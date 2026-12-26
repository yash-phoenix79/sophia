---
id: second-order-thinking
title: Second-order thinking
kind: method
domains: [decision-making, systems, economics, policy, engineering, finance, health]
aliases: [and then what, consequences of consequences, unintended consequences, unanticipated consequences, downstream effects, knock-on effects, ripple effects, behavioral response]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual method grounded in Merton's 1936 analysis of unanticipated consequences; documented policy evaluations show behavioral responses cancelling intended effects, but no study measures whether the habit itself improves decisions
summary: Before acting, ask "and then what?" by tracing how people, systems and markets will react to the first effect over time, because those later reactions can outweigh or reverse the result you intended.
---

# Second-order thinking

## Essence

A first-order effect is the direct, intended result of an action. Second-order effects are what happens next: how people, systems and prices react to the first effect, and what those reactions cause in turn. Second-order thinking asks "and then what?" several times, over a longer time horizon, before deciding.

## Origins and first principles

- **Sociology.** Robert K. Merton's 1936 paper "The Unanticipated Consequences of Purposive Social Action" is the classic analysis ([Merton, 1936](https://doi.org/10.2307/2084615)). Reading the paper, he names factors that limit our ability to foresee consequences: **ignorance** (lack of knowledge, including the many details needed for even rough prediction); **error** (for example, assuming that actions that worked before will work again in changed conditions); the **"imperious immediacy of interest"**, where concern with the foreseen immediate result crowds out thought about other results of the same act; **basic values**, where a felt duty to act stops people from considering further consequences; and public predictions that change the course they predicted. He also notes that unforeseen consequences are not always undesirable.
- **Why it happens (first principles).** Three primitives produce second-order effects. (1) **Agents adapt:** people and organizations respond to changed payoffs. (2) **Systems are coupled:** a change in one part shifts load, cost or behavior to other parts. (3) **Effects have delays:** some reactions take weeks or years, so they are missing from the first measurement.
- **Popularization.** Farnam Street (Shane Parrish) popularizes the term "second-order thinking". It is a discovery source here, not evidence.
- **What kind of claim this is.** The method is a normative thinking habit. The observation it rests on, that purposive actions often have unanticipated consequences, is supported by case evidence and sociological analysis, not by a single law.

## How it works

Procedure (conceptual):

1. **State the action and its intended first-order effect.** "Add a retry to every client call so transient errors disappear."
2. **List who or what reacts.** Users, competitors, employees, other services, prices, regulators, your own future self.
3. **Ask how each one adapts.** What is now cheaper, more expensive, more rewarded or less visible for them?
4. **Follow each reaction one step further,** over at least two time horizons (for example, next week and next year).
5. **Compare the net result.** Does any later effect cancel or reverse the intended effect? If so, change the design, add a limit, or run a small test first.

```mermaid
flowchart LR
  A["Action"] --> F["First-order effect (intended)"]
  F --> R1["Agents adapt to new payoffs"]
  F --> R2["Load or cost shifts elsewhere"]
  R1 --> S["Second-order effects"]
  R2 --> S
  S --> N{"Net effect still positive?"}
  N -- no --> D["Redesign, limit, or test small"]
  N -- yes --> G["Proceed and measure later effects"]
```

The method is closely related to feedback-loop analysis: some second-order effects come back and change the original cause. Not all do. A one-way shift of load to another team is second-order without being a loop.

## Case study (interpretation)

**Case type:** interpretation. Policymakers in Mexico City did not describe their decision in terms of "second-order thinking"; this applies the idea to a documented policy evaluation.

**Situation.** In 1989, Mexico City introduced *Hoy No Circula*, a program that bans most drivers from using their vehicles one weekday per week, chosen by the last digit of the license plate. The first-order logic: fewer cars on the road each day, so less pollution.

