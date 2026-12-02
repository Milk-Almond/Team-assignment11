# Orchestration and synthesis

The [Lab 10 design](https://github.com/Milk-Almond/Team-Assignment10/blob/eac81b6363cace94fbbc0becf809158ecce668c6/README.md) routes every complete case to the seven committed specialists. The same intake, dated register and decision owner reach every slot. Distinct instructions and identities provide the seven analytical perspectives. This is an application-level MoE, with ChatGPT as the interactive model runtime.

```mermaid
flowchart TD
 I[Review intake and decision owner] --> D{Scope clear?}
 D -->|No| Q[Request clarification]
 D -->|Yes| P[Freeze seven independent packets]
 P --> V{Validate each raw reply}
 V -->|Valid or abstaining| T[Close slot and preserve evidence]
 V -->|First failure| R[Retry unchanged packet once]
 R --> V
 V -->|Second failure| U[Close slot as unavailable]
 T --> S[Compare positions across seven slots]
 U --> S
 S --> H[Human reviews draft and claims]
 H --> J[Record disposition and reopening trigger]
```

| Stage | Operator rule and implementation |
| --- | --- |
| Intake and freeze | Check the 11-field intake and the decision owner. Pin case revision, evidence cutoff, contract files, specialist identities and packet hashes. The application rejects missing required fields. Ambiguity and the authority of a proposed owner require human judgment. See packets.py. |
| Independent dispatch | Each slot receives the course-built prompt plus the common dated register. Keep model sessions independent across specialists. The operator associates each returned file with the issued packet. |
| Validation and failure | moe.py archives the original bytes. It checks the frozen schemas' object, array, string and required-key constraints and exact metadata. A valid abstention is terminal. For a stale identity, compare the expected and returned metadata, diagnose the routed packet and use the single retry. The operator owns further diagnosis after closure. |
| Synthesis | Wait for seven terminal outcomes. Keep general technology, application and organization in distinct fields. Compare competing positions concerning the same action and horizon. Distinguish local novelty from broad significance. Cite the originating specialist and a dated source for each consequential inference. Identify the alternative, what could reverse the decision, next owner and reopening condition. |
| Missing or contested evidence | A failed response has no vote and contributes no findings. Show both positions, why the discrepancy matters, and which missing observation would resolve it. A majority count or mean confidence cannot resolve a disagreement. If an unavailable specialist could reverse the decision, ask for human review and the relevant evidence. |
| Management brief | The automatic draft retains attributed recommendations, limitations and triggers. An optional case-specific management narrative supplies a short synthesis. Every narrative citation must resolve to a validated expert's own evidence list. Source relevance, completeness and accurate paraphrase require editorial review. |
| Decision | A human may accept, modify, reject or request evidence. Keep reviewer, decision time, rationale, scope, next owner, reopening trigger and the draft fingerprint separately. Refer matters outside the reviewer’s delegated scope to the authorized owner. |

The interactive operator cannot prove a schema-valid file came from the intended conversation solely by inspecting the JSON. Retain the original session reference and packet hash. A proof of receipt or authenticated decision log would require a separately approved change to this prototype.
