---
id: com-b
title: COM-B model
kind: model
domains: [behavior, psychology, learning]
aliases: [capability opportunity motivation behavior, behaviour change wheel core]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: published conceptual framework built from a review of 19 earlier frameworks; coding reliability tested on two policy documents; no direct evidence in the source that using it yields more effective interventions
summary: Behavior depends on capability, opportunity and motivation together, so diagnose which is plausibly missing before choosing a technique or giving more information.
---

# COM-B model

## Essence

A behavioral difficulty may reflect limited capability, limited opportunity, motivation, or their interaction. Identify a plausible barrier before prescribing a technique or more information.

## Origins and first principles

Michie, van Stralen and West (2011) introduced COM-B as the "behaviour system" at the hub of the Behaviour Change Wheel. They built it after reviewing 19 existing intervention frameworks against three criteria (comprehensive coverage, coherence, and a link to an overarching model of behavior) and finding that none met all three.

The primitives, as the paper defines them:

- **Capability**: the person's physical and psychological capacity to do the behavior; psychological capability covers thought processes such as comprehension and reasoning.
- **Opportunity**: factors outside the person that make the behavior possible or prompt it: physical opportunity from the environment and social opportunity from the cultural milieu.
- **Motivation**: brain processes that energize and direct behavior, split into reflective (evaluations, plans) and automatic (emotions, impulses, associative or innate processes).

Behavior can in turn change those components. The framework organizes possible explanations and intervention design; classification alone does not prove the cause or treatment. Its status is **conceptual**: a structured checklist of candidate conditions, not an empirical law or a calibrated predictive model.

## How it works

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

