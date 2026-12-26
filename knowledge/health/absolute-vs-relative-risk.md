---
id: absolute-vs-relative-risk
title: Absolute versus relative risk
kind: scientific-concept
domains: [health, decision-making, probability, finance, engineering]
aliases: [relative risk reduction, absolute risk reduction, number needed to treat, NNT, number needed to harm, NNH, NNTB, NNTH, risk difference, risk ratio, percentage points versus percent, halves your risk]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: arithmetic definitions from evidence-based-medicine handbooks (Cochrane Handbook ch. 15; Bell et al. 2018) plus experiments and surveys, reviewed by Gigerenzer et al. 2007, showing that relative-risk framing makes the same effect look larger; framing effect sizes vary by study
summary: A relative risk says how much an outcome changes compared with a baseline, an absolute risk says how many people out of a fixed group are affected, so always ask for the baseline, the absolute difference and the time frame before judging how big a benefit or harm is.
---

# Absolute versus relative risk

<!-- Standard: knowledge/models/NOTE_STANDARD.md. Validate: python3 -m tools.sophia validate -->

## Essence

"Halves your risk" and "1 fewer case per 1,000 people over 10 years" can describe the same effect. A relative measure compares two risks as a ratio. An absolute measure counts the difference in people affected. Without the baseline risk and the time frame, a relative number cannot tell you whether an effect is large or tiny. This is true for benefits, and equally for harms.

## Origins and first principles

This is arithmetic, not a behavioural hypothesis. Take two groups followed for the same period. The comparison (control) group has risk R0 and the intervention or exposed group has risk R1. Each risk is the share of people who have the event in that period.

- **Risk ratio (relative risk, RR)** = R1 / R0.
- **Relative risk reduction (RRR)** = (R0 − R1) / R0 = 1 − RR. For a harm it is a **relative risk increase**, (R1 − R0) / R0.
- **Absolute risk reduction (ARR)**, also called the risk difference = R0 − R1. For a harm it is an **absolute risk increase**, R1 − R0.
- **Number needed to treat (NNT)** = 1 / |ARR|. It is the expected number of people who must receive the intervention, rather than the comparator, for one additional person to have the outcome in that time frame. The Cochrane Handbook rounds the NNT up to a whole number. It says to call it NNTB when the extra outcome is a benefit and NNTH when it is a harm. The Handbook warns that the common term "number needed to harm" (NNH) can be misread ([Schünemann et al., Cochrane Handbook ch. 15](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)).

Two facts follow. First, the same RRR gives a different ARR and NNT at every baseline risk. The Handbook notes that "different comparator group risks lead to different RDs and NNTs". Second, an NNT without a time period has no meaning.

The empirical part is separate. People, including physicians and health-funding reviewers, judge an effect as bigger when it is shown as a relative change ([Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf)).

## How it works

Mechanism (arithmetic): a ratio hides its denominator. When the baseline is small, a large relative change can be a very small absolute change.

Worked example (synthetic numbers, computed for this note; this is not trial data). A drug is tested against placebo for 10 years.

| | Placebo | Drug | Relative | Absolute | Number needed |
|---|---|---|---|---|---|
| Heart attacks (benefit) | 40 per 1,000 (4%) | 30 per 1,000 (3%) | RR 0.75, RRR 25% | ARR 1 percentage point (10 per 1,000) | NNTB = 1 / 0.01 = 100 over 10 years |
| Serious side effect (harm) | 10 per 1,000 (1%) | 15 per 1,000 (1.5%) | RR 1.5, relative increase 50% | absolute increase 0.5 percentage points (5 per 1,000) | NNTH = 1 / 0.005 = 200 over 10 years |

Read it as counts. Out of 1,000 people taking the drug for 10 years, about 10 avoid a heart attack and about 5 have an extra serious side effect. The other people, about 985, have the same outcome as they would have without the drug, and they still carry its cost and inconvenience. The headline "cuts heart attacks by 25%" is true, and so is "for every 100 people treated for 10 years, 1 heart attack is prevented."

```mermaid
flowchart LR
  B["Baseline risk R0"] --> A["ARR = R0 × RRR"]
  RRR["Relative risk reduction (constant?)"] --> A
  A --> N["NNT = 1 / ARR, for a stated time frame"]
  N --> D["Decision: weigh benefit counts against harm counts and costs"]
```

