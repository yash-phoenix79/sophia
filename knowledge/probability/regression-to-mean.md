---
id: regression-to-mean
title: Regression to the mean
kind: formal-model
domains: [probability, statistics, health, engineering, finance, management]
aliases: [regression toward the mean, regression to mediocrity, reversion to the mean, mean reversion, RTM]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: statistical consequence of imperfect correlation between repeated measures; first described with data by Galton (1886); well established in epidemiology; the flight-instructor story is a first-person anecdote, not a study
summary: When two measurements are imperfectly correlated, cases picked because the first one was extreme will on average be less extreme on the second, even if nothing was done to them, so an observed improvement or decline after an extreme needs a comparison group before it is credited to a cause.
---

# Regression to the mean

## Essence

An unusually high or low measurement is partly signal and partly luck. If you measure again, the luck does not repeat on average, so the second value tends to fall back toward the average. Anything you did in between, such as praise, a fix or a treatment, will look effective or harmful even when it did nothing.

## Origins and first principles

Francis Galton described the pattern with data in 1886. He used the heights of 930 adult children and their 205 "mid-parents" (the average of the two parents, with female heights scaled by 1.08). He stated "the law of regression" as follows: "the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage." Galton also noted that the relationship is not symmetric. It does not follow that the parents of an exceptional child are one and a half times as exceptional. Because people near the average are so numerous, an exceptional person is more often "the somewhat exceptional son of rather mediocre parents" ([Galton 1886](https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf)).

The phenomenon is a statistical consequence, not a biological force. The primitives:

- **Observed value = stable component + transient component** (measurement error, day-to-day variation, luck).
- **Imperfect correlation** between the first and second measurement (|ρ| < 1).
- **Selection on the first measurement.** The cases are chosen because they were extreme.

## How it works

Mechanism (mathematical constraint). Standardize both measurements to mean 0 and standard deviation 1. If they are linearly related with correlation ρ, the best linear prediction of the second given the first value x is ρ·x. With ρ = 0.5, a case two standard deviations above the mean on the first test is predicted to be one standard deviation above on the second. The lower the reliability of the measure, the stronger the pull back.

```mermaid
flowchart LR
  A["Population measured once"] --> B["Select the extreme tail (worst readings, best quarter)"]
  B --> C["Tail is enriched for unlucky or lucky noise"]
  C --> D["Noise does not repeat on re-measurement"]
  D --> E["Group average moves back toward the population mean"]
  E --> F["Any intervention applied at B looks effective (or harmful)"]
```

Barnett, van der Pols and Dobson (2005) summarize the epidemiological version. The effect "becomes more noticeable with increasing measurement error and when follow-up measurements are only examined on a sub-sample selected using a baseline value." They describe it as "a ubiquitous phenomenon in repeated data" that "should always be considered as a possible cause of an observed change" (abstract). The remedies are a randomized control group that was selected the same way, several baseline measurements averaged together, and analysis that adjusts for the baseline.

## Case study (documented)

**Case type:** documented

