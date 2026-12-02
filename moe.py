#!/usr/bin/env python3
"""Milk Almonds • local course MoE. Run with --help for the operator commands."""
import argparse
import json
import re
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from packets import ROOT, VERSION, digest, prepare, read, schema_check, write

def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def checked(run):
    m = read(run / "run.json")
    if m["version"] != VERSION:
        raise ValueError("Use the application version recorded in run.json")
    for name, checksum in m["files"].items():
        if digest(run / name) != checksum:
            raise ValueError("Frozen run input changed: " + name)
    return m

def attempts(run, slot):
    folder = run / "attempts" / slot
    rows = []
    for path in sorted(folder.glob("*.json")):
        record = read(path)
        if digest(run / record["raw"]) != record["raw_sha256"]:
            raise ValueError("Archived reply changed: " + record["raw"])
        rows.append(record)
    return rows

def submit(run, slot, raw, operator, runtime, origin=None):
    m = checked(run)
    if slot not in m["experts"]:
        raise ValueError("Unknown slot: " + slot)
    if not operator.strip() or not runtime.strip():
        raise ValueError("Record the operator and runtime")
    history = attempts(run, slot)
    if history and history[-1]["status"] != "retry":
        raise ValueError("Slot is closed: " + slot)
    expert = m["experts"][slot]
    n = len(history) + 1
    data = raw.read_bytes()
    returned = None
    try:
        answer = json.loads(data.decode("utf-8"))
        if isinstance(answer, dict) and isinstance(answer.get("agent"), dict):
            returned = answer["agent"].get("version")
        schema_check(answer, read(ROOT / "core/output_schema.json"))
        if answer["agent"] != expert["agent"]:
            raise ValueError("Identity mismatch: expected " + str(expert["agent"]) + ", received " + str(answer["agent"]))
        status, reason = "valid", "Schema and exact specialist identity match."
        requests = answer["abstention_or_more_information_needed"]
        # Some specialists combine a usable finding with an explicit partial abstention.
        levels = [answer[key] for key in ("general_et_finding", "application_finding", "organization_specific_finding")]
        explicit_level_abstention = any(re.match(r"\s*(?:I |we )?abstain\b", field, re.I) for field in levels)
        if explicit_level_abstention or any(re.search(r"\b(abstain(?:s|ing)?|abstention)\b", item, re.I) for item in requests):
            status, reason = "qualified", "Explicit abstention language; inspect scope and information requests."
    except (UnicodeError, ValueError) as error:
        status = "retry" if n == 1 else "unavailable"
        reason = str(error)
    folder = run / "attempts" / slot
    folder.mkdir(parents=True, exist_ok=True)
    raw_path = folder / f"{n}.raw"
    # Exclusive creation also prevents two operators writing the same ordinal.
    with raw_path.open("xb") as f:
        f.write(data)
    log = dict(case_id=m["case_id"], revision=m["revision"], slot=slot, attempt=n, expected_version=expert["agent"]["version"],
               returned_version=returned, status=status, reason=reason, operator=operator, runtime=runtime,
               recorded_utc=utc(), packet_sha256=m["files"][expert["packet"]], raw=raw_path.relative_to(run).as_posix(),
               raw_sha256=digest(raw_path), origin=origin or "Operator supplied the response for this frozen packet.")
    try:
        write(folder / f"{n}.json", log)
    except BaseException:
        raw_path.unlink()
        raise
    return log

def states(run):
    m = checked(run)
    return {slot: attempts(run, slot) for slot in m["experts"]}

def source_ids(text, known):
    return [s for s in known if re.search(r"(?<![A-Za-z0-9_])" + re.escape(s) + r"(?![A-Za-z0-9_])", text)]