The diagram shows a common simplifying assumption: that the RRR stays constant across baseline risks. That is a hypothesis to check, not a law. Whether a trial's relative effect transfers to a different risk group should be checked rather than assumed (the Cochrane Handbook notes relative effects are more stable across risk groups than absolute ones, but not perfectly so).

## Case study

**Case type:** documented

**Situation.** In October 1995, the UK Committee on Safety of Medicines warned that third-generation oral contraceptive pills doubled the risk of potentially life-threatening blood clots, an increase of 100%. The warning went out in "Dear Doctor" letters to 190,000 general practitioners, pharmacists and directors of public health, and in an emergency announcement to the media ([Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf)).

**How the model applies.** Gigerenzer et al. report the figures from the studies behind the warning. About 1 in every 7,000 women on second-generation pills had a thrombosis, and about 2 in 7,000 on third-generation pills. That gives:

- RR = 2 (a relative increase of 100%);
- absolute increase = 1 in 7,000, which is about 0.014 percentage points;
- NNTH ≈ 7,000. About 7,000 women would have to use the newer pill instead of the older one for one extra thrombosis. The passage does not state the time period, so this figure cannot be fully specified from that source.

**Outcome.** Gigerenzer et al., citing Furedi (1999), report the following. Women stopped taking the pill. In the following year, England and Wales had an estimated 13,000 additional abortions, which reversed a decline that had run since 1990. There was a matching rise in births, with some 800 extra conceptions among girls under 16. The extra cost to the National Health Service for abortion provision was estimated at about £46 million. The authors also note that pregnancy and abortion are linked to a higher risk of thrombosis than the third-generation pill. I did not open Furedi (1999). These outcome figures are as Gigerenzer et al. report them.

**Counterfactual.** If the warning had said "about 1 extra case per 7,000 users", it would have stated the same evidence in a form that allows a comparison with the risks of stopping the pill. Gigerenzer et al. argue that few women would then have panicked. That is the authors' judgment, not a measured counterfactual. The case does not show that the warning was wrong to report a real increase. It shows that leaving out the absolute risk and the competing risks changed behaviour in ways that caused net harm.

## Real-world examples

- **Screening decisions (documented):** in a New Zealand telephone survey, 306 people were told about a cancer screening test in one of three ways. When the benefit was given as a relative risk reduction ("around one third over 10 years"), 80% said they would likely accept the test. When the identical benefit was given as an absolute reduction (from about 3 to about 2 in 1,000) or as an NNT (about 1,000 screened for 1 saved), 53% and 43% said so ([Sarfati et al. 1998, as reported in Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf)). A trial report shows the same pattern. For lung cancer screening, a 20% RRR in mortality equals 3 fewer deaths per 1,000, an ARR of 0.33%, and a number needed to screen of about 308 ([Bell et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5851390/)). These rounded figures are not exactly consistent (3 per 1,000 is 0.30 points; 0.33% and 308 imply unrounded counts), so treat them as approximate. Where it breaks: absolute numbers from one trial population may not transfer to a person whose baseline risk is higher or lower.
- **Funding and policy (documented):** UK health-authority reviewers were sent four proposals that differed only in how the same benefit was expressed. Only 3 of 140 noticed that the proposals were equivalent. They favoured the version that used relative risk reduction ([Fahey et al. 1995, as reported in Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf)). Where it breaks: a budget decision also needs costs per outcome, not just absolute counts.
- **Finance (illustrative):** "This fund halved its fees" may mean 1.0% to 0.5% a year, or 0.10% to 0.05%. On a fixed balance, the first saves ten times as much money as the second. Likewise, "default risk doubled" from 0.1% to 0.2% is a different problem from 5% to 10%. Where it breaks: in finance, exposure size and correlation across holdings often matter more than the per-item probability.
- **Engineering reliability (illustrative):** "the new release doubles the crash rate" might mean 1 to 2 crashes per million sessions, or 1 to 2 per thousand. The on-call and customer impact is the absolute count multiplied by traffic, not the ratio. Where it breaks: at very large scale, a tiny absolute rate can still mean many affected users, so convert to expected counts per day.
- **Health headlines (illustrative):** "Food X raises cancer risk by 18%" is a relative statement, usually from observational data. Ask: 18% of what baseline, over what period, and is it causal? Where it breaks: for a rare outcome, the absolute change can be tiny even when the relative estimate is precise.

## When to use it

