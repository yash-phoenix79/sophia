---
id: working-backwards-prfaq
title: Working Backwards — First-Principles Product Discovery and PRFAQ
aliases:
  - Product discovery
  - Working Backwards
  - PRFAQ
kind: playbook
domains: [product, entrepreneurship, engineering, decision-making]
status: reviewed-draft
reviewed: 2026-12-26
evidence: documentation-level synthesis; not a validated product outcome
---

# Working Backwards — First-Principles Product Discovery and PRFAQ

## Essence

A PRFAQ is a decision instrument, not a sales pitch, requirements inventory, or authorization to implement. Work backward from a meaningful customer outcome, expose the assumptions that must be true, compare the cheapest viable alternatives, and decide whether to proceed, experiment, revise or stop. Product discovery precedes technical architecture. A good decision can be to build nothing.

**Recognition cue:** a proposed product, feature, investment or major engineering initiative is exciting but the actual customer's pain, differentiated value, adoption, risk or evidence is unclear. The technique is also useful for internal tools, open-source projects and personal workflows; a commercial business model is not mandatory. Scale depth to risk and reversibility; use a short brief for low-risk reversible improvements.

## 1. Derive the problem before proposing the solution

Remove product names, AI, code and architecture from the initial question.

1. Who experiences the problem, in what situation, and what progress do they want?
2. What happened the last time? What do they currently do, including doing nothing?
3. Which specific step fails: notice, find, understand, judge, choose, execute, or learn from feedback? Is the constraint information, skill, capacity, incentive, environment, access, trust or something else?
4. How frequent, costly or consequential is the failure? What is evidence versus inference?
5. What smallest intervention changes the underlying mechanism? Why would the customer adopt it?
6. What observable outcome would change if it works, and what result would disprove it?

State the problem in one sentence: **When [specific person] faces [real situation], they struggle to [desired progress] because [evidenced or explicitly hypothesized constraint], with [observable consequence].**

Separate what was observed, the inferred root cause, the proposed product, and its predicted benefit. Do not mistake feature requests, an impressive technology, founder enthusiasm or agreement with a pitch for customer demand. Jobs to Be Done: examine the functional, social and emotional circumstances and substitutes without exploiting vulnerabilities.

## 2. Research from complementary perspectives

| Lens | Required question or output |
|---|---|
| First principles | What irreducible need and causal mechanism exist without the proposed solution? |
| Customer / JTBD | Last occurrence, desired progress, pain, severity/frequency, present workaround; who benefits? |
| Initial segment / wedge | Narrow recurring job, reachable users, qualifying and disqualifying circumstances; why this first? |
| Product experience | First-use journey, time to useful result, exceptional cases, accessibility, repeat use, exit; test with real tasks. |
| Alternatives / competition | Do nothing, manual process, existing products, direct expert/source, open-source reuse and build; evaluate same outcome. |
| Founder / strategy | Why now, why this team, differentiation, leverage, durable advantage, opportunity cost and what not to build. |
| Distribution / adoption | How will the person discover, trust, try, switch and return? Friction and incentives for all stakeholders. |
| Business viability | Payer vs beneficiary, price/cost hypothesis, affordability, ongoing support; bottom-up market sizing and unit economics only when commercially relevant. |
| Builder / technical feasibility | Smallest feasible intervention, dependencies, skills, existing assets and uncertainty; defer architecture until the product decision. |
| Operations / maintainership | Ownership, resources, lifecycle, run and maintenance costs, failures, support, correction and retirement. |
| Quality / trust / safety | Truthfulness, reliability, user control, harmful misuse, privacy, security, permissions, relevant compliance and rights; define safe failure. |
| Evidence / skeptical reviewer | Strongest disconfirming evidence, unsupported assumptions, confounders, base rates; what would change our minds? |
| Opportunity cost / prioritization | Compare marginal value and risk with finishing existing commitments, paying down risk or doing nothing. |
| Portability / exit | Data ownership, export/migration, interoperability, reversibility, dependence and failure of vendors where relevant. |

Distinguish human beneficiary, decision-maker, buyer/payer, builder/maintainer, distribution channel and machine consumer. One person may occupy several roles. No assumption that a user's goals, buyer's incentives and platform's metrics align. These perspectives are intellectual tools, not the claimed opinions or endorsements of named entrepreneurs.

## 3. Research standard: evidence before conviction

For each material question, capability or option (in the existing decision document, not an extra reporting system), record:

- problem, user, outcome, scope and non-goals;
- smallest baseline and alternative/prior-art comparisons, including existing apps, repositories, research and manual workflow;
- mechanism and theory, source authority, exact link/revision/date/section, supported claim, applicability, limits, counterevidence and usage rights;
- functional fit, inputs/outputs and data boundaries, permission/privacy, safety and misuse, compatibility/portability;
- feasibility constraints, cost/latency/resources where relevant, maintenance, failure and recovery;
- a falsifiable test, success/failure threshold, owner and next decision;
- adopt/adapt/defer/reject with rationale; explicit unknowns or N/A with reason.

