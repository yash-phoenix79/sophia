---
id: first-principles-thinking
title: First-principles thinking
kind: framework
domains: [reasoning, engineering, strategy]
aliases: [reasoning from fundamentals, first-principles reasoning]
level: foundation
status: starter-reviewed
reviewed: 2026-12-26
schema_version: 1
evidence: conceptual framework and source-screened explanation; applications are illustrative
---

# First-principles thinking

## Essence
Identify the essential requirements, constraints, mechanisms and justified assumptions behind a problem, then derive a candidate solution from them instead of assuming that existing implementations are necessary.

## Origins and first principles
This is an approach to reasoning, not a single universally validated intervention. Separate what must hold from what happens to be customary. In a real engineering or life problem, fundamentals might be physical constraints, arithmetic, contractual requirements, observed facts, or explicit values. Human preferences, uncertain measurements and laws are not interchangeable with physical laws. The required depth depends on the problem; stop when the uncertain assumption that matters has been exposed.

## Mechanism and visual intuition
```mermaid
flowchart LR
 A["Desired outcome"] --> B["Separate requirements, facts and assumptions"]
 B --> C["Identify mechanisms and constraints"]
 C --> D["Derive candidate approaches"]
 D --> E["Compare baseline; test decisive assumption"]
 E -->|Evidence conflicts| B
```
The explanation is falsifiable only when assumptions and expected observations are sufficiently specific.

## Recognition cues and applicability
Use when people disagree about requirements, familiar approaches fail, a design seems overcomplicated, or an analogy is being used outside its scope. Do not unnecessarily rederive established knowledge for routine tasks.

## Application procedure
State the job and observable success. List hard constraints and known facts. Label assumptions and unresolved uncertainties. Ask which mechanism must achieve the job. Derive at least the simplest candidate and compare a proven existing approach. Test the assumption with greatest decision impact, consider failure modes, then revise.

## Worked case (synthetic)
Requirement: do not apply the same approved request twice after a network retry. Instead of selecting a framework first, identify the invariant (one intended state transition), durable identity of the request, failure window between applying and acknowledging, and how retries are observed. Compare a transactional uniqueness constraint plus durable result with a larger workflow engine. Test concurrent duplicate requests and crash/retry behavior. Do not claim correctness until the relevant failure cases are verified.

## Applications across domains
- Engineering: derive invariants, capacity limits and failure modes before choosing infrastructure.
- Product: distinguish a user's actual job from proposed features.
- Learning: reconstruct why a mechanism works before memorizing its label.
- Everyday decisions: distinguish constraints from preferences and test a pivotal assumption.

## Limits and counterexamples
A medical finding, legal requirement or mature engineering standard may depend on expertise and empirical evidence that cannot be derived from intuition. An elegant first-principles story may rest on a false premise. Do not replace evidence, specialists or established standards with speculation; use analogy and existing solutions when appropriate.

## Common errors
Treat an assumption as a law; reason at unnecessary depth; invent a solution without benchmarking current alternatives; dismiss domain knowledge; use the label without testing anything.

## Practice and transfer
Pick a small problem (e.g., duplicate notifications). Write one invariant, two unknowns, a baseline and a failing example before reading solutions. In a changed case with out-of-order events, explain which assumption is different and what test must change. Observe independent reasoning rather than answer fluency.

## Evidence and uncertainty
This note describes a reasoning method; it makes no numeric claim of improved performance. The recommended loop is original synthesis informed by source references and the existing engineering notes. Contextual judgment and empirical verification remain essential.

## Connections
- **applies-in** [Invariants](../engineering/invariants.md) — explicit requirements constrain valid state.
- **applies-in** [Idempotency](../engineering/idempotency.md) — derive replay behavior from invariants and failure windows.
- **complements** [Working Backwards](../product/working-backwards.md) — establish the problem and observable value.
- **complements** [Technology selection](../engineering/technology-selection.md) — compare proven baselines before building.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — tests can invalidate assumptions.

## Sources
- [Farnam Street: First Principles Thinking](https://fs.blog/first-principles/) — conceptual discovery, not an effectiveness study.
- [Working Backwards playbook](../product/working-backwards.md) and [invariants](../engineering/invariants.md) — original internal cross-references, separate sources identified in each note.

## Revision
v1 — original generic note; source screened 2026-12-26; not independently evaluated.