- "A study says this drug cuts my risk by half. Is that a lot?"
- "The headline says eating X raises cancer risk by 20%. Should I stop?"
- "The side-effect risk triples. How scared should I be?"
- "Our error rate doubled after the deploy. Is that an incident?"
- "Why does the pamphlet say 25% fewer deaths but my doctor says the benefit is small?"
- "What does number needed to treat mean? How many people actually benefit?"
- "The fees went down 50%. How much do I save?"
- Symptoms: only a percentage change is quoted; the baseline risk or time frame is missing; benefits are given as relative numbers but harms as absolute ones (or the reverse); "percent" and "percentage points" are mixed up.
- Necessary conditions: you can find or estimate both risks (R0 and R1) for a comparable group over a stated period.
- **Not when:** the question is about mechanism or causation rather than size (first ask whether the association is causal); or the outcome is continuous, such as blood pressure in mmHg, where mean differences are the natural measure. For your own medical decision, use these numbers to prepare questions for a qualified clinician, not to replace their judgment.

## Common mistakes

- **Reporting a ratio without its baseline.** A 50% reduction from 20% to 10% and one from 0.0002% to 0.0001% have the same RRR but very different clinical importance. This is Gigerenzer et al.'s example.
- **Mismatched framing:** showing the benefit as relative ("cuts risk 30%") and the harms as absolute ("1 in 100 get a rash"). This makes benefits look large and harms look small. Use the same format for both.
- **Percent versus percentage points:** going from 4% to 3% is a fall of 1 percentage point and also a 25% relative fall. Saying "a 1% decrease" for this is ambiguous. Gigerenzer et al. point out that the authors of one study themselves mislabelled an absolute reduction in this way.
- **NNT without a time frame,** or comparing NNTs from trials of different lengths or different comparators.
- **Transferring the NNT to a different baseline.** If your baseline risk is a tenth of the trial group's and the RRR holds, your NNT is roughly ten times larger.
- **Reading the NNT as "1 person benefits, the rest are harmed".** The other people mostly have the same outcome as they would have without treatment. A separate NNTH counts the harms.
- **Treating relative risk from observational data as causal.** The arithmetic is correct either way. Whether the number reflects a causal effect is a separate question.

## Try it now

About 10 minutes, paper or spreadsheet.

1. Find a recent health or product headline that quotes a percentage change in risk, or use this synthetic one: "New treatment cuts stroke risk by 40% over 5 years; 2% of users get a serious bleed versus 1% on placebo." Assume a 5-year stroke risk on placebo of 5%.
2. Compute R1, the ARR, and the NNTB for stroke. Compute the absolute increase and the NNTH for bleeding.
3. Write one plain sentence for 1,000 people: "Out of 1,000 people treated for 5 years, about __ avoid a stroke and about __ have an extra serious bleed."

**How to check:** R1 = 5% × 0.6 = 3%. ARR = 2 percentage points, so NNTB = 50. Bleeding: absolute increase = 1 percentage point, so NNTH = 100. Per 1,000 people: about 20 strokes avoided and about 10 extra serious bleeds. Whether that trade is worth it depends on how bad each outcome is, which the arithmetic does not settle.

**Changed case:** keep the 40% RRR and the bleeding numbers, but set the placebo stroke risk to 1%. Recompute: ARR = 0.4 points, NNTB = 250, so about 4 strokes avoided per 1,000 against 10 extra bleeds. Explain in one sentence why the same relative benefit can turn a treatment from favourable to unfavourable.

## Limits and counterexamples

- **Relative measures are often the more stable summary.** The Cochrane Handbook says relative effects "tend to be substantially more stable across risk groups than absolute effects", and that risk differences are the least likely to stay consistent across baseline rates. So the absolute format is not "the honest one" in every use. Absolute numbers are needed for decisions, but compute them for the reader's own baseline risk (the Handbook presents them as events per 1,000 people), not copied from one trial.
- **Outcomes differ in severity.** One avoided death and one avoided rash are not interchangeable. NNTs need value judgments about which outcomes matter, and ideally preference-sensitive discussion with a clinician.
- **Small trials give imprecise NNTs.** When the confidence interval for the ARR includes zero, the NNT interval runs through infinity, and a single NNT figure is misleading.
- **The absolute format can mislead too.** Very small absolute numbers can make a meaningful population-level harm feel ignorable. For public health, report the expected count in the whole exposed population as well.
- **Individual decisions.** These figures are averages for groups. They are not personalized medical advice. A qualified professional who knows the person's baseline risk, other conditions and preferences is the right source for individual decisions.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| RRR, ARR and NNT are linked by fixed arithmetic; NNT = 1/ARR for a stated time frame; NNTs depend on baseline risk | Definitions in a methods handbook ([Cochrane Handbook ch. 15, v6.5.1, 2026](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15)) and a clinical teaching article ([Bell et al., 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5851390/)) | Exact given the risks. The uncertainty lies in estimating R0 and R1, and in whether the relative effect transfers to other baselines. |
| Relative framing makes people, physicians and policy reviewers judge the same effect as larger | Surveys and experiments reviewed in [Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf), including a meta-analysis (Covey, 2007) they summarize | Gigerenzer et al. also report a contrary study (Sheridan et al., 2003), which they attribute to awkward wording of the absolute risk. I did not open the primary studies (Sarfati 1998, Fahey 1995, Naylor 1992, Covey 2007). Their figures are as reported in the review. |
| The 1995 UK pill scare was framed as a 100% increase, when the absolute increase was about 1 in 7,000, and was followed by an estimated 13,000 extra abortions | Narrative review citing Furedi (1999) and a time series of abortions ([Gigerenzer et al., 2007](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf)) | Furedi (1999) was not opened. The rise in abortions follows the warning in time. Attributing all of it to the framing is an inference. The time frame for "1 in 7,000" is not stated in the passage I read. |

