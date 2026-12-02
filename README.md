# Milk Almonds | Emerging Technology Decision Advisor

**Team Lab 11 · approved final demonstration version `lab11-rc2`**  
Seven specialists advise a manager on one technology, application and organization. Each gets the same case and evidence. The application checks the returned identity, retains failed attempts, shows disagreements and leaves the decision to a named reviewer.

[Run the advisor](RUN_AGENT.md) · [Three-case system test report](reports/system-test.md) · [Seven specialist versions](manifest.json) · [Original acceptance criteria](records/acceptance-baseline.md)

[Submission report (PDF)](submission/Team_Lab_11_Milk_Almonds_System_Test_Report.pdf) · [Editable report (Word)](submission/Team_Lab_11_Milk_Almonds_System_Test_Report.docx)

## Run the demonstration

From a terminal on macOS or Linux with Git and Python 3.9 or later:

```sh
git clone https://github.com/Milk-Almond/Team-assignment11.git
cd Team-assignment11
python3 moe.py demo A
```

The command prints the proposed decision and the location of the full Markdown brief and audit trail. It runs offline with Python's standard library. Use `python3 moe.py demo B`, then `python3 moe.py demo B-hold` to see why removing sandbox permission changes the decision. Use `python3 moe.py demo C` to inspect a missing expert. Run `python3 verify.py` for the complete regression check.

**中文使用说明**　已经下载仓库的话，直接在仓库目录运行第三行。演示命令读取已保存的专家回答，重新执行校验和综合。要让七个专家分析一个新问题，请按 [RUN_AGENT.md](RUN_AGENT.md) 准备案例，在七个独立的 ChatGPT 对话中运行，再将原始回答交回本地程序。课程工作流无需 API key。

## What the candidate demonstrates

| Case | Management decision under test | Observed result |
| --- | --- | --- |
| A · NYU stockroom robot | Design a comparison or begin powered testing? | Plan the comparison, prioritize the staff-cart baseline, and defer the powered trial. The historical team review relates to the Lab 10 brief. |
| B · Internal drafting | Is a four-week shadow comparison supportable? | With assumed sandbox permission, Adoption recommends a capped experiment. Readiness requests evidence before entry. Removing permission changes Adoption to defer. |
| C · On-premises versus hosted accelerators | Can the sponsor select a provider or run a benchmark on the available evidence? | Two invalid Landscape attempts close the slot. The draft requests independent comparison and facilities evidence and withholds a procurement ranking. |

**Team decision.** On December 1, 2026, Milk Almonds approved `lab11-rc2` for the final demonstration. Reviewers retain responsibility for deciding whether the evidence supports each management recommendation. [Decision and team roles](records/handoff.md#final-demonstration-decision) · [Workshop runs](records/workshop/README.md) · [System test results](reports/system-test.md)

## Follow a decision through the repository

| Artifact | Use |
| --- | --- |
| [RUN_AGENT.md](RUN_AGENT.md) | Offline demonstration, a fresh ChatGPT run and the review procedure |
| [Integration rules](records/orchestration.md) | Routing diagram, retry rule, synthesis boundaries and operator ownership |
| [Version manifest](manifest.json) and [seven Agent Records](records/agents) | Pinned commits, local snapshots, checksums and specialist limitations |
| [Three-case report](reports/system-test.md) and [case briefs](reports) | Expected versus actual behavior across six runs and the formal evidence gaps |
| [Attempt index](evidence/index.json) and [raw responses](evidence/responses) | Input fingerprints, runtime, raw bytes, source paths and original fault injections |
| [First-candidate failure](records/rc1/failure.md) and [first-candidate commit](https://github.com/Milk-Almond/Team-assignment11/commit/cea17745a88c1f005608beb93691ed33d0b6ba9a) | Reproduce the original missed abstention before the RC2 correction |
| [Source checks](records/source-verification.md) and [handoff](records/handoff.md) | Claim limits, human authority, contribution record and revision conditions |

The [Lab 10 design and reviewed stockroom run](https://github.com/Milk-Almond/Team-Assignment10/tree/eac81b6363cace94fbbc0becf809158ecce668c6) are the integration baseline. This repository includes all files necessary for a local replay.
