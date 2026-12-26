---
id: implementation-intentions
title: Implementation intentions
kind: method
domains: [psychology, learning, behavior]
aliases: [if-then plans, when-where-how plans]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: meta-analytic support (94 independent tests, medium-to-large average effect) plus a field experiment with a small, condition-dependent effect; effects vary and are not guarantees
summary: Turn a genuine goal into a specific "if situation X, then I do Y" plan so the moment of action is recognized and started without fresh deliberation.
---

# Implementation intentions

## Essence

Turn a genuine goal into a specific cue and feasible response: "If situation X occurs, then I will do Y." A simple conditional plan can reduce the need to deliberate at the moment a recognizable situation occurs. A plan is not an attempt, and an attempt is not evidence of lasting change.

## Origins and first principles

The idea comes from Peter Gollwitzer's work on goal pursuit; the 2006 meta-analysis by Gollwitzer and Sheeran is the main quantitative summary. The starting observation is the **intention-behavior gap**: a strong goal intention ("I will study more") does not guarantee action, because pursuit fails at specific points (not noticing the moment, being distracted, not stopping a failing approach).

Primitives:

- A **goal intention** says *what* you want.
- An **implementation intention** adds *when, where and how*: a situational cue linked to a specific response.
- The model is **empirical**: it is a technique with measured effects, plus a proposed psychological mechanism, not a logical necessity.

## How it works

```mermaid
flowchart LR
 G["Goal intention"] --> P["If-then plan: cue X -> response Y"]
 P --> A["Cue becomes easier to notice"]
 P --> R["Response is pre-decided"]
 A --> S["Cue encountered -> action starts"]
 R --> S
 S --> O["Observe: attempted? result?"]
 O -->|revise| P
```

The diagram is original orientation, not a causal estimate.

1. **Mechanism (supported by the meta-analysis):** forming the plan makes the specified situation more mentally accessible, so it is noticed when it happens.
2. **Mechanism (supported by the meta-analysis):** the link from cue to response becomes more automatic, so the response starts with less deliberation.
3. **Uses (reported in the meta-analysis):** plans helped people get started, shield pursuit from unwanted influences, disengage from failing courses of action, and conserve capacity for later effort.
4. **Constraint (conceptual):** the plan only helps if the cue actually occurs and the response is feasible at that moment. It does not create skill, time or desire that are absent.

## Case study

**Case type:** documented

