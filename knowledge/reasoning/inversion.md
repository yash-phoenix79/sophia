---
id: inversion
title: Inversion
kind: method
domains: [reasoning, decision-making, engineering, finance, health, risk]
aliases: [invert always invert, think backwards, pre-mortem, premortem, prospective hindsight, what would guarantee failure, avoid stupidity, failure-first thinking]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual method with a long practitioner tradition; the pre-mortem variant has small experimental support for prospective hindsight, and the original 1989 study found that certainty of the outcome, not past-tense framing, drove the change in explanations
summary: Instead of only asking how to succeed, ask what would guarantee failure or what must never happen, then remove or guard against those causes, because failure paths are often easier to list than success recipes.
---

# Inversion

## Essence

Turn the question around. Instead of asking only "How do I make this work?", ask "What would make this fail for certain?" or "What must never happen?". Then avoid, block or monitor each answer. Failure causes are often concrete and few, while success recipes are vague and many, so the inverted question can find risks that the forward question hides.

## Origins and first principles

- **Mathematics.** Solving a problem by working from the result back to the givens, or by proving that the opposite leads to a contradiction, is standard mathematical practice. The saying "Invert, always invert" is attributed to the 19th-century mathematician Carl Gustav Jacob Jacobi (1804–1851), who worked on elliptic functions and determinants ([MacTutor biography](https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/)). **Attribution status:** the MacTutor biography does not mention the saying, and I did not find a primary source in Jacobi's writings. Treat it as a reported attribution, not a documented quotation.
- **Popularization.** Charlie Munger used the phrase in a talk to the Harvard School graduating class on 13 June 1986. He said that Jacobi "was known for his constant repetition of one phrase", which he gave as "Invert, always invert", and he built the talk around prescriptions for a guaranteed miserable life. The transcript I read is a secondary reproduction ([James Clear transcript](https://jamesclear.com/great-speeches/how-to-guarantee-a-life-of-misery-by-charlie-munger)), not an official Munger publication. Farnam Street and Shane Parrish popularize inversion as a mental model; they are a discovery source here, not evidence.
- **Pre-mortem.** Gary Klein developed the pre-mortem: a team imagines that its plan has already failed and lists the reasons why ([Klein, pre-mortem page](https://www.gary-klein.com/premortem); also Klein, "Performing a project premortem", *Harvard Business Review*, September 2007, not opened here because the site returned an error).
- **What kind of claim this is.** Inversion is a conceptual method, not a law. Its logic is simple: a plan succeeds only if no critical failure occurs. So a complete list of critical failures, each blocked, is a necessary part of success. It is not sufficient. Avoiding all known failures does not create value by itself.

## How it works

Mechanism (conceptual, with a partly tested cognitive hypothesis):

1. **State the goal and its opposite.** "The migration preserves every customer record" becomes "What would lose or corrupt customer records?"
2. **Generate failure causes.** List concrete ways to reach the opposite: actions, omissions, conditions and people's incentives. A pre-mortem frames this as "It is six months later and the project failed. Why?"
3. **Rank them.** Use likelihood, severity and how easy each is to detect.
4. **Convert each serious cause into a guard.** Remove the cause, add a check, set an alarm, set a stop rule, or accept the risk explicitly.
5. **Return to the forward plan.** Inversion finds what to avoid; you still need a positive plan for what to do.

```mermaid
flowchart LR
  G["Goal"] --> O["Opposite: guaranteed failure"]
  O --> C["Concrete failure causes"]
  C --> R["Rank by severity and likelihood"]
  R --> X["Guards: remove, check, alarm, stop rule"]
  X --> P["Forward plan with guards built in"]
```

**Why it might work (hypothesis).** People find it easier to explain an outcome that they treat as certain. Mitchell, Russo and Pennington (1989) studied "prospective hindsight", which means explaining a future event as if it had already happened. Their abstract reports that, in the first experiment, the time frame (past or future) had little influence, while outcome **certainty** strongly changed the explanations: explanations for sure events were longer and contained more episodic reasons ([Mitchell, Russo & Pennington, 1989](https://doi.org/10.1002/bdm.3960020103); abstract only). So the active ingredient of a pre-mortem may be the instruction "assume it failed", not the past tense. A widely repeated figure, that prospective hindsight raises the number of reasons people find by about 30%, is **unverified** here: I did not find it in the sources I opened.

## Case study (synthetic)

**Case type:** synthetic

**Situation.** A payments team plans to move card-refund processing from an old batch job to a new event-driven service. The forward plan is clear: build the service, run both systems in parallel for two weeks, then switch off the batch job.

**Applying inversion.** The lead asks: "Assume the cut-over has happened and customers are angry. What went wrong?" In ten minutes, the team writes down:

- a refund is paid twice, because both systems process it during the parallel run;
- a refund is never paid, because each system assumes that the other one owns it;
- refunds in one currency fail silently, because the new service rejects an amount format;
- nobody notices for days, because the old daily report was the only check and it is being retired.

**Outcome.** Each cause becomes a guard: one owner per refund ID, enforced by a database constraint; a daily reconciliation that counts refunds requested, paid and pending in both systems; a test case per currency; and an alarm on "requested but not paid after 24 hours" before the old report is retired.

**Counterfactual.** The forward plan alone ("run in parallel, then switch") contains the double-payment risk inside its own safety step. Without the inverted question, the parallel run, which was meant to reduce risk, would have been a new way to fail. This case is invented to show the procedure. It is not evidence that pre-mortems reduce incidents.

## Real-world examples

- **Engineering (illustrative):** before a launch, ask "What would make this page every on-call engineer at 3 a.m.?" Typical answers are an unbounded queue, a retry storm, or a dependency with no timeout. Where it breaks: some failures come from interactions that no one can list in advance, so inversion supplements testing and gradual rollout; it does not replace them.
- **Finance (illustrative):** instead of "Which investment will make me rich?", ask "What reliably destroys household wealth?" Common answers are high-interest debt, forced selling in a downturn because there is no cash buffer, and concentration in one employer's stock. Where it breaks: avoiding ruin does not tell you what to buy, and this is general education, not personal advice. For individual decisions, a qualified, regulated adviser is preferable.
- **Health (illustrative):** a clinician or patient can ask "What would make this treatment plan fail?" Typical answers are missed doses, interactions with other medicines, or a follow-up that never gets booked. Where it breaks: listing failure modes is not a diagnosis. Clinical decisions belong with qualified professionals.
- **Personal productivity (illustrative):** "How would I make sure I never finish this course?" might give: study only when I feel like it, never test myself, start the night before the exam. Each answer suggests a fix. Where it breaks: knowing the failure behaviors does not supply motivation or time.
- **Writing and communication (illustrative):** "How could a reader misunderstand this message?" catches ambiguous dates, undefined acronyms and buried requests. Where it breaks: it cannot replace asking a real reader.

## When to use it

- "We have a plan. What are we missing?"
- "Everyone in the room agrees and that worries me."
- "How could this launch, migration or deal go wrong?"
- "I keep failing at this habit and I do not know why."
- "What should we never do here, whatever else we choose?"
- "Before we sign off the design, what would make it fail in production?"
- Symptoms: a plan written only in terms of success; no stop rules or rollback; a team under deadline or optimism pressure; a past failure that "came out of nowhere".
- Necessary conditions: you can name the goal clearly enough to state its opposite, and someone can act on the failure causes you find.
- **Not when:** the main problem is finding a new, better option (inversion prunes options, it does not generate many good ones); or the situation is an emergency that needs action now, where a long failure list costs time you do not have.

## Common mistakes

- **Stopping at the list.** Listing failure causes without turning each serious one into a guard, an owner and a check.
- **Treating avoidance as a strategy.** "Do not lose money" is a constraint, not a plan. You still need the forward question.
- **Endless worst cases.** Listing every imaginable disaster without ranking by likelihood and severity leads to paralysis or a theatre of risk management.
- **Only blaming outsiders.** Pre-mortems often list external shocks and skip "our own estimates were wrong" or "we ignored the warning signs". Ask directly about your own team's errors.
- **Running it after commitment.** If the decision is already made and announced, people defend it instead of looking for its flaws. Run the inversion while change is still cheap.
- **Confusing it with pessimism.** The aim is a better plan, not a reason to do nothing.

## Try it now

About 10 minutes, alone or with one colleague.

1. Pick one plan you will act on this month (a release, a purchase, a training goal).
2. Write one sentence: "It is three months from now and this has clearly failed."
3. In five minutes, list at least eight reasons why. Include at least two that are about your own judgment or behavior.
4. Mark the three that are most likely or most severe.
5. For each of those three, write one guard: a check, a stop rule, an alarm or a change to the plan, and a date.

**How to check:** each of your three guards should be observable. Someone else should be able to tell whether it happened. If a guard says "be careful" or "communicate better", rewrite it as a concrete action.

**Changed case:** now invert in the other direction for the same plan: "It is three months from now and this went far better than expected. Why?" Compare the two lists. Causes that appear in both lists in opposite forms (for example "we tested early" and "we never tested") are the levers that matter most.

## Limits and counterexamples

- **Unknown unknowns.** Inversion relies on imagination and experience. Failure modes that no one in the room has seen before are likely to be missed. Testing, gradual rollout and independent review catch some of what imagination misses.
- **Failure lists are not probabilities.** A vivid failure story can feel more likely than it is. Combine inversion with base rates and data where you have them.
- **Asymmetric domains.** In creative or discovery work, the cost of trying many ideas can be low, while too much attention to failure can stop useful experiments.
- **Groups.** A pre-mortem can still be dominated by the most senior voice. Having people write their reasons alone before discussing them reduces this risk. This is practitioner advice, not a tested claim in the sources here.
- **Safety-critical, clinical and financial decisions.** Inversion is a thinking aid. Formal hazard analysis, clinical guidance and qualified advice beat an informal list.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| A plan cannot succeed if a critical failure occurs, so blocking critical failures is necessary | Logical argument | Necessary, not sufficient. It says nothing about which failures are critical. |
| "Invert, always invert" was Jacobi's phrase | Reported by Munger (1986 talk, secondary transcript) | Primary Jacobi source not found. MacTutor biography does not mention it. Treat as unverified attribution. |
| Imagining an outcome as certain changes the explanations people produce | One 1989 study with two experiments (abstract read only) | Certainty mattered more than past or future framing. Small lab study; effect on real project outcomes not shown. |
| Pre-mortems improve project success rates | Practitioner claim (Klein's page states the goal of increasing plan success rate) | No controlled outcome study was opened in this note. Treat as plausible but unmeasured here. |
| Prospective hindsight raises the number of reasons by about 30% | Widely repeated figure | **Unverified:** not found in the sources opened. Do not repeat it on this note's authority. |

## Connections

- **contrasts** [First-principles thinking](../decision/first-principles-thinking.md) — first principles rebuilds a solution forward from what must be true, while inversion works backward from what must not happen; the first generates designs, the second prunes them by finding failure causes.
- **complements** [Second-order thinking](../decision/second-order-thinking.md) — inversion lists ways a plan fails directly, and second-order thinking traces how a plan that works at first triggers later reactions; together they cover immediate and delayed failure paths.
- **complements** [Margin of safety](../risk/margin-of-safety.md) — inversion names the failure modes you can imagine and guards each one, while a margin of safety buffers against the ones you could not list.
- **applies-in** [Invariants](../engineering/invariants.md) — asking "what state must never occur?" is inversion applied to system design, and the answers become invariants checked at every boundary.
- **applies-in** [Idempotency and safe retries](../engineering/idempotency.md) — the inverted question "what if this request arrives twice?" is how duplicate-effect bugs are found before they reach production.
- **applies-in** [Working Backwards](../product/working-backwards.md) — the skeptical FAQ in a PRFAQ is an inversion step: list the reasons a customer would reject the product before building it.

## Sources

- Mitchell, D. J., Russo, J. E., & Pennington, N. (1989). Back to the future: temporal perspective in the explanation of events. *Journal of Behavioral Decision Making*, 2(1), 25–38. [doi:10.1002/bdm.3960020103](https://doi.org/10.1002/bdm.3960020103). **Abstract only** (via Crossref). Supports the definition of prospective hindsight and the finding that outcome certainty, not temporal perspective, mainly changed explanations.
- Klein, G. [Pre-mortem Method of Risk Assessment](https://www.gary-klein.com/premortem). Author's own site. Supports the three-step procedure (brief the plan, imagine it has failed, generate threats) and the stated goal. The *Harvard Business Review* article (Klein, 2007, "Performing a project premortem") is cited bibliographically only; I could not open it.
- Munger, C. (1986). Talk to the Harvard School graduating class, 13 June 1986. [Transcript reproduced by James Clear](https://jamesclear.com/great-speeches/how-to-guarantee-a-life-of-misery-by-charlie-munger). Secondary transcript. Supports that Munger attributed "Invert, always invert" to Jacobi and used inversion to frame the talk.
- O'Connor, J. J., & Robertson, E. F. [Carl Gustav Jacob Jacobi](https://mathshistory.st-andrews.ac.uk/Biographies/Jacobi/). MacTutor History of Mathematics, University of St Andrews. Supports Jacobi's dates and fields; it does not mention the inversion saying.
- Farnam Street / Shane Parrish: discovery source for the model name only. No content, examples or structure were taken from it.
