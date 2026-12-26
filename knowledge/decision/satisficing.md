---
id: satisficing
title: Satisficing
kind: mental-model
domains: [decision-making, economics, psychology]
aliases: [satisficing versus maximizing, aspiration-threshold search]
level: foundation
status: starter-reviewed
reviewed: 2026-12-26
schema_version: 1
evidence: conceptual decision model and research references screened; no personal or product validation
---

# Satisficing

## Essence
In a search problem with scarce time and information, predefine acceptance conditions, then stop or compare a bounded shortlist once a feasible option satisfies them. The aim is suitable performance after search cost, not maximum theoretical score.

## Origins and first principles
Herbert A. Simon's behavioral model of rational choice accounts for the fact that decision makers have incomplete information and limited computation. Relevant primitives: feasible options, minimum acceptable outcomes, search cost, uncertainty, remaining time, and the consequence of a mistaken choice. Exhaustive search can itself consume the resource that makes the decision valuable. A higher aspiration threshold can improve the eventual choice but can also lead to endless delay. A threshold is a decision policy, not proof of optimality.

## Mechanism and visual intuition
Consider a sequence of candidates with an estimated outcome on each constraint. Reject candidates that fail a hard constraint. Among acceptable candidates, continue only if the expected improvement from more information is worth its cost and remaining risks. A high-stakes or irreversible choice can warrant bounded further verification even when a threshold is met.

```mermaid
flowchart LR
  A["Set constraints and search budget"] --> B["Inspect candidate"]
  B --> C{"Meets hard criteria?"}
  C -->|No; budget remains| B
  C -->|Yes| D{"Material unresolved risks?"}
  D -->|Yes| E["Bounded comparison or verification"]
  D -->|No| F["Choose and record stop"]
  E --> F
  C -->|No; budget exhausted| G["Reconsider constraints or defer"]
```

Illustrative policy, not an optimization theorem or a universal decision rule.

## Recognition cues and applicability
Good candidate: repetitive or reversible decisions, many comparable alternatives, worsening delay, low expected marginal benefit of search. Ask whether the hard criteria are legitimate, whether there is meaningful choice, and whether new information could change the decision. Avoid using a threshold as a shortcut to dismiss material risks.

## Application procedure
1. Specify the outcome, constraints, minimum acceptable quality and time/cost budget.
2. Reject infeasible options; distinguish safety or legal requirements from preferences.
3. Inspect the cheapest reliable alternatives first.
4. Assess material uncertainty and reversibility; compare a small shortlist if warranted.
5. Decide, defer, or revise criteria explicitly. Reopen only when a material assumption changes.

## Worked case (synthetic)
A team needs to choose a local documentation search tool. Required: stable Markdown support, exact term search, no new account, and a small corpus. Existing terminal search meets those constraints. A graph service adds potential features but no demonstrated recurring retrieval failure. The team stops at terminal search, reserves time for the actual writing task, and decides to reassess if repeated relevant documents cannot be found. The result is a proposed choice, not an observed success.

## Applications across domains
- Engineering: choose a solution meeting correctness, performance and maintenance constraints before evaluating sophisticated alternatives.
- Work: agree concrete acceptance criteria for a draft, then deliver it for feedback.
- Personal purchases: set budget and functional criteria; check material product safety and terms.
- Learning: select one sufficient foundational resource and spend the remaining capacity on an independent attempt.
- Relationships: use compatible values as a conversation aid, never a numerical ranking, shortcut to consent, or guarantee of compatibility.

## Limits and counterexample
If serious harm is plausible, requirements are poorly understood, options cannot be compared, or later switching is very costly, additional due diligence or expert help is warranted. In a security-critical design, a convincing first candidate may hide unacceptable failure paths. Reject false dichotomies: a bounded comparison can be more appropriate than the first acceptable choice or exhaustive search.

## Common errors
- Setting acceptance criteria after seeing a preferred option.
- Confusing low effort with good enough quality.
- Ignoring the opportunity cost of delay or the downside of stopping.
- Reopening a decision repeatedly without changed evidence.
- Treating correlations between maximization tendencies and well-being as proof that satisficing always makes people happier.

## Practice and transfer
Choose a low-stakes reversible decision. Write three relevant acceptance constraints, a time budget and one reopening trigger. Try the decision, record actual follow-through privately. Changed-case test: a candidate meets four convenience criteria but has unverified data deletion behavior. Explain why the previous stopping rule may no longer suffice. Do not reveal the suggested answer before a learner attempts it.

## Evidence and uncertainty
Simon's 1955 model is a foundational conceptual account of bounded choice, not a universal empirical guarantee. Research on maximizing tendencies and satisfaction is context- and measurement-sensitive. The visual, examples and procedure here are original applications; not evidence of better outcomes in a particular person.

## Connections
- **complements** [Opportunity cost](opportunity-cost.md) — search time itself competes with alternative uses.
- **complements** [First-principles thinking](first-principles-thinking.md) — derive acceptance constraints rather than copying an existing solution.
- **applies-in** [Technology selection](../engineering/technology-selection.md) — use a sufficient baseline when added features lack evidence.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — reopen a concluded decision if relevant assumptions materially change.

## Sources
- Herbert A. Simon, [A Behavioral Model of Rational Choice](https://academic.oup.com/qje/article-abstract/69/1/99/1919737), 1955: bounded decision processes and satisfactory alternatives.
- [Satisficing: Integrating Two Traditions](https://www.aeaweb.org/articles?id=10.1257%2Fjel.20201396), 2022: conceptual distinctions in satisficing.
- Schwartz et al., [Maximizing versus satisficing: happiness is a matter of choice](https://pubmed.ncbi.nlm.nih.gov/12416921/), 2002: relationships in studied populations, not causality or prescribed life choices.
- [ThinkingKit — Satisficing](https://thinkingkit.org/models/satisficing/): discovery reference only. No text, images, case study, exercise or catalog arrangement reproduced.

## Revision
v1 — original public generic note; reviewed at source-discovery level on 2026-12-26. Independent applicability/transfer not yet tested.
