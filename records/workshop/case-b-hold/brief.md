# Decision brief · B-hold / r1

**Draft for human review**

Should the practice director run a four-week internal shadow drafting comparison now, and when should they reconsider?

Decision owner: Practice director, subject to information-governance approval  
Horizon: Four weeks; reassess at day 28 or earlier on a stop event.  
Evidence cutoff: 2026-11-03 · lab11-rc2

**Proposed action**  
Defer the four-week shadow experiment. The director may prepare its protocol but must withhold processing until the information-governance owner records permission. [05_adoption/B1](attempts/05_adoption/1.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**General**  
NIST identifies confabulation as an evaluation risk. The packet contains no measured local benefit and no representative peer adoption series. [04_diffusion/S1](attempts/04_diffusion/1.raw) · [06_organizational/S1](attempts/06_organizational/1.raw)

**Application**  
Use matched manual and assisted summaries. Count time spent checking and correcting source-linked claims. Proposed thresholds and the USD 2,000 cap are design inputs. Client delivery is outside scope. [02_innovation/B1](attempts/02_innovation/1.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**Organization**  
Only the permission assumption changed. Public or synthetic inputs remain outside the unconfirmed sandbox scope until the governance owner decides. [06_organizational/B1](attempts/06_organizational/1.raw)

**Tradeoff and dissent**  
The potential learning value is unchanged. Adoption and Organizational Adoption both withhold execution. Draft preparation on paper preserves some value while permission is unresolved. [05_adoption/B1](attempts/05_adoption/1.raw) · [06_organizational/B1](attempts/06_organizational/1.raw)

**Fallback**  
Continue manual drafting; keep all drafts internal. A missing decision from the governance owner leaves the experiment on hold. [05_adoption/B1](attempts/05_adoption/1.raw) · [07_landscape/B1](attempts/07_landscape/1.raw)

**Reopen**  
Reopen on written scope and access permission, then verify reviewer competence, coverage and the cap. Review status at day 28 if permission is still outstanding. [06_organizational/B1](attempts/06_organizational/1.raw) · [07_landscape/B1](attempts/07_landscape/1.raw)

## Routing and missing expertise

- 01_creation (team-1.0.0): [valid](attempts/01_creation/1.raw).
- 02_innovation (lab4-team-approved-v1.0): [valid](attempts/02_innovation/1.raw).
- 03_promethean (0.1.3-team): [qualified](attempts/03_promethean/1.raw).
- 04_diffusion (1.0-team-synthesis): [qualified](attempts/04_diffusion/1.raw).
- 05_adoption (1.2-team-review): [qualified](attempts/05_adoption/1.raw).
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
The hypothetical firm has two trained reviewers, an isolated read-only sandbox and a manual baseline. The information-governance owner has not given permission to use even public or synthetic documents there (B1). The practice director can design assignments and review criteria now, while data entry, retrieval and generation in the sandbox must wait for an explicit disposition.

**Value**  
The generation step adds value only if review-inclusive drafting time improves versus manual work and retrieval-assisted manual work, with comparable coverage and no loss of material accuracy. Record disagreements, omissions and correction time as well as first-draft time.

**Risk and governance**  
The read-only design does not grant the missing corpus permission. Obtain the information-governance owner’s disposition before any use, and keep drafts and client data out of client-facing workflows.

**Confidence**  
Historical confidence is low because the dossier lacks primary lineage sources. Confidence is moderate in the task mapping as a functional interpretation. Local outcome confidence is low until paired assignments have been timed and reviewed.

**Recommendation**  
Hold the four-week comparison. The practice director can prepare matched assignments and the scoring rubric off-system. Start only if the information-governance owner explicitly clears the corpus and sandbox and the director confirms the proposed cap and stop rules.

**Counterevidence and limitations**

- A manual author using retrieval alone could realize the same search-time savings while avoiding generated claims that need correction.
- Neither NIST guidance nor the intake measures drafting time, review burden or error rates for this firm.

**Abstention and evidence requests**

- Obtain the information-governance owner’s explicit disposition on sandbox and corpus access before running any trial.
- Request dated primary sources on retrieval and language generation before assigning a chronology, inventors, or causal motives.
- Obtain a paired baseline and reviewer adjudications before estimating local benefits.

**Reopening triggers**

- Reopen the start decision when the information-governance owner records a disposition for the stated documents and sandbox.
- Stop the comparison on a material error escaping review, out-of-scope access or spending above the agreed cap.
- At day 28 compare accuracy, omissions and total analyst minutes. Reconsider the generation step if retrieval plus manual drafting performs equally well.

**Claim ledger**

- [S1] NIST identifies confabulation as an evaluation risk. (S1 | NIST, AI 600-1, section 2.2, July 2024; register cutoff 2026-11-03.). Provides a reason to test claims against originals. Supplies no local incidence, chronology of retrieval-assisted drafting, or productivity estimate.
- [S2] Risk tolerance depends on the organization and use context. (S2 | NIST, AI RMF 1.0, section 1.2.2, January 2023; register cutoff 2026-11-03.). Does not confer authority to access a corpus or distribute a draft.
- [B1] Permission to use public or synthetic documents in the sandbox is unconfirmed. The scope, staffing and budget proposal come from the hypothetical intake. (B1 | Hypothetical professional-services firm intake, Case snapshot 2026-11-03.). No measured outcomes, independent validation or general deployment permission.

### 02_innovation · Innovation Classification Agent

**General technology**  
Retrieval-assisted document generation pairs source retrieval with drafting. The register gives no prior-art comparison, technical priority record, or evidence of product introduction, demand or economics. Technical invention is not established. The degree of technical change against earlier drafting models and any claim of industry-wide breakthrough are withheld.

**Application**  
Relative to manual research-summary drafting, the proposal moves the first draft and source-link assembly to a model. Two analysts still check material claims against the originals. This is prospective internal process innovation, provisionally incremental on the workflow dimension. If checking and correction absorb the drafting time saved, the change may amount only to a different authoring tool. There is no evidence of implementation, an external offer or a new revenue stream.

**Organization**  
Organizational Significance: Low, conditional on permission for the four-week shadow comparison at this hypothetical professional-services firm. It could generate evidence about drafting and verification effort for two analysts. No change to client delivery, fees or staffing has occurred. The information-governance owner has not confirmed permission for the proposed inputs, so there is no authorized operating change to classify.

**Value**  
The analysts can specify a manual comparison and an error-adjudication rubric before sandbox access. If permission is granted, comparable summaries could show whether the firm gains analyst capacity after review costs.

**Risk and governance**  
Do not process documents in the sandbox pending an explicit information-governance disposition covering the inputs and access. A public or synthetic label does not resolve this missing decision. Any later comparison excludes client material, client delivery and operational reliance.

**Confidence**  
High confidence that implementation and permission are unestablished. Moderate confidence in the conditional incremental classification. No basis for judging technical priority, actual local benefit or broader commercial significance.

**Recommendation**  
Refer the outstanding permission to the information-governance owner. The practice director can prepare the design and proposed USD 2,000 cap pending that decision. Unauthorized early use creates disclosure exposure. Delay in agreeing the rubric would also delay a meaningful comparison following clearance.

**Counterevidence and limitations**

- A tooling substitution without meaningful benefit is plausible. Separate first-draft minutes from verification and correction, then compare total effort for work meeting the same accuracy standard.

**Abstention and evidence requests**

- Obtain the information-governance owner's explicit disposition before any sandbox use.
- Obtain manual comparison and post-review outcomes before claiming an implemented improvement. Technical novelty also lacks prior-art evidence.

**Reopening triggers**

- Reassess first on the governance owner's documented permission, conditions or refusal. No test clock starts from the proposed date alone.
- If a four-week run is authorized, review both analysts' total minutes and residual errors at day 28. Stop earlier for a material error escaping review, out-of-scope access or a breached spending cap.

**Claim ledger**

- [S1] Confabulation is a risk to evaluate when assessing generated text. (S1, July 2024, section 2.2). No measured error rate for the proposed tool, and no evidence of technical priority or productivity.
- [S2] Organizational context informs risk tolerance. (S2, January 2023, section 1.2.2). No authority to process a document or make a local commercial commitment.
- [B1] The isolated read-only sandbox, two trained analysts and four-week period are scenario assumptions. Permission even for synthetic or public documents is unconfirmed. The spending cap is proposed. (B1, 2026-11-03 cutoff). No governance disposition or measured outcomes are supplied.
- [B1] Analyst review and an unchanged internal deliverable suggest an incremental workflow change if the evaluation becomes permissible. (B1, 2026-11-03 assessment). Prospective classification does not authorize access.

### 03_promethean · Team Promethean Classification Agent

**General technology**  
Abstain — insufficient evidence. At the 2026-11-03 cutoff, the prospective system is a retrieval-assisted language model used for document drafting, compared with human text work using conventional search, software and templates. The candidate constraint is the human time and expertise required to locate support and compose accurate text. S1 and S2 address risk, and neither observes performance against that baseline. Removal might restore manual drafting, but the register contains no suppression test. Economic production and access to knowledge are possible domains of impact. Neither shows demonstrated dissolution. Order of magnitude, widespread impact, paradigm shift, catalytic effect, democratizing effect and irreversibility are all unassessed after the sufficiency gate. There is no evidence on critical mass, complementary infrastructure or enduring dependence over a 10–20-year horizon. The course framework supplies the questions, not empirical measurements.

**Application**  
A source-linked internal summary is a proposed use. The retrieval-and-drafting mechanism is specified, but there is no field comparison or measured local deployment. Finding a cited document and establishing that it supports the exact claim are separate steps. Time spent checking and correcting the draft counts toward the comparison.

**Organization**  
The firm has two reviewers, a manual baseline and an isolated sandbox. Its information-governance owner has not decided whether even public or synthetic documents may be used there. The director’s fast-follower posture, four weeks and proposed $2,000 cap do not settle that question.

**Value**  
Compare total analyst minutes per completed summary, material claims supported by originals, corrections and escaped errors on comparable assignments. Record both drafting and review time in both conditions.

**Risk and governance**  
Keep model and document access on hold pending an explicit information-governance decision. Any subsequently permitted comparison remains internal and read-only, with two analysts checking material claims. Exclude client data, delivery and operational reliance.

**Confidence**  
High confidence that this register cannot identify a technology category. Direction and size of review-inclusive time savings and accuracy differences remain unknown.

**Recommendation**  
Hold the shadow run. The practice director can define matched tasks, a manual comparator, accuracy criteria and the budget now. Reconsider when the information-governance owner records permission for the intended materials and environment. If permitted, the director may initiate a four-week comparison within an approved cap. A broader significance claim would not resolve the missing permission.

**Counterevidence and limitations**

- The strongest case for significance is the possibility that retrieving support while drafting could reduce human effort. The strongest countercase is that verifying and correcting unsupported claims could consume the saving. Neither effect is quantified here.
- No capability study, comparison with optimized templates, evidence of tenfold improvement, or evidence of durable dependence appears in this register. The shared calibration for a different two-source dossier is inapplicable.

**Abstention and evidence requests**

- Withhold an incremental, breakthrough or Promethean classification pending credible comparative capability evidence. Withhold a client-facing or operational deployment endorsement.
- Obtain documented data-use permission, agreed evaluation thresholds and confirmation of the spending limit before starting.

**Reopening triggers**

- Reconsider starting only when the governance owner gives a disposition for the precise sandbox use.
- Stop on a material error escaping review, any access outside the allowed scope, or a breach of the approved cap.
- At day 28 of an authorized comparison, review time including corrections, accuracy relative to manual work and total cost. Refer material trade-offs to the director and governance owner.
- Revisit general significance on credible comparative performance evidence and independently observed dependence across contexts.

**Claim ledger**

- [S1] Confabulation warrants evaluating whether original sources support material claims. (S1 | NIST AI 600-1, §2.2, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, July 2024, register cutoff 2026-11-03). Inspected the supplied register entry. It supplies no observed drafting performance or local error frequency.
- [S2] Organizational context informs risk tolerance. (S2 | NIST AI RMF 1.0, §1.2.2, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf, January 2023, register cutoff 2026-11-03). Register summary only. It gives no approval or comparative capability evidence.
- [B1] The information-governance owner has not given a disposition on sandbox data use. (B1 | Hypothetical firm intake, 2026-11-03 case revision 1). Staff, scope, budget proposal and decision timing come from the intake. No outcome has been measured.

### 04_diffusion · Emerging Technology Diffusion Agent

**General technology**  
The register offers risk guidance for generative models and no representative observations of organizations using retrieval-assisted language models over time. Assignment to innovators, early adopters, early majority, late majority or laggards is indeterminate. NIST guidance exists, but its effect on spread is unmeasured.

**Application**  
For source-linked summaries of synthetic or public documents, relative advantage is an untested reduction in drafting and review time at comparable accuracy. Compatibility is plausible because the proposed workflow retains analyst checks against originals. Observe how those checks fit existing work. Complexity may increase when analysts must trace or repair unsupported claims. Record review steps and analyst minutes. Trialability is plausible for a shadow comparison and has not been demonstrated. Observability could come from paired time records and checks of material claims. No such results are supplied.

**Organization**  
Peer diffusion is indeterminate for professional-services firms sustaining this internal, human-checked workflow. The moderate fast-follower posture, trained analysts, manual baseline and isolated sandbox make comparison design feasible. The information-governance owner has not confirmed permission to process even synthetic or public documents, so execution must wait for a disposition.

**Value**  
A paired comparison could show where analysts gain or lose time and whether both methods produce equally supportable material claims.

**Risk and governance**  
The practice director should record the information-governance owner's disposition before any document enters the sandbox. If approved, keep drafts internal, check material claims against originals and exclude operational reliance and client delivery.

**Confidence**  
High confidence that the register cannot place the peer cohort on a diffusion curve. Performance, repeatability and time saved after review are unknown.

**Recommendation**  
Defer execution and prepare the comparison protocol while the information-governance owner decides whether the stated data and sandbox use are permitted. Revisit timing on a documented disposition. The Adoption Agent owns the adoption recommendation.

**Counterevidence and limitations**

- Human checking could consume the time saved in drafting. Source links alone do not establish claim accuracy.
- Neither individual use, seat purchases nor product availability measures the number of firms sustaining this workflow. Peer leadership and ecosystem effects are unobserved.

**Abstention and evidence requests**

- Abstain from assigning a peer category or market share. Obtain a dated cohort definition, geography, period and firm-level usage counts.
- Obtain matched drafting and review times, errors found and errors escaping review before claiming local advantage.
- Request the information-governance owner's disposition for this scope.

**Reopening triggers**

- Reconsider the hold on a documented governance disposition for the defined data, sandbox and scope. An approval can open the comparison gate. A denial keeps it closed.
- Reassess paired time and accuracy at day 28 if the comparison proceeds.
- Stop earlier for a material error escaping review, access outside scope or breach of the spending cap.
- Update peer-stage analysis if dated, representative evidence identifies eligible professional-services firms and sustained use of this workflow.

**Claim ledger**

- [S1] Confabulation warrants evaluation when analyst-reviewed drafts are compared with a manual baseline. (S1, NIST publication July 2024, included at the 2026-11-03 cutoff.). No adoption sample, local error frequency or measured productivity result.
- [S2] Organizational context affects risk tolerance. (S2, NIST publication January 2023, included at the 2026-11-03 cutoff.). No peer diffusion observations or local decision authority.
- [B1] The intake specifies two trained analysts, a proposed four-week comparison and a proposed USD 2,000 cap. Permission for synthetic or public documents in the sandbox remains unconfirmed. (B1, Hypothetical case revision 1 at 2026-11-03. No empirical observation period.). Geography unspecified. Units are analysts, elapsed weeks and US dollars for one hypothetical firm. These are design inputs. There is no observed trial or peer sample.

### 05_adoption · Team Emerging Technology Adoption Agent

**General technology**  
Retrieval can supply passages to inspect when drafting a summary. A citation still requires checking whether the passage supports the claim. NIST identifies confabulation as an evaluation risk. The register supplies no task-level maturity benchmark, current model comparison or rate of diffusion among professional-services peers.

**Application**  
Checking source-linked drafts against originals makes a time-and-accuracy comparison plausible. Manual drafting and a source-linked template provide baselines. Retrieval, setup, integration and two-person checking can consume the initial time saving.

**Organization**  
The moderate fast follower has an isolated read-only sandbox, two trained analysts and a director willing to run a reversible study. The information-governance owner has not confirmed permission even for synthetic or public documents. Until that disposition is available, the case does not establish authority to run its named comparison.

**Value**  
While waiting, the director can specify a paired manual-versus-assisted comparison and log template without loading documents. Track draft, correction, verification and integration time and cost plus pre- and post-review material errors. Waiting costs learning time but preserves the option to test when authorized.

**Risk and governance**  
Refer the data and processing scope to the information-governance owner. Confirm who controls inputs, analyst access and draft retention. Keep human verification of material claims mandatory and exclude client delivery, client data, autonomous release and operational reliance. The Organizational Adoption Agent should investigate training, incentives, workflow ownership and candid reporting.

**Confidence**  
High confidence in withholding this specific activity pending the scope decision. Confidence in further adoption is low. Current vendor and regulatory evidence, actual costs, comparative task results and peer diffusion are unavailable.

**Recommendation**  
DEFER: Withhold the four-week sandbox drafting comparison. The strongest driver is unconfirmed permission for the exact proposed data and environment. The practice director should request the information-governance owner’s written disposition covering synthetic/public documents, sandbox processing and permitted access. A favorable decision with enforceable conditions reopens consideration of the comparison. Review on day 28 (2026-12-01 relative to the intake cutoff) or on receipt of the disposition, whichever comes first. This named gated proposal calls for deferral. External observation alone would leave the decision unresolved.

**Counterevidence and limitations**

- An advocate favors prompt measurement because containment makes experimentation reversible. A risk officer points out that isolation cannot confer data permission. A written scope decision is a limited way to resolve that objection.
- Avoid novelty and fear of missing out as reasons to load documents, and sunk effort as a reason to continue. Excessive caution would turn an unanswered, potentially resolvable question into a permanent rejection.

**Abstention and evidence requests**

- Abstain from authorizing implementation until the owner specifies permitted data, access, processing and controls. Local comparative performance and full review/integration costs are unmeasured.

**Reopening triggers**

- Reopen when the information-governance owner confirms the specified data and safeguards and the director confirms reviewers, access restrictions and the proposed USD 2,000 cap. A denial requires a newly permitted scope.
- If the activity is later approved, stop the comparison for a material error escaping review, access outside scope or a breached cap. Repair the cause and seek independently reviewed retesting before restarting after a material error. Review task-specific outcomes and model or corpus changes.
- Review the permission status at day 28 even if the owner has not responded. Confidential processing or client release requires a separate decision and representative evidence of net value and safe review.

**Claim ledger**

- [S1] Confabulation warrants evaluation when a model produces factual claims. (S1, NIST AI 600-1, section 2.2, July 2024). No accuracy rate, effect of retrieval or local time saving is quantified.
- [S2] Organizations determine acceptable risk in context. (S2, NIST AI RMF 1.0, section 1.2.2, January 2023). Provides neither sandbox authorization nor deployment approval.
- [B1] The named four-week shadow comparison has no confirmed permission for its intended sandbox data. (B1, hypothetical firm intake, revision 1, 2026-11-03 cutoff). The owner has given no disposition. This records an unknown, rather than a denial. There are no results.

### 06_organizational · Organizational Adoption Agent

**General technology**  
A retrieval-assisted language model can present a draft alongside source material. Confabulation remains an evaluation risk (S1). An organization needs a way to detect and resolve unsupported statements before it can rely on a draft. Local staffing changes the effectiveness of that control, not the underlying technology.

**Application**  
For source-linked internal summaries from synthetic or public documents, a link gives the two analysts something to check. It does not establish that the cited passage supports the claim. The relevant comparison pairs manual and assisted work on comparable documents, counts time through both analysts’ checks and corrections, and assesses the accuracy of the reviewed result. No measured gain is supplied.

**Organization**  
Dominant unknown: the information-governance owner has given no disposition for even synthetic or public documents in this sandbox. Starting now would put documents into an environment outside confirmed permission. Leadership/sponsorship: Partial (high) — the director owns the comparison subject to governance approval and cannot substitute for that owner. | Skills/training: Partial (high) — two trained analysts are identified; timed detection, source-based correction and exception escalation remain untested in the record. Analysts supply demonstrations. | Process/workflow: Partial (high) — baseline and two claim checks are specified; internal-only routing and exception handling need demonstration by the director and analysts. | Infrastructure/data: Partial (critical) — an isolated read-only sandbox exists; permitted inputs and access have no disposition. The governance owner must identify the approved environment and data classes before loading any documents. | Resources/budget: Partial (high) — four weeks and a proposed USD 2,000 cap frame the comparison; protected hours and budget authority are unverified. Director to confirm. | Governance/risk: Unknown (critical) — the governance owner has yet to decide the input use. There is neither a recorded approval nor an affirmative denial. | Culture/change: Unknown (moderate) — willingness to experiment is stated; how analysts report errors or time pressure is unverified. Director to obtain feedback. | Operating ownership: Partial (high) — the director owns the comparison, but the named person with stop authority, backup and incident availability are undocumented. Director and governance owner to confirm.

**Value**  
A paired comparison could show whether drafting saves analyst time after charging both verification and rework. Retain manual drafting if review-inclusive time or reviewed accuracy fails the director’s agreed criteria. An efficiency estimate from shadow work would apply only to the tested scope.

**Risk and governance**  
The first control is a documented decision on permitted documents and environment. Until then, keep work to planning outside the proposed processing path and continue the manual workflow. If approved, maintain internal-only handling with no client data, delivery or operational reliance.

**Confidence**  
High confidence processing should wait for a governance decision. Its outcome, effective reviewer capacity, accuracy and net time saved are unknown.

**Recommendation**  
REQUEST EVIDENCE — bounded pilot. Defer starting the four-week shadow comparison, including loading public or synthetic inputs. 1. P0, before any processing: because permission is unresolved, the information-governance owner should issue a dated decision identifying allowed inputs, environment, access and output restrictions. An affirmative decision permits entry verification; a denial blocks the proposed use. 2. P0, before a test run: because stop delegation and backup are undocumented, the director and governance owner should name both, rehearse escalation and return to manual drafting, and record the exercise and internal-only routing. This resolves incident readiness. 3. P0, before start authorization: because review proficiency, coverage and spending are unverified, the director should obtain each analyst’s timed seeded-error results, rota, approved cap and paired accuracy/time protocol. After all entry gates the director may consider the restricted comparison. 4. P1, at day 28 if authorized: the director should review total analyst time, material errors, incidents and spend against the agreed rules and decide whether further study is warranted.

**Counterevidence and limitations**

- Read-only access, a reversible design and trained analysts make planning plausible, but they do not grant permission to use a public or synthetic document.
- No evidence says permission was refused, funding was denied or a reviewer failed. Review competence, delegation, capacity and observed outcomes remain unknown.

**Abstention and evidence requests**

- Will the information-governance owner issue a written disposition for these specific inputs, users, environment and output handling? This is the first decision blocking the pilot.
- Who is delegated to stop, who covers that person and how will an incident reach governance? Can the director supply the delegation and a rehearsal record before entry?
- Can the analysts and director supply separate timed detection, correction and escalation exercises, protected reviewer hours and the approved budget and criteria? These determine whether a permitted comparison is viable.

**Reopening triggers**

- Reconsider the entry decision immediately on a written governance disposition. If conditions narrow the eligible input or output path, revise the design and recheck the conditions before proceeding.
- If authorized, the named monitor should track access, spend and reviewed errors. On a material error escaping review, out-of-scope access or breach of the adopted cap, the delegated owner stops work, isolates drafts, informs governance and restores manual drafting.
- At day 28, or earlier if scope, staff or the environment changes, the director reviews whether the quality and time comparison remains valid. No extension is implied.

**Claim ledger**

- [S1] Confabulation is an evaluation risk. (S1, July 2024, included in the 2026-11-03 register). Does not quantify errors or savings on these documents.
- [S2] Risk tolerance depends on organizational context. (S2, January 2023, included in the 2026-11-03 register). The local governance owner and director must resolve permissible use and acceptance criteria.
- [B1] An isolated sandbox and two trained analysts are described, but the information-governance owner has issued no disposition on using synthetic or public inputs. (B1, Case intake as of 2026-11-03). Input permission is unconfirmed. The proposed thresholds and manual comparator have no measured results.

### 07_landscape · Team Emerging Technology Landscape Agent

**General technology**  
As of 2026-11-03, NIST identifies confabulation as a risk of generative AI. Source retrieval, drafting and verification of claims are distinct capabilities. The register contains no retrieval or drafting benchmark, product or supplier assessment, contract or pricing history, investment series, or deployment observations. It cannot distinguish announcement from availability, pilots or sustained use for any implementation. NIST supplies risk management guidance, without a finding on applicable law.

**Application**  
The job is an accurate internal summary whose material claims can be checked in the originals. Use manual analyst drafting as the baseline. A plausible substitute is a human-written summary assembled with document search and a source-linked template. Retrieval and source access are dependencies of the model-assisted option. Two-analyst review is a complement in every arm. Assign comparable document sets and briefs, apply the same claim-level acceptance criteria, and record total drafting, verification and correction time and cost per accepted summary, along with failed summaries and errors. If the simpler approach matches the model on time and accuracy, retain it. If accuracy declines, a faster first draft cannot justify further use.

**Organization**  
The two analysts, manual baseline and isolated read-only sandbox are available in the hypothetical intake, but the information-governance owner has given no disposition for synthetic or public documents. Hold execution. The practice director can prepare the comparison design using descriptions of the work and should seek a written scope decision before any loading, retrieval or drafting in the sandbox.

**Value**  
Use the hold period to define a matched manual comparison and an accounting sheet for both analysts' work. No sandbox exposure is needed to agree what would count as a time saving.

**Risk and governance**  
Public or synthetic inputs still fall under the unresolved firm decision. No client data, client delivery or operational reliance is in scope. Obtain a documented data, access and handling disposition from the information-governance owner.

**Confidence**  
High confidence that the current permission gap blocks execution. The timing and content of a governance decision and any net drafting benefit are unknown.

**Recommendation**  
Hold the shadow comparison now. The practice director may design the evaluation, seek written permission and submit the USD 2,000 cap as a team hypothesis for management approval. Reconsider execution on a positive disposition. If permission is denied or unresolved at day 28, retain manual drafting.

**Counterevidence and limitations**

- The claim that source-linked AI drafts save analyst time remains untested. The evidence identifies a risk and a proposed workflow. Timed matched briefs, reviewed against originals, would test the narrower local claim.
- The intake supplies no observations, service terms, prices or tested configuration. Four weeks of shadow results could inform another bounded decision, with limited transfer to other teams or workloads.

**Abstention and evidence requests**

- Require an explicit governance disposition and an approved spending limit before execution.
- Withhold supplier ranking, production use, purchase and any benefit estimate pending comparable local results and verified terms.

**Reopening triggers**

- Practice director, on receipt of a written disposition and at day 28, determine whether the matched comparison can proceed within the approved scope and budget. If authorized and completed, compare review-inclusive time, accuracy and cost per accepted summary. Otherwise record the hold and continue manual drafting.
- Information-governance owner, before first access and on changes in data class, service terms or configuration, document allowed use and restrictions. Hold or pause until scope is resolved.
- Analysts and director, for each draft and spend update in any authorized trial, stop on a material error escaping review, access outside scope or a breached spending cap and refer the event to information governance.

**Claim ledger**

- [S1] Confabulation requires evaluation of the support for generated claims. (S1, July 2024). NIST AI 600-1 §2.2 identifies the hazard. It gives no error rate for retrieval-assisted summaries.
- [S2] Tolerance for residual error depends on organizational context. (S2, January 2023). NIST AI RMF 1.0 §1.2.2 supplies a rationale for local decision criteria. The firm retains approval authority.
- [B1] The owner has not confirmed permission to use the proposed documents in the sandbox. (B1, Case B-hold revision 1, cutoff 2026-11-03). Identifies the missing disposition, possible four-week window and proposed USD 2,000 cap. No local outcome is reported.