def draft(run, narrative=None):
    all_rows = states(run)
    pending = [s for s, h in all_rows.items() if not h or h[-1]["status"] == "retry"]
    if pending:
        raise ValueError("Awaiting response or single retry: " + ", ".join(pending))
    c, route = read(run / "case.json"), read(run / "routing.json")
    valid, missing = {}, []
    for slot, history in all_rows.items():
        last = history[-1]
        if last["status"] == "unavailable":
            missing.append(slot)
        else:
            valid[slot] = read(run / last["raw"])
    lines = [f"# Decision brief · {route['id']} / r{route['revision']}", "",
             "**Draft for human review**", "", c["management_question"], "",
             f"Decision owner: {route['decision_owner']}  ", f"Horizon: {c['time_horizon']}  ",
             f"Evidence cutoff: {route['cutoff']} · {VERSION}", ""]
    known = route["source_ids"]
    if narrative:
        summary = read(narrative)
        for field in ("proposed_action", "general", "application", "organization", "tradeoff_and_dissent", "fallback", "reopen"):
            part = summary[field]
            if not part["text"].strip() or not part["references"]:
                raise ValueError(f"Missing narrative or references in {field}")
            citations = []
            for ref in part["references"]:
                slot, sid = ref.split("/")
                if slot not in valid or sid not in known:
                    raise ValueError(f"Unknown or unavailable citation: {ref}")
                if not any(sid in source_ids(e["source_or_reference"], known) for e in valid[slot]["evidence"]):
                    raise ValueError(f"No matching evidence entry for {ref}")
                citations.append(f"[{ref}]({all_rows[slot][-1]['raw']})")
            lines.extend([f"**{field.replace('_', ' ').capitalize()}**  ", part["text"] + " " + " · ".join(citations), ""])
    else:
        lines.extend(["## Proposed action and decision gates", ""])
        if missing:
            lines += ["**Request evidence before extending scope.** The missing judgments below can change the action.", ""]
        for slot in ("05_adoption", "06_organizational", "07_landscape"):
            if slot in valid:
                ans = valid[slot]
                lines += [f"**{ans['agent']['name']}**  ", ans["recommendation_management_implication"], "",
                          "Reopen when: " + " ".join(ans["change_monitoring_triggers"]), ""]
        lines += ["The reviewer must compare scope, tradeoffs and cited sources across the independent positions below before recording a disposition.", ""]
    lines.extend(["## Routing and missing expertise", ""])
    for slot, history in all_rows.items():
        last = history[-1]
        trace = " → ".join(f"[{r['status']}]({r['raw']})" for r in history)
        lines += [f"- {slot} ({last['expected_version']}): {trace}."]
        if slot in missing:
            why = {"05_adoption":"The bounded adoption judgment and its reversal conditions are missing. Ask the responsible owner which missing evidence would change the proposed action.",
                   "07_landscape":"The comparison of alternatives lacks its specialist judgment. Obtain independent evidence before ranking options."}.get(slot,"This analytical dimension has no validated response. Ask its owner what evidence could change the decision.")
            lines += [f"  {why} Operator for follow-up: {last['operator']}. See both attempts."]
    lines += ["", "## Specialist findings and evidence for review", "",
              "The following statements are attributed to their originating expert. Source IDs establish traceability; the reviewer checks relevance, factual support, and same-level disagreements. Retain both positions where they diverge.", ""]
    for slot, a in valid.items():
        lines.extend([f"### {slot} · {a['agent']['name']}", ""])
        for label, field in (("General technology","general_et_finding"),("Application","application_finding"),
                             ("Organization","organization_specific_finding"),("Value","value_opportunity_implication"),
                             ("Risk and governance","risk_governance_implication"),("Confidence","confidence_and_uncertainty"),
                             ("Recommendation","recommendation_management_implication")):
            lines += [f"**{label}**  ", a[field], ""]
        for label, field in (("Counterevidence and limitations","contrary_evidence_or_limitations"),
                             ("Abstention and evidence requests","abstention_or_more_information_needed"),("Reopening triggers","change_monitoring_triggers")):
            lines.extend([f"**{label}**", ""] + ["- " + x for x in a[field]] + [""])
        lines += ["**Claim ledger**", ""]
        for item in a["evidence"]:
            ids = source_ids(item["source_or_reference"], known)
            flag = ", ".join(ids) or "UNMATCHED — exclude from decisive synthesis"
            lines += [f"- [{flag}] {item['claim']} ({item['source_or_reference']}, {item['date_or_recency']}). {item['notes']}"]
        lines += [""]
    output = run / "brief.md"
    rendered = "\n".join(lines) + "\n"
    if output.exists() and output.read_text(encoding="utf-8") != rendered:
        raise ValueError("A different draft is already frozen. Create a new run or use a separate human disposition.")
    output.write_text(rendered, encoding="utf-8")
    return output

def review(run, person, decision, reason, scope, owner, trigger):
    checked(run)
    if not (run / "brief.md").exists():
        raise ValueError("Freeze the draft before review")
    if not all(s.strip() for s in (person, reason, scope, owner, trigger)):
        raise ValueError("Complete all human disposition fields")
    receipt = dict(reviewer=person, disposition=decision, reasoning=reason, scope=scope, next_owner=owner,
                   reopening_trigger=trigger, recorded_utc=utc(), draft_sha256=digest(run / "brief.md"))
    path = run / "review.json"
    with path.open("x", encoding="utf-8") as f:
        json.dump(receipt, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return path

def demo(key, out):
    from replay import replay
    if out is None:
        out = Path(tempfile.mkdtemp(prefix="milk-almonds-")) / key
    return replay(key, out)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="command", required=True)
    d = commands.add_parser("demo", help="Replay a preserved technical run offline")
    d.add_argument("case", nargs="?", default="A", choices=["A", "A-thin", "B", "B-hold", "B-double", "C"])
    d.add_argument("--out", type=Path)
    prep = commands.add_parser("prepare", help="Build seven independent packets for an included case or a custom case directory")
    prep.add_argument("case")
    prep.add_argument("run", type=Path)
    sub = commands.add_parser("submit", help="Archive a raw reply and check it against the frozen contract")
    sub.add_argument("run", type=Path); sub.add_argument("slot"); sub.add_argument("raw", type=Path)
    sub.add_argument("--operator", required=True); sub.add_argument("--runtime", required=True)
    stat = commands.add_parser("status"); stat.add_argument("run", type=Path)
    ds = commands.add_parser("draft"); ds.add_argument("run", type=Path); ds.add_argument("--narrative", type=Path)
    rv = commands.add_parser("review"); rv.add_argument("run", type=Path)
    rv.add_argument("--decision", choices=["accept", "modify", "reject", "request-evidence"], required=True)
    for k in ("reviewer","reason","scope","owner","trigger"):
        rv.add_argument("--" + k, required=True)
    args = p.parse_args()
    if args.command == "demo":
        output = demo(args.case, args.out)
        print(output.read_text(encoding="utf-8").split("## Specialist findings")[0])
        print("Full brief and audit:", output.resolve())
    elif args.command == "prepare":
        prepare(args.case, args.run)
        print("Seven packets ready:", (args.run / "packets").resolve())
    elif args.command == "submit":
        entry = submit(args.run, args.slot, args.raw, args.operator, args.runtime)
        print(entry["status"], entry["reason"])
    elif args.command == "status":
        for s, hist in states(args.run).items():
            print(s, " → ".join(h["status"] for h in hist) or "awaiting")
    elif args.command == "draft":
        print(draft(args.run, args.narrative).resolve())
    elif args.command == "review":
        print(review(args.run, args.reviewer, args.decision, args.reason, args.scope, args.owner, args.trigger).resolve())

if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(str(exc))
