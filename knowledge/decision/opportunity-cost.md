---
id: opportunity-cost
title: Opportunity cost
kind: mental-model
domains: [economics, decision-making]
aliases: [cost of the next-best alternative, displaced value, trade-off cost]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: core textbook economic concept; consumer experiments show people often neglect it unless prompted; one documented public-policy application with contested empirical estimates
summary: The real cost of any choice is the value of the best feasible alternative you give up with the same scarce time, money, attention or capacity, so compare against that alternative, not against doing nothing.
---

# Opportunity cost

## Essence

Choosing one feasible alternative gives up the value of the best feasible alternative not chosen. Scarce time, money, attention and capacity make this comparison unavoidable. An attractive option is not necessarily the best option available.

## Origins and first principles

Standard economics defines opportunity cost as the value of the next-best alternative, meaning what you must give up to get something ([OpenStax, §2.1](https://openstax.org/books/principles-microeconomics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint); [Henderson, Econlib](https://www.econlib.org/library/Enc/OpportunityCost.html)). It follows from two primitives:

- **Scarcity:** a resource used for A cannot also be used for B at the same time. This is a constraint.
- **Ranking:** the decision maker can at least roughly order the alternatives by value. This is a judgment, often uncertain and personal.

On a budget constraint, the slope is the opportunity cost of one good measured in units of the other (OpenStax). The concept is mathematical in structure but normative in use: "value" depends on whose goals count. Opportunity costs include non-monetary items such as time. OpenStax gives the forgone wages of students and the time spent in airport screening as examples.

## How it works

Mechanism (constraint plus comparison):

1. Name the scarce resource the choice consumes: hours, budget, engineers, attention, sleep.
2. List the realistic alternative uses of that same resource *from now on*. Sunk costs are excluded, because they are spent whichever way you choose (OpenStax).
3. Find the best of the alternatives, not their sum. You could only have done one of them with that resource.
4. Compare option A's expected value with that best alternative's value, including uncertainty and risk.
5. Choose. Record what was displaced, so the trade-off stays visible.

Decisions are often marginal: the question is a little more or a little less of something, compared at the margin, rather than all-or-nothing (OpenStax). Opportunity cost is not the same as an accounting cost. A "free" option can still be expensive if it uses up the resource the best alternative needed.

## Case study (documented)

**Case type:** documented

**Situation.** England's NHS has a largely fixed budget. When NICE recommends a new technology, funding it means money and staff are not available for other care. NICE's methods manual states this directly: decisions about a new technology must consider other patient groups' care that may be displaced, and it calls this the opportunity cost. It includes programmes NICE never evaluated ([NICE PMG36, §6.2.25](https://www.nice.org.uk/process/pmg36/chapter/committee-recommendations)).

**How the idea applied.** NICE judges value for money against a cost-per-QALY (quality-adjusted life year) threshold. The current manual (last updated 2 December 2026) normally bases recommendations on cost-effectiveness below £25,000 per QALY gained. Above that, it requires extra considerations. It also asks for net health benefit to be shown at £25,000 and £35,000 per QALY, so committees can see whether a technology adds more health than it displaces (§§6.2, 6.3.4–6.3.5). In 2015, Claxton and colleagues tried to estimate the opportunity cost directly: how much health NHS spending actually produced at the margin. Their central estimate was £12,936 per QALY (using 2008 spending data). They estimated a 0.89 probability that the true figure was below £20,000, and 0.97 that it was below £30,000. They also judged that the central figure was, if anything, likely an overestimate ([Claxton et al., 2015](https://doi.org/10.3310/hta19140)).

**Outcome.** If the displaced care really produces a QALY for about £13,000, then approving a technology at, say, £25,000 per QALY would displace roughly two QALYs elsewhere for each QALY it gains. That is a net health loss, even though the new technology "works". This is an inference from the estimate, not a measured result. The estimate is contested, and health economists disagree on which threshold should apply. A 2022 paper recommends reporting results under both the policy threshold and the latest empirical opportunity-cost evidence until the gap is resolved ([Lomas, Ochalek & Faria, 2022](https://doi.org/10.1007/s40258-021-00679-9), abstract).

**Counterfactual.** Comparing a technology only against "no treatment" would make almost any effective drug look worth buying. Making the displaced alternative explicit changes the question from "does it help?" to "does it help more than what we would stop doing?"

## Real-world examples

- **Health policy (documented):** the NICE threshold case above.
- **Education (documented):** much of the cost of college is the earnings a student gives up while attending, not only tuition ([OpenStax](https://openstax.org/books/principles-microeconomics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint); [Henderson](https://www.econlib.org/library/Enc/OpportunityCost.html)). Where it breaks: a student with no realistic job alternative has a lower opportunity cost.
- **Engineering teams (illustrative):** a team has four hours. A speculative dashboard might save effort later, or the same four hours could close a known release-blocking defect. Compare expected benefits and risks against current priorities. Do not count every forgone alternative as if all of them could have been done, and do not treat uncertain outcomes as certain. Where it breaks: if the dashboard removes a recurring daily cost, the comparison can reverse.
- **Personal spending (documented tendency):** in experiments, reminding consumers of what else their money could buy reduced purchases and shifted choices toward cheaper options. This suggests people often fail to generate the alternatives themselves ([Frederick et al., 2009](https://academic.oup.com/jcr/article-abstract/36/4/553/1793212)).
- **Time and rest (illustrative):** an extra hour of late work displaces sleep, and so tomorrow's attention. The best alternative use of that hour may be rest. Where it breaks: occasional, deliberate trade-offs under a real deadline can be worth it. Chronic ones compound.

## When to use it

- "Should I take this project or meeting? It sounds useful."
- "Is this feature worth building?" or "What would we not build if we did this?"
- "This option is free. Why am I hesitating?"
- "We've already spent so much on this. Should we keep going?" Ignore the sunk part and compare only future costs and benefits.
- "Should I study, rest or take on side work this evening?"
- "Is buying this the best use of the money, or just a good one?"
- Symptoms: every option is judged against doing nothing; "yes" is easy because the cost is invisible (time, attention); a backlog keeps growing; nobody can say what was displaced.
- Necessary conditions: a resource that is actually scarce, and at least one feasible alternative use of it.
- **Not when:** the resource is not actually constrained (idle capacity with no alternative use); the choices are tiny and frequent, so tracking them costs more than it saves; or the alternatives cannot be compared on any common scale. In that last case, make the trade-off explicit in words instead of forcing a number.

## Common mistakes

- **Summing alternatives:** counting every forgone option as the cost, instead of only the best one.
- **Comparing with nothing:** "it's positive, so do it" ignores the better use of the same resource.
- **Counting sunk costs:** letting money already spent decide what happens next.
- **Ignoring non-financial value:** rest, relationships, learning and health are real alternatives for time.
- **Treating estimates as certainties:** the alternative's value is often a guess, so state the uncertainty.
- **Forgetting delay:** waiting has its own opportunity cost, including value lost while you keep searching.

## Try it now

Under 15 minutes.

1. Pick a real decision for this week that competes for one scarce resource, for example four free hours or a budget line.
2. Write the realistic alternatives (aim for 2–4). For each, note what could actually be finished, how uncertain it is, and what happens if it is postponed.
3. Choose one. Write one sentence: "By choosing X, I am giving up Y, worth roughly Z." Write one fact that would make you revisit the choice.

**How to check:** Y should be a single best alternative, not a list. Z should come from the decision point forward, with nothing sunk in it. Ask someone else whether they would have named the same Y. If they would not, your ranking is a hidden assumption.

**Changed case:** the next-best alternative disappears (for example, the defect was fixed by someone else). Recompute. The opportunity cost of your choice falls, and an option you rejected may now be the best use.

## Limits and counterexamples

- Values are often uncertain, personal or incommensurable. The model structures the comparison but does not supply the values.
- Empirical estimates of opportunity cost, like the NHS figure, rest on models and data that experts dispute. Treat them as ranges.
- Over-applying the model can cause analysis paralysis or a joyless habit of optimising everything. For small, reversible choices, a "good enough" rule may be better (see satisficing).
- When options interact (doing A makes B cheaper later), simple one-period comparisons can mislead. Model the sequence.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Opportunity cost is the value of the next-best alternative; sunk costs should not drive future choices | Standard textbook economics (OpenStax; Econlib) | A definitional and normative standard. People do not always act this way. |
| People often neglect opportunity costs unless prompted | Consumer experiments (Frederick et al., 2009, abstract); review of the time domain (Spiller, 2019, abstract) | Lab and survey settings. Sensitivity varies with spending attitudes. I read the abstracts only, not the full papers. |
| NHS marginal spending produced health at about £12,936 per QALY | Econometric estimate (Claxton et al., 2015, abstract) | 2008 data. Structural uncertainty acknowledged. Contested, and the policy threshold differs. |
| NICE requires committees to consider displaced care and uses a £25,000 reference ICER | Official methods manual (NICE PMG36, last updated 2 Dec 2026) | Policy may change. Highly specialised technologies use a different (£100,000) reference. |

## Connections

- **applies-in** [Working Backwards](../product/working-backwards.md) — before committing to build, compare the proposed product against the best alternative use of the same team and time, not against doing nothing.
- **applies-in** [Technology and feature judgment](../engineering/technology-selection.md) — a feature's cost includes the evidenced work it displaces, which is why the smallest sufficient alternative is the comparison point.
- **complements** [Bounded flow and backpressure](../engineering/bounded-flow.md) — a hard capacity bound makes displacement explicit at system level: admitting one more item means delaying or rejecting another.
- **applies-in** [Sleep, capacity and recovery](../health/sleep.md) — trading sleep for extra work hours has an opportunity cost in next-day attention and health that a simple hours count hides.
- **complements** [Compounding and real purchasing power](../finance/compounding-real-value.md) — money spent today forgoes its compounded real growth, so the displaced alternative grows with the time horizon.
- **complements** [Second-order thinking](second-order-thinking.md) — opportunity cost widens the frame across the alternatives given up now, while second-order thinking widens it across later reactions and time; both counter fixation on the visible first effect.

## Sources

- OpenStax. [Principles of Microeconomics 3e, §2.1 How Individuals Make Choices Based on Their Budget Constraint](https://openstax.org/books/principles-microeconomics-3e/pages/2-1-how-individuals-make-choices-based-on-their-budget-constraint). Supports: definition; budget-constraint slope as opportunity cost; non-monetary and time costs; sunk costs; marginal decision-making. The non-financial applications in this note are original synthesis.
- Henderson, D. R. [Opportunity Cost](https://www.econlib.org/library/Enc/OpportunityCost.html). *The Concise Encyclopedia of Economics*, Econlib. Supports the definition and the forgone-earnings cost of college.
- National Institute for Health and Care Excellence. [NICE health technology evaluations: the manual (PMG36), §6 Committee recommendations](https://www.nice.org.uk/process/pmg36/chapter/committee-recommendations). Published 31 Jan 2022, last updated 2 Dec 2026. Supports the displaced-care wording (§6.2.25), the £25,000 reference ICER (§6.3.4–6.3.5), and net health benefit reported at £25,000 and £35,000.
- Claxton, K., Martin, S., Soares, M., Rice, N., Spackman, E., Hinde, S., Devlin, N., Smith, P. C., & Sculpher, M. (2015). Methods for the estimation of the National Institute for Health and Care Excellence cost-effectiveness threshold. *Health Technology Assessment*, 19(14). [doi:10.3310/hta19140](https://doi.org/10.3310/hta19140). Abstract read via Europe PMC (PMID 25692211). Supports the central estimate and its probabilities.
- Lomas, J., Ochalek, J., & Faria, R. (2022). Avoiding opportunity cost neglect in cost-effectiveness analysis for health technology assessment. *Applied Health Economics and Health Policy*, 20(1), 13–18. [doi:10.1007/s40258-021-00679-9](https://doi.org/10.1007/s40258-021-00679-9). Abstract read via Europe PMC. Supports the recommendation to report under both thresholds.
- Frederick, S., Novemsky, N., Wang, J., Dhar, R., & Nowlis, S. (2009). [Opportunity cost neglect](https://academic.oup.com/jcr/article-abstract/36/4/553/1793212). *Journal of Consumer Research*, 36(4), 553–561. Abstract only. Supports the claim that consumers often fail to generate alternatives and that cues reduce purchases.
- Spiller, S. A. (2019). Opportunity cost neglect and consideration in the domain of time. *Current Opinion in Psychology*, 26, 98–102. [doi:10.1016/j.copsyc.2018.10.001](https://doi.org/10.1016/j.copsyc.2018.10.001). Abstract read via Europe PMC. Supports the claim that time opportunity costs are often neglected when alternatives are not top of mind.