## Connections

- **requires** [Base rates and conditional probability](../decision/base-rates.md) — converting any relative effect into a count of people affected needs the baseline risk of a comparable reference class over the same period.
- **complements** [Expected value](../probability/expected-value.md) — absolute risk differences, not ratios, are the probabilities to multiply by outcome severity and cost when weighing benefits against harms.
- **applies-in** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the size of a belief update from a new study should follow the absolute change in one's own reference class, not the headline ratio.
- **not-equivalent-to** [Dose-response](dose-response.md) — a single risk ratio compares two groups at two exposure levels; it says nothing about the shape of risk across amounts, so "raises risk 20%" is not evidence of a graded relationship.

## Sources

- Gigerenzer, G., Gaissmaier, W., Kurz-Milcke, E., Schwartz, L. M., & Woloshin, S. (2007). Helping doctors and patients make sense of health statistics. *Psychological Science in the Public Interest*, 8(2). doi:10.1111/j.1539-6053.2008.00033.x. [Author-hosted PDF (Max Planck Institute library)](https://library.mpib-berlin.mpg.de/ft/gg/GG_Helping_2008.pdf). Supports: the 1995 pill scare details and figures (citing Furedi, 1999); the 20%→10% versus 0.0002%→0.0001% example; the Sarfati, Fahey and Naylor framing results as reported; NNT defined as 1/ARR. Full text read for the relevant sections.
- Schünemann, H. J., Vist, G. E., Higgins, J. P. T., Santesso, N., Deeks, J. J., Glasziou, P., Akl, E. A., & Guyatt, G. H. Chapter 15: Interpreting results and drawing conclusions [last updated November 2026]. In *Cochrane Handbook for Systematic Reviews of Interventions*, version 6.5.1. Cochrane, 2026. [cochrane.org](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-15). Supports: NNT definition with time frame; the rounding-up convention; NNTB/NNTH terminology and the caution about "number needed to harm"; dependence of risk differences and NNTs on comparator risk; relative effects being more stable across risk groups than absolute effects.
- Bell, N. R., Dickinson, J. A., Grad, R., Singh, H., Kasperavicius, D., & Thombs, B. D. (2018). Understanding and communicating risk: Measures of outcome and the magnitude of benefits and harms. *Canadian Family Physician*, 64(3), 181–185. [PMC5851390](https://pmc.ncbi.nlm.nih.gov/articles/PMC5851390/). Supports: the RR/RRR/ARR/number-needed-to-screen definitions and the lung screening worked figures (13 vs 16 per 1,000; ARR 0.33%; NNS about 308; note these figures are not fully consistent with each other, since 16 − 13 per 1,000 is 0.30 points; the 0.33% and 308 imply about 16.6 vs 13.3 per 1,000, presumably from unrounded counts. Page not re-reachable on 2026-12-26); the point that relative measures exaggerate perceived effects when base rates are low.
- Fischhoff, B., Brewer, N. T., & Downs, J. S. (Eds.). *Communicating Risks and Benefits: An Evidence-Based User's Guide*. US Food and Drug Administration. [fda.gov landing page](https://www.fda.gov/about-fda/reports/communicating-risks-and-benefits-evidence-based-users-guide). Only the landing page was opened (the PDF did not download). It is cited only as a further reading pointer; no claim in this note rests on it.
