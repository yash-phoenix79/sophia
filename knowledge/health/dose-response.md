---
id: dose-response
title: Dose-response
kind: scientific-concept
domains: [health, toxicology, epidemiology, engineering, finance]
aliases: [dose-response relationship, dose-response curve, exposure-response, biological gradient, the dose makes the poison, therapeutic index, therapeutic window, threshold dose, J-shaped curve, U-shaped curve, hormesis, how much is too much]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: core pharmacology and toxicology concept with regulatory definitions; human dose-response shapes mostly from observational cohorts and meta-analyses open to confounding; hormesis and protective low-dose alcohol effects are contested
summary: Effects depend on how much exposure and how it is timed, and the curve can be linear, have a threshold or bend back on itself, so ask for the shape across amounts, the gap between helpful and harmful doses, and whether an apparent curve is confounded.
---

# Dose-response

<!-- Standard: knowledge/models/NOTE_STANDARD.md. Validate: python3 -m tools.sophia validate -->

## Essence

"Is X good or bad?" is usually the wrong question. The better question is: how much, for how long, at what point in life, and for whom? The same substance or activity can do nothing, help or harm depending on the amount. The shape of the relationship between amount and effect often matters more than its direction.

## Origins and first principles

**Attribution.** The phrase "the dose makes the poison" compresses a statement by Paracelsus (Theophrastus von Hohenheim). Grandjean (2016) gives it in English as: "What is there that is not poison? All things are poison and nothing is without poison. Solely the dose determines that a thing is not a poison." Grandjean says it appears in "The Third Defense", written in 1538 and first printed in 1564, after Paracelsus's death ([Grandjean, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4942381/)). The short slogan is a later paraphrase. I did not open the original German text.

**Causal inference.** In his 1965 address, Austin Bradford Hill listed a "biological gradient" among nine aspects of an association to weigh before calling it causal. Fedak et al. (2015) paraphrase it as: if a dose response is seen, the association is more likely to be causal. They also state that Hill's aspects were never meant as a rigid checklist ([Fedak et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4589117/)). I could not open Hill's original paper. Its bibliographic record was confirmed: *Proc R Soc Med* 58(5):295–300, 1965.

**Primitives.**
- **Exposure (dose):** amount × duration × route, and sometimes timing. Grandjean quotes the phrase "the timing makes the poison" for exposures during early development.
- **Response:** a measured effect, which can be graded (blood pressure) or a share of people affected (incidence).
- **Shape:** the function linking the two. It can be monotonic (always rising or always falling) or non-monotonic (U- or J-shaped, or an inverted U), with or without a threshold below which no effect is detected.
- **Variability:** people differ, so a population curve is a spread of individual curves.

This is partly a mechanism (pharmacology: binding, saturation, repair capacity) and partly an empirical description (fitted curves). Keep those two separate when you reason about it.

## How it works

Mechanism and constraint, labelled:

1. **Thresholds (mechanism, where shown).** Repair and defence systems can absorb small exposures, so effects appear only above a level. Toxicology uses this to set "no observed adverse effect levels". Fedak et al. note that molecular changes measurable below such levels may not lead to disease.
2. **Saturation (mechanism; standard pharmacology, not separately sourced here).** Once receptors or pathways are fully engaged, more dose adds little benefit but can still add toxicity.
3. **Therapeutic index or window (constraint).** This is the gap between doses that help and doses that harm. One US regulation, 21 CFR 320.33, treats a drug as having a "narrow therapeutic ratio" when the median lethal dose (LD50) is less than twice the median effective dose (ED50), or when the minimum toxic blood concentration is less than twice the minimum effective concentration. Warfarin, digoxin, phenytoin, lithium, theophylline, cyclosporine and tacrolimus are standard examples of narrow-therapeutic-index drugs. They often need blood-level monitoring ([Liu et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13610058/)).
4. **Non-monotonic curves (empirical; mechanism often unclear).** Effects can reverse direction across doses. Fedak et al. cite non-monotonic changes in DNA methylation in mice exposed to bisphenol A (BPA) and caution that the link to disease is not established.
5. **Apparent curves from bias (correlation, not mechanism).** In observational data, the group at "zero dose" may differ systematically from the others. This can create a J-shape that the exposure did not cause (see the case study).

