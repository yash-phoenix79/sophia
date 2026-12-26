---
id: revise-beliefs-with-evidence
title: Revise beliefs when evidence changes
kind: principle
domains: [epistemology, decision-making, learning]
aliases: [evidence-responsive judgment, reality checking, belief updating, changing your mind]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: normative principle with a formal basis (Bayesian conditionalization) and a documented scientific case; no measured outcome for people who adopt it
summary: Hold beliefs as revisable, state in advance what evidence would change them, and keep, narrow or revise them in proportion to the quality of new evidence rather than defending a conclusion that no longer fits.
---

# Revise beliefs when evidence changes

## Essence

Prefer a revisable, clearly stated belief to protecting a conclusion that no longer fits reliable observations. Keep a record of what would change the decision, and move in proportion to the strength of the evidence, not its vividness.

## Origins and first principles

This is a norm for reasoning, not an empirical law. Its primitives: a map is a limited representation of the territory and can go out of date; observations can be noisy; preferences and values differ; and good decisions under uncertainty can still yield bad outcomes. The rationale is to reduce persistent error while preserving autonomy and safety.

- **Map and territory (conceptual).** Farnam Street's summary treats every model as a simplification and a snapshot that must be checked against experience, with reality as the final update.
- **Formal version (mathematical-normative).** Bayesian epistemology states conditionalization: on learning evidence E, set your new credence in X to your old credence in X given E. It is defended mainly by Dutch Book and accuracy arguments and criticised for depending on priors and for handling "old evidence" poorly (Stanford Encyclopedia of Philosophy). The practical principle here borrows the direction (update in proportion to how much more likely the evidence is under one belief than another) without claiming people can compute exact probabilities.
- **Inspiration.** Ray Dalio's public principles are one inspiration for aligning plans with what is true; the specific principle linked below asks for clear metrics, ideally tracked by someone else, with misses diagnosed. The wording, boundaries, examples and procedure here are independent synthesis, not reproduction or endorsement of an entire philosophy.

## How it works

```mermaid
flowchart LR
 H["Belief or prediction"] --> A["Feasible observation or test"]
 A --> E["Evaluate evidence and alternatives"]
 E --> U["Keep, narrow or revise belief"]
 U --> H
```

*Procedure (normative), with a mechanism analogy to a balancing loop on prediction error.*

1. State the belief and its consequence, the supporting evidence and your uncertainty.
2. Before looking, name an observation that would matter and what result would change your mind.
3. Compare the actual result with the prediction. Weigh quality, measurement error, competing explanations, confounders and prior evidence. A single observation may be ambiguous.
4. Retain, revise, narrow or suspend judgment in proportion to the evidence.
5. Record the changed assumption and the next user-chosen action rather than hiding a correction.
6. For significant stakes, verify externally with qualified sources.

## Case study

**Case type:** documented. The measurements and versions are from the papers linked; reading them as an example of this principle is this note's framing.

**Situation.** In September 2011 the OPERA collaboration posted a measurement of neutrinos travelling about 730 km from CERN to the Gran Sasso laboratory. Version 1 reported that they arrived 60.7 ± 6.9 (stat.) ± 7.4 (sys.) nanoseconds earlier than light would, a fractional speed excess of about 2.5 × 10⁻⁵. Taken at face value, that conflicts with special relativity, which rests on a very large body of prior evidence.

**How the principle applied.** Two beliefs were in play: "relativity holds for neutrinos" (strong prior, many independent confirmations) and "this measurement is accurate" (one complex instrument chain). A strong anomaly from one setup is more likely to reflect an unidentified error than an overturned law, so the proportionate response was to seek independent tests and recheck the instrument, not to revise physics. In March 2012 the ICARUS experiment, on the same beam, timed seven neutrino events and found them compatible with arrival at the speed of light, explicitly contrasting OPERA's result. After upgrades to the beam timing system and the detector and a new geodesy campaign, OPERA's final version (July 2012) reported an early arrival of only 6.5 ns with uncertainties larger than that value, a speed difference compatible with zero, and stated that this version replaces all previous ones.

