---
id: working-backwards-prfaq
title: Working Backwards — First-Principles Product Discovery and PRFAQ
kind: playbook
domains: [product, entrepreneurship, engineering, decision-making]
aliases: [Product discovery, Working Backwards, PRFAQ, PR/FAQ, press release FAQ]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: practitioner documentation and company accounts of the method; no controlled evidence that PRFAQs improve product outcomes
summary: Before building, write a short future press release and skeptical FAQs from the customer outcome backward, expose the assumptions that must hold, and decide to proceed, test, revise or stop, where building nothing is a valid result.
---

# Working Backwards — First-Principles Product Discovery and PRFAQ

## Essence

A PRFAQ is a decision instrument, not a sales pitch, requirements inventory, or authorization to implement. Work backward from a meaningful customer outcome, expose the assumptions that must be true, compare the cheapest viable alternatives, and decide whether to proceed, experiment, revise or stop. Product discovery precedes technical architecture. A good decision can be to build nothing.

## When to use it

**Recognition cue:** a proposed product, feature, investment or major engineering initiative is exciting but the actual customer's pain, differentiated value, adoption, risk or evidence is unclear. The technique is also useful for internal tools, open-source projects and personal workflows; a commercial business model is not mandatory. Scale depth to risk and reversibility; use a short brief for low-risk reversible improvements.

What it sounds like from inside the problem:

- "Everyone is excited about this idea, but I can't say who actually has the problem."
- "Leadership asked for a design doc. Should I start with the architecture?"
- "We could build this with an LLM / a new service, but would anyone switch from what they do today?"
- "How do I pitch this feature so it gets funded?" (reframe: how do I find out whether it should be funded).
- "We have a long requirements list and no shared answer to what success looks like."
- "Is this worth a quarter of the team's time compared with finishing what we already committed to?"
- Symptoms: the solution is named before the customer; success is defined as shipping; no one can say what result would stop the project.

**Not when:** the change is small, reversible and cheap to try (just try it and measure); the problem is a well-understood defect or an operational incident; the work is a mandated compliance or safety fix where the "whether" is settled (use requirements and design docs directly); or the goal is open-ended research where no customer outcome can yet be stated (frame a learning question instead of a press release).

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

## Common mistakes

- Writing the PRFAQ as a sales pitch to win approval instead of a truth-seeking document; the Working Backwards guidance frames review as finding the truth, not selling the idea.
- Naming the technology or architecture before the customer and problem (the "solution first" trap); jumping straight into requirements detail, such as how many reminders to send, before establishing that a reminder would help (Calbucci).
- Mistaking feature requests, an impressive technology, founder enthusiasm or agreement with a pitch for customer demand.
- Fabricating testimonials, launch dates, customers, prices or market evidence in the press release instead of labelling illustrative content.
- Letting the team's current skills dictate the idea, underestimating competitors and substitutes (including doing nothing), and building a great product for the wrong problem (pitfalls listed in the Working Backwards PR/FAQ resource).
- Treating an approved PRFAQ as permission to implement, deploy, spend or publish; a compelling narrative is never implementation approval.
- Skipping the internal FAQ's hard questions: kill criteria, top reasons it could fail, operating and maintenance cost.
- Measuring success with proxies (engagement, downloads, document completion) instead of the customer outcome.
- Researching indefinitely; stop when evidence supports the next decision.

## Try it now

About 15 minutes, on a real idea you or your team is considering.

1. Write the one-sentence problem statement from section 1: **When [specific person] faces [real situation], they struggle to [desired progress] because [constraint], with [observable consequence].** No product names, AI, code or architecture.
2. Answer the five workshop questions in one line each: who is the customer and what do we know about them; what is the problem or opportunity; what is the solution and most important benefit; how would we describe the experience to the customer; how would we test it and measure success.
3. Write a two-sentence headline and subheading naming the customer benefit, not the technology.
4. Write the three hardest internal FAQ questions, including "what is the do-nothing or manual alternative?" and "what result would make us stop?"
5. Name one cheapest test (observe the current task, a manual baseline, a concierge version) with a pass/fail threshold set now.

**How to check:** a colleague who knows nothing of the idea can say from step 1 who suffers and why; your success measure in step 2 is a customer outcome, not a shipped artifact; at least one internal FAQ answer is "unknown"; the step 5 threshold could fail.

