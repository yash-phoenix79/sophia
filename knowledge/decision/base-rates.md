---
id: base-rates
title: Base rates and conditional probability
kind: mental-model
domains: [probability, decision-making]
aliases: [base-rate neglect, prior probability, Bayes theorem, Bayes' rule, positive predictive value]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: mathematical identity (Bayes' theorem) plus replicated survey and experimental findings that people neglect base rates; the size of format effects varies by study
summary: What a positive signal means depends on how common the event is in the first place, so combine the base rate with the signal's hit and false-alarm rates before trusting an alert, test or anecdote.
---

# Base rates and conditional probability

## Essence

A signal's meaning depends on how often the underlying event occurs, as well as on how the signal behaves when the event is present and when it is absent. When the event is rare, even an accurate detector can produce mostly false alarms. The probability of the event given the signal is not, in general, the same as the probability of the signal given the event.

## Origins and first principles

This is a mathematical result, not a behavioural hypothesis. Bayes' theorem follows from the definition of conditional probability: if events B1…Bm partition the sample space (mutually exclusive and exhaustive), the probability of one Bi given an observed event A equals P(A | Bi)·P(Bi) divided by the sum of P(A | Bj)·P(Bj) over all j (Penn State STAT 414, Lesson 6). The primitives are:

- **Prior (base rate):** P(event) in an appropriate reference class, before seeing the signal.
- **Hit rate (sensitivity):** P(signal | event).
- **False-alarm rate:** P(signal | no event), i.e. 1 − specificity.
- **Posterior (positive predictive value):** P(event | signal), the number a decision usually needs.

The empirical part of the model is separate: people, including trained professionals, often answer as if the posterior equalled the hit rate, which is called base-rate neglect.

## How it works

Mechanism (mathematical identity): the posterior is the share of all signals that come from true events.

posterior = (base rate × hit rate) / (base rate × hit rate + (1 − base rate) × false-alarm rate)

When the base rate is small, the second term in the denominator, false alarms from the large pool of non-events, can dominate even when the false-alarm rate is low. Counting is usually easier than formula work, so translate rates into whole numbers out of a fixed population (natural frequencies):

```mermaid
flowchart TD
  P["1,000 messages"] --> D["10 truly defective (base rate 1%)"]
  P --> N["990 not defective"]
  D --> TP["9 flagged (hit rate 90%)"]
  D --> FN["1 missed"]
  N --> FP["99 flagged (false-alarm rate 10%)"]
  N --> TN["891 not flagged"]
  TP --> R["108 flags in total; 9/108 ≈ 8.3% are real"]
  FP --> R
```

The diagram uses fabricated, fixed rates to show the arithmetic. A detector with 90% sensitivity does not mean that a flag is 90% likely to be real. Real distributions can shift over time, and the reference class can be disputed. If rates are unknown, report the uncertainty and vary the assumptions rather than invent a precise posterior.

## Case study (documented)

**Case type:** documented

**Situation.** In 1978, Casscells, Schoenberger and Graboys asked clinicians and students a short question. A disease has a prevalence of 1 in 1,000. A test for it has a false-positive rate of 5%. What is the chance that a person who tests positive actually has the disease? In 2014, Manrai and colleagues asked the same question again at a Boston-area hospital, assuming a perfectly sensitive test. They asked 61 people: 24 attending physicians, 26 house officers, 10 medical students and 1 retired physician.

**How the model applies.** Out of 100,000 people, 100 have the disease and all of them test positive. Of the 99,900 who do not, 5% (about 4,995) also test positive. So about 100 of 5,095 positives are real, which is close to 2%.

**Outcome.** In 2014, 14 of 61 respondents (23%) gave the answer of about 2%. The most common answer was 95%, given by 27 of 61 (44%). The median answer was 66%. Manrai et al. report that the 1978 study had 11 of 60 correct and 27 of 60 answering 95%. The difference between the two studies was not statistically significant ([Manrai et al., 2014](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1861033)). The usual wrong answer of 95% is what you get if you ignore the base rate and treat "1 − false-positive rate" as the answer.