```mermaid
flowchart LR
  E["Exposure: amount × duration × timing"] --> M{"Mechanism?"}
  M -->|"repair capacity"| T["Threshold: flat, then rising"]
  M -->|"receptor saturation"| S["Plateau of benefit; toxicity keeps rising"]
  M -->|"unknown / mixed"| N["Non-monotonic: U, J, inverted U"]
  E --> B["Observational comparison groups"] --> C["Confounded curve: check who is in the zero group"]
```

## Case study

**Case type:** documented

**Situation.** For decades, many cohort studies reported a J-shaped curve for alcohol and death from all causes. Light drinkers appeared to die at lower rates than non-drinkers, and risk rose at higher intakes. This was often read as evidence that moderate drinking protects health (background framing; the sources below document the bias, not how widely the curve was believed).

**How the model applies.** A J-shape is a non-monotonic dose-response claim. Before reading it as causal, ask who is in the zero-dose reference group. Zhao et al. (2023) meta-analysed 107 cohort studies covering 4,838,825 participants and 425,564 deaths. They focused on two biases. Former drinkers, many of whom quit or cut down because of illness, are often counted as "abstainers". Occasional drinkers are sometimes counted the same way. Only 21 of the 107 studies were free of both biases. Former drinkers had higher mortality than lifetime abstainers (fully adjusted RR 1.26, 95% CI 1.12–1.42). That pattern fits the "sick quitter" explanation ([Zhao et al., 2023](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2802963)).

**Outcome.** After adjustment, low-volume drinking (1.3–24.0 g of alcohol a day) was not significantly associated with all-cause mortality compared with lifetime non-drinkers (RR 0.93, 95% CI 0.85–1.01). Risk was higher at 45–64 g/day (RR 1.19, 1.07–1.32) and at 65 g/day or more (RR 1.35, 1.23–1.47). For women, risk was already higher at 25–44 g/day (RR 1.21, 1.08–1.36). The authors list limitations: self-reported intake measured once, unreliable classification of abstainers, too little data on binge drinking. The Results also report high heterogeneity between studies. Separately, a January 2023 WHO statement summarized by WHO/Europe said that no safe level of alcohol has been identified for cancer risk. It said available evidence "cannot indicate the existence of a threshold" for alcohol's carcinogenic effects, and that suggested protective effects are "tightly connected with the comparison groups chosen and the statistical methods used" ([WHO/Europe, 4 January 2023](https://www.who.int/europe/news/item/04-01-2023-no-level-of-alcohol-consumption-is-safe-for-our-health)).

**Counterfactual.** A reader who treated the J-curve as a causal dose-response might start drinking, or keep drinking, for heart protection. A reader who asked about the reference group would ask whether the low point of the J is real before acting. The newer analysis does not prove that low intake is harmless or harmful for mortality. Its estimate was not significant either way. What it does show is that the evidence for a protective effect is weak once the comparison group is fixed. This is a population-level finding. It is not advice for any one person.

## Real-world examples

