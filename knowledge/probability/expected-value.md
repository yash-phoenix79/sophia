---
id: expected-value
title: Expected value
kind: formal-model
domains: [probability, decision-making, finance, engineering, health]
aliases: [expectation, mathematical expectation, expected return, probability-weighted average, EV, St Petersburg paradox]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: mathematical definition (textbook); classic paradox and its utility-based responses documented in the history of probability; ergodicity critique is newer and partly preprint-stage
summary: Expected value is the probability-weighted average of a quantity's possible outcomes; it is the right yardstick for many small, repeatable, independent bets, but not for one-shot decisions, ruin-prone choices or compounding wealth, where utility, tails and the time path matter.
---

# Expected value

## Essence

Multiply each possible outcome by its probability and add them up. The result, the expected value, is the long-run average per trial if the same situation could be repeated many times under the same conditions. It is not the outcome you should expect on any single trial, and it is not the same as how much the result is worth to you.

## Origins and first principles

This is a mathematical definition, not an empirical claim. For a discrete random variable X, the expected value is μ = Σ x·P(x). OpenStax *Introductory Statistics 2e* (section 4.2) calls it the long-term average of a probability experiment, connecting it to the law of large numbers. As the number of trials grows, observed relative frequencies approach the theoretical probabilities.

The idea's main limitation has been debated since early probability theory. In a letter dated 9 September 1713, Nicolaus Bernoulli posed a problem to Pierre Rémond de Montmort. In its standard coin form, the game pays 2ⁿ if the first head appears on toss n. Each term contributes 2ⁿ × (1/2ⁿ) = 1, so the expected payout is infinite. Still, almost nobody would pay much to play. Gabriel Cramer (1728) and Daniel Bernoulli (1738) answered that people value money by its usefulness, not its amount. Bernoulli proposed the logarithm of wealth, which makes the expected *utility* finite ([Stanford Encyclopedia of Philosophy, "The St. Petersburg Paradox"](https://plato.stanford.edu/entries/paradox-stpetersburg/)).

Primitives:

- **Outcomes** in a measurable unit (money, hours, lives, incidents).
- **Probabilities** that sum to 1 over a complete set of outcomes.
- **Independence and repetition.** The long-run reading needs many comparable trials.

## How it works

Mechanism (mathematical identity): EV = Σ outcomeᵢ × probabilityᵢ. Three distinctions do most of the practical work.

