---
id: goodhart-law
title: Goodhart's law
kind: heuristic
domains: [systems, economics, management, engineering, health, finance, education, machine-learning]
aliases: [Goodhart's law, when a measure becomes a target it ceases to be a good measure, Campbell's law, metric gaming, teaching to the test, surrogate endpoint problem, proxy gaming, specification gaming]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: observational regularity with many documented cases in policy, education, health and industry; original statements are informal; no general quantitative law of how fast or how far a proxy degrades
summary: A measure that tracks a goal well while nobody is steering by it tends to track it worse once rewards, punishments or control efforts are tied to it, because people and systems find ways to move the number that do not move the goal.
---

# Goodhart's law

## Essence

A number that was a good sign of something you care about can stop being a good sign once you start pushing on it. Pressure goes to whatever moves the number most cheaply, and that is often not the thing the number used to indicate. Before making a metric a target, ask how it could rise while the real goal stays flat or gets worse.

## Origins and first principles

**What Goodhart wrote.** Charles Goodhart, an economist then associated with the Bank of England (affiliation commonly reported; not confirmed from a source opened here), made the point in 1975 about monetary policy: statistical relationships that central banks relied on, such as between measured money supply and spending, broke down once the bank tried to control them. His wording is widely reported as "Any observed statistical regularity will tend to collapse once pressure is placed upon it for control purposes," in "Problems of Monetary Management: The U.K. Experience" (*Papers in Monetary Economics*, Reserve Bank of Australia, 1975). I could not open the original paper; this wording comes from a secondary source ([Wikipedia, "Goodhart's law"](https://en.wikipedia.org/wiki/Goodhart%27s_law)) and is marked **unverified against the primary**.

**The popular form is Strathern's, not Goodhart's.** The sentence most people quote, "When a measure becomes a target, it ceases to be a good measure," comes from the anthropologist Marilyn Strathern's 1997 paper on audit in British universities. I read that sentence in her paper. She follows it with an example (the more a 2.1 degree class becomes an expectation, the poorer it becomes at telling students apart) and says that Keith Hoskin "describes this as 'Goodhart's law'" ([Strathern, 1997](https://doi.org/10.1002/(SICI)1234-981X(199707)5:3%3C305::AID-EURO184%3E3.0.CO;2-4), full text via the Internet Archive). Hoskin's 1996 chapter calls it "'Goodhart's Law' – that every measure which becomes a target becomes a bad measure" ([Hoskin, 1996](https://gwern.net/doc/statistics/decision/1996-hoskin.pdf)). The generalisation from monetary control to all targets therefore passed through Hoskin and Strathern.

**Campbell's law, a parallel statement.** The social scientist Donald T. Campbell stated a similar principle for social programmes: "The more any quantitative social indicator is used for social decision-making, the more subject it will be to corruption pressures and the more apt it will be to distort and corrupt the social processes it is intended to monitor." I read this wording as quoted by Nichols and Berliner (2005), who cite Campbell's 1975/1976 version. The journal version is Campbell (1979), *Evaluation and Program Planning* 2(1), 67–90; I read its abstract only.

First principles. The law is an **observational regularity**, not a theorem. It follows from three conditions:

1. **A proxy, not the goal.** The measure M correlates with the goal G but is not G.
2. **Cheaper routes to M.** Some actions raise M without raising G: gaming, selection, reclassification, fraud, or narrow optimisation.
3. **Pressure on M.** Once reward, punishment or control is attached to M, effort flows to the cheapest way of raising it.

If any condition fails, the law weakens. If M *is* G, as when the goal is literally "process this many orders correctly", there is nothing to decouple.

## How it works

Mechanism (causal, labelled as a model):

```mermaid
flowchart LR
  G["Goal G (e.g. learning, health, clean air)"] -->|"correlates before targeting"| M["Measure M (test score, lab value, lab emission)"]
  T["Target or reward on M"] --> A["Actors look for cheapest ways to raise M"]
  A --> R1["Route 1: improve G (expensive)"]
  A --> R2["Route 2: move M without G (cheap)"]
  R1 --> M
  R2 --> M
  R2 -.->|"weakens"| C["Correlation between M and G"]
```

Typical routes that move M without moving G:

- **Narrowing:** optimise only the measured part, as in teaching to the test.
- **Selection:** change who or what is counted, such as avoiding hard cases.
- **Reclassification:** change labels so items fall outside the measure.
- **Detecting the test:** behave differently only when measured.
- **Over-optimising a real but partial signal:** push a biomarker or benchmark further than the relationship it was based on.

The last route needs no bad intent at all. The proxy relationship can simply fail outside the range where it was observed.

## Case study

**Case type:** interpretation

This applies Goodhart's law to a documented event whose actors and regulators did not describe it in Goodhart's terms.

**Situation.** US emissions standards are checked by testing vehicles under defined conditions. The test result (M) is meant to indicate real-world emissions (G). According to the US Environmental Protection Agency (EPA), Volkswagen, Audi and Porsche diesel vehicles contained software that could "detect when the vehicle is undergoing emissions testing" and turn on full emissions controls only during the test ([EPA, "Learn About Volkswagen Violations"](https://www.epa.gov/vw/learn-about-volkswagen-violations)).

**How the model applies.** The test was a high-stakes target: passing was required to sell the cars. The software took route 4 ("detect the test"), which moved M without moving G. On the road, the EPA reports, nitrogen oxide emissions from the 2.0-litre diesels reached "up to 40 times the standard", and up to nine times the standard for the 3.0-litre models.

**Outcome.** EPA issued Notices of Violation on 18 September 2015 (2009–2015 2.0-litre models) and 2 November 2015 (2014–2016 3.0-litre models). The Department of Justice filed a complaint on 4 January 2016. The case covers about 590,000 vehicles from model years 2009 to 2016 (EPA).

**Counterfactual.** If compliance had also depended on measurement under varied real-world conditions, detecting the test would have bought much less. Note the limit of the interpretation: this was deliberate fraud, which is the extreme form of route 4. Goodhart's law also covers cases without any bad intent, as the health example below shows.

## Real-world examples

- **Health care, surrogate endpoints (documented, interpretation):** HbA1c (glycated haemoglobin) is a blood marker associated with cardiovascular events in type 2 diabetes. The ACCORD trial randomised 10,251 high-risk patients to intensive therapy targeting HbA1c below 6.0% or standard therapy targeting 7.0–7.9%. Intensive therapy reached a median 6.4% versus 7.5% but did not significantly reduce major cardiovascular events (hazard ratio 0.90, 95% CI 0.78–1.04) and increased deaths (257 versus 203; hazard ratio 1.22, 95% CI 1.01–1.46), so the intensive arm was stopped after a mean 3.5 years ([ACCORD Study Group, *NEJM* 2008](https://doi.org/10.1056/NEJMoa0802743), abstract read). Pushing the marker harder did not deliver the outcome it was associated with. Where it breaks: there was no gaming here. The proxy relationship failed under aggressive optimisation in this population. This is not treatment advice; diabetes targets are an individual decision with a clinician.
- **Education (documented as reported):** Nichols and Berliner (2005) used Campbell's law to frame a report on high-stakes testing in US schools, arguing that test scores became corruptible indicators because of the stakes attached to them. Where it breaks: their report is an advocacy-oriented policy review, and the size of the effects varies across studies.
- **Universities (documented, Strathern 1997):** the more a 2.1 degree class is expected, the worse it separates students. Where it breaks: this is an argument from an anthropologist's analysis of audit culture, not a measured effect.
- **Engineering (illustrative):** a team targeted on "tickets closed per week" closes duplicates and splits tasks. A team targeted on test coverage writes tests that execute code without checking results. Where it breaks: some metrics are close to the goal (for example, the measured error rate users actually see), and gaming them is hard.
- **Finance (illustrative):** a lender rewarded on loan volume can raise volume by loosening standards, so the volume number rises while the quality of the book falls. Where it breaks: if the reward also depends on realised defaults over time, the gap narrows. Not financial advice.
- **Machine learning (illustrative):** a model optimised hard against one benchmark or reward signal can learn shortcuts that score well and generalise badly. Where it breaks: if the benchmark is refreshed and held out, the shortcut pays less.

## When to use it

- "We hit every target this quarter but customers are angrier than ever."
- "Should we put this metric in people's performance goals?"
- "Our test coverage is 95%, so why do bugs still ship?"
- "The marker improved but the patient didn't. How can that be?"
- "Scores went up after we tied bonuses to them. Is that real improvement?"
- Symptoms: a metric jumps soon after rewards are attached; the metric and other independent signals start to disagree; people talk about "making the number"; definitions and classifications quietly change; hard cases get avoided.
- Necessary conditions: the measure is a proxy rather than the goal itself, there are cheaper ways to move it than improving the goal, and someone is applying pressure to it.
- **Not when:** the measure is the goal, or so close that moving it necessarily moves the goal; or the metric is used only for learning and nobody is rewarded or punished by it (pressure is lower, though it is rarely zero).

## Common mistakes

- **Concluding "never measure".** The law is about pressure on a single proxy, not about measurement. Unmeasured goals are also easy to neglect.
- **Assuming every gain is gaming.** Real improvement and regression to the mean can also raise a targeted number. Check against independent signals.
- **Quoting Strathern's line as Goodhart's words.** The popular sentence is Strathern's 1997 phrasing of Hoskin's generalisation.
- **Fixing it with one more metric.** Adding a counter-metric helps, but every metric under pressure is open to the same effect. Rotate, audit and check with qualitative evidence too.
- **Only looking for cheating.** Optimising an honest proxy too far, as in the HbA1c case, can harm the goal without any bad intent.

## Try it now

About 15 minutes.

1. Pick one metric that someone is rewarded or judged on: yours, your team's or a public one.
2. Write the goal (G) it is meant to indicate, in one sentence.
3. List at least three ways the metric could rise without G improving, using the routes above: narrowing, selection, reclassification, detecting the test, over-optimisation.
4. For each route, name one independent signal that would reveal it, such as a customer complaint rate, a random audit or a measure taken under different conditions.
5. Decide one change: add a guard signal, measure under less predictable conditions, or lower the stakes on this metric.

**How to check:** each route should be concrete enough that you could imagine someone doing it this week. Each guard signal should be hard to move by the same route.

**Changed case:** now assume nobody will try to game the metric on purpose. Which of your routes still apply? Only over-optimisation and, often, selection should remain. Explain why honest optimisation can still break the link, using the HbA1c trial as a model.

## Limits and counterexamples

- **Not universal or quantitative.** The statements are informal. They do not say how fast or how far a proxy degrades, and some targeted metrics stay useful for a long time.
- **Some measures are the goal.** Measured latency that users actually experience, or the count of correct deliveries, can be both measure and goal. Gaming them still happens, for example by selective sampling, but is harder.
- **Targets can work.** Clear targets can focus effort and improve real outcomes. The law is a warning about side effects, not a proof that targets fail.
- **Confounding.** A post-target change in a metric may reflect gaming, real improvement, regression to the mean or outside events. Separating them needs comparison groups or independent signals.
- **Professional decisions.** Clinical targets, financial covenants and regulatory standards need qualified professionals. This note does not give advice on any individual target.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Goodhart (1975) wrote that statistical regularities collapse once pressure is placed on them for control | Secondary report of a primary paper (Wikipedia citing the 1975 RBA conference volume) | **Unverified against the primary.** The monetary-policy context is widely reported. |
| "When a measure becomes a target, it ceases to be a good measure" is Strathern's 1997 phrasing, crediting Hoskin's "Goodhart's law" | Primary texts read (Strathern 1997; Hoskin 1996) | Verified in both texts. |
| Campbell's law wording | Secondary quotation (Nichols & Berliner, 2005) of Campbell 1975/76; journal version (1979) read as abstract only | Wording consistent across sources; the primary full text was not opened. |
| VW software detected testing and raised on-road NOx up to 40 times the standard | US regulator account (EPA) | Official findings. Calling it a Goodhart case is my interpretation. |
| Intensive HbA1c lowering in ACCORD did not significantly reduce major cardiovascular events and increased mortality | Large randomised controlled trial (NEJM 2008; abstract read) | One population: high-risk adults with type 2 diabetes. Does not generalise to all patients or all targets. Framing it as Goodhart's law is an interpretation. |

## Connections

- **specializes** [Map versus territory](../reasoning/map-vs-territory.md) — a metric is a map of the goal; Goodhart's law is the special case where using the map to steer changes how well it matches the territory, because effort flows into the map itself.
- **limits** [Base rates and conditional probability](../decision/base-rates.md) — hit rates and correlations measured before a metric became a target may not hold after, so a reference class built from pre-target data can overstate what a targeted signal means.
- **complements** [Inversion](../reasoning/inversion.md) — asking "how would I make this number rise without the goal improving?" is inversion applied to a metric, and it surfaces gaming and over-optimisation routes before the target is set.
- **not-equivalent-to** [Regression to the mean](../probability/regression-to-mean.md) — when a targeted metric improves for units that started worst, regression to the mean is a rival explanation to real gains or gaming; a comparison group is needed to tell them apart.
- **analogous-to** [Feedback loops](feedback-loops.md) — targeting a metric sets up a balancing loop that closes the gap between metric and target, but the analogy breaks because loop analysis assumes the measured variable is the one being controlled, whereas Goodhart's point is that the measure can drift away from the goal.

## Sources

- Strathern, M. (1997). "Improving ratings": audit in the British University system. *European Review*, 5(3), 305–321. [doi:10.1002/(SICI)1234-981X(199707)5:3<305::AID-EURO184>3.0.CO;2-4](https://doi.org/10.1002/(SICI)1234-981X(199707)5:3%3C305::AID-EURO184%3E3.0.CO;2-4). Full text read via the [Internet Archive](https://archive.org/details/ImprovingRatingsAuditInTheBritishUniversitySystem). Supports the popular wording, the 2.1 degree example and the credit to Hoskin.
- Hoskin, K. (1996). The "awful idea of accountability": inscribing people into the measurement of objects. In *Accountability: Power, Ethos and the Technologies of Managing* (editors not verified here). [PDF copy](https://gwern.net/doc/statistics/decision/1996-hoskin.pdf). Supports Hoskin's phrasing "every measure which becomes a target becomes a bad measure".
- Goodhart, C. A. E. (1975). Problems of monetary management: the U.K. experience. *Papers in Monetary Economics*, Vol. 1, Reserve Bank of Australia. **Not opened**; wording and venue taken from [Wikipedia, "Goodhart's law"](https://en.wikipedia.org/wiki/Goodhart%27s_law) (accessed 2026-12-26).
- Campbell, D. T. (1979). Assessing the impact of planned social change. *Evaluation and Program Planning*, 2(1), 67–90. [doi:10.1016/0149-7189(79)90048-X](https://doi.org/10.1016/0149-7189(79)90048-X). Abstract only (via Semantic Scholar); bibliographic details confirmed via Crossref.
- Nichols, S. L., & Berliner, D. C. (2005). [The Inevitable Corruption of Indicators and Educators Through High-Stakes Testing](https://web.archive.org/web/20170709050743/http://epsl.asu.edu//epru/documents/EPSL-0503-101-EPRU.pdf). Education Policy Research Unit, Arizona State University. Supports the full Campbell's law quotation (citing Campbell 1975) and the education example.
- US Environmental Protection Agency. [Learn About Volkswagen Violations](https://www.epa.gov/vw/learn-about-volkswagen-violations) (accessed 2026-12-26). Supports the defeat-device mechanism, NOx multiples, dates and vehicle count in the case study.
- Action to Control Cardiovascular Risk in Diabetes (ACCORD) Study Group (2008). Effects of intensive glucose lowering in type 2 diabetes. *New England Journal of Medicine*, 358(24), 2545–2559. [doi:10.1056/NEJMoa0802743](https://doi.org/10.1056/NEJMoa0802743). Abstract read via PubMed (PMID 18539917). Supports all ACCORD figures.
- Farnam Street (Shane Parrish) popularises this model. It was used for discovery only.