**Counterfactual.** A clinician who reads a positive screen as 95% likely to be disease could move to invasive follow-up or cause alarm when the actual probability is about 2%. One who uses the base rate would treat the positive as a reason for a confirmatory test. The study measured answers to a written question, not clinical decisions or patient outcomes. Do not read it as evidence of harm in practice.

## Real-world examples

- **Medicine (documented):** the screening question above ([Manrai et al., 2014](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1861033)). Where it breaks: a patient with symptoms belongs to a different reference class, with a higher prior, than a randomly screened person, so the same test result means more.
- **Engineering alerts (illustrative):** a new anomaly detector with a low false-alarm rate, run over millions of healthy requests per day, can still produce mostly false pages. Where it breaks: if incidents cluster, for example during deploys, the base rate in that window is much higher than the daily average.
- **Fraud and security screening (illustrative):** when true fraud is rare, most flagged transactions are legitimate. Where it breaks: an adaptive adversary changes both the base rate and the detector's hit rate over time.
- **Product evidence (illustrative):** "Three customers asked for this" is a signal. Ask how many customers who asked for a similar feature in the past actually used it once it shipped. Where it breaks: early-stage products may have no meaningful reference class yet.
- **Forecasting projects (illustrative):** before trusting a detailed plan, ask how often similar projects finished on time. Where it breaks: if the project really differs in mechanism, a naive reference class can mislead.

## When to use it

- "The test came back positive. How worried should I be?"
- "This alert is 99% accurate, so why are most of the pages noise?"
- "The model flagged this account as fraud. Should we block it?"
- "A customer story is compelling. Is it typical or a rare outlier?"
- "Our detector caught 9 of 10 known bugs. Does that mean a flag is 90% likely to be a bug?"
- "How likely is this forecast, screening result or piece of evidence to be right, given how rare the thing is?"
- Symptoms: someone quotes sensitivity or accuracy but not prevalence; the event is rare; there are many more negatives than positives; a vivid single case is driving a decision.
- Necessary conditions: you can name a reasonable reference class and get at least rough estimates of the prior, hit rate and false-alarm rate, or you can bound them and run a sensitivity check.
- **Not when:** you already have direct, well-measured posterior data for this exact population (for example, the measured precision of an alert in production); or the case clearly differs in mechanism from every available reference class. Then a borrowed base rate adds false confidence.

## Common mistakes

- **Inverting the conditional:** reading P(signal | event) as P(event | signal). This is the error in the case study.
- **Wrong reference class:** using a population-wide prior for a person or system that has already been pre-selected, for example someone referred because of symptoms, or a service that is mid-incident.
- **Inventing precision:** reporting a posterior to two decimals when the prior is a guess. Vary the assumptions instead and report a range.
- **Ignoring costs:** a low posterior does not by itself mean "ignore the signal". When a miss is very costly, a cheap confirmatory step may still be justified.
- **Static rates:** assuming the base rate stays fixed after a policy, release or adversary change.

## Try it now

Under 10 minutes, with paper or a spreadsheet.

1. A defect detector has sensitivity 90% and a false-alarm rate of 10%. Suppose 100 of 1,000 messages are truly defective.
2. Draw the natural-frequency tree: how many true defects are flagged, how many clean messages are flagged, and how many flags there are in total.
3. Compute the share of flags that are real. Then write one sentence on the conditions needed to trust that number: stable rates, a representative sample, and the same population.

**How to check:** 90 true positives and 90 false positives (10% of 900), so 180 flags in total and 50% are real. Compare this with the 1% base-rate example above (about 8.3%). Only the base rate changed.

**Changed case:** keep the base rate at 1%, but cut the false-alarm rate to 1%. Recompute: 9 true flags and about 10 false flags (1% of 990), so roughly 47% are real. Explain why, at low base rates, cutting false alarms raises precision far more than raising sensitivity does.

## Limits and counterexamples

