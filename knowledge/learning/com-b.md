---
id: com-b
title: COM-B model
kind: model
domains: [behavior, psychology, learning]
aliases: [capability opportunity motivation behavior, behaviour change wheel core]
level: foundation
status: starter-reviewed
reviewed: 2026-12-26
schema_version: 1
evidence: published behavior-change framework and ontology references; no guaranteed intervention effect
---

# COM-B model

## Essence
A behavioral difficulty may reflect limited capability, limited opportunity, motivation, or their interaction. Identify a plausible barrier before prescribing a technique or more information.

## Origins and first principles
Michie, van Stralen and West (2011) introduced COM-B within the Behaviour Change Wheel. Capability includes physical and psychological capacities; opportunity includes physical and social conditions; motivation includes reflective and automatic processes. Behavior can in turn change those components. The framework organizes possible explanations and intervention design; classification alone doesn't prove the cause or treatment.

## Mechanism and visual intuition
```mermaid
flowchart LR
 C["Capability"] --> B["Behavior"]
 O["Opportunity"] --> B
 M["Motivation"] --> B
 B --> C
 B --> O
 B --> M
```
The diagram is original simplified orientation, not a calibrated causal or predictive model.

## Recognition cues and applicability
Use when a voluntary chosen action repeatedly does not occur despite stated intention, or when the same advice has not helped. The person may need skill, capacity, a better opportunity, a different cue or support, or may genuinely prefer another goal. More than one barrier can matter. Do not infer medical or mental health diagnoses from texts or use it to manipulate someone.

## Application procedure
Choose a concrete, observable behavior and context. Ask whether the person wants it and whether it is feasible. List evidence for and against each barrier rather than labeling the person. Select one small, safe, user-chosen change addressing the strongest plausible barrier. Observe whether the opportunity occurred, the behavior was attempted, and the result. Revise the hypothesis or seek appropriate help if necessary.

## Worked case (synthetic)
A learner intends to practice coding but does not start. They demonstrate the skill required for a small exercise, yet their normal practice period is interrupted. A reasonable hypothesis is opportunity rather than lack of motivation. They choose a short interruption-free slot and an appropriately sized task. If the gap remains, reconsider ambiguity, energy, skill and preference. No claim of actual improvement is implied.

## Applications across domains
- Learning: match skill scaffolding to the learner's ability and available time.
- Work: investigate access, dependencies and unclear goals before attributing delay to effort.
- Everyday habits: use voluntary small changes to prompts and environment.
- Health: general education and safe support only; seek appropriate professionals for medical concerns.

## Limits and counterexample
The same apparent behavior can arise from different causes. A lack of practice may reflect necessary rest, disability, structural constraints or a changed priority. A taxonomy does not determine individual intervention effectiveness. Do not force action, moralize, or override informed refusal.

## Common errors
Default to motivation; classify a barrier based on one sentence; recommend every behavior-change technique; confuse intended action with completed action; treat a private anecdote as a universal finding.

## Practice and transfer
Pick one voluntary low-risk behavior. Write the context, observed action, two plausible barriers, one uncertainty and a small reversible test. Later compare with what actually occurred. Changed case: a learner has time and wants to practice but repeatedly cannot solve the first prerequisite; explain how the intervention differs from the initial worked case.

## Evidence and uncertainty
COM-B is a research-developed conceptual framework, not a diagnosis or causal effect estimate. Evidence for specific interventions differs by behavior and population. Implementation intentions and goal-setting references are separate procedures, not equivalent concepts.

## Connections
- **complements** [Implementation intentions](implementation-intentions.md) — helps specify a feasible cue-action once the barrier supports that approach.
- **limits** [Retrieval practice](retrieval-practice.md) — insufficient skill, time or capacity can make a particular exercise inappropriate.
- **complements** [Feedback loops](../systems/feedback-loops.md) — new behavior may change conditions, subject to observation.
- **complements** [Sleep and recovery](../health/sleep.md) — biological capacity must be respected.

## Sources
- Michie et al., [The behaviour change wheel: a new method for characterising and designing behaviour change interventions](https://pmc.ncbi.nlm.nih.gov/articles/PMC3096582/), 2011: COM-B framework and components.
- [Human Behaviour Change Project — BCIO](https://humanbehaviourchange.org/bcio-ontology) and [ontology repository](https://github.com/HumanBehaviourChangeProject/ontologies): structured vocabulary for interventions and their evaluations.
- [BCIO_007010 action planning BCT](https://www.bciosearch.org/BCIO_007010) and [BCIO_007003 set behaviour goal BCT](https://www.bciosearch.org/BCIO_007003): related external concept identifiers; not synonyms for COM-B or implementation intentions. Repository metadata lists CC BY 4.0; direct source links retained, no ontology file imported or definitions copied. Inspect pinned release and attribution before reuse.

## Revision
v1 — original generic source-screened explanatory note, 2026-12-26. No individualized recommendations or outcome validation.