1. **Constraint (conceptual):** behavior occurs when the person can do it, the world allows and prompts it, and they want it more than competing behaviors at that moment. If one is absent, adding more of another may not help.
2. **Interaction (authors' claim):** the three components interact to produce behavior.
3. **Feedback (authors' claim):** doing the behavior alters the components in turn; for example practice can build skill and repetition can build habit. The authors note such links can reduce or amplify an intervention's effect.
4. **Link to interventions:** the wheel surrounds the behavior system with nine intervention functions (education, persuasion, incentivisation, coercion, training, restriction, environmental restructuring, modelling, enablement) and then seven policy categories (communication/marketing, guidelines, fiscal, regulation, legislation, environmental/social planning, service provision). The practical move: a capability gap points toward training or enablement rather than persuasion; an opportunity gap toward environmental restructuring rather than education.

## Case study

**Case type:** documented

**Situation.** [Michie, van Stralen and West (2011)](https://doi.org/10.1186/1748-5908-6-42) needed to check whether their new framework could be applied consistently to real policy, not just described.

**How the idea applied.** They coded two documents with the Behaviour Change Wheel: the 2010 English tobacco control strategy (24 components) and the 2006 NICE obesity guidance (21 components). Each component was classified by intervention function and policy category.

**Outcome.** Two coders agreed on 88% of tobacco components and 79% of obesity components. When two further people (a Department of Health implementation lead and a tobacco researcher) coded against the consensus, they agreed with it on 85% and 75%. The paper reports percent agreement, not kappa.

**Counterfactual and what the case does not show.** The test shows trained people can apply the categories fairly consistently. It does not show that strategies designed with COM-B change behavior more than strategies designed otherwise; the authors call that the most important test and state it was not yet established.

### Worked case (synthetic)

A learner intends to practice coding but does not start. They demonstrate the skill required for a small exercise, yet their normal practice period is interrupted. A reasonable hypothesis is opportunity rather than lack of motivation. They choose a short interruption-free slot and an appropriately sized task. If the gap remains, reconsider ambiguity, energy, skill and preference. No claim of actual improvement is implied.

## Real-world examples

- **Learning (illustrative):** a learner says they "lack discipline" to practice, but cannot yet start the first exercise. That is a psychological capability gap; match skill scaffolding to the learner's ability and available time rather than adding motivational talk.
- **Work (illustrative):** a teammate's review is late. Investigate access, dependencies and unclear goals (opportunity) before attributing delay to effort (motivation).
- **Everyday habits (illustrative):** someone wants to drink more water but has no bottle at the desk. Use voluntary small changes to prompts and environment; a physical opportunity change may do more than a reminder.
- **Public policy (documented):** the tobacco and obesity documents in the case study, where the wheel was used to classify existing policy, not to design it ([Michie et al. 2011](https://doi.org/10.1186/1748-5908-6-42)).
- **Health (illustrative):** general education and safe support only; seek appropriate professionals for medical concerns.
- **Where the analogy breaks:** the three labels are not independent switches. A tired person may look unmotivated when the cause is capability (fatigue) or opportunity (no quiet time), and the categories blur at the edges.

## When to use it

Use when a voluntary chosen action repeatedly does not occur despite stated intention, or when the same advice has not helped. Questions people actually ask:

- "I keep saying I'll do it. Why don't I?"
- "We explained the new process three times and nobody follows it."
- "Is this a motivation problem or something else?"
- "Reminders aren't working. What should I try instead?"
- "Why does my study plan fall apart every week?"
- "Users say they want the feature but don't use it."

Symptoms: the default explanation is laziness or willpower; more information has already been given; the behavior happens in one setting but not another. The person may need skill, capacity, a better opportunity, a different cue or support, or may genuinely prefer another goal. More than one barrier can matter.

Necessary conditions: a concrete, observable behavior; someone who wants the change (or a legitimate, consented reason to design for it); a way to observe whether it happened.

**Not when:**

- The behavior is not defined yet ("be healthier"); first make it specific.
- The person has decided they do not want the goal; respect informed refusal rather than hunting for a "barrier".
- The question is medical or mental-health diagnosis; do not infer diagnoses from text.
- The aim is to manipulate someone into a behavior against their interests.
- You need a predicted effect size; COM-B does not supply one.

## Common mistakes

- **Default to motivation** before checking capability and opportunity.
- **Classify a barrier based on one sentence**, with no evidence for or against.
- **Recommend every behavior-change technique** instead of the function that matches the barrier.
- **Confuse intended action with completed action.**
- **Treat a private anecdote as a universal finding.**
- **Treat the label as the cause.** COM-B names candidate explanations; the actual cause is a hypothesis to test.
- **Conflate with neighbouring tools.** Implementation intentions and goal-setting are specific techniques, not synonyms for COM-B.

## Try it now

About 10 minutes. Pick one voluntary low-risk behavior you intend to do but often skip.

1. Write the behavior concretely: what, when, where (one line).
2. Write the context and the observed action last time.
3. Under C, O and M, note one piece of evidence for and one against each being the barrier. Do not label the person.
4. Name two plausible barriers and one uncertainty.
5. Choose one small, safe, reversible, self-chosen test that targets the strongest barrier (capability: a smaller first step; opportunity: change place or time; automatic motivation: a cue or easier default).
6. Write what you will observe: did the opportunity occur, was the behavior attempted, what was the result.

**How to check:** after the next real occasion, compare with what actually occurred. If the behavior changed, your barrier hypothesis gains some support; if not, revise the hypothesis rather than adding effort, or seek appropriate help if necessary.

**Changed case:** a learner has time and wants to practice but repeatedly cannot solve the first prerequisite. Explain how the intervention differs from the synthetic worked case (hint: the barrier is psychological capability, so the fix is a smaller prerequisite or a worked example, not a new time slot).

## Limits and counterexamples

- The same apparent behavior can arise from different causes. A lack of practice may reflect necessary rest, disability, structural constraints or a changed priority.
- A taxonomy does not determine individual intervention effectiveness.
- The authors state their own limits: the review may have missed frameworks or functions, the categories involved judgement and may not be optimal, different frameworks may suit different circumstances, and the wheel may be difficult to use in practice.
- Structural barriers (cost, law, caregiving load) can dominate; an individual-level fix may be the wrong level.
- Do not force action, moralize, or override informed refusal. Where health, safety or distress is involved, direct professional help beats a self-applied framework.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| No earlier framework met coverage, coherence and behavior-model criteria | Structured review of 19 frameworks (8 from database search, 11 from expert consultation) | Authors' own criteria and judgement; review may be incomplete |
| The wheel can be applied consistently to policy documents | Reliability test: 88% and 79% inter-rater agreement on two documents | Two documents, few coders, percent agreement only |
| Designing with COM-B produces more effective interventions | Not established in the 2011 paper | Authors call this the most important outstanding test |
| Behavior feeds back on capability, opportunity and motivation | Conceptual claim of the framework | Plausible; not quantified in the source |
| Effects of specific interventions | Differ by behavior and population | Must be evaluated per intervention, not inferred from COM-B |

COM-B is a research-developed conceptual framework, not a diagnosis or causal effect estimate. Implementation intentions and goal-setting references are separate procedures, not equivalent concepts. Unverified here: later validation studies of COM-B-guided interventions; none were opened for this note.

## Connections

- **complements** [Implementation intentions](implementation-intentions.md) — when diagnosis points to a missing cue or start-up friction, an if-then plan specifies the feasible cue-action; COM-B decides whether that tool fits at all.
- **limits** [Retrieval practice](retrieval-practice.md) — insufficient skill, time or capacity can make a particular retrieval exercise inappropriate; a capability gap may call for worked examples first.
- **complements** [Feedback loops](../systems/feedback-loops.md) — COM-B claims behavior feeds back on its own components; loop thinking shows how that can reinforce or dampen change, subject to observation.
- **complements** [Sleep, capacity and recovery](../health/sleep.md) — sleep and recovery shape physical and psychological capability, so an apparent motivation gap may be a capacity limit that must be respected.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the chosen barrier is a hypothesis; observed attempts after a small test are the evidence that should update it.
- **complements** [Second-order thinking](../decision/second-order-thinking.md) — when a rule changes, asking which capability, opportunity or motivation it alters for each actor gives a structured way to predict how people will adapt.

## Sources

- Michie, S., van Stralen, M. M., West, R. (2011). [The behaviour change wheel: a new method for characterising and designing behaviour change interventions](https://doi.org/10.1186/1748-5908-6-42). *Implementation Science* 6:42. Open full text [PMC3096582](https://pmc.ncbi.nlm.nih.gov/articles/PMC3096582/) (read via Europe PMC). Supports: COM-B definitions and sub-components, interaction and feedback, the 19-framework review and criteria, nine intervention functions and seven policy categories, reliability figures, stated limitations, and that effectiveness was not yet tested.
- [Human Behaviour Change Project — BCIO](https://humanbehaviourchange.org/bcio-ontology) and [ontology repository](https://github.com/HumanBehaviourChangeProject/ontologies): structured vocabulary for describing behavior change interventions and their evaluations, developed by the Wellcome-funded Human Behaviour Change Project; the repository states CC BY 4.0.
- [BCIO_007010 action planning BCT](https://www.bciosearch.org/BCIO_007010) (parent: goal directed BCT) and [BCIO_007003 set behaviour goal BCT](https://www.bciosearch.org/BCIO_007003) (parent: goal setting BCT): related external concept identifiers; not synonyms for COM-B or implementation intentions. Direct source links retained; no ontology file imported or definitions copied. Inspect pinned release and attribution before reuse.
- The synthetic worked case and illustrative examples are original; no individualized recommendations or outcome validation.