- When there is no credible reference class, as with new technologies, unprecedented events or adaptive adversaries, the prior is itself a judgment. Show it as an explicit assumption and test how sensitive the answer is to it.
- Probability alone does not settle a decision. The costs of misses and false alarms, how much exposure you have, and whether the action can be reversed all matter.
- Rates measured in one population may not transfer to another, for example a different hospital, region, traffic mix or user base.
- In clinical, legal or safety-critical decisions, use validated local data and qualified professionals rather than a hand calculation.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| The posterior depends on the prior as well as the hit and false-alarm rates | Mathematical identity (Bayes' theorem; Penn State STAT 414) | Exact, given the probabilities. The uncertainty is in estimating the inputs, not in the rule. |
| Many clinicians answer a base-rate screening question incorrectly, most often with 95% | Two small surveys (Casscells et al. 1978, as reported by Manrai et al. 2014; Manrai et al. 2014, n = 61) | Written hypothetical question. Small convenience samples. Says nothing directly about clinical decisions. I did not open the 1978 paper itself; its figures here come from Manrai et al. |
| Natural-frequency formats improve Bayesian answers | Experiments and meta-analysis, summarized in a 2023 literature review (Cui, Lo & Liu). The review reports Gigerenzer & Hoffrage (1995) as 48% correct with frequency formats against 22% with probability formats | Not universal. Some studies find little or no format effect. There is disagreement over whether the benefit comes from frequencies themselves or from making nested sets visible. Numeracy and spatial ability moderate the effect. The 1995 paper was not opened directly here. |
| Base-rate neglect appears in classic psychology experiments, for example personality descriptions overriding stated proportions | Widely cited Kahneman & Tversky work | **Unverified in this note:** the primary papers were not opened in this pass, so no specific result is claimed. |

## Connections

- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the base rate is the prior and the signal's hit and false-alarm rates set the size of the update; revising beliefs without a prior over-reacts to vivid evidence.
- **contrasts** [First-principles thinking](first-principles-thinking.md) — base rates reason from how often similar cases turned out (outside view), whereas first principles derive from mechanism; use the reference class when mechanisms are poorly known, and derivation when the case really differs.
- **complements** [Diversification and shared exposure](../finance/diversification.md) — a low probability of loss does not settle a risk decision; how much exposure you hold and how correlated it is decide the damage when the rare event happens.
- **applies-in** [Working Backwards](../product/working-backwards.md) — check compelling customer anecdotes and demand claims against how often similar requests or launches actually turned into usage.
- **applies-in** [Sunk-cost fallacy](../learning/sunk-cost-fallacy.md) — reference-class data on how far similar projects overran give a better estimate of the remaining cost than the team's own optimistic forecast, so spending to date is used only as information about forecasts.
- **complements** [Circle of competence](circle-of-competence.md) — outside your circle, case-specific judgment is unreliable, so falling back on the reference-class base rate is the safer default until feedback is available.

## Sources

- Penn State Eberly College of Science, [STAT 414: Introduction to Probability Theory, Lesson 6 — Bayes' Theorem](https://online.stat.psu.edu/stat414/Lesson06). Supports the statement of Bayes' theorem over a partition, and its use to reverse a known conditional probability. The detector example in this note is synthetic arithmetic, not performance evidence.
- Manrai, A. K., Bhatia, G., Strymish, J., Kohane, I. S., & Jain, S. H. (2014). [Medicine's uncomfortable relationship with math: calculating positive predictive value](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/1861033). *JAMA Internal Medicine*. doi:10.1001/jamainternmed.2014.1059. Supports the 2014 replication figures and the reported 1978 comparison figures.
- Casscells, W., Schoenberger, A., & Graboys, T. B. (1978). Interpretation by physicians of clinical laboratory results. *New England Journal of Medicine*. [doi:10.1056/NEJM197811022991808](https://doi.org/10.1056/NEJM197811022991808). Bibliographic details confirmed through Europe PMC (PMID 692627). The full text was not accessible, so its results are cited only as reported by Manrai et al.
- Cui, L., Lo, S., & Liu, Z. (2023). [The use of visualizations to improve Bayesian reasoning: a literature review](https://www.mdpi.com/2411-5150/7/1/17). *Vision*, 7(1), 17. Supports: a definition of base-rate neglect; natural frequencies helping on average, including its summary of Gigerenzer & Hoffrage (1995); and the reported mixed and null findings and moderators.