**What happened.** Lucas Davis measured the effect using high-frequency data from air-quality monitoring stations. The abstract reports that, across pollutants and specifications, there is no evidence that the restrictions improved air quality. Evidence from other sources indicates that the restrictions led to more vehicles in circulation and a shift toward high-emissions vehicles ([Davis, 2008](https://doi.org/10.1086/529398); abstract only). A later study of the program's expansion to Saturdays found almost no effect on eight major pollutants, in contrast to an earlier prediction of a fall of more than 15% in Saturday vehicle emissions. It found no evidence that the expansion moved drivers to subway, bus or light rail ([Davis, 2017](https://doi.org/10.1038/srep41652); abstract only).

**How the model applies.** The first-order prediction assumed that drivers would simply drive less. The second-order question, "how will households adapt to a one-day ban?", points to the adaptation the evidence suggests: obtaining another vehicle, often a high-emissions one ([Davis 2008](https://doi.org/10.1086/529398), abstract), so that some car is always allowed.

**Counterfactual.** A policy designed with that reaction in mind might have targeted emissions per vehicle, or the cost of driving, rather than access on certain days. Whether such alternatives would have worked better in Mexico City is not shown by these papers.

## Real-world examples

- **Engineering (illustrative):** adding automatic retries makes single requests more reliable (first order). During an outage, every client retries at once and multiplies the load on the struggling service (second order), which can turn a short failure into a long one. Where it breaks: with backoff, jitter and retry budgets, the second-order effect can be small; the point is to ask, not to ban retries.
- **Engineering, team level (illustrative):** a rule that every bug must be fixed within 48 hours speeds up fixes (first order). Then people log fewer bugs, or split them into tiny tickets (second order). Where it breaks: if logging is automated, the gaming route is closed.
- **Finance (illustrative):** a very low interest rate on a promotional loan makes a purchase affordable now (first order). Later, the rate resets, or the buyer takes on more debt because the monthly payment felt small (second order). Where it breaks: a buyer with a clear repayment plan and stable income may face no second-order cost. This is general education, not personal advice; consult a qualified, regulated adviser for individual decisions.
- **Health (illustrative):** a medicine that relieves a symptom quickly is welcome (first order). Then ask: does relief lead people to stop a longer treatment early, or does frequent use carry its own risks? Where it breaks: many treatments have no important second-order effects. Decisions about specific medicines belong with qualified clinicians.
- **Management (illustrative):** paying a team bonus for meeting a single metric raises that metric (first order) and can draw effort away from everything unmeasured (second order).

## When to use it

- "This fix is obvious. Why has nobody done it already?"
- "If we change this rule, how will people work around it?"
- "It worked in the pilot. Will it still work when everyone does it?"
- "The metric improved, so why do things feel worse?"
- "What happens next quarter, not just next week?"
- "Who pays for this change, even if it is not us?"
- Symptoms: a decision that affects people who can adapt; a change that shifts load or cost to another team, system or market; a fix with an immediate visible benefit and diffuse, delayed costs; a policy that depends on people not changing their behavior.
- Necessary conditions: you have some knowledge of how the affected actors or systems respond, and enough time to think one or two steps ahead.
- **Not when:** the action is small, cheap and easy to reverse, so testing beats predicting; or you are in an emergency that needs the first-order effect now (stop the bleeding, roll back the deploy). Then think about second-order effects afterwards.

## Common mistakes

- **Endless chains.** Speculating ten steps ahead with no evidence. After two or three steps, uncertainty usually dominates; switch to a small test and measure.
- **Only negative effects.** Merton notes that unforeseen consequences are not always undesirable. Second-order effects can also help, for example a safety feature that raises user trust.
- **Assuming fixed behavior.** Treating people, competitors or other services as if they will not react to your change.
- **Ignoring time.** Measuring right after the change and declaring success before the slower reactions arrive.
- **Using it to block all action.** Every action has some second-order effect. The question is whether they change the net result enough to matter.

## Try it now

About 10–15 minutes.

1. Pick a change you are about to make or propose: a rule, a feature, a price, a habit.
2. Write the intended first-order effect in one line.
3. List at least four actors or systems that will notice the change.
4. For each one, write how they could adapt, and what that adaptation causes one step later.
5. Mark any second-order effect that could cancel or reverse the first-order effect.
6. Choose one: change the design, add a limit, or define a small test and the measurement that would show the reaction.

**How to check:** a good answer names at least one adaptation that is specific (who does what differently) and one measurement that would detect it in the first month. If every effect you wrote is "people will be happy" or "it might be bad", you have not yet traced a mechanism.

**Changed case:** redo step 4 for the time horizon of one year instead of one month. Note which effects appear only at the longer horizon. Those are the ones most often missed in a launch review.

## Limits and counterexamples

- **Prediction is hard.** Merton stresses that many consequences are beyond reach because they depend on many details and on chance. Second-order thinking reduces surprises; it does not remove them.
- **Analysis paralysis.** In fast-moving situations, a cheap experiment shows the real reactions faster than reasoning does.
- **Overconfidence in a story.** A clever second-order story can be just as wrong as the naive first-order one. Ask for evidence of the reaction, such as a pilot, a past case or data.
- **Apocryphal examples.** Popular stories, such as the "cobra effect" bounty said to have happened in colonial India, are usually repeated without a cited historical source; I did not verify it. Prefer documented cases such as the policy evaluation above.
- **Specialist domains.** For public health, financial and safety decisions, formal modeling and qualified experts beat informal chains of reasoning.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Purposive actions often have unanticipated consequences, for identifiable reasons (ignorance, error, immediacy of interest, basic values, self-altering predictions) | Classic sociological analysis (Merton, 1936; full text read) | Conceptual, not a measured rate. Merton warns that causal attribution of consequences is itself hard. |
| Mexico City's one-day driving ban did not measurably improve air quality and was followed by more and dirtier vehicles | Econometric evaluation (Davis, 2008; abstract only) | Observational data. The vehicle-fleet evidence comes from "additional sources", details not read here. |
| The Saturday expansion had almost no effect on eight pollutants and no measured shift to public transport | Econometric evaluation (Davis, 2017; abstract only) | One city and one policy design. Results may not transfer to other restriction designs. |
| Practising second-order thinking improves decision outcomes | No direct study opened | Plausible method; treat as unmeasured. |

## Connections

- **complements** [Feedback loops](../systems/feedback-loops.md) — loop analysis supplies the mechanism when a later effect returns to change its own cause, while second-order thinking is the habit of asking about later effects at all, including one-way shifts that never loop back.
- **complements** [Incentives](../economics/incentives.md) — the most common second-order effect is people adapting to the new payoffs a decision creates, as when a driving ban made a second car worth buying.
- **not-equivalent-to** [Goodhart's law](../systems/goodhart-law.md) — Goodhart's law describes one specific second-order effect, a measure losing meaning once it becomes a target, whereas second-order thinking covers every downstream reaction, good or bad.
- **contrasts** [Satisficing](satisficing.md) — tracing consequences further costs time and grows less reliable at each step, so for cheap and reversible actions a good-enough choice plus measurement beats deeper prediction.
- **applies-in** [Bounded flow and backpressure](../engineering/bounded-flow.md) — raising limits, adding retries or removing a queue bound helps the first caller but shifts load downstream, the classic second-order failure in distributed systems.

## Sources

- Merton, R. K. (1936). The unanticipated consequences of purposive social action. *American Sociological Review*, 1(6), 894–904. [doi:10.2307/2084615](https://doi.org/10.2307/2084615). Full text read from a [scanned copy](https://www.d.umn.edu/cla/faculty/jhamlin/4111/Readings/MertonSocialAction.pdf). Supports the factors listed above, the point that unforeseen results are not always undesirable, and the difficulty of causal attribution.
- Davis, L. W. (2008). The effect of driving restrictions on air quality in Mexico City. *Journal of Political Economy*, 116(1), 38–81. [doi:10.1086/529398](https://doi.org/10.1086/529398). **Abstract only** (via OpenAlex). Supports the program description, the null effect on air quality and the reported increase in vehicles and shift toward high-emissions vehicles.
- Davis, L. W. (2017). Saturday driving restrictions fail to improve air quality in Mexico City. *Scientific Reports*, 7, 41652. [doi:10.1038/srep41652](https://doi.org/10.1038/srep41652). **Abstract only** (via Crossref). Supports the Saturday-expansion findings and the earlier prediction of a 15%+ decrease.
- Farnam Street / Shane Parrish: discovery source for the term only. No content, examples or structure were taken from them.
