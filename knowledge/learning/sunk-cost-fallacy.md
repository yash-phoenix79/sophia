---
id: sunk-cost-fallacy
title: Sunk-cost fallacy
kind: empirical-effect
domains: [decision-making, learning, engineering, finance, health, management]
aliases: [sunk cost effect, sunk cost bias, escalation of commitment, Concorde fallacy, throwing good money after bad, too much invested to quit]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: replicated experimental and field findings summarized in a 2015 meta-analysis (98 effect sizes); some well-cited field studies find no effect; vignette measures show low reliability; the normative rule is standard economics
summary: People tend to keep going with a project, purchase or plan because of the money, time or effort already spent, even though only future costs and benefits can change the outcome; decide by comparing what continuing will cost and yield against the best alternative from here.
---

# Sunk-cost fallacy

## Essence

Money, time and effort already spent and not recoverable are sunk. They are gone whichever way you choose now. The fallacy is letting them push you to continue ("we've put too much in to stop") when the forward-looking comparison favours stopping or switching. The clean question is: *starting from today, with what we now know, would we choose this?*

## Origins and first principles

**Normative part (economics).** Rational choice compares only the future costs and benefits of the available options. A cost that is the same under every option cannot change which option is best. Roth, Robbert and Straus (2015) state the textbook principle: "people should base their decisions only on current and future benefits and costs" ([Roth et al. 2015](https://doi.org/10.1007/s40685-014-0014-8)).

**Empirical part (psychology).** Arkes and Blumer (1985) defined the sunk-cost effect as "a greater tendency to continue an endeavor once an investment in money, effort, or time has been made" (as quoted in Roth et al. 2015). In management research, Staw (1976) is credited with showing escalation of commitment: decision-makers allocate more resources to an initially chosen project. The literature links escalation to justifying previous decisions and to a desire not to appear wasteful (Roth et al. 2015's summary; Staw's paper was not opened here).

**Name.** In animal behaviour the same error is called the Concorde fallacy, after the supersonic airliner. The usage is commonly traced to Dawkins and Carlisle's 1976 *Nature* paper "Parental investment, mate desertion and a fallacy" (bibliographic record checked; text not read, so the attribution is unverified). Arkes and Ayton (1999) say the two terms describe the same thing, applied to animals and humans respectively. They argue there are "no unambiguous instances of the Concorde fallacy in lower animals," that young children behave more normatively than adults, and that adults overgeneralize a "Don't waste" rule ([Arkes & Ayton 1999, abstract](https://doi.org/10.1037/0033-2909.125.5.591)).

## How it works

Hypothesized mechanisms (more than one may operate; none is established as the single cause):

- **Waste aversion.** Stopping feels like admitting the past spending was wasted (Arkes & Ayton's "Don't waste" overgeneralization).
- **Self-justification.** People responsible for the original decision escalate to vindicate it (the escalation literature after Staw 1976).
- **Loss framing.** Quitting makes a paper loss real.
- **Social signalling.** Persisting looks consistent and committed to others.

Two decision types behave differently (Roth et al. 2015):

| Decision type | Example | Meta-analytic finding |
|---|---|---|
| **Utilization:** use what you already paid for | Going to a paid event you no longer want to attend | Raw mean effect d ≈ 0.57; the effect weakens as time passes since payment; older participants show smaller effects |
| **Progress:** fund the next stage of a project | Approving the next tranche for an over-budget build | Mean effect d ≈ 0.43; the effect *grows* with a long delay between linked investments |

The corrective procedure:

```mermaid
flowchart TD
  A["Option: continue"] --> C["Future cost to finish + risks"]
  A --> D["Future value if finished"]
  B["Best alternative: stop, switch or pause"] --> E["Its future cost and value, including salvage"]
  C --> F{"Compare forward value net of forward cost"}
  D --> F
  E --> F
  X["Already spent (sunk)"] -.->|"excluded, except as information about forecasts"| F
```

## Case study (synthetic)

**Case type:** synthetic

**Situation.** An engineering team is 14 months into migrating a monolith's billing module to a new event-driven platform. The original estimate was 6 months. A review asks whether to fund another two quarters. The team lead argues: "We've spent over a year and most of the budget; stopping now wastes all of it."

**How the model applied.** The review restates the choice from today. Option A: continue, an estimated 2 to 4 more quarters given the track record, delivering the new platform's benefits. Option B: stop, keep the parts already in production (a reusable event bus), and harden the existing billing path at an estimated cost of one quarter. The 14 months spent appear in neither option's future costs. They enter only as evidence: the original estimate was off by more than 2×, so the remaining estimate should be widened too.

**Outcome (synthetic).** With the wider estimate, Option B's forward value is higher, and the team stops, salvaging the event bus. Had the forward comparison favoured A, continuing would have been correct, and not an instance of the fallacy.

**Counterfactual.** Judged on "how much we've already put in," the team funds two more quarters, then faces the same argument again with an even larger sunk amount. That is the escalation pattern.

## Real-world examples

- **Engineering (illustrative):** Keeping a failing vendor integration or a home-grown framework "because we built so much on it." The analogy is imperfect when switching costs are real future costs (retraining, migration risk). Those belong in the forward comparison and are not sunk.
- **Aerospace and public policy (reported):** The Concorde programme is the namesake case. Arkes and Ayton (1999, p. 591, as quoted by Roth et al. 2015) describe it as becoming far more expensive than expected early in development, with funding continued partly on the grounds that past investment should not be wasted. This note did not verify the programme's history in primary sources.
- **Finance (illustrative, not advice):** Holding an investment until it "gets back to what I paid." The purchase price is sunk. The relevant question is whether you would buy it today at today's price, given alternatives, taxes and costs. Tax effects can make the purchase price legitimately relevant, so a qualified adviser is preferable for individual decisions.
- **Health (illustrative, not advice):** Continuing a treatment course, training plan or diet mainly because of the time already invested, rather than because of current evidence about benefit and harm. The analogy breaks where finishing a course matters medically (some treatments are designed to be completed). That is a forward-looking reason, decided with a clinician.Counter-evidence: a large field experiment in Zambia that varied the price of a water-purification product found no effect of price paid on usage (Ashraf et al. 2010, as summarized by Roth et al.).

## When to use it

- "We've already spent so much on this, we can't stop now."
- "I'll finish the book, course or film because I've started." "I paid for the gym, so I have to go even though I'm injured."
- "Let's give the project one more quarter" after several missed milestones, when the main argument is the past spend.
- "I'll sell when it gets back to break-even."
- You or your team made the original decision and feel responsible for vindicating it.
- Necessary conditions: some cost is truly unrecoverable, and the choice now is between continuing and an alternative.
- **Not when:** the "sunk" cost is actually recoverable (refundable, resaleable, reusable). Not when the past investment has created real future advantages (skills learned, assets built), which count as future value. Not when quitting has real future costs, such as reputation, contracts or the credibility of commitments. Those are forward-looking and belong in the comparison.

## Common mistakes

- Calling every persistence a fallacy. Persisting because the forward value is still higher is correct; grit and the fallacy look alike from outside.
- Ignoring the informational content of past spending. A large overrun is evidence that remaining estimates are too optimistic. Use it to update forecasts, not as a reason to continue.
- Treating switching costs as sunk. Future migration costs are real and must be counted.
- Over-correcting into constant switching. Each switch has costs, and frequent pivots can destroy value too.
- Assuming the effect is uniform. Effect sizes differ by decision type, time delay and setting, and some careful studies find none.

## Try it now

Under 15 minutes.

1. Pick one ongoing commitment: a project, subscription, course, investment or plan.
2. Write two columns, "Continue from today" and "Best alternative from today." List only future costs (money, hours) and future benefits in each.
3. Write the sunk amount separately at the bottom and cross it out. Then write one line on what it tells you about your forecasting (were estimates too optimistic?).
4. Decide: "If I were starting fresh today, would I choose to continue?"

**Check:** neither column mentions the past spend. If your decision changed after crossing it out, the sunk cost was driving it. If reputational or contractual consequences matter, they should appear as explicit future costs, not as "we've invested too much."

**Changed case:** imagine a colleague inherits the commitment tomorrow with no history. What would they decide? A difference between their answer and yours often points to self-justification.

## Limits and counterexamples

- **Reputation and commitment can be rational.** Quitting can harm future credibility, as when a firm abandons a promised product or a person breaks a commitment. Białek and Biesiada (2025) describe reputation building and moral signalling as possible adaptive functions of sunk-cost behaviour. Those effects belong in the forward comparison, and they can favour continuing.
- **Information asymmetry.** Some researchers argue apparent sunk-cost behaviour reflects informational problems rather than a bias (Shin 2008; Simester & Zhang 2010, as cited by Roth et al. 2015; not read here). Past investment can also signal project quality to others.
- **Completion effects are confounded.** Being close to completion is a real forward-looking reason to finish. Several authors argue that studies confuse it with the sunk-cost effect (Roth et al. 2015).
- **Measurement is weak.** Classic hypothetical vignettes are not reliable as a measure of a single trait. Internal consistency was ω = 0.14–0.57 across two experiments with N = 395 (Białek & Biesiada 2025). Vignettes may tap distinct mechanisms, so "susceptibility to sunk cost" should not be treated as one stable trait.
- **Null field results.** Ashraf et al. (2010) and Friedman et al. (2007), both as reported by Roth et al., found little or no sunk-cost influence in their settings.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| A sunk-cost effect exists in economic decisions | Meta-analysis of 98 effect sizes (Roth et al. 2015, full text read): utilization mean d ≈ 0.57, progress mean d ≈ 0.43 | Heterogeneous; some well-cited studies find no effect; design matters: in progress decisions, surveys and field studies showed larger effects than scenario-based experiments. |
| Utilization effects fade with time since payment; progress effects grow with long delays; older adults show smaller effects | Moderator analyses in the same meta-analysis | Correlational across studies, not experimental manipulation of moderators. |
| Lower animals show no unambiguous Concorde fallacy; children are more normative than adults | Review argument (Arkes & Ayton 1999; **abstract only read**) | Interpretive review; animal cases depend on how investment and future value are defined. |
| Vignette measures of sunk-cost susceptibility are unreliable | Two online experiments, N = 395 (Białek & Biesiada 2025) | One research group and one participant pool (Prolific). |
| Staw (1976) demonstrated escalation in resource allocation | As described by Roth et al. 2015; **primary not read** | Details of the design not verified here. |

## Connections

- **requires** [Opportunity cost](../decision/opportunity-cost.md) — avoiding the fallacy means comparing continuing with the best alternative use of the same future resources, which is exactly the opportunity-cost comparison.
- **contrasts** [Expected value](../probability/expected-value.md) — a forward-looking expected-value comparison excludes the sunk amount by construction, whereas the fallacy weights options by what has already been spent on them.
- **contrasts** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — escalation keeps the original plan after evidence has turned against it; using past overruns to update forecasts is the corrective alternative to treating them as reasons to continue.
- **not-equivalent-to** [Satisficing](../decision/satisficing.md) — sticking with an option because it still meets a pre-set acceptance threshold is a deliberate stopping rule, not the sunk-cost fallacy; the difference is whether the forward value or the past spend justifies staying.
- **complements** [Implementation intentions](implementation-intentions.md) — pre-committed "if milestone X is missed by date Y, then we stop or re-decide" rules make the kill decision before self-justification and waste aversion are triggered.
- **complements** [Second-order thinking](../decision/second-order-thinking.md) — the legitimate reasons to honour a past commitment (reputation, credibility, relationships) are downstream consequences of quitting, and they belong in the forward comparison rather than being dismissed.

## Sources

- Roth, S., Robbert, T., & Straus, L. (2015). [On the sunk-cost effect in economic decision-making: a meta-analytic review](https://doi.org/10.1007/s40685-014-0014-8). *Business Research*, 8, 99–138. Open access, full text read. Supports the normative principle, the Arkes & Blumer definition quote, the description of Staw (1976), the utilization and progress distinction, the 98 effect sizes, the mean effects (0.569 and 0.432, Cohen's d), the moderator findings, the cited field studies (Ashraf et al. 2010; Friedman et al. 2007; a buffet study by Just & Wansink 2011 is deliberately not used here because work from that lab faced extensive retractions and its status was not checked), the Concorde description attributed to Arkes & Ayton (1999, p. 591) and the information-asymmetry critique.
- Arkes, H. R., & Ayton, P. (1999). The sunk cost and Concorde effects: Are humans less rational than lower animals? *Psychological Bulletin*, 125(5), 591–600. [doi:10.1037/0033-2909.125.5.591](https://doi.org/10.1037/0033-2909.125.5.591). **Abstract only read** (via OpenAlex). Supports the equivalence of the terms, the claim about animals and children, and the "Don't waste" overgeneralization.
- Białek, M., & Biesiada, E. (2025). [On the Low Reliability of Sunk Cost Vignettes](https://www.mdpi.com/2076-3425/15/8/808). *Brain Sciences*, 15(8), 808. Supports the reliability figures and the mention of reputation and moral signalling as possible adaptive functions.
- Arkes, H. R., & Blumer, C. (1985). The psychology of sunk cost. *Organizational Behavior and Human Decision Processes*, 35, 124–140. [doi:10.1016/0749-5978(85)90049-4](https://doi.org/10.1016/0749-5978(85)90049-4). Bibliographic record checked via Crossref; **text not read**. Its definition is cited via Roth et al. 2015.
- Staw, B. M. (1976). Knee-deep in the big muddy: a study of escalating commitment to a chosen course of action. *Organizational Behavior and Human Performance*, 16, 27–44. [doi:10.1016/0030-5073(76)90005-2](https://doi.org/10.1016/0030-5073(76)90005-2). Bibliographic record checked; **text not read**.
- Dawkins, R., & Carlisle, T. R. (1976). Parental investment, mate desertion and a fallacy. *Nature*, 262, 131–133. [doi:10.1038/262131a0](https://doi.org/10.1038/262131a0). Bibliographic record checked; **text not read**. Commonly credited as the origin of the "Concorde fallacy" usage in animal behaviour; that attribution was not verified from the text.