1. **Expected value versus typical outcome.** A lottery-like payoff can have a positive mean while the median trial loses. Look at the whole distribution, not just its centre.
2. **Expected value versus expected utility.** If the tenth thousand of dollars means less to you than the first, maximize the expected value of a concave utility (Bernoulli's log is one choice), not raw money.
3. **Ensemble average versus time average.** When the stake is your accumulated wealth and results multiply, the average across many parallel players can grow while almost every individual's wealth path shrinks.

Worked arithmetic for point 3 (synthetic numbers). Each round, a coin flip multiplies your wealth by 1.5 or by 0.6.

- Expected multiplier per round: 0.5 × 1.5 + 0.5 × 0.6 = 1.05, so the mean wealth grows 5% per round.
- Typical (geometric) multiplier per round: √(1.5 × 0.6) = √0.9 ≈ 0.949, so a typical path shrinks about 5% per round.

Kelly (1956) made this point in a gambling setting. Betting everything on each favourable bet "would maximize the expected value of his capital," yet over many bets the gambler "would be broke with probability one if he continued indefinitely." He maximized the long-run growth rate (expected log wealth) instead. At even odds, that means betting the fraction q − p of capital, where q is the probability of winning and p the probability of losing ([Kelly 1956](https://www.princeton.edu/~wbialek/rome/refs/kelly_56.pdf)). Peters and Adamou call the general condition non-ergodicity, where the expectation value and the time average differ. They argue that matching utility to the wealth dynamics (linear for additive, logarithmic for multiplicative) recovers growth-optimal choices ([arXiv:1801.03680](https://arxiv.org/abs/1801.03680), preprint).

```mermaid
flowchart TD
  Q["Is the decision repeated many times, small relative to your resources, and independent?"] -->|yes| EV["Rank options by expected value"]
  Q -->|no| R["Can one bad outcome end the game (ruin, death, firm failure)?"]
  R -->|yes| S["Cap exposure first; then compare expected utility or growth rate"]
  R -->|no| U["Use expected utility and look at the distribution (median, tails)"]
```

## Case study (documented)

**Case type:** documented

**Situation.** The St Petersburg game, posed by Nicolaus Bernoulli in 1713 and later given its coin form, offers an infinite expected payout. Expected-value reasoning says a player should pay any finite entry fee, but intuition and practice say the game is worth a modest sum ([SEP](https://plato.stanford.edu/entries/paradox-stpetersburg/)).

**How the model applied.** The paradox shows the gap between expected value and the value of a gamble to a person. Cramer's 1728 reply argued that beyond a large amount, extra money adds little for a sensible person. He proposed a concave "moral value" such as the square root of money. Daniel Bernoulli's 1738 paper proposed the logarithm. Under either function the large but very unlikely prizes contribute little, and the expected utility is finite.

**Outcome.** The episode is the standard origin story for expected-utility theory. The SEP entry also records later objections. One is that no real bank can promise arbitrarily large prizes. Another is that a utility fix can be defeated by redesigning the payoffs. The debate continues in philosophy.

**Counterfactual.** A decision rule based only on expected value would sell the house to buy one ticket. A rule that adds a concave utility, a cap on exposure and a check of what one play typically pays declines the game at a high price. No historical player outcome is claimed here. The case is a thought experiment.

## Real-world examples

- **Engineering (illustrative):** Expected annual cost of an outage equals probability times impact, summed over failure modes. It is a good way to rank many small, independent reliability fixes. It breaks for correlated, catastrophic failures, such as a region-wide outage or data loss. There, one event can exceed any expected-cost budget, so set hard limits on exposure (backups, blast-radius limits) regardless of the EV ranking.
- **Finance (illustrative, not advice):** A fund's average annual return is an arithmetic expectation. What an investor compounds is closer to the geometric mean, which is lower when returns vary. Kelly's analysis shows that leverage that maximizes expected wealth can drive typical wealth toward zero. The analogy breaks when the true probabilities are unknown, which is the usual case for investments, and estimation error argues for smaller bets than formulas suggest. Individual decisions are better made with a qualified adviser.
- **Health (illustrative, not advice):** The expected benefit of a treatment depends on the absolute change in risk multiplied by how much the outcome matters, minus the expected harms. A relative risk reduction alone cannot enter the sum without the baseline risk. The analogy breaks for an individual patient: one person lives one outcome, so values and the shape of the risks (a small chance of severe harm) matter beyond the average. A clinician is the right partner for individual decisions.
- **Product and operations (illustrative):** For an A/B test portfolio with many small, independent bets, expected uplift is a sound ranking metric. For a single bet-the-company launch, it is not.

## When to use it

- "Which of these options is better on average?" You face many similar, independent choices, each small relative to your budget, such as pricing tests, bug-fix triage or routine insurance claims.
- "Is this bet worth taking at this price?" There is a known or estimable set of outcomes and probabilities.
- "How do I compare a likely small gain to an unlikely large loss?" Use EV to put them in the same unit, then check the tail separately.
- Necessary conditions: outcomes in a common unit, probabilities you can defend (usually from base rates), and either repetition or a utility function that reflects your attitude to risk.
- **Not when:** one outcome can ruin you or cannot be reversed. Not when wealth compounds and you are betting a fraction of it each round (use growth rate or expected log). Not when the probabilities are guesses dressed as data. Not when a heavy tail dominates (the mean may be undefined or unstable).

## Common mistakes

- Treating the expected value as the expected outcome. A 50/50 bet between 0 and 100 never pays 50.
- Ignoring ruin. A positive-EV bet repeated with all your capital eventually wipes you out, as Kelly showed.
- Confusing the arithmetic mean return with the compounded return.
- Using precise probabilities with no reference class behind them. The EV inherits all the error.
- Leaving out costs and outcomes that are hard to count, such as time, reputation and option value.
- Applying expected *money* when the decision maker's utility is clearly concave. Insurance can be rational for a risk-averse person despite its negative expected money value, because it trades a small certain loss for protection against a ruinous one (standard expected-utility reasoning; illustrative, not sourced here).

## Try it now

Under 15 minutes.

1. Pick a real decision with uncertain payoffs: a feature bet, an extended warranty, a side project.
2. List three to five outcomes with a value each (money or hours) and a probability, so the probabilities sum to 1. Write where each probability comes from.
3. Compute the EV. Then write down the median outcome and the worst outcome.
4. Ask: "If the worst outcome happened, could I continue?" and "Will I face this choice many times?"

**Check:** your probabilities sum to 1, and each has a stated source. If the decision flips when you move the least certain probability by ±10 percentage points, your EV is not robust. Report a range instead.

**Changed case:** redo step 3 as if this were your entire savings and the outcome multiplied it. Compute the geometric mean multiplier as well as the arithmetic one, and see whether the ranking changes.

## Limits and counterexamples

- **Non-repeatable and ruinous choices.** The long-run-average justification disappears when there is no long run.
- **Undefined or exploding means.** St Petersburg-type payoffs, and heavy-tailed losses such as pandemics or financial crises, can make the sample mean unstable, so an "expected" figure from past data misleads.
- **Probability ambiguity.** When probabilities are unknown rather than risky, an EV built on invented numbers gives false precision. Use scenario ranges, robustness checks or a margin of safety instead.
- **Values that do not trade off.** Some outcomes, such as lives or rights, may not be reducible to one unit, and a weighted sum can hide ethical choices.
- **Model error in Kelly-type sizing.** Full Kelly assumes the probabilities are known. If you overestimate your edge, the formula tells you to bet too much. Practitioners are often said to bet a fraction of the Kelly amount; that practice was not verified against a primary study here.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| EV is Σ x·P(x), the long-run average per trial | Mathematical definition; textbook (OpenStax) | Long-run reading needs repeated, comparable trials. |
| St Petersburg game has infinite EV; Cramer and D. Bernoulli proposed concave utility | History of mathematics, summarized by SEP | Many later resolutions exist; none is universally accepted. |
| Betting everything maximizes expected capital yet leads to ruin with probability one; log-optimal betting maximizes long-run growth | Mathematical result in Kelly (1956), primary source read | Assumes known probabilities and an indefinitely repeated game. Samuelson-style critiques say log utility is not right for everyone (not verified from primary sources here). |
| Expectation and time average diverge in non-ergodic (multiplicative) dynamics | Mathematical argument; Peters & Adamou preprint (abstract read only) | Ergodicity economics is contested within economics; this note uses only the uncontested arithmetic. |

## Connections

- **complements** [Base rates and conditional probability](../decision/base-rates.md) — an expected value is only as good as its probabilities, and the defensible source for them is usually a reference-class base rate updated by evidence.
- **not-equivalent-to** [Compounding and real purchasing power](../finance/compounding-real-value.md) — the arithmetic expected return is not the compounded growth an investor experiences; volatility pulls the geometric rate below the mean.
- **contrasts** [Margin of safety](../risk/margin-of-safety.md) — EV ranks options by their weighted average, while a margin of safety caps exposure so that estimation error or a tail event cannot ruin you; use the buffer first when ruin is possible.
- **limits** [Diversification and shared exposure](../finance/diversification.md) — spreading holdings leaves the expected return of the mix a weighted average but changes the spread of outcomes, showing why the mean alone cannot settle a risk decision.
- **contrasts** [Satisficing](../decision/satisficing.md) — maximizing EV needs a full list of outcomes and probabilities, whereas satisficing sets an acceptance threshold when that search is too costly or the probabilities are unknowable.
- **applies-in** [Absolute versus relative risk](../health/absolute-vs-relative-risk.md) — an expected benefit needs the absolute change in risk times the outcome's value; a relative reduction cannot enter the sum without the baseline.

## Sources

- Illowsky, B., & Dean, S. (OpenStax). [*Introductory Statistics 2e*, section 4.2: Mean or Expected Value and Standard Deviation](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation). Supports the definition μ = Σ x·P(x), the long-term-average reading and the link to the law of large numbers.
- Stanford Encyclopedia of Philosophy. [The St. Petersburg Paradox](https://plato.stanford.edu/entries/paradox-stpetersburg/). Supports the 1713 origin in Nicolaus Bernoulli's letter to Montmort, the infinite expectation, Cramer's 1728 and Daniel Bernoulli's 1738 concave-utility responses, and later objections about finite banks.
- Kelly, J. L., Jr. (1956). [A New Interpretation of Information Rate](https://www.princeton.edu/~wbialek/rome/refs/kelly_56.pdf). *Bell System Technical Journal*, 35(4), 917–926. Primary source read. Supports the quoted statements that betting everything maximizes expected capital but leads to ruin with probability one, and the log-growth-optimal fraction at even odds.
- Peters, O., & Adamou, A. (2018). [The time interpretation of expected utility theory](https://arxiv.org/abs/1801.03680). arXiv:1801.03680, preprint. **Abstract only read.** Supports the claim that expectation values and time averages diverge in non-ergodic systems, and that linear and log utility match additive and multiplicative dynamics.