**Outcome.** The anomalous claim was revised in the public record, by its own authors, in proportion to new evidence; the strong prior belief was kept. (The specific instrumental faults behind the original result are not summarised here because the sources opened for this note do not state them; owner may add them from a verified source.)

**Counterfactual.** Defending the 60 ns result after ICARUS, or abandoning relativity on one measurement, would both have been failures of proportion: the first ignores new evidence, the second ignores prior evidence.

Sources: [OPERA v1, arXiv:1109.4897v1 (2011)](https://arxiv.org/abs/1109.4897v1); [OPERA v4 (2012)](https://arxiv.org/abs/1109.4897v4); [ICARUS, arXiv:1203.3433 (2012)](https://arxiv.org/abs/1203.3433).

## Real-world examples

- **Engineering (illustrative, synthetic):** a team expects a sophisticated search feature to beat basic keyword search on its small dataset. A fair held-out comparison shows similar results while the feature adds maintenance effort. The team narrows the claim to an unverified possibility for larger or harder queries and defers expansion. One observed result does not prove no richer tool will ever help.
- **Incident response (illustrative):** the first hypothesis ("the deploy broke it") is tested by rolling back; if errors continue, drop it instead of searching for reasons it might still be true.
- **Product experiments (illustrative):** a pre-registered success threshold turns "the launch went well" into a checkable claim; moving the threshold after the data arrives is a goalpost change, not an update.
- **Learning (illustrative):** predicting your quiz score before checking exposes overconfidence; the analogy breaks when the test measures recall rather than the transferable skill.
- **Everyday choices and non-sensitive forecasts (illustrative):** write the forecast and what would change it, then compare. For health, law and finance use current authoritative evidence and appropriate expert input, not a model's confident narrative.

## When to use it

- "The forecast was wrong; do I change the plan or wait for more data?"
- "A better source contradicts what I've been telling people. How much should I back off?"
- "The test came back negative and I was sure it would pass."
- "We're still executing a plan whose assumptions have quietly changed."
- "One weird data point, should I throw out the model?"
- "How do I admit I was wrong without looking flaky?" (record the changed assumption openly).
- Necessary conditions: a belief stated clearly enough to be wrong, and access to evidence of knowable quality.
- **Not when:** the disagreement is about ethical values or taste rather than facts (not all differences are errors); an ethical constraint is being tested by an attractive short-term result; the next action is already justified and more data would not change it (stop collecting); or the stakes call for qualified expert judgment rather than personal reweighing.

## Common mistakes

- Changing a goalpost after results arrive.
- Overfitting an anecdote, or the opposite: dismissing every contrary result as noise.
- Ignoring contradictory evidence; equating confidence with truth.
- Confusing an output (a report, a dashboard) with a real-world outcome.
- Treating one striking anomaly as overturning a well-tested model (the OPERA lesson).
- Updating on source prestige or repetition instead of evidence quality.
- Making an irreversible change to test a speculative claim.

## Try it now

About 10 minutes.

1. Pick one low-risk action you will take this week (a code change, a meeting outcome, a commute route).
2. Write one prediction with a rough probability, and the minimum observation that would make you revise it.
3. Write what you will do differently if that observation occurs.
4. After the event, compare the result with the prediction, note one competing explanation, and record keep, narrow or revise.

**Check:** the prediction could have been wrong; the threshold was written before the result; your revision is smaller after a noisy single result than after a clean repeated one.

**Changed case:** two tests disagree and one uses unrealistic inputs. Explain what additional information matters (input realism, sample size, whether the tests measure the same thing) and when to abstain from a conclusion. Keep personal attempts and outcomes in a private log only if useful.

## Limits and counterexamples

- A noisy single outcome need not invalidate a robust model; the OPERA case is the counterexample to naive "always update on new data".
- An ethical constraint is not abandoned simply because violating it produces an attractive short-term result. Protect safety and consent.
- Avoid compulsively collecting more observations when the next action is already justified.
- Priors can be wrong too; strong priors can make people dismiss genuine anomalies, and the principle gives no formula for how strong a prior should be.
- In adversarial settings (manipulated data, motivated sources), "evidence" can be manufactured; check provenance before updating.
- Where qualified expertise exists (clinical, legal, financial), the right update is often to defer to it.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Credences should be updated by conditionalizing on evidence | Formal normative argument (Dutch Book, accuracy); philosophy, not empirical data | Problem of priors and old-evidence objections; real people cannot compute exact posteriors |
| An anomalous measurement was revised after independent tests and instrument upgrades | Documented primary papers (OPERA versions, ICARUS) | Single case; selection effect, as it is memorable because it was resolved |
| Maps simplify and go stale | Conceptual essay | Not evidence about any particular map |
| People who adopt this principle decide better | No measured evidence cited here | Unvalidated application outcome; examples are synthetic or illustrative |

Normative principle with links to established decision and learning methodologies; it does not establish that every person adopting it improves a specified outcome. The synthetic examples are fabricated for instruction, not research data.

## Connections

- **complements** [Base rates and conditional probability](../decision/base-rates.md) — incorporate prior evidence and avoid overreacting to one observation; base rates supply the prior that the update starts from.
- **applies-in** [Working Backwards](../product/working-backwards.md) — compare evidence against product hypotheses and pre-set kill criteria so a compelling PRFAQ cannot outlive its disconfirming test.
- **analogous-to** [Feedback loops](../systems/feedback-loops.md) — belief revision works like a balancing loop on prediction error; the analogy breaks because confirmation bias can make the loop reinforcing and evidence is not a physical flow.
- **applies-in** [Technology and Feature Judgment](../engineering/technology-selection.md) — a fair held-out comparison against a simple baseline is the evidence that should narrow or revise a belief that a richer tool is better.
- **applies-in** [Goodhart's law](../systems/goodhart-law.md) — deciding in advance which independent signal would show that a targeted metric has decoupled from its goal is belief revision applied to metrics.
- **complements** [Circle of competence](../decision/circle-of-competence.md) — a written record of predictions and how they turned out is the evidence that shows where your circle really ends, rather than where confidence says it ends.

## Sources

- OPERA Collaboration (2011). [Measurement of the neutrino velocity with the OPERA detector in the CNGS beam, arXiv:1109.4897v1](https://arxiv.org/abs/1109.4897v1). Original 60.7 ns early-arrival result over about 730 km.
- OPERA Collaboration (2012). [Same paper, v4](https://arxiv.org/abs/1109.4897v4) (published in JHEP 2012). Revised 6.5 ns result compatible with zero after timing upgrades; replaces previous versions.
- Antonello et al., ICARUS (2012). [Measurement of the neutrino velocity with the ICARUS detector at the CNGS beam, arXiv:1203.3433](https://arxiv.org/abs/1203.3433). Independent result compatible with light speed, contrasting OPERA.
- Stanford Encyclopedia of Philosophy (first published 2022). [Bayesian Epistemology](https://plato.stanford.edu/entries/epistemology-bayesian/). Conditionalization, its justifications and objections.
- Farnam Street. [The Map Is Not the Territory](https://fs.blog/map-and-territory/). Conceptual distinction between representation and reality; models need updating.
- Ray Dalio. [Principles — set clear metrics to confirm you're following your plan](https://www.principles.com/principles/ed392714-a0e1-40fc-8c73-93f70abbaf6d/). Normative discovery reference for external, metric-based reality checks; not proof.
- Related notes [Base-rate thinking](../decision/base-rates.md) and [Working Backwards](../product/working-backwards.md) are original application references; see their own sources.
