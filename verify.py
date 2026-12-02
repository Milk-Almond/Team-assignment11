"""Regression checks for the Lab 10 acceptance rules. No model or network required."""
import tempfile
from pathlib import Path

from packets import ROOT, digest, prepare, read
from moe import draft, review, states, submit
from replay import replay

def must_block(call, expected):
    try:
        call()
    except (ValueError, FileExistsError) as err:
        assert expected.lower() in str(err).lower(), err
    else:
        raise AssertionError("Expected operation to be blocked: " + expected)

def check():
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp)
        results = {}
        for key in ("A", "B", "B-hold", "C", "B-double", "A-thin"):
            folder = out / key
            file = replay(key, folder)
            history = states(folder)
            assert len(history) == 7
            assert all(1 <= len(h) <= 2 for h in history.values())
            assert not (folder / "review.json").exists()
            results[key] = history
            print(key, sum(len(h) for h in history.values()), "attempts;", file.name)
        old, new = results["B"]["05_adoption"]
        assert old["returned_version"] == "1.0-team-review" and old["status"] == "retry"
        assert new["returned_version"] == "1.2-team-review" and new["status"] == "valid"
        assert old["packet_sha256"] == new["packet_sha256"]
        for key, slot in (("C", "07_landscape"), ("B-double","05_adoption")):
            history = results[key][slot]
            assert [r["status"] for r in history] == ["retry", "unavailable"]
            assert history[0]["packet_sha256"] == history[1]["packet_sha256"]
            must_block(lambda: submit(out/key,slot,ROOT/"evidence/faults/old-adoption.json","test","fixture"),"closed")
        for k in ("B", "B-hold", "C", "A-thin"):
            assert results[k]["03_promethean"][-1]["status"] == "qualified"
        assert len(results["A-thin"]["04_diffusion"]) == 1
        assert results["A-thin"]["04_diffusion"][0]["status"] == "qualified"
        b = read(out/"B/case.json")
        hold = read(out/"B-hold/case.json")
        assert [k for k in b if b[k] != hold[k]] == ["capabilities_constraints"]
        assert digest(out/"B/evidence.md") == digest(out/"B-hold/evidence.md")
        for slot in results["B"]:
            a = read(out/"B"/results["B"][slot][-1]["raw"])
            h = read(out/"B-hold"/results["B-hold"][slot][-1]["raw"])
            assert a["general_et_finding"] == h["general_et_finding"]
            if slot == "05_adoption":
                assert a["recommendation_management_implication"].startswith("BOUNDED_EXPERIMENT:")
                assert h["recommendation_management_implication"].startswith("DEFER:")
        run = out / "B"
        before = digest(run/"brief.md")
        # Disposable test identity, never part of the team's recorded decisions.
        receipt = review(run,"Test fixture","request-evidence","Test hold","Test only","Test owner","Test trigger")
        assert read(receipt)["draft_sha256"] == before == digest(run/"brief.md")
        must_block(lambda: review(run,"Test fixture","accept","Test","Test","Test","Test"),"exist")
        fresh = out / "fresh"
        prepare("B",fresh)
        must_block(lambda: draft(fresh),"awaiting")
        packet = fresh/"packets/05_adoption.txt"
        packet.write_bytes(packet.read_bytes() + b"changed")
        must_block(lambda: states(fresh),"changed")
        print("PASS • six replays, retry limits, abstentions, permission contrast, protected draft and tamper checks")

if __name__ == "__main__":
    check()
