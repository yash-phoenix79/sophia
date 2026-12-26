---
id: occams-razor
title: Occam's razor
kind: heuristic
domains: [reasoning, science, statistics, engineering, health, finance, decision-making]
aliases: [Ockham's razor, law of parsimony, principle of parsimony, simplest explanation, entities should not be multiplied beyond necessity, overfitting]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: methodological heuristic with philosophical defences and a formal analogue in statistical model selection (AIC, BIC); no proof that simpler explanations are more often true in every domain
summary: Among explanations that fit the evidence about equally well, prefer the one that assumes the fewest extra entities, causes or adjustable parameters, and treat that preference as a starting bet to be tested, not as proof.
---

# Occam's razor

## Essence

When two or more explanations account for the same evidence about equally well, start with the one that needs fewer extra assumptions. The razor ranks hypotheses for testing. It does not say the world is simple, and it never overrides evidence that the simpler explanation fails.

## Origins and first principles

The idea is named after the 14th-century philosopher William of Ockham, but the popular slogan is not his. The Stanford Encyclopedia of Philosophy (SEP) entry on Ockham states that the slogan "one must not multiply entities beyond necessity" does not appear in his texts, though the sentiment is genuinely his. It describes his razor as a cautionary method, not a claim that the world contains few things. Ockham allowed extra entities when reason, experience or, for him, scripture required them ([Spade, Panaccio & Pelletier, SEP "William of Ockham", rev. 2024](https://plato.stanford.edu/entries/ockham/)).

Phrasings attributed to Ockham's own works include "Numquam ponenda est pluralitas sine necessitate" ("plurality must never be posited without necessity"). The familiar "entia non sunt multiplicanda praeter necessitatem" is credited to John Punch's 1639 commentary on Duns Scotus. These two points come from a secondary source ([Wikipedia, "Occam's razor"](https://en.wikipedia.org/wiki/Occam%27s_razor)); I did not check the Latin originals. The SEP entry on simplicity says modern versions of the razor are "connected only very tenuously" to Ockham himself ([Baker, SEP "Simplicity in the Philosophy of Science", rev. 2022](https://plato.stanford.edu/entries/simplicity/)).

First principles. The heuristic is **methodological and conceptual**, not empirical. Baker separates two kinds of simplicity:

- **Parsimony (ontological simplicity):** how many kinds of things a theory posits.
- **Elegance (syntactic simplicity):** how many basic principles it needs, and how short they are.

The two can pull apart. Baker's example is that positing the planet Neptune added an entity but kept celestial mechanics unchanged. "Simplest" is therefore ambiguous until you say which measure you mean.

## How it works

The mechanism is a trade-off between fit and flexibility (a statistical mechanism, labelled as such).

1. List the candidate explanations that fit what you have observed.
2. For each one, count what it adds: new causes, coincidences that must all be true at once, free parameters, special exceptions.
3. Rank by fit first and by added assumptions second. Prefer the lower count when fit is close.
4. Test the top-ranked explanation first, and design a test that the explanation could fail.
5. If it fails, move on. The razor told you where to look, not what is true.

Why should fewer assumptions help? In curve fitting, a model with many adjustable parameters can pass through every data point, noise included, and then predict new data badly. Baker calls parsimony "a counterbalance to such overfitting." Formal criteria make the trade-off explicit. In the form Baker gives, the **Akaike Information Criterion (AIC)** maximises log-likelihood per data point minus k/n, where k is the number of parameters and n the number of data points. The **Bayesian Information Criterion (BIC)** charges a larger penalty, k·log(n)/2n, so as data grows it favours simpler models more strongly than AIC. The two criteria can disagree, and the SEP entry notes there is no consensus on which weighting is right.

```mermaid
flowchart LR
  A["Candidate explanations"] --> B{"Fit the evidence about equally well?"}
  B -- "No" --> C["Prefer the better fit"]
  B -- "Yes" --> D["Count added entities, coincidences, parameters"]
  D --> E["Test the leanest first"]
  E --> F{"Survives a test it could fail?"}
  F -- "Yes" --> G["Keep, provisionally"]
  F -- "No" --> H["Discard; test the next one"]
```

## Case study

**Case type:** synthetic

**Situation.** A payment service's error rate jumps from near zero to 4% at 14:05. Three explanations are on the table. (a) A configuration change deployed at 14:03 set a wrong timeout. (b) A rare kernel bug and a simultaneous network-provider fault. (c) A coordinated attack that looks exactly like timeouts.

**How the razor applies.** All three fit "errors began around 14:05". Explanation (a) needs one event that is already in the deploy log. Explanation (b) needs two unrelated rare faults to line up within minutes. Explanation (c) needs an adversary plus a disguise. The team ranks (a) first and runs the cheapest test that could prove it wrong: roll back the configuration in one region only.

**Outcome (synthetic).** Errors fall in the rolled-back region and stay high elsewhere. The team rolls back everywhere and confirms in the config diff.

**Counterfactual.** Suppose errors had stayed high after the rollback. Then (a) is refuted and the razor's ranking was simply wrong. The correct move is to drop (a), not to add epicycles to save it ("maybe the rollback didn't propagate"), unless you have independent evidence for the epicycle.

## Real-world examples

- **Statistics and machine learning (documented concept):** AIC and BIC penalise extra parameters to limit overfitting ([Baker, SEP 2022](https://plato.stanford.edu/entries/simplicity/)). Where it breaks: with very large data and a truly complex process, a heavily penalised model can underfit. The criterion is a tool for a goal (prediction or recovering the true model), and the right penalty depends on that goal.
- **Engineering debugging (illustrative):** check the recent change before the exotic hardware fault. Where it breaks: a system with feedback loops and shared dependencies can fail from several interacting causes, and the "single recent change" may only be the trigger.
- **Medicine (illustrative):** clinicians are taught to look for one diagnosis that explains all the findings. Where it breaks: people, especially older people, often have several conditions at once. A single unifying diagnosis is a hypothesis to test, not a rule. Individual diagnosis belongs with a qualified clinician.
- **Finance (illustrative):** a trading rule with many tuned thresholds can fit past prices almost perfectly and still fail out of sample. Where it breaks: a simple rule can fail too. Parsimony reduces one failure mode (fitting noise) and does not guarantee an edge. This is not investment advice.
- **Science (documented in Baker 2022):** the Neptune example shows that an explanation with one more entity can be the simpler theory overall. Where it breaks: counting entities alone would have ranked it wrongly.

## When to use it

- "We have three theories for why the build broke. Which do we check first?"
- "This explanation needs five things to all go wrong at once. Is there something simpler?"
- "My model fits the training data perfectly but does badly on new data."
- "Someone has a complicated story for this result. Does a plainer one fit just as well?"
- "How do I choose between a model with 3 parameters and one with 30?"
- Symptoms: stacking coincidences or special exceptions to save an explanation; adding parameters until the fit is perfect; arguing for a dramatic cause when a mundane one is already in the logs.
- Necessary conditions: two or more explanations fit the current evidence about equally well, and you can test them.
- **Not when:** one explanation fits clearly better (use the evidence, not the razor); the system is known to be multi-causal, such as a complex outage or a patient with several conditions; or the cost of missing the rarer explanation is severe, such as a security breach. Then test the dangerous option in parallel even if it is less parsimonious.

## Common mistakes

- **Treating it as proof.** "Simplest, therefore true" is a bet, not a conclusion.
- **Counting the wrong thing.** Fewer words is not fewer assumptions. A short story can hide large coincidences, and a theory with one extra entity can be simpler overall.
- **Using it to stop investigating.** Taking the first easy explanation and closing the incident without a test that could refute it.
- **Ignoring base rates.** "Simple" and "common" are different. A simple cause that is rare in this context can be less likely than a more complex but common one.
- **Using it against evidence.** If the data need the complex explanation, the razor does not apply.

## Try it now

About 10 minutes.

1. Pick a recent puzzle: a failed test, a surprising metric, a health or money question you read about.
2. Write down three candidate explanations, including at least one "exotic" one.
3. For each, list every assumption it needs that you have not yet verified. Count them.
4. Rank by fit first, then by assumption count. For the top one, write a single test that could prove it wrong, and what result would do so.

**How to check:** each explanation should have a concrete assumption list, not a feeling. Your test should be able to come out against your top choice. If no outcome could refute it, the test is not a test.

**Changed case:** now suppose missing the exotic explanation would be very costly, such as a data breach or a dangerous drug interaction. Rewrite your plan so that you test the cheap, likely explanation and also rule out the dangerous one in parallel. Note how cost changed the order without changing the probabilities.

## Limits and counterexamples

- **No guarantee of truth.** The SEP describes many attempts to justify simplicity (it is truth-tracking, it has pragmatic value, it is built into priors) and no settled answer ([Baker, SEP 2022](https://plato.stanford.edu/entries/simplicity/)).
- **Multi-causal systems.** In systems with feedback, shared dependencies or several concurrent diseases, insisting on one cause produces wrong fixes.
- **Measure dependence.** Parsimony and elegance can disagree, and AIC and BIC weight simplicity differently, so "simplest" can name different winners.
- **High stakes.** When a rarer explanation is very dangerous, rank tests by expected cost as well as by simplicity.
- **Expert judgment.** In clinical, legal or safety-critical work, follow established diagnostic procedures and qualified professionals rather than a single heuristic.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| The slogan "entities must not be multiplied beyond necessity" is not in Ockham's texts | Scholarly reference work (SEP, Spade, Panaccio & Pelletier, rev. 2024) | Strong. The specific Latin phrasings and the Punch 1639 attribution here come from Wikipedia; I did not check the originals. |
| Simplicity has distinct facets (parsimony vs elegance) that can conflict | Philosophy of science review (Baker, SEP 2022) | Conceptual. The Neptune example is from the entry. |
| Penalising parameters limits overfitting; AIC and BIC formalise this with different penalties | Statistical theory as summarised in Baker, SEP 2022 | Formal results hold under their assumptions. Which criterion is right depends on the goal; there is no consensus. |
| Simpler explanations are more often true in general | Contested philosophical claim | Unresolved. Treat the razor as a way to order tests, not as evidence. |

## Connections

- **complements** [Base rates and conditional probability](../decision/base-rates.md) — simplicity orders hypotheses by added assumptions, while base rates order them by how often each cause actually occurs in this reference class; when the two disagree, the base rate usually deserves more weight.
- **applies-in** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the razor picks the provisional favourite, and the stated refutation test is the evidence that should make you drop it instead of adding epicycles.
- **contrasts** [Feedback loops](../systems/feedback-loops.md) — in looped systems the parsimonious single-cause story is often wrong, because the effect feeds back on its own cause; loop analysis gives up some parsimony to explain the dynamics.
- **not-equivalent-to** [First-principles thinking](../decision/first-principles-thinking.md) — first principles rebuilds an answer from verified constraints and may end with a more complex model, whereas the razor only chooses among explanations that already fit; fewer assumptions is not the same as more fundamental.
- **complements** [Map versus territory](map-vs-territory.md) — a parsimonious model is a deliberately sparse map; it is useful when it predicts held-out data, and its sparseness is a reason to check where it departs from the territory.

## Sources

- Baker, A. (2004; substantive revision 2022). [Simplicity](https://plato.stanford.edu/entries/simplicity/). *Stanford Encyclopedia of Philosophy*. Supports: the tenuous link between modern versions and Ockham; parsimony vs elegance and the Neptune example; curve fitting and overfitting; the AIC and BIC forms and the extra log(n) penalty in BIC; disagreement among criteria.
- Spade, P. V., Panaccio, C., & Pelletier, J. (2002; substantive revision 2024). [William of Ockham](https://plato.stanford.edu/entries/ockham/). *Stanford Encyclopedia of Philosophy*. Supports: the slogan does not appear in Ockham's texts; the razor as a methodological principle with exceptions for reason, experience and scripture.
- Wikipedia contributors. [Occam's razor](https://en.wikipedia.org/wiki/Occam%27s_razor) (accessed 2026-12-26). Secondary source, used only for the Latin phrasings attributed to Ockham's works, the John Punch 1639 formulation and the Froidmont 1649 naming claim. Not independently verified.
- Farnam Street (Shane Parrish) popularises this model in its mental-models collection. It was used for discovery only; no content is drawn from it.
