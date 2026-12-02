# Run the seven-expert advisor

## 1. Show the frozen demo

Open Terminal in the downloaded project folder. Use Python 3.9+ on macOS or Linux. On Windows, run the same commands in WSL. A private repository requires a GitHub account with read access for download. The downloaded folder runs offline.

```sh
python3 moe.py demo A --out runs/stockroom
```

Open `runs/stockroom/brief.md`. The top section is the decision brief. The appendix retains the three context levels, risk, confidence, evidence and dissent for each available specialist. In `attempts/`, the numbered `.raw` files preserve the exact replies and the numbered `.json` files show validation details. `historical-review.md` is the November 24 decision on the original stockroom brief. A new review is a separate action.

For a short presentation, run:

```sh
python3 moe.py demo B
python3 moe.py demo B-hold
python3 moe.py demo C
```

First show Adoption's change from a bounded experiment to deferral. Then open C's Landscape failure log and show where the manager can find the missing comparison. The optional `--out` directory must be new so a prior run is preserved. Omitting it creates a unique temporary directory. `demo B-double` and `demo A-thin` replay the other two hostile tests. Each demo rebuilds packets and revalidates archived model output. It incurs no model calls.

## 2. Run a fresh case with ChatGPT or Codex

1. Use a teaching case such as `B`, or copy `cases/B/` to a new folder. Edit `case.json` with the 11 required intake fields, `evidence.md` with dated, scoped sources and stable IDs, and `routing.json` with case ID, revision, cutoff, source IDs and decision owner. Clarify an ambiguous organization, question or owner before dispatch. Record what remains unknown.
2. Prepare the run. Example: `python3 moe.py prepare B runs/live-drafting`. For a custom folder use its path in place of `B`. Seven self-contained text files will appear under `runs/live-drafting/packets/`.
3. Open **one fresh ChatGPT conversation per packet**. Paste or upload that entire packet and request the JSON response. In Codex, each isolated specialist session should read only its assigned packet and return the original response. Keep the original model text byte-for-byte, including a malformed response or Markdown fence. Save it to a file. Record the actual operator and model/session reference. Do not feed one expert another expert's answer.
4. Submit each reply to the matching run and slot. For example, replace the example filename and operator/runtime strings:

```sh
python3 moe.py submit runs/live-drafting 05_adoption my-reply.txt --operator "Your name" --runtime "ChatGPT, model and session reference"
python3 moe.py status runs/live-drafting
```

Use the seven slot names from the packet filenames. A first formatting or identity failure returns `retry`. Repeat **that same packet once** and submit the untouched reply. A second failure closes the slot as `unavailable`. A valid response can be `qualified` because its author abstained from part of the judgment. It goes directly to synthesis. If no response was received, record the observed service error as a raw failed attempt with an accurate runtime note. Never invent a model response.

5. Build the brief after the seven slots have dispositions. For a first working run:

```sh
python3 moe.py draft runs/live-drafting
```

This builds an attributed decision draft plus the full evidence ledger. For a concise management summary, use the checked replies, register and [synthesis rules](records/orchestration.md) to author a narrative **before freezing the draft**. Follow the seven-field JSON structure in [B's narrative](evidence/narratives/B.json), replacing all prose and references with case-specific findings. Then run `python3 moe.py draft runs/live-drafting --narrative my-narrative.json`. The program checks that every cited source ID occurs in the cited valid expert's evidence. The reviewer checks entailment, conflicting positions and missing authority. A different draft needs a new run; preserve the original.

6. An actual reviewer reads the brief and evidence, checks the scope of their authority, and records a disposition. Fill in the placeholders with a real decision:

```sh
python3 moe.py review runs/live-drafting --reviewer "<reviewer name>" --decision request-evidence --reason "<reason>" --scope "<scope within your remit>" --owner "<next owner>" --trigger "<evidence or date for reopening>"
```

Supported decisions are `accept`, `modify`, `reject` and `request-evidence`. For a modification, state the replacement action in the scope and explain the change. The command writes a separate `review.json` with a UTC timestamp and draft SHA-256. It preserves the draft and refuses to replace an existing decision. It does not authenticate identity or grant institutional authority.

## 3. Verify the checkout

```sh
python3 tools/check_frozen_core.py
python3 verify.py
```

The second command uses temporary folders. Its review test uses a disposable fixture identity. It never signs a team disposition. To re-run the first candidate, download the [RC1 checkpoint](https://github.com/Milk-Almond/Team-assignment11/tree/cea17745a88c1f005608beb93691ed33d0b6ba9a) into its own folder and run `python3 moe.py demo B`.
