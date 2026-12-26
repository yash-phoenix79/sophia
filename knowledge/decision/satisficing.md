---
id: satisficing
title: Satisficing
kind: mental-model
domains: [decision-making, economics, psychology]
aliases: [satisficing versus maximizing, aspiration-threshold search, good-enough decision rule, bounded rationality stopping rule]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: foundational conceptual model (Simon, 1955) with a large theoretical and empirical literature; performance relative to optimizing depends on risk versus uncertainty; well-being correlations are observational
summary: When search is costly and the future uncertain, set acceptance conditions in advance and take the first option, or a small shortlist, that meets them, instead of searching for the theoretical best.
---

# Satisficing

## Essence

In a search problem with scarce time and information, set the acceptance conditions in advance. Then stop, or compare a bounded shortlist, once a feasible option meets them. The aim is suitable performance after counting the cost of search, not the maximum theoretical score.

## Origins and first principles

Herbert A. Simon introduced satisficing in 1955 as part of a behavioural model of rational choice: an agent searches for an option that meets an *aspiration level* instead of optimising ([Simon, 1955](https://academic.oup.com/qje/article-abstract/69/1/99/1919737); [Artinger, Gigerenzer & Jacobs, 2022](https://www.aeaweb.org/articles?id=10.1257/jel.20201396)). The model accounts for the fact that decision makers have incomplete information and limited computation. Simon continued the argument in "Rational choice and the structure of the environment" ([Simon, 1956](https://doi.org/10.1037/h0042769)).

The relevant primitives are: feasible options, minimum acceptable outcomes, search cost, uncertainty, remaining time, and the consequence of a mistaken choice. Exhaustive search can use up the very resource that makes the decision valuable. A higher aspiration threshold can improve the eventual choice but can also lead to endless delay. A threshold is a decision policy, not proof of optimality.

What kind of idea it is: a descriptive model of how bounded agents choose, and also a normative claim about when that is sensible. Artinger et al. separate two traditions. Under *risk* (known probabilities), satisficing is modelled within the neoclassical framework and usually does worse than optimisation. Under *uncertainty* (unknown probabilities or options), empirically derived satisficing strategies can do very well.

## How it works

Consider a sequence of candidates, each with an estimated outcome on each constraint. Reject candidates that fail a hard constraint. Among the acceptable ones, keep going only if the expected improvement from more information is worth its cost and the remaining risks. A high-stakes or irreversible choice can justify bounded further checking even after the threshold is met.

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

This is an illustrative policy, not an optimisation theorem or a universal decision rule. As a procedure:

1. Specify the outcome, the constraints, the minimum acceptable quality and the time or cost budget.
2. Reject infeasible options. Separate safety or legal requirements from preferences.
3. Inspect the cheapest reliable alternatives first.
4. Assess material uncertainty and reversibility. Compare a small shortlist if that is warranted.
5. Decide, defer, or revise the criteria explicitly. Reopen only when a material assumption changes.

## Case study (interpretation)

**Case type:** interpretation

*This applies the satisficing model to a real historical decision. Eisenhower and his staff did not describe their reasoning as satisficing. Simon's concept was published in 1955, eleven years later. The reading below is ours, not theirs. It covers the June 1944 go/no-go timing decision for the Normandy landings, not Overlord planning as a whole. That planning ran over many months and involved extensive optimisation of forces, logistics and deception.*

**Situation.** According to the US Army official history, only 5, 6 and 7 June 1944 met the invasion force's combined needs for tide, moon and daylight. Eisenhower chose 5 June on 8 May. He told the Combined Chiefs that 6 or 7 June would be acceptable if the weather intervened. Any later delay meant major changes to the operation or waiting until about 19 June, when the tides would again be favourable ([Pogue, 1954, ch. IX](https://www.ibiblio.org/hyperwar/USA/USA-E-Supreme/USA-E-Supreme-9.html)). Forecasts came from a committee chaired by Group Captain J. M. Stagg.

**What happened.** Early on 4 June, the forecasters reported that conditions on 5 June would not let the air forces do their part. Eisenhower postponed for 24 hours, and convoys already at sea were turned back. At a 21:30 meeting that evening at Southwick House, Stagg forecast a temporary improvement through the morning of 6 June. Leigh-Mallory and Tedder were doubtful. Montgomery wanted to go. Eisenhower judged that the greater danger lay in not going. The official history lists the costs of waiting that he weighed: loss of secrecy, mishaps from returning loaded ships to harbour, more chances for German pilotless aircraft, probably worse weather in the mid-June tide period, and damage to the troops' morale. At about 03:30 on 5 June, the forecasters offered some hope of a break lasting about 36 hours, and would not predict beyond it. Eisenhower confirmed 6 June (Pogue, 1954). He also handwrote a short statement accepting responsibility in case the landings failed, mistakenly dated "July 5" instead of June 5 ([Eisenhower Presidential Library](https://www.eisenhowerlibrary.gov/research/online-documents/world-war-ii-d-day-invasion-normandy)).

**The satisficing reading.** The search space was a handful of dates fixed by tides and moon. The hard criteria were the minimum conditions for the air, naval and landing tasks. The forecast for 6 June did not promise good weather, only a short window that was probably *acceptable*. Instead of waiting for better certainty, which the forecasters could not provide beyond 36 hours, Eisenhower accepted the first option that met the threshold, once he had counted the rising cost of further search (delay). The failure statement shows the threshold was understood as "good enough to act on", not "certain to succeed".

**Outcome and counterfactual.** The landings took place on 6 June. The fallback window turned out worse. Beginning on 19 June, a three-day gale hit the invasion coast, wrecked scores of craft and destroyed the American artificial harbour (Mulberry A), which was never rebuilt ([Ruppenthal, 1953, ch. X](https://www.ibiblio.org/hyperwar/USA/USA-E-Logistics1/USA-E-Logistics1-10.html)). That is hindsight: Eisenhower could not have known it on 5 June, so the outcome does not prove the decision rule was right.

**Where this reading is weak.** The decision can just as well be read as comparing two options, go now or wait, by their expected consequences. That is closer to optimising over a very small set. Satisficing fits best in two places: accepting a marginal forecast window instead of extending the search for certainty, and fixing the acceptance conditions in advance.

## Real-world examples

- **Engineering (illustrative, synthetic):** a team needs a local search tool for its documentation. The requirements: stable Markdown support, exact term search, no new account, and a small corpus. The existing terminal search meets all of them. A graph service would add features, but there is no evidence of a recurring retrieval failure. The team stops at terminal search, keeps its time for the writing itself, and agrees to reassess if relevant documents repeatedly cannot be found. This is a proposed choice, not an observed success. Where it breaks: if the corpus grows by orders of magnitude, the criteria need revisiting.
- **Engineering, general (illustrative):** choose a solution that meets the correctness, performance and maintenance constraints before evaluating sophisticated alternatives.
- **Work (illustrative):** agree concrete acceptance criteria for a draft, then deliver it for feedback instead of polishing indefinitely.
- **Personal purchases (illustrative):** set a budget and functional criteria. Still check material product safety and the terms.
- **Learning (illustrative):** choose one sufficient foundational resource and spend the remaining time on an independent attempt.
- **Relationships (illustrative):** use shared values as a conversation aid, never as a numerical ranking, a shortcut to consent, or a guarantee of compatibility.
- **Military timing (interpretation):** the June 1944 weather-window decision above.

## When to use it

- "I've compared ten options and I still can't decide."
- "How much more research is enough before I pick?"
- "We keep reopening this decision. When do we stop?"
- "Is it OK to just take the first one that works?"
- "Waiting for better information is getting expensive. Do we go now?"
- "I'm stuck choosing a library, vendor, apartment or laptop."
- Symptoms: delay is getting costly; options are many and comparable; new information is changing little; the decision is reversible or repeats.
- Necessary conditions: you can state the acceptance criteria before seeing the options; there is genuine choice; you can say what evidence would reopen the decision.
- **Not when:** serious or irreversible harm is plausible and more checking is cheap compared with the stakes; the requirements are poorly understood; the options cannot be compared; switching later is very costly; or probabilities and payoffs are well known and computable. Under known risk, optimisation usually does better (Artinger et al., 2022). Never use a threshold as a shortcut to dismiss material risks.

## Common mistakes

- Setting the acceptance criteria after seeing a preferred option.
- Confusing low effort with "good enough" quality.
- Ignoring the opportunity cost of delay, or the downside of stopping too soon.
- Reopening a decision repeatedly without any changed evidence.
- Treating correlations between maximising tendencies and well-being as proof that satisficing always makes people happier.
- A false dichotomy: a bounded comparison is often better than either the first acceptable option or an exhaustive search.

## Try it now

Under 15 minutes.

1. Choose a low-stakes, reversible decision you are putting off.
2. Write three acceptance constraints that matter, a time budget (for example 10 minutes of search), and one trigger that would reopen the decision.
3. Search until the first option meets all three, or the budget runs out. Decide, and privately record whether you followed through.

**How to check:** were the criteria written *before* you looked? Did you stop when an option met them? If you kept searching, write down what you hoped to gain and whether you gained it.

**Changed case:** a candidate meets four convenience criteria, but its data-deletion behaviour is unverified. Explain why your earlier stopping rule may no longer be enough: a hidden, hard-to-reverse risk calls for bounded checking before you stop. If you are teaching this, let the learner try before you reveal the answer.

## Limits and counterexamples

- If serious harm is plausible, requirements are poorly understood, options cannot be compared, or later switching is very costly, more due diligence or expert help is warranted.
- In a security-critical design, a convincing first candidate may hide unacceptable failure paths.
- Under known risk, with stable and computable probabilities and payoffs, satisficing usually does worse than optimisation (Artinger et al., 2022).
- An aspiration level set too low locks in mediocrity. One set too high makes the rule a maximiser in disguise. Both need checking against outcomes.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Bounded agents search to an aspiration level rather than optimise | Foundational conceptual model (Simon, 1955), summarised by Artinger et al. (2022) | Descriptive and normative. Not a universal empirical guarantee. I did not open the 1955 full text; its content is cited through the 2022 review. |
| Satisficing can be rational under uncertainty but is usually inferior under risk | Review synthesising six decades of work (Artinger et al., 2022, abstract) | Depends on how the environment is structured. |
| People who tend to maximise report lower happiness and more regret | Correlational studies (Schwartz et al., 2002) | Associations in the samples studied. Not causal. Measurement- and context-sensitive. |
| The June 1944 timing decision can be read as satisficing | Interpretation built on official histories (Pogue 1954; Ruppenthal 1953) and an archival document | The actors did not use these terms. An alternative reading is a two-option expected-value comparison. Pogue gives 8 May as the date 5 June was chosen; some secondary accounts give 17 May, so treat that date as uncertain. |

The visual, examples and procedure are original applications. They are not evidence of better outcomes for any particular person.

## Connections

- **complements** [Opportunity cost](opportunity-cost.md) — search time itself competes with other uses, so the cost of continuing to search sets where the aspiration threshold should stop the search.
- **complements** [First-principles thinking](first-principles-thinking.md) — derive the acceptance constraints from what must actually be true, instead of copying an existing solution's feature list as the threshold.
- **applies-in** [Technology and feature judgment](../engineering/technology-selection.md) — take the smallest sufficient baseline when the extra features of richer options lack evidence of need.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the reopening trigger is a belief-revision rule: reopen a settled decision only when a relevant assumption materially changes.
- **complements** [Occam's razor](../reasoning/occams-razor.md) — when diagnosing under time pressure, the razor orders which hypothesis to test first, and a satisficing stop rule says when one that survives its test is good enough to act on.
- **complements** [Margin of safety](../risk/margin-of-safety.md) — an acceptance threshold set in advance can include a required buffer (e.g. price below estimated value by a set fraction), so the first option that passes also survives estimation error.

## Sources

- Simon, H. A. (1955). [A behavioral model of rational choice](https://academic.oup.com/qje/article-abstract/69/1/99/1919737). *Quarterly Journal of Economics*, 69(1). Publisher page confirmed. Content (aspiration-level search instead of optimisation) cited as summarised by Artinger et al.
- Simon, H. A. (1956). Rational choice and the structure of the environment. *Psychological Review*, 63(2), 129–138. [doi:10.1037/h0042769](https://doi.org/10.1037/h0042769). Bibliographic record confirmed via Europe PMC. The full text was not read, so no specific claim is drawn from it.
- Artinger, F. M., Gigerenzer, G., & Jacobs, P. (2022). [Satisficing: Integrating two traditions](https://www.aeaweb.org/articles?id=10.1257/jel.20201396). *Journal of Economic Literature*, 60(2), 598–635. Supports the 1955 origin, the aspiration-level definition, and the risk-versus-uncertainty distinction.
- Schwartz, B., Ward, A., Monterosso, J., Lyubomirsky, S., White, K., & Lehman, D. R. (2002). [Maximizing versus satisficing: happiness is a matter of choice](https://pubmed.ncbi.nlm.nih.gov/12416921/). *Journal of Personality and Social Psychology*, 83(5), 1178–1197. Supports associations in the populations studied, not causality or prescribed life choices. Abstract read via Europe PMC.
- Pogue, F. C. (1954). *The Supreme Command*. United States Army in World War II, European Theater of Operations. Office of the Chief of Military History. [Chapter IX, "Final Preparations for the Invasion" (HyperWar transcription)](https://www.ibiblio.org/hyperwar/USA/USA-E-Supreme/USA-E-Supreme-9.html). Supports the acceptable dates, the 4–5 June meetings, the commanders' views, the costs of waiting, and the 36-hour forecast limit.
- Ruppenthal, R. G. (1953). *Logistical Support of the Armies, Vol. I*. Office of the Chief of Military History. [Chapter X (HyperWar transcription)](https://www.ibiblio.org/hyperwar/USA/USA-E-Logistics1/USA-E-Logistics1-10.html). Supports the 19–22 June storm and the destruction of Mulberry A.
- Dwight D. Eisenhower Presidential Library. [World War II: D-Day, the invasion of Normandy](https://www.eisenhowerlibrary.gov/research/online-documents/world-war-ii-d-day-invasion-normandy). Supports the handwritten "in case of failure" statement and its misdating.
- [ThinkingKit — Satisficing](https://thinkingkit.org/models/satisficing/). Discovery reference only. No text, images, case study, exercise or catalog arrangement reproduced.
