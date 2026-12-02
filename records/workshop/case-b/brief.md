# Decision brief · B / r1

**Draft for human review**

Should the practice director run a four-week internal shadow drafting comparison now, and when should they reconsider?

Decision owner: Practice director, subject to information-governance approval  
Horizon: Four weeks; reassess at day 28 or earlier on a stop event.  
Evidence cutoff: 2026-11-03 · lab11-rc2

**Proposed action**  
Consider the four-week, internal-only shadow comparison under the assumed sandbox permission. Hold the start until the practice director confirms the proposed cap, reviewer coverage and stop delegation. [05_adoption/B1](attempts/05_adoption/2.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**General**  
NIST identifies confabulation as an evaluation risk. The packet contains no measured local benefit and no representative peer adoption series. [04_diffusion/S1](attempts/04_diffusion/1.raw) · [06_organizational/S1](attempts/06_organizational/1.raw)

**Application**  
Use matched manual and assisted summaries. Count time spent checking and correcting source-linked claims. Proposed thresholds and the USD 2,000 cap are design inputs. Client delivery is outside scope. [02_innovation/B1](attempts/02_innovation/1.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**Organization**  
Permission for synthetic or public documents is a case assumption. Two trained analysts do not establish demonstrated error-detection ability, reserved time, or an incident backup. [06_organizational/B1](attempts/06_organizational/1.raw)

**Tradeoff and dissent**  
Adoption recommends a bounded experiment; Organizational Adoption requests readiness evidence before it starts. Waiting delays a reversible learning opportunity. Beginning without review coverage could allow a material error to escape. [05_adoption/B1](attempts/05_adoption/2.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**Fallback**  
Continue manual drafting. Stop the shadow run on out-of-scope access, an escaped material error, or a breached spending cap. Keep every draft internal. [05_adoption/B1](attempts/05_adoption/2.raw)

**Reopen**  
The practice director should review scope, cap, seeded-error checks and coverage before starting. Reassess matched outcomes on day 28 or at the first stop event. [05_adoption/B1](attempts/05_adoption/2.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

## Routing and missing expertise

- 01_creation (team-1.0.0): [valid](attempts/01_creation/1.raw).
- 02_innovation (lab4-team-approved-v1.0): [valid](attempts/02_innovation/1.raw).
- 03_promethean (0.1.3-team): [qualified](attempts/03_promethean/1.raw).
- 04_diffusion (1.0-team-synthesis): [qualified](attempts/04_diffusion/1.raw).
- 05_adoption (1.2-team-review): [retry](attempts/05_adoption/1.raw) → [valid](attempts/05_adoption/2.raw).
- 06_organizational (team-subagent-6-v1.0.0): [valid](attempts/06_organizational/1.raw).
- 07_landscape (lab09-landscape-v1.0.0-rc1): [valid](attempts/07_landscape/1.raw).

## Specialist findings and evidence for review

The following statements are attributed to their originating expert. Source IDs establish traceability; the reviewer checks relevance, factual support, and same-level disagreements. Retain both positions where they diverge.

### 01_creation · Emerging Technology Creation Agent

**General technology**  
The system specified in B1 combines document retrieval with language-model generation. In functional terms, retrieval supplies candidate source passages and generation composes a draft from them. This is an interpretation of the architecture named in the intake. The register contains no dated predecessor research, development milestones or evidence of the original motivation for combining the two. NIST identified confabulation as a generative AI risk by July 2024 (S1). That date documents a risk assessment, not the invention of retrieval-assisted drafting.

**Application**  
Document retrieval can give an analyst passages to check when drafting a summary, although a retrieved passage can be relevant to a topic without supporting the particular claim. Language generation can assemble passages into readable prose, but a draft can combine details into an unsupported assertion (S1). A source link aids inspection. It does not demonstrate that the claim follows from the original. Compare manual drafting with retrieval plus manual drafting and with retrieval plus model drafting on the same assignments to distinguish search savings from composition savings.

**Organization**  
In the hypothetical firm, B1 assumes permission for public or synthetic documents in an isolated read-only sandbox. That narrow scope, two trained analysts and an existing manual baseline make a four-week shadow comparison possible within the exercise. Count both reviewers’ time. The results cannot establish performance on client documents or authorize client delivery.

**Value**  
The generation step adds value only if review-inclusive drafting time improves versus manual work and retrieval-assisted manual work, with comparable coverage and no loss of material accuracy. Record disagreements, omissions and correction time as well as first-draft time.

**Risk and governance**  
The practice director owns the comparison subject to information governance. Keep the corpus to permitted public or synthetic material, restrict drafts to the two analysts’ internal review, and exclude client delivery, client data and operational reliance.

**Confidence**  
Historical confidence is low because the dossier lacks primary lineage sources. Confidence is moderate in the task mapping as a functional interpretation. Local outcome confidence is low until paired assignments have been timed and reviewed.

**Recommendation**  
Run the four-week internal shadow comparison under the intake’s assumed sandbox permission once the director confirms the proposed USD 2,000 cap and evaluation criteria. Retain manual drafting as the operational process. Review the comparison at day 28.

**Counterevidence and limitations**

- A manual author using retrieval alone could realize the same search-time savings while avoiding generated claims that need correction.
- Neither NIST guidance nor the intake measures drafting time, review burden or error rates for this firm.

**Abstention and evidence requests**

- Request dated primary sources on retrieval and language generation before assigning a chronology, inventors, or causal motives.
- Obtain a paired baseline and reviewer adjudications before estimating local benefits.

**Reopening triggers**

- Stop the comparison on a material error escaping review, out-of-scope access or spending above the agreed cap.
- At day 28 compare accuracy, omissions and total analyst minutes. Reconsider the generation step if retrieval plus manual drafting performs equally well.

**Claim ledger**

- [S1] NIST identifies confabulation as an evaluation risk. (S1 | NIST, AI 600-1, section 2.2, July 2024; register cutoff 2026-11-03.). Provides a reason to test claims against originals. Supplies no local incidence, chronology of retrieval-assisted drafting, or productivity estimate.
- [S2] Risk tolerance depends on the organization and use context. (S2 | NIST, AI RMF 1.0, section 1.2.2, January 2023; register cutoff 2026-11-03.). Does not confer authority to access a corpus or distribute a draft.
- [B1] Permission for public or synthetic sandbox documents is assumed in the exercise. The scope, staffing and budget proposal come from the hypothetical intake. (B1 | Hypothetical professional-services firm intake, Case snapshot 2026-11-03.). No measured outcomes, independent validation or general deployment permission.

### 02_innovation · Innovation Classification Agent

**General technology**  
Retrieval-assisted document generation pairs source retrieval with drafting. The register gives no prior-art comparison, technical priority record, or evidence of product introduction, demand or economics. Technical invention is not established. The degree of technical change against earlier drafting models and any claim of industry-wide breakthrough are withheld.

**Application**  
Relative to manual research-summary drafting, the proposal moves the first draft and source-link assembly to a model. Two analysts still check material claims against the originals. This is prospective internal process innovation, provisionally incremental on the workflow dimension. If checking and correction absorb the drafting time saved, the change may amount only to a different authoring tool. There is no evidence of implementation, an external offer or a new revenue stream.

**Organization**  
Organizational Significance: Low for the four-week shadow comparison at the hypothetical professional-services firm. In this scope, two analysts can learn whether first-pass composition time shifts into verification. The firm could capture evidence about staff capacity, while client delivery, professional judgment and fees continue as before. The four weeks cannot establish business-model change.

**Value**  
Measure authoring, verification and correction time separately. The difference in total analyst minutes for comparable, equally accurate summaries is a candidate internal benefit. Draft speed alone could misstate it.

**Risk and governance**  
Keep the manual baseline, two-analyst checking and source record. The assumed permission covers only public or synthetic documents inside the isolated read-only sandbox. Exclude client data, client delivery and operational reliance.

**Confidence**  
High confidence that this case describes a proposal. Moderate confidence in the incremental workflow classification and low significance of the tightly bounded comparison. Evidence is insufficient for global novelty, achieved accuracy, time savings or full-practice significance.

**Recommendation**  
Give the practice director a classification hypothesis and a matched comparison design for the four-week decision. The exercise assumes scoped sandbox permission, while the proposed spending cap and thresholds remain for human disposition. Premature rollout could commit the practice on unmeasured savings. Delay would postpone evidence about verification effort.

**Counterevidence and limitations**

- Review, source tracing and corrections could consume the apparent gain from faster first drafting. Compare matched summaries using total analyst minutes and adjudicated errors after both reviews.
- A material process redesign would require evidence of a sustained change to analyst duties or new work capacity beyond this shadow exercise.

**Abstention and evidence requests**

- Obtain matched task and post-review error records before claiming an implemented improvement or estimating practice-wide gains.
- A dated prior-art comparison would be needed for technical invention or global degree of change.

**Reopening triggers**

- At day 28 compare total drafting and review minutes and residual material errors against the manual baseline. Reclassify only if the evidence changes the magnitude or stage.
- Stop and notify the practice director and information-governance owner on a material error escaping review, out-of-scope access, or breach of the spending cap.

**Claim ledger**

- [S1] Confabulation is a risk to evaluate when assessing generated text. (S1, July 2024, section 2.2). No measured error rate for the proposed tool, and no evidence of technical priority or productivity.
- [S2] Organizational context informs risk tolerance. (S2, January 2023, section 1.2.2). No authority to process a document or make a local commercial commitment.
- [B1] The intake proposes an internal four-week comparison, two reviewers, an isolated read-only sandbox and a USD 2,000 cap. It assumes permission for synthetic or public documents. (B1, 2026-11-03 cutoff). Only the named sandbox and records are in scope. The thresholds are proposals. No measured results are supplied.
- [B1] Retaining human claim checking and the same deliverable supports an incremental workflow classification. (B1, 2026-11-03 assessment). The comparison has yet to establish a meaningful improvement.

### 03_promethean · Team Promethean Classification Agent

**General technology**  
Abstain — insufficient evidence. At the 2026-11-03 cutoff, the prospective system is a retrieval-assisted language model used for document drafting, compared with human text work using conventional search, software and templates. The candidate constraint is the human time and expertise required to locate support and compose accurate text. S1 and S2 address risk, and neither observes performance against that baseline. Removal might restore manual drafting, but the register contains no suppression test. Economic production and access to knowledge are possible domains of impact. Neither shows demonstrated dissolution. Order of magnitude, widespread impact, paradigm shift, catalytic effect, democratizing effect and irreversibility are all unassessed after the sufficiency gate. There is no evidence on critical mass, complementary infrastructure or enduring dependence over a 10–20-year horizon. The course framework supplies the questions, not empirical measurements.

**Application**  
A source-linked internal summary is a proposed use. The retrieval-and-drafting mechanism is specified, but there is no field comparison or measured local deployment. Finding a cited document and establishing that it supports the exact claim are separate steps. Time spent checking and correcting the draft counts toward the comparison.

**Organization**  
The hypothetical intake assumes the firm may use public or synthetic documents in the isolated read-only sandbox. Two analysts can check claims against originals. The practice director has a manual baseline and four weeks for a shadow comparison with a proposed $2,000 cap. Client harm from disclosure or error limits the comparison to internal work.

**Value**  
Compare total analyst minutes per completed summary, material claims supported by originals, corrections and escaped errors on comparable assignments. Record both drafting and review time in both conditions.

**Risk and governance**  
Use only permitted public or synthetic materials. Keep drafts inside the read-only sandbox and away from client delivery and operational decisions. Both analysts check material claims against originals. Log discrepancies and any escape from review.

**Confidence**  
High confidence that this register cannot identify a technology category. Direction and size of review-inclusive time savings and accuracy differences remain unknown.

**Recommendation**  
Recommend that the practice director run the four-week internal shadow comparison under the exercise’s assumed permission, after agreeing the scoring rule and spending cap. The governance owner owns data scope. Review the matched results on day 28. Use local value and risk findings for any subsequent decision. Broader technological potential provides no independent basis for expansion.

**Counterevidence and limitations**

- The strongest case for significance is the possibility that retrieving support while drafting could reduce human effort. The strongest countercase is that verifying and correcting unsupported claims could consume the saving. Neither effect is quantified here.
- No capability study, comparison with optimized templates, evidence of tenfold improvement, or evidence of durable dependence appears in this register. The shared calibration for a different two-source dossier is inapplicable.

**Abstention and evidence requests**

- Withhold an incremental, breakthrough or Promethean classification pending credible comparative capability evidence. Withhold a client-facing or operational deployment endorsement.
- Record the agreed accuracy threshold and spending limit. Obtain paired local measurements before judging value.

**Reopening triggers**

- Stop on a material error escaping review, any access outside the allowed scope, or a breach of the approved cap.
- At day 28 of an authorized comparison, review time including corrections, accuracy relative to manual work and total cost. Refer material trade-offs to the director and governance owner.
- Revisit general significance on credible comparative performance evidence and independently observed dependence across contexts.

**Claim ledger**

- [S1] Confabulation warrants evaluating whether original sources support material claims. (S1 | NIST AI 600-1, §2.2, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, July 2024, register cutoff 2026-11-03). Inspected the supplied register entry. It supplies no observed drafting performance or local error frequency.
- [S2] Organizational context informs risk tolerance. (S2 | NIST AI RMF 1.0, §1.2.2, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf, January 2023, register cutoff 2026-11-03). Register summary only. It gives no approval or comparative capability evidence.
- [B1] Use of synthetic or public documents in the sandbox is assumed permitted for this exercise. (B1 | Hypothetical firm intake, 2026-11-03 case revision 1). Staff, scope, budget proposal and decision timing come from the intake. No outcome has been measured.

### 04_diffusion · Emerging Technology Diffusion Agent

**General technology**  
The register offers risk guidance for generative models and no representative observations of organizations using retrieval-assisted language models over time. Assignment to innovators, early adopters, early majority, late majority or laggards is indeterminate. NIST guidance exists, but its effect on spread is unmeasured.

**Application**  
For source-linked summaries of synthetic or public documents, relative advantage is an untested reduction in drafting and review time at comparable accuracy. Compatibility is plausible because the proposed workflow retains analyst checks against originals. Observe how those checks fit existing work. Complexity may increase when analysts must trace or repair unsupported claims. Record review steps and analyst minutes. Trialability is plausible for a shadow comparison and has not been demonstrated. Observability could come from paired time records and checks of material claims. No such results are supplied.

**Organization**  
The relevant peer unit is a professional-services firm that sustains this specific internal, human-checked workflow. The register supplies neither a count of eligible peer firms nor the number using it over a defined interval. Peer stage is indeterminate. The firm's moderate fast-follower posture describes its tolerance for a reversible experiment. Its manual baseline, trained analysts and isolated sandbox give it a way to learn locally within the assumed permission.

**Value**  
A paired comparison could show where analysts gain or lose time and whether both methods produce equally supportable material claims.

**Risk and governance**  
Keep inputs synthetic or public, drafts internal, and conclusions outside operational and client workflows. Check all material claims against the originals.

**Confidence**  
High confidence that the register cannot place the peer cohort on a diffusion curve. Performance, repeatability and time saved after review are unknown.

**Recommendation**  
There is no evidence of peer pressure to accelerate. Under the assumed sandbox permission the practice director can consider the four-week comparison now. Specify the baseline and review measures before collecting data. The Adoption Agent retains the final adoption recommendation.

**Counterevidence and limitations**

- Human checking could consume the time saved in drafting. Source links alone do not establish claim accuracy.
- Neither individual use, seat purchases nor product availability measures the number of firms sustaining this workflow. Peer leadership and ecosystem effects are unobserved.

**Abstention and evidence requests**

- Abstain from assigning a peer category or market share. Obtain a dated cohort definition, geography, period and firm-level usage counts.
- Obtain matched drafting and review times, errors found and errors escaping review before claiming local advantage.

**Reopening triggers**

- Reassess paired time and accuracy at day 28 if the comparison proceeds.
- Stop earlier for a material error escaping review, access outside scope or breach of the spending cap.
- Update peer-stage analysis if dated, representative evidence identifies eligible professional-services firms and sustained use of this workflow.

**Claim ledger**

- [S1] Confabulation warrants evaluation when analyst-reviewed drafts are compared with a manual baseline. (S1, NIST publication July 2024, included at the 2026-11-03 cutoff.). No adoption sample, local error frequency or measured productivity result.
- [S2] Organizational context affects risk tolerance. (S2, NIST publication January 2023, included at the 2026-11-03 cutoff.). No peer diffusion observations or local decision authority.
- [B1] The intake assumes two trained analysts and sandbox permission for synthetic or public documents. It proposes four weeks and a USD 2,000 cap. (B1, Hypothetical case revision 1 at 2026-11-03. No empirical observation period.). Geography unspecified. Units are analysts, elapsed weeks and US dollars for one hypothetical firm. These are design inputs. There is no observed trial or peer sample.

### 05_adoption · Team Emerging Technology Adoption Agent

**General technology**  
Retrieval can supply passages to inspect when drafting a summary. A citation still requires checking whether the passage supports the claim. NIST identifies confabulation as an evaluation risk. The register supplies no task-level maturity benchmark, current model comparison or rate of diffusion among professional-services peers.

**Application**  
The task has a checkable output. A draft may save drafting time but add source verification and correction work. Compare reviewed summaries on matched briefs against manual drafting with the same sources and review standard. A fixed source-and-claim template is a lower-complexity alternative.

**Organization**  
The intake assumes that synthetic or public documents may be used in the isolated read-only sandbox. The director owns the comparison and two analysts can check the originals. These conditions fit a moderate fast follower’s tolerance for reversible learning. Client exposure or operational reliance would change the consequences and scope.

**Value**  
Compare analyst minutes per completed and checked brief, including setup, corrections, review and integration effort. Report both accuracy and cost alongside time so faster drafting alone cannot conceal additional reviewer work.

**Risk and governance**  
Keep human verification against originals mandatory for material claims. Confine drafts and logs to the sandbox and prohibit client delivery, client data and autonomous release. Refer training, incentives, workflow ownership and feedback candor to the Organizational Adoption Agent. The information-governance owner handles scope changes.

**Confidence**  
High confidence in a scoped comparison under the intake assumptions. Low confidence in deployment readiness. Comparative accuracy, analyst time, actual costs, independent diffusion evidence, current vendor assurances and applicable client-data requirements are unresolved.

**Recommendation**  
BOUNDED_EXPERIMENT: The strongest driver is the opportunity to measure net workflow value reversibly. The practice director should run four weeks under a proposed USD 2,000 cap in the approved synthetic/public sandbox. Propose eight matched briefs spanning single- and multi-source tasks, alternating analyst and method across comparable briefs. Use identical review criteria on manual and assisted outputs. Both analysts check material claims against originals. Log active minutes, outlay, unsupported claims, citation mismatches, human/model disagreements and review failures by task and document type. Pause the experiment immediately for a material error escaping review, access outside scope or breach of the cap. At day 28 close the test and compare review-inclusive time and accuracy. Proposed continuation criteria are lower total time, no worse checked accuracy and compliance with all stops. A favorable small sample supports considering a further bounded test. A technical PoC alone could not answer the workflow question.

**Counterevidence and limitations**

- A practice advocate expects a faster first draft. A risk officer can reasonably expect citation checking to erase that gain. Time both paths through approval and count errors before and after review.
- Novelty, peer pressure and prior effort are poor reasons to continue. Waiting for comprehensive deployment evidence would forfeit a comparatively cheap opportunity to learn inside the approved boundary.

**Abstention and evidence requests**

- No production or client-facing recommendation is supportable. Actual time, accuracy, control performance, sustained costs and applicable permissions for any broader use remain unknown.

**Reopening triggers**

- A material error escaping review reverses the test decision immediately. Record the cause, repair it and obtain independently reviewed retesting before resuming. The director and governance owner must also resolve any access or cost stop before restart.
- At day 28 inspect between-brief variability, document mix, model/version drift and total costs. End the comparison if the manual path performs as well or better after review. A materially changed corpus or model requires a new comparison.
- Any request for confidential data, client delivery or operational use requires separate evidence of permission, quality on representative material, effective controls and management acceptance.

**Claim ledger**

- [S1] Confabulation warrants evaluation when a model produces factual claims. (S1, NIST AI 600-1, section 2.2, July 2024). No accuracy rate, effect of retrieval or local time saving is quantified.
- [S2] Organizations determine acceptable risk in context. (S2, NIST AI RMF 1.0, section 1.2.2, January 2023). Provides neither sandbox authorization nor deployment approval.
- [B1] The firm specifies a four-week shadow comparison, two trained analysts, a manual baseline, an isolated sandbox and assumed permission for synthetic or public documents. (B1, hypothetical practice intake, revision 1, 2026-11-03 cutoff). USD 2,000 and stop criteria are proposed. No measured local outcomes are supplied.

### 06_organizational · Organizational Adoption Agent

**General technology**  
A retrieval-assisted language model can present a draft alongside source material. Confabulation remains an evaluation risk (S1). An organization needs a way to detect and resolve unsupported statements before it can rely on a draft. Local staffing changes the effectiveness of that control, not the underlying technology.

**Application**  
For source-linked internal summaries from synthetic or public documents, a link gives the two analysts something to check. It does not establish that the cited passage supports the claim. The relevant comparison pairs manual and assisted work on comparable documents, counts time through both analysts’ checks and corrections, and assesses the accuracy of the reviewed result. No measured gain is supplied.

**Organization**  
Dominant unknown: who can immediately suspend the comparison and who covers an incident in that person’s absence. A director responsible for the comparison may still lack delegated authority to halt access when an error or scope breach is detected. Leadership/sponsorship: Partial (high) — the director owns the comparison subject to information-governance approval; pilot acceptance and delegation are undocumented. | Skills/training: Partial (high) — two trained analysts are identified; neither’s ability to detect, correct and escalate a material error under timed review has been demonstrated. Analysts supply exercise records. | Process/workflow: Partial (high) — the two checks and manual baseline are specified; the director needs a tested exception handoff and evidence that rejected drafts stay internal. | Infrastructure/data: Strength for the proposed input scope (moderate residual risk) — B1 assumes permitted synthetic/public inputs in an isolated read-only sandbox. Information governance should check the actual input list and output path before entry. | Resources/budget: Partial (high) — four weeks and a proposed USD 2,000 cap are defined; protected review hours, spending approval and cost monitoring are undocumented. Director to confirm. | Governance/risk: Partial (high) — input permission is assumed for this exercise, with explicit restrictions on delivery and reliance. Final pilot disposition and incident handling fall to the director and information-governance owner. | Culture/change: Unknown (moderate) — openness to experimentation does not establish willingness to record slow reviews or challenge claims. Director to solicit analyst feedback. | Operating ownership: Unknown (critical) — director coordinates, but named stop authority, backup and incident cover are unverified. Director and information-governance owner to establish who may act.

**Value**  
A paired comparison could show whether drafting saves analyst time after charging both verification and rework. Retain manual drafting if review-inclusive time or reviewed accuracy fails the director’s agreed criteria. An efficiency estimate from shadow work would apply only to the tested scope.

**Risk and governance**  
The director should keep the manual workflow authoritative. Escalate out-of-scope access or attempted delivery to information governance and secure the affected draft. Sandbox input permission does not confer release or operational-use authority.

**Confidence**  
High confidence that the evidence does not yet justify starting. Reviewer performance, stop delegation, actual review time and comparative quality remain unknown.

**Recommendation**  
REQUEST EVIDENCE — bounded pilot. Withhold the four-week internal shadow comparison pending entry evidence; preparation can continue. 1. P0, before entry: because stop rights and backup are undocumented, the director and information-governance owner should sign a scope/delegation and incident contact sheet and rehearse a stop and return to manual drafting. This establishes an enforceable intervention. 2. P0, before scheduling: because reviewer proficiency and protected time are unverified, the two analysts should separately complete a representative error-seeded exercise; the director should retain detection, correction, escalation and elapsed-time records plus an agreed review rota. This establishes workable review coverage. 3. P0, at the start decision: because the cap and evaluation rules remain proposals, the director should obtain the governance disposition, confirm the budget and internal-only output path, then sign the matched-document protocol with quality and total-time criteria. Completion of all three gates permits the director to decide on the restricted pilot. 4. P1, at day 28: the director should reconcile paired accuracy, time, spend, exceptions and analyst feedback to decide whether the experiment yielded a repeatable benefit.

**Counterevidence and limitations**

- The bounded setting, two trained analysts and manual fallback favor a reversible comparison. They do not establish who may stop it or whether review works under the time available.
- No organization-specific outcome measurements, protected-hours schedule or signed budget are supplied. An omitted record does not prove denial.

**Abstention and evidence requests**

- Which named person and backup can stop work and access? Can the director and information-governance owner supply the delegation, incident path and rehearsal record before the pilot decision?
- Can each analyst supply a timed seeded-review record showing detection, source-based correction and escalation, and can the director protect hours for both reviews? These determine whether the proposed control can work.
- Can the director supply the authorized cap, criteria, monitoring assignment and governance acknowledgment of the internal-only workflow before starting?

**Reopening triggers**

- If a material error escapes review, access goes outside scope, or an adopted spending cap is breached, the designated stop owner should suspend comparison work immediately, retain the record, notify information governance and revert to manual drafting.
- If reviewer coverage, sources or routing change, pause affected work for the director and governance owner to reassess. At day 28 the director reviews completed pairs and all incidents; extension or broader use needs a fresh decision.

**Claim ledger**

- [S1] Confabulation is an evaluation risk. (S1, July 2024, included in the 2026-11-03 register). Does not quantify errors or savings on these documents.
- [S2] Risk tolerance depends on organizational context. (S2, January 2023, included in the 2026-11-03 register). The local governance owner and director must resolve permissible use and acceptance criteria.
- [B1] The exercise assumes the restricted inputs are permitted and describes two trained analysts, a manual baseline, an isolated read-only sandbox and a proposed spending cap. (B1, Case intake as of 2026-11-03). The intake does not document pilot sign-off, delegated stop authority, representative reviewer performance or actual savings.

### 07_landscape · Team Emerging Technology Landscape Agent

**General technology**  
As of 2026-11-03, NIST identifies confabulation as a risk of generative AI. Source retrieval, drafting and verification of claims are distinct capabilities. The register contains no retrieval or drafting benchmark, product or supplier assessment, contract or pricing history, investment series, or deployment observations. It cannot distinguish announcement from availability, pilots or sustained use for any implementation. NIST supplies risk management guidance, without a finding on applicable law.

**Application**  
The job is an accurate internal summary whose material claims can be checked in the originals. Use manual analyst drafting as the baseline. A plausible substitute is a human-written summary assembled with document search and a source-linked template. Retrieval and source access are dependencies of the model-assisted option. Two-analyst review is a complement in every arm. Assign comparable document sets and briefs, apply the same claim-level acceptance criteria, and record total drafting, verification and correction time and cost per accepted summary, along with failed summaries and errors. If the simpler approach matches the model on time and accuracy, retain it. If accuracy declines, a faster first draft cannot justify further use.

**Organization**  
The hypothetical intake assumes permission for synthetic or public material in the isolated read-only sandbox. The practice director can sponsor a reversible four-week comparison with two trained analysts within that scope, subject to information-governance approval. The proposed USD 2,000 cap is a team hypothesis for management to approve. Keep client material, client delivery and operational reliance outside the exercise.

**Value**  
The potential gain is analyst time released after both reviewers finish. Charge correction time and the cost of failed drafts to the method that produced them.

**Risk and governance**  
Keep drafts internal and have both analysts check material claims against the originals. The director stops on an escaped material error, access outside scope or breach of the approved cap and refers the event to information governance.

**Confidence**  
High confidence in the scope stated by the case and the need for a comparable baseline. The direction and size of any net benefit are unknown.

**Recommendation**  
Recommend the four-week internal shadow comparison now under the assumed sandbox permission, with the practice director confirming the information-governance scope and cap before use. At day 28 weigh verified quality, review-inclusive time and spending against manual drafting before deciding whether further evaluation is warranted.

**Counterevidence and limitations**

- The claim that source-linked AI drafts save analyst time remains untested. The evidence identifies a risk and a proposed workflow. Timed matched briefs, reviewed against originals, would test the narrower local claim.
- The intake supplies no observations, service terms, prices or tested configuration. Four weeks of shadow results could inform another bounded decision, with limited transfer to other teams or workloads.

**Abstention and evidence requests**

- No evidence supports a supplier ranking, procurement, client-facing use or rollout.
- Obtain the approved cost cap, a recorded configuration and cost basis, and comparable claim-level outcomes before judging net benefit.

**Reopening triggers**

- Practice director and both analysts, at day 28 or earlier if a stop event occurs, compare matched briefs on verified accuracy, review-inclusive time and cost per accepted summary. Retain manual drafting on a tie or a quality loss. Consider a further bounded test only on a documented advantage.
- Analysts and the practice director, for every draft and spend update, stop immediately on a material error escaping review, out-of-scope access or an approved cap breach, preserve the record and notify information governance.
- Information-governance owner and director, before starting and on any model, price, retention or access change, verify the terms and authorized data boundary. Pause if the change invalidates either the comparison or its controls.

**Claim ledger**

- [S1] Confabulation requires evaluation of the support for generated claims. (S1, July 2024). NIST AI 600-1 §2.2 identifies the hazard. It gives no error rate for retrieval-assisted summaries.
- [S2] Tolerance for residual error depends on organizational context. (S2, January 2023). NIST AI RMF 1.0 §1.2.2 supplies a rationale for local decision criteria. The firm retains approval authority.
- [B1] A manual baseline, trained reviewers and a sandbox with assumed permission for the specified materials make a shadow comparison feasible to propose. (B1, Case B revision 1, cutoff 2026-11-03). Supplies the four-week horizon and proposed cap. No measured savings, verified implementation or actual corporate authorization.