Research loop: frame → find primary evidence and actual prior implementations → compare baseline → appraise claims and counterexamples → synthesize in original words with attribution → design a test → review rights, safety and privacy → decide → observe and correct. For engineering, running reproducible tests beats unsupported repo descriptions. For empirical claims, use suitable research quality and scope; current consequential legal/financial/clinical claims require authoritative timely sources and appropriate expertise. Normative philosophical principles and anecdotes are not empirical proof. No fabricated citations, invented evidence or universalizing a single experience.

Evidence maturity: discovered → screened → evaluated → adopted → verified for a specific use → superseded/withdrawn. Documentation-level screening does not prove working integration, licensing suitability, customer value or security. Stop when the evidence supports the next decision, or acknowledge the unresolved uncertainty; don't research indefinitely.

## 4. Write a concise, original PRFAQ

### Press release (hypothetical intended future state)

- Headline: specific customer benefit, not a technology label.
- Subheading: audience and differentiated intended experience.
- Context: real customer problem, present situation and cost.
- Solution: what changes in the user's experience, why the mechanism might work and how it compares with their alternative.
- Concrete first-use example and next step; label illustrative scenarios or quotes explicitly. Never fabricate testimonials, launch dates, customers, prices, URLs, performance or market evidence.

### External FAQ — customer's questions

Who is it for (and not for)? Why switch? What is the first five minutes? What is included, required, available and how much does it cost, including any separate tools? What if it is wrong, unavailable or incomplete? Is it accessible and usable? Can I inspect sources, control my data, leave, export, update safely and seek help? Explain limitations, alternatives and genuine benefits in ordinary language. Unknowns stay unknown.

### Internal FAQ — skeptical leadership, product and operators

What actual demand evidence exists? What is the root cause? What is the smallest lovable experience and causal mechanism? Compare do-nothing/manual/current product/existing project/build alternatives. What does switching cost? Why now, why us, why this wedge? What are key dependencies, high-risk assumptions, staffing, costs, opportunity costs, distribution, lifecycle, operational responsibilities, maintenance and relevant governance? What are the non-goals, failure scenarios and kill criteria? What exact experiment and decision are requested, with what evidence? Keep deep research appendices out of the short primary narrative.

For a commercial product, add grounded reachable-customer × realistic price assumptions, acquisition and operating costs, uncertainty and sensitivity; don't manufacture market size, revenue or willingness to pay. For an internal, personal or public-good initiative, assess outcome value, resource cost, maintenance burden and sustainability instead.

## 5. Prove value in reality

Write a causal chain: intervention → intermediate change → user-chosen action or experience → actual benefit. Each arrow can fail. State predicted observations and competing explanations. Confirm the last real instance without leading the person into the solution.

Assess the four product risks independently: value (will users choose it?), usability (can they use it?), feasibility (can it be delivered reliably?), viability (can it be sustained within constraints?). Separately assess evidence quality, privacy, safety, legality, misuse, operations and ownership as appropriate.

Use the cheapest meaningful experiment: observe the current task, try a manual or existing-tool baseline, then compare the proposed experience on equivalent tasks. Define metric, measurement method, time window, threshold, negative cases and stopping conditions *before* evaluating. Example metrics: actual task completion, quality/support for decision, time to a useful result, independent skill transfer, repeat use when a need recurs, sustainable cost. Measure sample/denominator and report actual observations with uncertainty. A single personal trial establishes only its own result. No causal guarantee from self-report, engagement, downloads, note count, GPT-generated output or completing a planning document.

Separate **intention → attempt → completed artifact/action → verified outcome**. Record unexpected or adverse results and confounders. If the simpler baseline wins, use it. If value is plausible but evidence inadequate, run a bounded test rather than write speculative architecture. If no recurring unmet need, stop. A compelling narrative is never implementation approval.

## 6. Stage gates and transfer of learning

| Stage | Exit evidence |
|---|---|
| Discovery | Concrete problem, first customer, alternatives, mechanisms, evidence gaps and proposed test. |
| PRFAQ | Short narrative + external/internal FAQs, risks and explicit decision; validate smallest no-build experience whenever practical. |
| Business/behavioral requirements (BRD) | Approved scope, non-goals, workflows, requirements, permission boundaries and observable acceptance criteria. |
| High-level design (HLD) | Architecture, boundaries, data flow, reuse, failures and cost/quality tradeoffs justified by approved requirements. |
| Low-level design (LLD) | Interfaces, contracts, invariants, data model, failure handling, tests and implementation sequence. |
| Bounded implementation | One approved slice, verified tests and review, source/config versions, safe rollout and rollback. |
| Use/maintenance | Real operating evidence against acceptance criteria, corrections and go/revise/stop decision. |