**Situation.** In his Nobel autobiography, Daniel Kahneman describes teaching instructors at an Air Force flight school (the passage says only "the Air Force"; that it was Israel's is inferred from his career), that praise works better than punishment for skill learning. A senior instructor objected. When he praised cadets for a clean manoeuvre, they usually did worse next time. When he screamed at them for a bad one, they usually did better. So, he said, the opposite of the lecture was true ([Kahneman, Nobel Prize biographical, 2002](https://www.nobelprize.org/prizes/economic-sciences/2002/kahneman/biographical/)).

**How the model applied.** The instructor praised after unusually good attempts and punished after unusually bad ones, so feedback was selected on extremes. Kahneman recognised that performance would drift back toward each cadet's average whatever the instructor said. He writes that "it is part of the human condition that we are statistically punished for rewarding others and rewarded for punishing them."

**Outcome.** Kahneman ran an immediate demonstration. Each participant tossed two coins at a target behind his back, with no feedback. The best first throws had mostly got worse on the second throw, and the worst had mostly improved. He adds that he did not expect one demonstration to undo "lifelong exposure to a perverse contingency."

**Counterfactual.** To test whether praise or punishment helps, randomize the feedback after attempts of similar quality, or compare each cadet's change with the change of comparable cadets who got no feedback. Without that, the before-and-after comparison measures regression, not teaching. This is a first-person anecdote about one session, not a controlled study of feedback.

## Real-world examples

- **Health (documented principle, illustrative application):** Patients are often enrolled in a study or clinic because a single blood-pressure or cholesterol reading was high. On re-measurement the group average falls even without treatment, which inflates uncontrolled before-and-after results (general principle per Barnett et al. 2005, abstract; the blood-pressure and cholesterol framing is illustrative). This is why trials compare against a randomized control group selected on the same baseline. Not medical advice; individual readings should be interpreted with a clinician.
- **Engineering (illustrative):** After the worst week of p99 latency, a team ships a tuning change and the next week is better. Some of that improvement would have happened anyway. Compare with services that had a similar bad week and no change, or replay the change against a stable load test. The analogy breaks when the bad week had a persistent cause (a real regression), which will not revert on its own.
- **Finance (illustrative, not advice):** Funds or stocks ranked by last year's top returns include many that had good luck. Their following-year rank tends to fall back. The analogy breaks where skill or a persistent structural edge exists. Regression shrinks the luck part, not the skill part, so the question is how much of the ranking was persistent.
- **Management (illustrative):** A manager who intervenes after a team's worst quarter and relaxes after its best one will be repeatedly "proven right" about intervention, as in the instructor case.

## When to use it

- "We fixed it and the numbers got better. Did the fix work?" when the fix was triggered by an unusually bad reading.
- "Why did last year's star performer have an average year?" or "Why does the follow-up never live up to the first hit?"
- "Patients enrolled with high readings improved on placebo; is the drug any better?"
- "Should we copy what the top-ranked teams, funds or schools did?" when the ranking came from one noisy period.
- Necessary conditions: the measure has noise or transient variation, and cases were selected or acted on because they were extreme.
- **Not when:** the measurement is essentially exact and stable (a part's physical dimension measured twice). Not when there is a persistent trend or real change in the underlying level. Regression does not deny change, it only gives the null expectation. And not when cases were selected at random rather than on the extreme.

## Common mistakes

- Treating regression as a force that pulls things toward the average. It is a property of selection plus noise; individuals do not "owe" the mean anything (the gambler's fallacy runs the other way).
- Thinking regression means everyone becomes average over time. The spread of the population can stay the same; different people occupy the tails each time.
- Crediting or blaming an intervention applied right after an extreme without a comparison group.
- Forgetting the reverse direction. Galton's point that extreme children usually have less extreme parents applies too.
- Over-applying it to a real shift, such as a genuine regression in code, and waiting for it to "revert."

## Try it now

Under 15 minutes, needing only a spreadsheet or a pen.

1. Take any metric you track weekly (support tickets, build time, sales calls) and list the last 12 to 20 weeks.
2. Mark the three worst weeks. For each, write down the following week's value.
3. Compute the average of those "next weeks" and compare it with the overall average and with the three worst weeks' average.
4. Repeat for the three best weeks.

**Check:** if the next-week averages sit between the extremes and the overall mean, you are seeing regression. Any action you took after those weeks needs a comparison before you credit it.

**Changed case:** pick a metric you know has a persistent cause of change (a launch, a team-size change). Does the pattern still hold, or does the post-extreme level stay shifted? That difference is what a real effect looks like.

## Limits and counterexamples

- **Real change exists.** Regression gives the expected drift under no effect; an effect beyond it is still possible and must be tested, not assumed away.
- **Non-stationary systems.** If the underlying level is trending (growth, decay, wear), there may be no fixed mean to return to.
- **Feedback can change the stable component.** In the instructor case, praise or punishment could truly matter. The point is that this cannot be read from the uncontrolled pattern.
- **Size depends on reliability.** For highly reliable measures, the effect is small and should not be overstated.
- **Statistical expertise beats the heuristic** when estimating how much shrinkage to expect. Use repeated baselines and proper models (for example, analysis of covariance) for decisions that matter.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Offspring height deviations are on average about two-thirds of mid-parent deviations; the converse is not the reciprocal | Galton's 1886 data (primary source read) | Historical data with transmuted female heights; the ratio is specific to that population and measure. |
| Prediction under imperfect correlation shrinks by ρ in standardized units | Mathematical result for linear prediction | Assumes a stable relationship and a linear model. |
| RTM is stronger with more measurement error and when follow-up is limited to cases selected on baseline | Methodological review in epidemiology (Barnett et al. 2005; **abstract only read**) | The body's examples and adjustment formulas were not read here. |
| Instructors perceived punishment as working and praise as backfiring | First-person anecdote (Kahneman, Nobel autobiography) | Not a controlled study; illustrates the mechanism only. |

## Connections

- **complements** [Base rates and conditional probability](../decision/base-rates.md) — shrinking an extreme observation toward the group mean is the same move as weighting a noisy signal by its prior; the less reliable the signal, the more the base rate should dominate.
- **not-equivalent-to** [Feedback loops](../systems/feedback-loops.md) — a return toward normal after an extreme is not evidence of a balancing loop; regression arises from selection plus noise with no corrective mechanism at all.
- **not-equivalent-to** [Survivorship bias](survivorship-bias.md) — regression follows cases selected for an extreme first measurement and watches them drift back on re-measurement; survivorship bias removes cases from view based on the outcome itself, so the missing failures never appear at all.
- **limits** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — one extreme reading is weaker evidence of a changed level than it looks, so the size of a belief update should be discounted for expected regression.
- **applies-in** [Incentives](../economics/incentives.md) — rewards and penalties triggered by extreme results will appear to work backwards, which can mislead the design of performance pay and feedback systems.

## Sources

- Galton, F. (1886). [Regression towards Mediocrity in Hereditary Stature](https://pdf.galton.org/essays/1880-1889/galton-1886-jaigi-regression-stature.pdf). *Journal of the Anthropological Institute of Great Britain and Ireland*, 15, 246–263. Primary source read. Supports the sample (930 adult children, 205 mid-parents, female heights × 1.08), the two-thirds law and the asymmetry of the converse.
- Barnett, A. G., van der Pols, J. C., & Dobson, A. J. (2005). [Regression to the mean: what it is and how to deal with it](https://academic.oup.com/ije/article/34/1/215/638499). *International Journal of Epidemiology*, 34(1), 215–220. doi:10.1093/ije/dyh299. **Abstract only read.** Supports the definition, the role of measurement error and baseline selection, and the recommendation to always consider RTM. The remedies listed in this note (control group, repeated baselines, baseline adjustment) are standard practice; that the paper's body details them is assumed from the abstract's "design and analysis" statement, not verified.
- Kahneman, D. (2002). [Biographical](https://www.nobelprize.org/prizes/economic-sciences/2002/kahneman/biographical/). The Nobel Prize. Supports the flight-instructor anecdote, the quoted sentences and the coin-tossing demonstration.
