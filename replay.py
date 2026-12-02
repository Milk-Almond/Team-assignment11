"""Replay the recorded bytes through the normal packet, validation and synthesis path."""
import shutil
from pathlib import Path

from packets import ROOT, digest, prepare, read
from moe import draft, submit

def replay(key, run):
    index = read(ROOT / "evidence/index.json")[key]
    prepare(index["case"], run)
    frozen = read(run / "run.json")
    if frozen["files"] != index["prepared_hashes"]:
        raise ValueError("The current packets differ from the recorded run")
    for attempt in index["attempts"]:
        src = ROOT / attempt["raw"]
        if digest(src) != attempt["raw_sha256"]:
            raise ValueError("Recorded output changed: " + attempt["raw"])
        slot = attempt["slot"]
        origin = attempt["origin"]
        if key == "A":
            original = ROOT / "archive/stockroom" / (slot + ".prompt.txt")
            if digest(original) != attempt["original_packet_sha256"]:
                raise ValueError("Historical packet changed: " + slot)
            origin += " Original Lab 10 packet SHA-256: " + digest(original)
        log = submit(run, slot, src, "Codex replay operator", attempt["runtime"], origin)
        if log["status"] != attempt["expected_status"]:
            raise ValueError(f"{slot}: replay status {log['status']} differs from the archived observation")
    summary = ROOT / "evidence/narratives" / (key + ".json")
    brief = draft(run, summary)
    if key == "A":
        shutil.copyfile(ROOT / "archive/stockroom/team-review.md", run / "historical-review.md")
    return brief