Stages can be lightweight or revisited; they are not a mandatory bureaucracy or an automatic progression. Never conflate a design review with permission to implement, deploy, spend or publish. Use the smallest decision record and existing feedback channel. Extract transferable methodology, generic models and evidence-backed patterns separately from restricted project specs and personal lessons. Keep one canonical reviewed version; private notes can link to a versioned generic artifact. Public release requires rights/privacy review and explicit authorization. Do not automatically promote an individual's feedback into a universal claim.

## 7. Agent steering: use this playbook on a real request

When asked to discover, evaluate or prepare a new product or significant feature:

1. Identify the user's stated goal, existing constraints and current commitment; ask only material missing questions. Read existing relevant project knowledge first.
2. Frame the problem and strongest simpler alternatives before researching technology; separate beneficiaries, payers and operators.
3. Retrieve only task-relevant research; prioritize primary evidence, actual implementations, source-specific claims, applicability and disconfirming evidence. Clearly label facts, hypotheses, unknowns and proposed versus verified results.
4. Draft the press release and both FAQs around a narrow outcome. Include a concrete first-use journey, economics/operations where relevant and risks. Never invent customer evidence or pretend to know named founders' private opinions.
5. Recommend one bounded test with baseline, pass/fail evidence and actual next human action. State what would make the proposal unnecessary. Keep stage-specific decisions and authority boundaries intact. No unapproved new code, services, tools, spend, consequential actions or public releases.
6. Return: problem, initial customer, existing alternative, differentiated hypothesis, key evidence/gaps, PRFAQ (if appropriate), experiment + stop criteria, recommendation/decision required, references. If an existing solution is enough, tell the user directly.
7. After actual use, distinguish personal/project-specific outcomes and independently transferable principles. Update only the correct knowledge owner with consent, evidence, source/version and privacy-safe content.

Related mental models (conceptual connections): first principles **derive** the problem; bottleneck analysis **locates** its constraint; incentives and JTBD **explain** adoption; inversion and pre-mortems **challenge** assumptions; opportunity cost **constrains** scope; reversibility and optionality **shape** experiments; feedback loops and Bayesian updating **correct** belief; Goodhart's law **warns** against proxies replacing outcomes. The relationships are explanatory, not empirical causal claims about any specific product.

## 8. Source map and provenance

Public documentation-level material previously screened for product-discovery practice. Original synthesis, not a verbatim template; no claim of formal validation, license audit or comprehensive coverage.

- [AWS — Working Backwards five questions](https://aws.amazon.com/blogs/publicsector/best-practices-for-project-management-in-the-aws-cloud/): customer, problem, benefit, experience and proof.
- [AWS — Product management at Amazon](https://aws.amazon.com/es/executive-insights/content/product-management-at-amazon/): product lifecycle, PRFAQ and minimum lovable experience.
- [Bryar & Carr — Working Backwards PRFAQ process](https://workingbackwards.com/concepts/working-backwards-pr-faq-process/) and [PRFAQ resource](https://workingbackwards.com/resources/working-backwards-pr-faq/): narrative, internal/external questions, honest review, viability and decision.
- [AWS sample — product team PRFAQ steering](https://github.com/aws-samples/sample-kiro-cli-prompts-for-product-teams/blob/main/.kiro/steering/specialist-prfaq.md): agent-readable prompts, skeptical product questions. Example, not dependency.
- [Green Software Foundation — archived PRFAQs](https://github.com/Green-Software-Foundation/pr-faqs) and [template](https://github.com/Green-Software-Foundation/pr-faqs/blob/main/TEMPLARE-PR-FAQ.md): public open-source proposal and review references. Historical archive; not an active workflow dependency.
- [Swinburne — Honeycomb illustrative PRFAQ](https://www.swinburne.edu.au/resources/internet/marketing/docs/2019/DSG_Challenge-2_Honeycomb_PRFAQ.pdf): bounded audience, journey and missing-data questions in a concept example.
- [Calbucci — Demystifying Working Backwards](https://www.theprfaq.com/articles/demystifying-working-backwards): customer, business and builder perspectives before requirements.
- [SVPG — Four Big Risks](https://www.svpg.com/four-big-risks/): value, usability, feasibility, viability.
- [Christensen Institute — Jobs to Be Done](https://www.christenseninstitute.org/theory/jobs-to-be-done/): circumstance, progress and functional/social/emotional forces.

Review on material changes to methodology or sources, contradictory real-world evidence, or errors. One source of truth; linked notes should cite the version used. Public sharing requires separate release authorization and appropriate rights review.