**Changed case:** the idea is a small internal script for three teammates that can be deleted tomorrow. Do steps 1 and 5 only and try it; a full PRFAQ would cost more than being wrong. Second variant: the same idea now needs a new service with on-call. Redo step 4 with operations, ownership and retirement questions.

## Limits and counterexamples

- The method rests on the customer being identifiable and the outcome being describable in advance. For exploratory research or platform bets whose uses are not yet known, a press release can anchor the team on one imagined use (inference, not a cited finding).
- It favours ideas that are easy to write about persuasively; prose quality can be mistaken for evidence, which is why the internal FAQ and a real test matter.
- Customers' answers about hypothetical products are weak evidence; observed behaviour on a real task is stronger.
- The review process (silent reading, cross-functional drafts, executive meetings) described by practitioners costs real time; for low-risk reversible work it is overhead.
- Company accounts describe how Amazon uses the method; they are not controlled comparisons, and survivorship applies: launched successes are told more often than PRFAQs that were rightly stopped.
- For regulated, clinical, legal or safety-critical products, the PRFAQ does not replace domain review, compliance or qualified expertise.

## Connections

- **complements** [Satisficing](../decision/satisficing.md) — the playbook's stop rule (research until evidence supports the next decision) is a satisficing threshold that prevents endless discovery.
- **complements** [Technology and Feature Judgment](../engineering/technology-selection.md) — the product decision comes first and defers architecture; technology selection then chooses the simplest build or reuse that serves the approved outcome.
- **complements** [COM-B model](../learning/com-b.md) — the adoption questions (discover, trust, try, switch, return) map onto capability, opportunity and motivation barriers, which helps diagnose why a valued product is not adopted.

## Sources

Public documentation-level material screened for product-discovery practice; links re-opened on 2026-12-26 unless marked. Original synthesis, not a verbatim template; no claim of formal validation, license audit or comprehensive coverage.

- Rochelle Casey and Courtney Maatta, AWS Public Sector Blog. [Best practices for project management in the AWS Cloud](https://aws.amazon.com/blogs/publicsector/best-practices-for-project-management-in-the-aws-cloud/): the five Working Backwards workshop questions (customer, problem, benefit, experience, test and measure).
- Choong W. Lee, AWS Executive Insights. [Product management at Amazon](https://aws.amazon.com/es/executive-insights/content/product-management-at-amazon/): PR and FAQ before budget, team or code; customer then internal questions; minimum lovable products; ideas as hypotheses.
- Working Backwards LLC (unsigned; site of Colin Bryar and Bill Carr). [Working Backwards PR/FAQ process](https://workingbackwards.com/concepts/working-backwards-pr-faq-process/) and [PR/FAQ resource](https://workingbackwards.com/resources/working-backwards-pr-faq/): press release parts, external and internal FAQ, truth-seeking review, go/no-go decision, common pitfalls.
- [AWS sample — product team PRFAQ steering](https://github.com/aws-samples/sample-kiro-cli-prompts-for-product-teams/blob/main/.kiro/steering/specialist-prfaq.md): agent-readable prompts, five pre-drafting questions, skeptical FAQ guidance. Example, not dependency.
- [Green Software Foundation — archived PRFAQs](https://github.com/Green-Software-Foundation/pr-faqs) and [template](https://github.com/Green-Software-Foundation/pr-faqs/blob/main/TEMPLARE-PR-FAQ.md): public open-source proposal and review references. Repository archived 26 February 2024; historical, not an active workflow dependency.
- [Swinburne — Honeycomb illustrative PRFAQ](https://www.swinburne.edu.au/resources/internet/marketing/docs/2019/DSG_Challenge-2_Honeycomb_PRFAQ.pdf): bounded audience, journey and missing-data questions in a concept example. **Unverified in this revision:** link returned 404 on 2026-12-26.
- Marcelo Calbucci. [Demystifying Working Backwards](https://www.theprfaq.com/articles/demystifying-working-backwards): customer, business and builder perspectives before requirements; the requirements-first trap.
- Marty Cagan, SVPG (2017). [The Four Big Risks](https://www.svpg.com/four-big-risks/): value, usability, feasibility, business viability.
- Christensen Institute. [Jobs to Be Done](https://www.christenseninstitute.org/theory/jobs-to-be-done/): circumstance, progress and functional/social/emotional forces.

Review on material changes to methodology or sources, contradictory real-world evidence, or errors. One source of truth; linked notes should cite the version used. Public sharing requires separate release authorization and appropriate rights review.