- **Medicines (documented):** narrow-therapeutic-index drugs such as lithium and warfarin have effective and toxic levels close together. That is why their doses are adjusted using blood levels rather than fixed doses alone ([Liu et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13610058/)). Where it breaks: blood level is only a proxy. Interactions and individual sensitivity shift the curve.
- **Exercise (documented, observational):** in a pooled analysis of 6 cohorts (661,137 adults, 116,686 deaths), leisure-time activity showed a steep early benefit and then a plateau. Compared with no activity, mortality was 20% lower below the 2008 US guideline minimum (HR 0.80) and 31% lower at 1–2 times it (HR 0.69). Benefit levelled off at 3–5 times the minimum (HR 0.61). No excess risk was seen at 10 or more times the minimum ([Arem et al., 2015](https://doi.org/10.1001/jamainternmed.2015.0533); abstract only). The WHO 2020 guidelines recommend 150–300 minutes of moderate or 75–150 minutes of vigorous activity a week, and say that some activity is better than none ([Bull et al., 2020](https://doi.org/10.1136/bjsports-2020-102955); abstract only). Where it breaks: activity was self-reported, and healthier people can exercise more (reverse causation). The curve is an association, not a measured individual dose effect.
- **Engineering capacity (illustrative):** as a service's load rises, latency stays nearly flat and then rises sharply near saturation. This is a threshold-and-knee shape, so a load test at 40% of capacity says little about 90%. Where it breaks: this curve comes from queueing mechanics that you can model directly, while biological curves vary between people and are often inferred from confounded data.
- **Finance leverage (illustrative):** modest borrowing scales returns roughly in proportion. Past some level, a normal price drop can trigger margin calls and forced selling, so outcomes become non-linear. Where it breaks: market "dose" thresholds move with other participants' behaviour, unlike a fixed physiological threshold.
- **Environmental exposure (documented):** Grandjean (2016) argues that developmental timing, genetic susceptibility and mixtures mean that "dose alone" can understate risk for vulnerable groups ([Grandjean, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4942381/)). Where it breaks: this widens the dose concept rather than refuting it.

## When to use it

- "Is coffee, alcohol, salt or sunlight good or bad for you?" Reframe it as: at what amount, and compared with what?
- "How much exercise is enough? Can I overdo it?"
- "If a little of this supplement helps, will more help more?"
- "This chemical is toxic at high doses. Is the trace amount in food a problem?"
- "The study found moderate drinkers live longer. Should I drink?"
- "Why does my doctor check blood levels for this drug but not that one?"
- "Our load test passed at half capacity. Are we safe at peak?"
- Symptoms: a yes/no verdict about something whose amount varies; extrapolation from high doses to low doses, or the reverse; a curve that dips below baseline at low exposure in observational data; a narrow gap between helpful and harmful amounts.
- Necessary conditions: you can name the exposure measure (amount, duration, timing) and the response, and find data across more than two exposure levels.
- **Not when:** the exposure is truly all-or-nothing, for example a one-time event with no meaningful amount; or the data cover only two levels, in which case use a two-group comparison and do not imply a curve. For decisions about your own medicine doses, supplements or alcohol, see a qualified clinician or pharmacist. A population curve is not your individual curve.

## Common mistakes

- **Monotonic assumption:** assuming that "more is better" or "less is always safer" without checking the shape. This leads to supplement megadoses or needless fear of trace exposures.
- **Reading a J-curve as protection** without checking who is in the reference group (former drinkers, sick people, occasional users).
- **Treating "the dose makes the poison" as "low dose is always safe".** Some effects show no identified threshold, as WHO says for alcohol and cancer. Timing and susceptibility also matter.
- **Treating a gradient as proof of causation.** A confounder that rises with the exposure produces a gradient too. Hill offered the biological gradient as one consideration among nine, not a test.
- **Using one person's curve for a population, or the reverse.** Narrow-therapeutic-index drugs show how much individuals vary.
- **Ignoring duration and timing.** The same daily amount over weeks or over decades, or in fetal life or adulthood, can be a different dose.
- **Overgeneralizing hormesis.** A low-dose benefit seen in some systems is not a default for all exposures (see Limits).

## Try it now

About 10–15 minutes.

1. Pick one claim you have heard recently, such as "X is good for you" or "X causes Y". Or use: "Moderate coffee is linked to lower mortality."
2. Write down: (a) the exposure measure (amount, duration, timing); (b) the response; (c) the shape you would expect if the claim were causal; (d) who is in the zero or lowest group and why they might differ.
3. Sketch three possible curves: linear, threshold, and J-shaped. For each, say what decision it would imply.

**How to check:** a good answer names a reference group problem (for example, people who avoid coffee because of illness or pregnancy). It also names at least one confounder that rises with the exposure, and says what data would tell the curves apart. That could be lifetime abstainers as the comparison group, repeated measurement of intake, or a randomized or genetic design. If the claim was about an individual decision, the answer should end with "ask a qualified professional", not a dose.

**Changed case:** now take an engineering version. A cache's hit rate improves as the cache grows, but costs rise linearly. Sketch hit rate against size (rising, then saturating) and cost against size (linear). Mark the size where the extra hit rate per extra gigabyte falls below its cost. Explain why this is a saturation curve and not a J-curve.

## Limits and counterexamples

- **Hormesis is contested.** Proponents describe low-dose stimulation with high-dose inhibition as common, and Fedak et al. summarize that view. Critics list problems. Kitchin and Drane (2005) cite unknown prevalence, post hoc testing, possible false positives and weak replication, and conclude that hormesis should not be the default assumption in risk assessment ([Kitchin & Drane, 2005](https://doi.org/10.1191/0960327105ht520oa); abstract only). Mushak (2007) finds gaps in definition, generalizability to humans and mechanism ([Mushak, 2007](https://doi.org/10.1289/ehp.9619); abstract only). Treat any claimed low-dose benefit as a hypothesis, not a rule.
- **No identified threshold does not mean proven harm at every dose.** It means the data cannot show a safe level. Communicating this needs care.
- **Gradients can be produced by bias:** confounding, reverse causation (sick people reduce exposure) and measurement error all bend curves.
- **Extrapolation beyond observed doses** (from animals to humans, or from high to low doses) depends on model assumptions that the data cannot check.
- **Mixtures and interactions:** real exposures rarely occur one at a time. Grandjean stresses this for environmental chemicals.
- Individual medicine and alcohol decisions belong with qualified professionals who know the person's conditions and other medicines.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Paracelsus wrote that "solely the dose determines that a thing is not a poison" (English translation), in a text written in 1538 | History-of-toxicology review ([Grandjean, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4942381/)) | Translation via Grandjean. The original German was not checked. "The dose makes the poison" is a paraphrase. |
| A biological gradient is one of Hill's nine aspects of causation, not a rule | Hill (1965) as reported by [Fedak et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4589117/) | Hill's original text was not opened; only its bibliographic record. The wording here is Fedak et al.'s. |
| Narrow-therapeutic-index drugs have close effective and toxic levels; one US regulatory criterion is LD50 < 2 × ED50 | Regulatory definition quoted in a 2026 review ([Liu et al., 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13610058/)) | Jurisdictions use different terms and criteria. I did not open the CFR text itself. |
| Low-volume drinking is not significantly associated with lower all-cause mortality once reference-group biases are addressed | Meta-analysis of 107 observational cohorts ([Zhao et al., 2023](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2802963)) plus WHO/Europe statement (2023) | Observational. High heterogeneity. Self-reported intake. Some researchers still argue for cardiovascular benefits; WHO says no study shows benefits outweigh cancer risk for individuals. |
| Leisure-time activity shows a steep early benefit, a plateau at about 3–5 times the guideline minimum, and no excess mortality at 10 times or more | Pooled prospective cohorts ([Arem et al., 2015](https://doi.org/10.1001/jamainternmed.2015.0533)); only the abstract was read | Self-reported activity, possible reverse causation, mortality outcome only. |
| Hormesis is a general low-dose rule | Disputed: proponents vs critiques ([Kitchin & Drane, 2005](https://doi.org/10.1191/0960327105ht520oa); [Mushak, 2007](https://doi.org/10.1289/ehp.9619)); only abstracts were read | No consensus. Do not use it as a default. |

## Connections

- **applies-in** [Margin of safety](../risk/margin-of-safety.md) — the therapeutic index is a safety margin in dose space; when effective and toxic levels sit close together, a small error or individual variation crosses the line, so monitoring replaces fixed buffers.
- **applies-in** [Sleep, capacity and recovery](sleep.md) — "how much sleep is enough" is a dose question; reading the seven-hour guidance as a threshold, not a "more is always better" rule, needs the shape of the curve.
- **analogous-to** [Bounded flow](../engineering/bounded-flow.md) — service latency against load is a threshold-and-knee curve like many toxic responses; the analogy breaks because queueing curves follow from modelled mechanics while biological curves vary by person and are often confounded.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — a gradient across several exposure levels should strengthen a causal belief more than a single two-group difference, but only after reference-group bias is ruled out.

## Sources

- Grandjean, P. (2016). Paracelsus revisited: the dose concept in a complex world. *Basic & Clinical Pharmacology & Toxicology*, 119(2), 126–132. doi:10.1111/bcpt.12622. [PMC4942381](https://pmc.ncbi.nlm.nih.gov/articles/PMC4942381/). Full text read (via NCBI). Supports: the English translation of Paracelsus's statement; "The Third Defense" written 1538, printed 1564; "the timing makes the poison"; susceptibility and mixtures widening the dose concept.
- Fedak, K. M., Bernal, A., Capshaw, Z. A., & Gross, S. (2015). Applying the Bradford Hill criteria in the 21st century: how data integration has changed causal inference in molecular epidemiology. *Emerging Themes in Epidemiology*, 12, 14. doi:10.1186/s12982-015-0037-4. [PMC4589117](https://pmc.ncbi.nlm.nih.gov/articles/PMC4589117/). Full text read (via NCBI). Supports: the list of Hill's nine aspects; the paraphrase of the biological gradient; Hill's aspects not being a checklist; thresholds and NOAEL; the BPA non-monotonic example; the proponents' description of hormesis.
- Hill, A. B. (1965). The environment and disease: association or causation? *Proceedings of the Royal Society of Medicine*, 58(5), 295–300. doi:10.1177/003591576505800503. Bibliographic record confirmed via NCBI. The full text could not be opened, so no content is quoted from it directly.
- Zhao, J., Stockwell, T., Naimi, T., Churchill, S., Clay, J., & Sherk, A. (2023). Association between daily alcohol intake and risk of all-cause mortality: a systematic review and meta-analyses. *JAMA Network Open*, 6(3), e236185. doi:10.1001/jamanetworkopen.2023.6185. [jamanetwork.com](https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2802963). Supports: study counts; risk ratios by intake band and by sex; the former-drinker result; limitations. The article was corrected on 9 May 2023.
- WHO Regional Office for Europe (4 January 2023). [No level of alcohol consumption is safe for our health](https://www.who.int/europe/news/item/04-01-2023-no-level-of-alcohol-consumption-is-safe-for-our-health). News release summarizing a WHO statement in *The Lancet Public Health*. Supports: no identified threshold for carcinogenic effects; the quote on comparison groups; the Group 1 carcinogen classification. The page notes a paragraph was amended on 17 September 2026. The *Lancet Public Health* statement itself was not opened.
- Liu, M., Wang, Z., et al. (2026). Narrow therapeutic index drugs: regulatory frameworks, bioequivalence, and model-informed precision dosing. *Pharmaceutics*, 18(9), 1190. doi:10.3390/pharmaceutics18091190. [PMC13610058](https://pmc.ncbi.nlm.nih.gov/articles/PMC13610058/). Full text read (via NCBI). Supports: the 21 CFR 320.33 criterion as quoted; the list of example NTI drugs; the need for therapeutic drug monitoring.
- Arem, H., Moore, S. C., Patel, A., et al. (2015). Leisure time physical activity and mortality: a detailed pooled analysis of the dose-response relationship. *JAMA Internal Medicine*. doi:10.1001/jamainternmed.2015.0533. Abstract only (via Europe PMC). Supports: the cohort sizes and hazard ratios quoted.
- Bull, F. C., Al-Ansari, S. S., Biddle, S., et al. (2020). World Health Organization 2020 guidelines on physical activity and sedentary behaviour. *British Journal of Sports Medicine*. doi:10.1136/bjsports-2020-102955. Abstract only (via Europe PMC). Supports: the 150–300 / 75–150 minute recommendations and "some physical activity is better than none".
- Kitchin, K. T., & Drane, J. W. (2005). A critique of the use of hormesis in risk assessment. *Human & Experimental Toxicology*. doi:10.1191/0960327105ht520oa. Abstract only. Supports: the listed objections, and that hormesis should not be the default assumption.
- Mushak, P. (2007). Hormesis and its place in nonmonotonic dose-response relationships: some scientific reality checks. *Environmental Health Perspectives*. doi:10.1289/ehp.9619. Abstract only. Supports: gaps in definition, generalizability, mechanism and dedicated testing.
