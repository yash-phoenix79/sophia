---
id: map-vs-territory
title: Map versus territory
kind: mental-model
domains: [reasoning, epistemology, engineering, finance, health, data-science]
aliases: [the map is not the territory, map is not the territory, all models are wrong, model versus reality, representation versus reality, general semantics, model risk]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual principle with a documented lineage (Korzybski's general semantics, Box on statistical models); documented cases show models and proxies drifting from what they represent, but the principle itself is not an empirical finding
summary: Every model, metric, plan, dashboard or description is a simplified representation that leaves things out and can drift from reality, so check what your map omits and test it against the thing itself before relying on it.
---

# Map versus territory

## Essence

A map is useful because it leaves things out. The same omissions mean it can be wrong exactly where you need it. Every model, metric, diagram, plan, budget or test result is a map of something more complex. Use maps, but keep asking what they omit, when they were last checked against reality, and whether reality has changed since.

## Origins and first principles

- **Korzybski.** Alfred Korzybski founded general semantics. His book *Science and Sanity* (1933) is the usual source cited for "a map is not the territory". **Not opened here:** the 1933 book is access-restricted online, so I did not verify its exact wording or page. I did read a 1939 transcript of Korzybski's *Five Lectures on General Semantics* (Los Angeles Society for General Semantics), which lists the premises as: "Map is not the Territory" (non-identity); "Map is not all the T[erritory]" (non-allness); and the map is "self-reflexive" ([1939 transcript, Internet Archive](https://archive.org/details/FiveLecturesOnGeneralSemantics-korzybski1939); OCR text, some characters garbled).
- **Box.** In statistics, George Box wrote in 1976: "Since all models are wrong the scientist cannot obtain a 'correct' one by excessive elaboration", and "Since all models are wrong the scientist must be alert to what is importantly wrong" ([Box, 1976](https://doi.org/10.1080/01621459.1976.10480949)). The fuller saying "all models are wrong, but some are useful" is usually traced to a later Box paper (1979); I did not open that one, so its wording is **unverified** here.
- **First principles.** Three primitives give the idea its force:
  1. **Compression:** a representation smaller than the thing it represents must drop information.
  2. **Selection:** someone chose what to keep, for a purpose; a map made for one purpose can mislead for another.
  3. **Time:** a map is a snapshot; the territory keeps changing.
- **What kind of claim this is.** Conceptual and normative. It follows from what a representation is. Whether a particular map is good enough is an empirical question about that map.

## How it works

Mechanism (conceptual):

```mermaid
flowchart LR
  T["Territory: the real system"] -- "measure, select, simplify" --> M["Map: model, metric, plan"]
  M -- "decide and act" --> A["Action"]
  A -- "changes" --> T
  T -. "drift, omitted factors" .-> G["Gap between map and territory"]
  G -. "check against reality" .-> M
```

A map fails in four common ways:

1. **Omission.** It leaves out a factor that turns out to matter (a dependency missing from the architecture diagram).
2. **Wrong purpose.** It was built for another question (an accounting profit used as a measure of cash available).
3. **Staleness.** The territory changed after the map was made (a runbook written before a migration).
4. **Feedback.** People act on the map and change the territory, so the map stops being true. This happens when a metric becomes a target.

The fix is not to abandon maps. It is to know each map's purpose, its date, its known omissions, and to schedule direct checks of the territory: logs, raw data, site visits, talking to users or patients.

## Case study (interpretation)

**Case type:** interpretation. The authors of the source did not use the map-and-territory metaphor; this applies the model to their documented analysis.

**Situation.** Google Flu Trends (GFT) estimated influenza-like illness from search queries. It was built to predict reports from the US Centers for Disease Control and Prevention (CDC), which are based on surveillance data.

**What happened.** Lazer, Kennedy, King and Vespignani (2014) report that in February 2013 *Nature* reported that GFT was predicting more than double the proportion of doctor visits for influenza-like illness than the CDC. They also report that GFT missed high in 100 of 108 weeks starting in August 2011. Their analysis points to two causes. First, the original method searched among 50 million search terms to fit 1,152 data points, which risks picking terms that fit by chance; they call the initial version "part flu detector, part winter detector". Second, "algorithm dynamics": changes by Google engineers to the search service, and changes in user behavior, altered the very data GFT relied on ([Lazer et al., 2014](https://doi.org/10.1126/science.1248506)).

**How the model applies.** Search queries were a map of flu. The map was selected by statistical fit, not by mechanism (omission and wrong purpose), and the search system that produced the map kept changing (staleness and feedback). The gap was invisible from inside the map. It showed up only when the map was compared with the territory, the CDC's surveillance data.

**Counterfactual.** Lazer et al. note that GFT's errors were not random; last week's error predicted this week's. In their out-of-sample comparison, the mean absolute error was 0.486 for GFT alone, 0.311 for a model using lagged CDC data, and 0.232 for a model combining GFT with lagged CDC data. They write that, by incorporating this information, GFT "could have largely healed itself". In map terms: regularly re-checking the map against the territory, and correcting it, beat both the map alone and the older, slower survey alone.

## Real-world examples

- **Engineering (illustrative):** a green dashboard says the service is healthy, while users cannot log in because the health check tests a page that does not need the login dependency. Where it breaks: some dashboards are measured end to end and do track user experience; the question is what each one actually measures.
- **Finance (illustrative):** a risk model calibrated on calm years shows a portfolio as low risk. In a crisis, assets that the model treated as independent fall together. Where it breaks: models stress-tested against past crises reduce, but do not remove, this gap. This is general education, not personal advice.
- **Health (illustrative):** a lab value (a surrogate marker) improves under a treatment, while the outcome patients care about does not. Where it breaks: some surrogate markers are well validated against outcomes; the judgment of which ones are belongs with qualified clinicians and evidence reviews.
- **Product (illustrative):** a user persona, built from early interviews, keeps guiding design years later after the real customer base has changed.
- **Personal (illustrative):** a calendar plan for the week assumes no interruptions. The real week has them. Where it breaks: if you add a buffer based on past weeks, the map becomes closer to the territory.

## When to use it

- "The dashboard is green but customers are complaining."
- "The model says this is safe. How sure are we?"
- "The numbers look great. Why does it feel wrong?"
- "This diagram or runbook is from last year. Is it still true?"
- "We hit the metric, but did we get the outcome?"
- "The test passed in staging. Will it pass in production?"
- Symptoms: decisions made from reports without anyone looking at raw data; a model that has not been checked against outcomes for a long time; a conflict between a measured number and direct observation; a proxy that people are rewarded for moving.
- Necessary conditions: there is some way, even a costly one, to observe the territory more directly than the map does.
- **Not when:** the map is the thing itself (a contract's text is the territory for "what did we sign?"); or the map has been validated recently for exactly this purpose and checking again costs more than the decision is worth.

## Common mistakes

- **Rejecting all maps.** "All models are wrong" is not a reason to use none. Box's point is to find what is importantly wrong.
- **Adding detail instead of testing.** A more detailed map is not necessarily a more accurate one. Box warns against excessive elaboration.
- **Forgetting the purpose.** Using a map built for one question to answer another.
- **Trusting precision.** Many decimal places on a model output say nothing about its accuracy.
- **Confusing names with things.** Labelling a component "highly available" or a fund "low risk" does not make it so.

## Try it now

About 10 minutes.

1. Pick one number, dashboard or model you used for a decision this month.
2. Write three lines: what it is meant to represent; how it is produced; when it was last compared with direct observation.
3. List two things it leaves out that could matter for your decision.
4. Find one direct check of the territory that you can do today: read ten raw log lines, ask two users, look at one real invoice, look at the physical thing.
5. Do the check and note whether it agrees with the map.

**How to check:** you succeeded if you can say, in one sentence, a condition under which this map would mislead you, and you have at least one direct observation that either supports it or does not.

**Changed case:** now assume that people are rewarded for moving this number. Write down how they could move the number without moving the reality it stands for. That is the feedback failure, and it tells you which extra check to add.

## Limits and counterexamples

- **Some maps are nearly perfect for their purpose.** Well-tested physical laws and validated engineering calculations can be trusted far inside their tested range. The danger lies near the edges of that range.
- **The territory may be inaccessible.** In some fields you only ever have maps (for example, models of the distant future). Then compare several independent maps and state uncertainty.
- **Infinite regress.** Every check of the territory uses another instrument, which is itself a map. In practice, prefer instruments with a different failure mode from the original map.
- **Expert judgment.** In clinical, financial and safety decisions, deciding which models are good enough is specialist work. Qualified professionals beat a general principle.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Representations leave out information and can drift from what they represent | Conceptual, follows from compression and time | Not disputed as a principle; the size of the gap is specific to each map. |
| Korzybski stated non-identity and non-allness of map and territory | 1939 lecture transcript (OCR, read) | 1933 *Science and Sanity* not opened; exact wording and page unverified here. |
| Box: "Since all models are wrong…" | Primary paper, 1976 (read) | "…but some are useful" wording traced to 1979, not opened here. |
| Google Flu Trends drifted far from CDC data, through overfitting and algorithm dynamics | Peer-reviewed policy forum (Lazer et al., 2014; full text read) | Authors' analysis; Google's own account not opened here. |

## Connections

- **explains** [Goodhart's law](../systems/goodhart-law.md) — a target is a map of the goal; once people optimize the map directly, the gap between metric and reality grows, which is one mechanism behind Goodhart's law (conceptual explanation, not a measured law).
- **limits** [First-principles thinking](../decision/first-principles-thinking.md) — the "fundamental truths" in a first-principles derivation are themselves representations, so a derivation is only as good as the measurement behind each axiom.
- **applies-in** [Base rates and conditional probability](../decision/base-rates.md) — a reference class is a map of the case at hand, and rates measured in one population can mislead when the new case differs.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — map-versus-territory says where to look for errors in a belief, and belief revision says how much to change it once the territory disagrees.
- **applies-in** [Feedback loops](../systems/feedback-loops.md) — when acting on a map changes the territory, the map becomes part of a loop and its accuracy decays, as with forecasts that change the behavior they forecast.

## Sources

- Lazer, D., Kennedy, R., King, G., & Vespignani, A. (2014). The parable of Google Flu: traps in big data analysis. *Science*, 343(6176), 1203–1205. [doi:10.1126/science.1248506](https://doi.org/10.1126/science.1248506). Full text read from the [author-hosted PDF](https://gking.harvard.edu/files/gking/files/0314policyforumff.pdf). Supports the overestimation figures, the 50 million terms and 1,152 data points, "algorithm dynamics" and the autocorrelated errors.
- Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association*, 71(356), 791–799. [doi:10.1080/01621459.1976.10480949](https://doi.org/10.1080/01621459.1976.10480949). Read from a [JSTOR-derived copy](http://www-sop.inria.fr/members/Ian.Jermyn/philosophy/writings/Boxonmaths.pdf). Supports the two quoted sentences on parsimony and worrying selectively.
- Korzybski, A. (1939). [*Five Lectures on General Semantics*](https://archive.org/details/FiveLecturesOnGeneralSemantics-korzybski1939). Los Angeles Society for General Semantics transcript, Internet Archive (CC BY-ND). OCR text read. Supports the three premises (non-identity, non-allness, self-reflexiveness).
- Korzybski, A. (1933). *Science and Sanity: An Introduction to Non-Aristotelian Systems and General Semantics*. Cited bibliographically only; not opened (access-restricted).
- Farnam Street / Shane Parrish: discovery source for the model name only. No content, examples or structure were taken from it.