**Situation.** [Milkman, Beshears, Choi, Laibson and Madrian (2011)](https://doi.org/10.1073/pnas.1103170108) ran a field experiment at a large employer that offered free on-site flu vaccination clinics. All eligible employees got a mailing with clinic times and locations.

**How the idea applied.** Randomly chosen employees also got a prompt on the mailing to write down the date they planned to get vaccinated, or the date and the time. Writing a date and time is a light implementation intention: it links a goal to a specific moment.

**Outcome.** The control group's vaccination rate was 33.1%. The date-only prompt raised it by 1.5 percentage points, not statistically significant. The date-and-time prompt raised it by 4.2 percentage points, which was significant.

**Counterfactual and lesson.** Without a prompt, the same reminder produced about one-third uptake; adding a specific when made the difference, while a vaguer plan (date only) did not reliably help. The effect was real but small compared with the gap left: most people still did not get vaccinated, so a plan addresses forgetting and start-up, not every barrier. (Sample sizes and further details are in the full paper, which was not opened for this note.)

## Real-world examples

- **Learning (illustrative):** a learner intends to practice design but often keeps reading. Plan: "When the work session starts, I open the exercise, close the solution and sketch a first attempt for five minutes." If an urgent obligation prevents it, choose a realistic later opportunity.
- **Health services (documented):** flu vaccination date-and-time prompts in the case study ([Milkman et al. 2011](https://doi.org/10.1073/pnas.1103170108)).
- **Work (illustrative):** "If a code review request arrives before noon, I review it right after stand-up." Fails if stand-up moves or the queue is too large; then revise the cue.
- **Shielding from distraction (illustrative):** "If I feel the urge to check my phone while studying, I put it in the other room." This targets an unwanted influence, one of the uses in the meta-analysis.
- **Disengaging (illustrative):** "If I have been stuck on one bug for 30 minutes, I write down what I tried and ask a teammate." A plan can also stop a failing approach.
- **Where the analogy breaks:** a plan is not a contract or a habit. Writing it is cheap, so people overproduce plans that never meet their cue.

## When to use it

Use when a clear chosen intention repeatedly fails to start in a predictable circumstance. Things people say:

- "I know what I want to do, I just never get around to starting."
- "I forget to do it until the day is over."
- "Every evening I mean to study and end up on my phone."
- "How do I make a goal actually happen?"
- "I keep missing the moment, then it's too late."
- "I start well but get distracted halfway."

Necessary conditions: the goal is genuinely held; a recognizable cue occurs reliably; the response is small, specific and within the person's control.

**Not when:**

- The person does not actually want the goal, or priorities have shifted; revise the goal instead.
- The barrier is capability, capacity, distress, structural constraints or conflicting goals; address those instead (see COM-B).
- The cue rarely happens or is unpredictable.
- As a treatment for a health condition or a guarantee of habit formation.
- When it would mean overriding rest or recovery needs through rigid plans.

## Common mistakes

- **Vague cue** ("sometime this week"): the case study suggests the more specific plan worked better.
- **Too large a response**, so the plan triggers but the action stalls.
- **Stacking many plans**: increasing commitments instead of fixing the bottleneck.
- **Counting the written plan as progress**, confusing a plan with an attempt.
- **Blaming the person** when the cue was never encountered or the response was not feasible; revise rather than blame.
- **Confusing with goal setting**: a goal says what; an implementation intention says when, where and how.

## Try it now

About 10 minutes.

1. Write one goal you hold and keep not starting.
2. Find the most recent moment you could have started. What was happening just before? That is a candidate cue.
3. Write one plan: "If [cue], then I will [response under 5 minutes]."
4. Check feasibility: is the cue certain to occur in the next two days? Can you do the response there, then?
5. Write three observations to record next time: cue occurred (yes/no), response attempted (yes/no), intended result (yes/no).

**How to check:** on the next actual occasion, record the three yes/no answers. The first "no" names the bottleneck: no cue means change the cue; cue but no attempt means shrink or clarify the response; attempt but no result may mean a capability or goal problem. Revise based on the bottleneck rather than increasing commitments.

**Changed case:** the cue is reliable and the response tiny, but you still skip it because you dislike the task. What does that tell you? (Likely a motivation or goal-conflict problem, which a sharper plan will not fix.)

## Limits and counterexamples

- A positive average effect hides variation; individual plans can fail.
- In the field experiment, a less specific plan (date only) did not produce a significant change.
- A plan does not supply skill, time, money, energy or desire.
- Rigid plans can crowd out rest and recovery; do not override health needs.
- If the cue is not encountered, the response is not feasible or priorities shift, revise rather than blame the person.
- Do not treat this as a treatment for a health condition or a guarantee of habit formation.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| If-then plans improve goal attainment on average | Meta-analysis, 94 independent tests, d = .65 (medium-to-large) | Average across studied contexts; effects not uniform; publication bias not assessed here |
| Plans work by making cues accessible and responses automatic | Process evidence summarized in the same meta-analysis | Mechanism supported in studied paradigms; not proof for every use |
| Plans help start, shield, disengage and conserve capacity | Same meta-analysis | Separate sub-findings; strength may differ by use |
| A date-and-time plan prompt raises real-world uptake | Randomized field experiment: +4.2 points over 33.1% control | One employer, one behavior, small absolute effect; date-only prompt not significant |

Unverified here: moderator results within the meta-analysis and later replications; only the abstract-level findings were read.

## Connections

- **applies-in** [Retrieval practice](retrieval-practice.md) — a specific cue can start an observable retrieval attempt, the step that study plans most often skip.
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — each plan claims a time slot, so reserve capacity for the actual chosen goal rather than stacking plans.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the cue/attempt/result record is the evidence for revising a plan instead of blaming the person.
- **analogous-to** [Feedback loops](../systems/feedback-loops.md) — plan, observe and revise form a corrective loop; the analogy breaks because a person's priorities can change the goal itself, not only the action.
- **contrasts** [Incentives](../economics/incentives.md) — an if-then plan changes behaviour by pre-deciding the response to a cue, whereas incentive design changes the external payoffs; when the payoff structure rewards the wrong act, a personal plan fights the incentive rather than removing it.
- **complements** [Inversion](../reasoning/inversion.md) — inversion names the specific obstacle or failure moment, and an if-then plan scripts the response to it so the guard actually fires when that moment arrives.

## Sources

- Gollwitzer, P. M., Sheeran, P. (2006). [Implementation Intentions and Goal Achievement: A Meta-analysis of Effects and Processes](https://doi.org/10.1016/S0065-2601(06)38002-1). *Advances in Experimental Social Psychology* 38. Abstract read via [Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/S0065-2601(06)38002-1?fields=title,authors,year,abstract). Supports: 94 independent tests, d = .65, uses (starting, shielding, disengaging, conserving capacity) and the two process findings (cue accessibility, automated response). Effects are not uniform or guarantees.
- Milkman, K. L., Beshears, J., Choi, J. J., Laibson, D., Madrian, B. C. (2011). [Using implementation intentions prompts to enhance influenza vaccination rates](https://doi.org/10.1073/pnas.1103170108). *PNAS* 108(26):10415–10420. Abstract read via Europe PMC (PMC3127912). Supports the case study figures (33.1% control, +1.5 and +4.2 points).
- The learning, work and distraction scenarios are original and generic.
