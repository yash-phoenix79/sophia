---
id: feedback-loops
title: Feedback loops
kind: model
domains: [systems-thinking, engineering, behavior]
aliases: [causal feedback, reinforcing and balancing feedback]
level: foundation
status: starter-reviewed
reviewed: 2026-12-26
schema_version: 1
evidence: systems theory conceptual source and illustrative cases; no observed personal outcome
---

# Feedback loops

## Essence
A feedback loop exists when a change affects other variables and those effects eventually influence the original variable. The closed chain may amplify a disturbance or counteract it.

## Origins and first principles
System dynamics distinguishes stocks, flows, causal direction, time delays, and feedback. A reinforcing loop tends to amplify a change in the relevant operating region; a balancing loop tends to oppose a deviation. Neither is intrinsically desirable or undesirable. A single loop diagram is a hypothesis about causation, not proof that a real system follows it.

## Mechanism and visual intuition
```mermaid
flowchart LR
 A["Queued work"] -->|more work prompts| B["Service effort"]
 B -->|completed items reduce| A
 C["Retry count"] -->|increases| D["Dependency load"]
 D -->|timeouts can cause| C
```
The first illustrates a balancing response, the second an amplifying response if those causal links hold. Capacity, delays and competing loops determine actual behavior. The diagram is conceptual; coefficients and times are deliberately unspecified.

## Recognition cues and applicability
Look for recurring oscillations, compounding changes, unintended effects of interventions, or a response that feeds back into the cause. Ask which variable is being accumulated and whether the feedback is delayed. Distinguish a closed causal path from a mere correlation or an unrelated chain.

## Application procedure
Choose a system boundary and observation interval. Identify the relevant stock or state. Draw the hypothesized direction and sign of each influence. Mark delays and resource limits. Look for one closed path, identify its likely polarity, and test whether changing one factor produces the expected downstream and return effects. Watch for unintended consequences and adjust conservatively.

## Worked case (synthetic)
A dependency slows, requests time out, callers retry and additional traffic slows it further. Retry safety alone does not stop this reinforcing overload. Bound retries/concurrency, introduce backpressure and observe latency, queue depth and errors. Validate whether retry volume caused the extra load; do not assume every timeout has the same cause.

## Applications across domains
- Engineering: retry storms, load shedding, controlled resource allocation.
- Learning: attempt, feedback, corrected attempt (learning outcomes and timing must be measured).
- Habit design: cue, behavior, outcome and changed context; not every repeated behavior is reinforcing.
- Economics: growth and constraints; eventual saturation, uncertainty, and external causes matter.

## Limits and counterexample
A loop with delay and excessive gain may oscillate rather than stabilize. Amplification can be limited or reverse at high resource use. A workplace correlation between activity and output may reflect a shared external cause rather than feedback. Avoid interpreting every connection as causal.

## Common errors
Call positive feedback good or negative feedback bad; omit delays; conflate stocks with flows; ignore external inputs and capacity; change a proxy instead of the mechanism.

## Practice and transfer
Draw a causal loop for a recurring non-sensitive problem, label at least one delay and a possible competing explanation, then choose one feasible observation that discriminates. Changed case: a team increases retry attempts during a downstream overload; identify the possible reinforcing loop and immediate containment before optimization.

## Evidence and uncertainty
Systems-theory explanation with original hypothetical examples; the exact mechanism and polarity of a real system are empirical questions. A graph in a note library is not a measured causal graph.

## Connections
- **applies-in** [Bounded flow](../engineering/bounded-flow.md) — amplification can create overload; resource containment changes behavior.
- **complements** [Compounding and real value](../finance/compounding-real-value.md) — accumulation can be modeled quantitatively; not all exponential effects share a feedback mechanism.
- **complements** [COM-B](../learning/com-b.md) — behavior and context can interact over time; the psychological framework is not a quantitative control model.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — observations can invalidate a loop hypothesis.

## Sources
- Donella Meadows, [Leverage Points: Places to Intervene in a System](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/): system structure, feedback, delays and bounded generalizations.
- [MIT OpenCourseWare, System Dynamics teaching materials](https://www.ocw.mit.edu/courses/15-988-system-dynamics-self-study-fall-1998-spring-1999/07c065bea0b75b6ae1978d365f073f82_teaching.pdf): reinforcing/balancing loop concepts.
- [Untools](https://untools.co/) index — discovery reference for the loop subtypes; no diagrams or templates reproduced.

## Revision
v1 — source-screened original synthesis, 2026-12-26. Causal diagrams are synthetic.
