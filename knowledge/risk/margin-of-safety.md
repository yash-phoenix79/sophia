---
id: margin-of-safety
title: Margin of safety
kind: heuristic
domains: [risk, engineering, finance, health, decision-making]
aliases: [factor of safety, safety factor, safety margin, buffer, headroom, uncertainty factor, design margin]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: codified in engineering specifications and regulatory risk assessment; supported by documented failures where margins were missing; investing usage rests on practitioner doctrine, not controlled tests
summary: Because estimates of loads, values and effects are uncertain, leave a deliberate gap between what you expect to need and the point where things fail, size it to the uncertainty and the cost of failure, and never spend it as spare capacity.
---

# Margin of safety

## Essence

Design, buy or plan so that the system still works even if your estimate is wrong by a plausible amount. The margin is the distance between the expected demand and the failure point. It exists to absorb what you did not know, so it is not a resource to use up when things go well.

## Origins and first principles

- **Estimates carry error (fact).** Loads, material strengths, future cash flows and human responses to a drug are all estimated with uncertainty. Some error comes from variability you can measure; some from things you have not thought of.
- **Failure costs are asymmetric (decision principle).** Being too conservative usually costs a little more material, a slightly lower return or a lower dose. Being too aggressive can cost a collapse, a permanent loss or harm. When the downside is large and irreversible, a buffer is cheap insurance.
- **Engineering form.** In working-stress steel design, nominal material strengths are reduced by a factor of safety. The US National Bureau of Standards (NBS) investigation of the Hyatt Regency collapse notes that under the applicable AISC Specification the lowest factor governing the walkway connections was 1.67, so a connection designed for a 40.7-kip load should have an ultimate capacity of at least 1.67 × 40.7 ≈ 68 kips ([NBS 1982](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf)).
- **Investing form.** Warren Buffett quotes Benjamin Graham's final chapter of *The Intelligent Investor*: "Confronted with a challenge to distill the secret of sound investment into three words, we venture the motto, Margin of Safety" ([Berkshire Hathaway 1990 letter](https://www.berkshirehathaway.com/letters/1990.html); the Graham book itself was not read). In the 1992 letter Buffett describes it as refusing to buy when calculated value is only slightly above price ([1992 letter](https://www.berkshirehathaway.com/letters/1992.html)).
- **Health-regulatory form.** The US EPA derives a reference dose by dividing a no-observed-adverse-effect level by uncertainty factors, typically 10-fold each for variation among people, animal-to-human extrapolation, short-to-long exposure and use of a lowest-effect level instead of a no-effect level ([EPA IRIS 1993](https://www.epa.gov/iris/reference-dose-rfd-description-and-use-health-risk-assessments)).

The idea is normative (a rule about how to act under uncertainty) built on an empirical fact (estimates are wrong) and simple arithmetic.

## How it works

1. **Define the failure point.** What load, price, dose or deadline breaks the system? Capacity C.
2. **Estimate the demand.** Expected load, fair value or effective dose, D.
3. **Name the error sources.** Measurement error, variability between units or people, model error, unknown unknowns, and degradation over time.
4. **Choose the margin from uncertainty and consequence.** Factor of safety = C / D (engineering); discount = (value − price) / value (investing); combined uncertainty factor (toxicology). Larger and less reversible consequences, and less well-understood systems, call for larger margins.
5. **Protect it.** Track the margin as a number. Any change (a design substitution, a new use, a higher leverage, a longer exposure) must recompute it. Erosion is the usual failure mode, not the original design.

```mermaid
flowchart LR
  D["Expected demand D"] -->|margin absorbs estimation error| C["Failure point C"]
  X["Design change, wear, new use"] -->|erodes| M(("Margin C/D"))
  M -->|recompute before accepting| D
```

**Illustrative numbers.** An investor estimates a business is worth 100 per share and buys only at 67 or less: a 33% margin, so the purchase still makes sense if value was overestimated by up to a third. A service expected to peak at 600 requests/s is provisioned for 1,000: a factor of about 1.67, so a 50% traffic surprise is absorbed. These numbers are examples, not recommendations.

## Case study

**Case type:** documented

**Situation.** On 17 July 1981 two suspended walkways in the atrium of the Hyatt Regency Hotel in Kansas City collapsed, killing 113 people and injuring 186 ([NBS 1982](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf)). The fourth-floor walkway hung from the roof by rods; the second-floor walkway hung from the fourth.

**How the idea applied.** NBS found two contributing factors. First, the original box-beam/hanger-rod connection was already inadequate: under the original continuous-rod design its ultimate capacity would have been only about 60% of what the Kansas City Building Code required (which embeds the 1.67 factor of safety). Second, during construction the continuous rods were replaced with two sets of rods, one from the roof to the fourth floor and one from the fourth floor to the second. This "essentially doubled the load" on the fourth-floor connections. A design that had already lost part of its margin then lost the rest.

**Outcome.** NBS concluded the maximum load at the time of collapse was only 31% of the ultimate capacity expected of a code-compliant connection, and that from construction the walkways "had only minimal capacity to resist their own weight and had virtually no capacity to resist additional loads imposed by people". Workmanship and materials were not significant in starting the collapse.

**Counterfactual (from the report).** NBS states that under the original rod arrangement the connections as drawn "would have had the capacity to resist the loads estimated to have been acting at the time of collapse", even though they still would not have met the code. In margin terms: the original design had a thin, non-compliant margin that happened to cover that night's load; the change removed it. The lesson is that every change must recompute the margin, and that "it held so far" is not evidence the margin exists.

## Real-world examples

- **Spaceflight (documented).** In his appendix to the Rogers Commission report, Richard Feynman criticised officials who called partial O-ring erosion (one-third of the radius on flight 51-C) a "safety factor of three". He argued the O-rings were not designed to erode at all, and, using a bridge analogy, that in that sense "there was no safety factor at all" ([Feynman, Rogers Commission vol. 2 app. F](https://www.nasa.gov/history/rogersrep/v2appf.htm)). Lesson: a margin is measured against a designed-for limit, not against how much damage has been survived.
- **Investing (documented doctrine).** Buffett's 1990 letter links the margin to leverage: plans that require dodging every pothole fail, and the failure to heed the margin "caused them staggering losses as the 1990s began" ([1990 letter](https://www.berkshirehathaway.com/letters/1990.html)). His 1997 letter says high price levels had "materially eroded" the margin ([1997 letter](https://www.berkshirehathaway.com/letters/1997.html)). Where the analogy to engineering breaks: a stock's "capacity" (intrinsic value) is itself an estimate, so the margin protects against your own valuation error as much as against events. Not personal advice; a qualified adviser is preferable for individual decisions.
- **Toxicology and drug safety (documented method).** EPA's combined 10-fold uncertainty factors can total 1,000 or more between an animal no-effect level and a human reference dose ([EPA IRIS 1993](https://www.epa.gov/iris/reference-dose-rfd-description-and-use-health-risk-assessments)). Where it breaks: the defaults are policy conventions for public exposure, not individual medical guidance; a clinician decides individual dosing.
- **Software capacity (illustrative).** Running servers at 60% peak utilisation leaves room for a failed node or a traffic spike; running at 95% "to save cost" spends the margin on day one. Near saturation, queueing makes the last few percent of capacity much less usable than the first.
- **Project planning (illustrative).** A schedule buffer absorbs estimation error only if the team does not plan new work into it. The analogy breaks because, unlike steel, people adapt: visible slack can expand work to fill it, so buffers are often held at project level rather than per task.

## When to use it

- "How much extra should we build in?" "What if our estimate is wrong?"
- "It worked in testing, so can we run it closer to the limit?"
- "We swapped a component (supplier, rod, library); does the old sign-off still hold?"
- "The price looks fair; is it cheap enough given what I might be wrong about?"
- "We've had small failures that didn't hurt anyone; are we safe?"
- Symptoms: decisions where the downside is severe or irreversible, estimates with wide or unknown error, systems that have drifted from their original design, leverage or tight coupling.
- Necessary condition: you can name a failure point and some estimate of demand or value, even roughly.
- **Not when:** failure is cheap and reversible and speed of learning matters more (a prototype, an experiment designed to fail fast); the margin's cost is itself a large risk (an over-heavy aircraft, an over-dosed drug, idle capital that guarantees missing a necessary goal); or the uncertainty is so large that no finite margin covers it, in which case avoid the exposure or change the design.

## Common mistakes

- Treating survived damage as margin (O-ring erosion as a "safety factor").
- Spending the margin: running near capacity because nothing has broken yet.
- Approving a change without recomputing the margin (the Hyatt rod substitution).
- Stacking margins at every layer until the system is wasteful, then cutting them all at once under cost pressure.
- Using one fixed number everywhere instead of sizing to uncertainty and consequence.
- Confusing margin with diversification: a margin protects one position or component against estimation error; spreading holdings protects against independent bad outcomes, and neither helps when everything shares one cause.

## Try it now

About 10 minutes.

1. Pick one decision with a real failure point: a server's capacity, a monthly budget, a project deadline, a load you will lift or carry.
2. Write the failure point C and your expected demand D. Compute C/D.
3. List three ways D could be higher or C lower than you think, with a rough size for each.
4. Ask: if the largest two happen together, is C/D still above 1?
5. Write one change that would erode the margin silently, and how you would notice.

**Check:** your margin should be larger where the consequence is worse and the estimate less tested. If you cannot name a failure point, you are not yet using this model; you are guessing.

**Changed case:** your team proposes replacing a component with a cheaper one that "meets spec". What would you recompute, and what evidence would show the margin is preserved, not just the nominal spec?

## Limits and counterexamples

- Margins cost something (weight, money, return, therapeutic effect). In aircraft and spacecraft, excess margin can itself be a hazard, which is why aerospace factors are often lower and backed by more testing.
- A margin covers expected kinds of error. It does not protect against a failure mode you have not modelled (a new load path, a correlated crash, a novel interaction).
- Margins sized from past variability fail in regime changes; "100-year" events come in clusters.
- Visible slack invites use. Organisations erode margins gradually, each step looking safe because the last one did not fail.
- In medicine and personal finance the right margin depends on individual circumstances; this note is general, and qualified professionals should guide individual decisions.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Building codes embed factors of safety (1.67 lowest governing value for the Hyatt connections) | Government investigation report citing the AISC specification; strong | Specific to working-stress steel design of that era |
| Loss of margin through an inadequate design plus a construction change caused the Hyatt collapse | NBS investigation with load tests and analysis; strong | Legal and professional findings beyond the NBS report not reviewed |
| Partial erosion is not a margin | Feynman's appendix, an expert opinion within an official report | His view, not necessarily the whole Commission's |
| A purchase-price margin is the cornerstone of investment success | Practitioner doctrine (Buffett quoting Graham); no controlled evidence reviewed | Graham's text read only through Buffett's quotation |
| Default 10-fold uncertainty factors protect public health | Regulatory method (EPA 1993); policy convention, not measured per substance | Factors can be modified with data |

## Connections

- **not-equivalent-to** [Diversification](../finance/diversification.md) — a margin protects a single position against valuation or estimation error, while diversification spreads exposure across positions; neither substitutes for the other, and both fail against a shared driver.
- **limits** [Expected value](../probability/expected-value.md) — maximising expected value with a thin margin ignores ruin, so when losses are irreversible the size of the buffer, not the average outcome, should constrain the choice.
- **not-equivalent-to** [Invariants](../engineering/invariants.md) — an invariant is a property that must hold exactly at every boundary, while a margin is a deliberate distance kept from a failure boundary to absorb error; one defines correctness, the other protects it under uncertainty.
- **applies-in** [Bounded flow and backpressure](../engineering/bounded-flow.md) — capacity headroom below saturation is a margin of safety for services, and admission limits stop that headroom from being consumed by a burst.
- **complements** [Circle of competence](../decision/circle-of-competence.md) — staying within what you understand narrows estimation error, and the margin covers the error that remains; Buffett's letters discuss both ideas, though the 1992 letter does not use the phrase "circle of competence".
- **complements** [Base rates](../decision/base-rates.md) — reference-class data on how far estimates usually miss give a principled size for the margin instead of a habitual number.

## Sources

- Marshall, R. D., et al., National Bureau of Standards (1982). [Investigation of the Kansas City Hyatt Regency Walkways Collapse](https://nvlpubs.nist.gov/nistpubs/Legacy/BSS/nbsbuildingscience143.pdf). NBS Building Science Series 143. Read (abstract, executive summary, findings, §10.3–10.5): 113 dead and 186 injured, 1.67 factor of safety, 31% and 60% capacity figures, doubled load from the rod change, workmanship not significant. Authors include R. D. Marshall, E. O. Pfrang, E. V. Leyendecker and K. A. Woodward (title page).
- Feynman, R. P. (1986). [Personal Observations on Reliability of Shuttle](https://www.nasa.gov/history/rogersrep/v2appf.htm). Report of the Presidential Commission on the Space Shuttle Challenger Accident, vol. 2, appendix F. O-ring erosion and "safety factor of three" critique.
- Buffett, W. Berkshire Hathaway shareholder letters for [1990](https://www.berkshirehathaway.com/letters/1990.html), [1992](https://www.berkshirehathaway.com/letters/1992.html), [1997](https://www.berkshirehathaway.com/letters/1997.html). Graham quotation, leverage argument, margin as cornerstone, eroded margin at high prices.
- US EPA (1993). [Reference Dose (RfD): Description and Use in Health Risk Assessments](https://www.epa.gov/iris/reference-dose-rfd-description-and-use-health-risk-assessments). IRIS Background Document 1A, 15 March 1993. Uncertainty factors and RfD = NOAEL / (UF × MF).
- Graham, B. *The Intelligent Investor*, final chapter on margin of safety. **Not read**; cited only via Buffett's quotation (chapter number and title not verified here).
- Farnam Street popularizes margin of safety as a mental model; used for discovery only. No text or examples reproduced.
