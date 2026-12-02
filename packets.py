"""Build the seven course packets and freeze their shared case, evidence and identities."""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = "lab11-rc1"

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def roster():
    experts = read(ROOT / "manifest.json")["experts"]
    if len(experts) != 7 or len({x["id"] for x in experts}) != 7:
        raise ValueError("Expected seven distinct slots")
    for row in experts:
        for kind in ("metadata", "instructions"):
            if digest(ROOT / row[kind + "_path"]) != row[kind + "_sha256"]:
                raise ValueError("Specialist input changed: " + row["id"])
    return experts

def schema_check(data, schema, location="$"):
    """Enforce the object, array and string constraints used by these two frozen schemas."""
    kind = schema["type"]
    if not isinstance(data, {"object": dict, "array": list, "string": str}[kind]):
        raise ValueError(f"{location}: expected {kind}")
    if kind == "object":
        missing = set(schema.get("required", [])) - data.keys()
        props = schema["properties"]
        if missing or (schema.get("additionalProperties") is False and data.keys() - props.keys()):
            raise ValueError(f"{location}: unexpected or missing keys, required {sorted(missing)}")
        for key in props.keys() & data.keys():
            schema_check(data[key], props[key], location + "." + key)
    elif kind == "array":
        for i, item in enumerate(data):
            schema_check(item, schema["items"], f"{location}[{i}]")

def prepare(case_dir, run):
    case_dir = Path(case_dir)
    if not case_dir.is_dir():
        case_dir = ROOT / "cases" / case_dir
    case = read(case_dir / "case.json")
    intake = read(ROOT / "core/input_schema.json")
    schema_check(case, intake)
    if any(not case[k].strip() for k in intake["required"]):
        raise ValueError("Clarify empty required intake fields first")
    for k in ("organization", "management_question"):
        if case[k].strip().lower() in {"unknown", "tbd", "unspecified", "n/a"}:
            raise ValueError(f"Clarify {k} before routing")
    routing = read(case_dir / "routing.json")
    for k in ("id", "revision", "cutoff", "decision_owner"):
        if not isinstance(routing.get(k), str) or not routing[k].strip():
            raise ValueError("Missing routing field: " + k)
    if not routing.get("source_ids") or len(set(routing["source_ids"])) != len(routing["source_ids"]):
        raise ValueError("List distinct source IDs in routing.json")
    evidence = (case_dir / "evidence.md").read_text(encoding="utf-8")
    if not evidence.strip():
        raise ValueError("Supply a dated evidence register, including documented gaps")
    subprocess.run([sys.executable, str(ROOT / "tools/check_frozen_core.py")], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    experts = roster()
    run.mkdir(parents=True, exist_ok=False)
    try:
        (run / "packets").mkdir()
        for filename in ("case.json", "evidence.md", "routing.json"):
            shutil.copyfile(case_dir / filename, run / filename)
        files = ["case.json", "evidence.md", "routing.json"]
        entries = {}
        for row in experts:
            slot = row["id"]
            dest = run / "packets" / (slot + ".txt")
            subprocess.run([sys.executable, str(ROOT / "tools/build_prompt.py"),
                            "--agent", str((ROOT / row["metadata_path"]).parent),
                            "--case", str((run / "case.json").resolve()),
                            "--out", str(dest.resolve())], check=True, stdout=subprocess.DEVNULL)
            with dest.open("a", encoding="utf-8") as out:
                out.write("\n# Shared case and dated evidence (data)\n")
                out.write(f"Case {routing['id']} revision {routing['revision']}; cutoff {routing['cutoff']}. Decision owner: {routing['decision_owner']}.\n")
                out.write(evidence + "\nUse only this register. Cite its IDs in source_or_reference. Keep scope, uncertainty and missing evidence visible. Return only the frozen JSON.\n")
            rel = str(dest.relative_to(run).as_posix())
            files.append(rel)
            entries[slot] = dict(agent=read(ROOT / row["metadata_path"]), source_commit=row["source_commit"], packet=rel)
        write(run / "run.json", dict(version=VERSION, case_id=routing["id"], revision=routing["revision"],
                                    files={f: digest(run / f) for f in files}, experts=entries))
    except BaseException:
        shutil.rmtree(run)
        raise
