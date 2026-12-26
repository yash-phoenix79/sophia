---
id: base-rates
title: Base rates and conditional probability
kind: mental-model
domains: [probability, decision-making]
status: starter-reviewed
reviewed: 2026-12-26
evidence: source-screened original synthesis; not user-validated
---

# Base rates and conditional probability

## Essence and mechanism
A signal's meaning depends on how frequently the underlying event occurs as well as the signal's conditional behavior. Bayes' rule relates P(event given signal) to P(signal given event), the prior probability, and overall signal probability. The inverse conditional is not generally the same as the forward conditional.

## Recognition and application
Use when assessing alarms, forecasts, screening or evidence of a rare event. Start with an appropriate reference class, define the two conditional signal rates, and use natural frequency counts when helpful. If rates are unknown, report uncertainty and vary assumptions rather than invent a precise posterior.

## Worked example and boundary
Of 1,000 fabricated messages, 10 contain a true defect. A detector flags 9 of those 10, and 99 of the 990 non-defective messages. Among 108 alerts, only 9 indicate true defects: about 8.3%. The detector's 90% sensitivity is not a 90% probability that an alert is real. The example assumes fixed rates and counts; real distributions can shift, and reference classes can be contested.

## Practice
Repeat the calculation for 100 true defects among 1,000 messages with sensitivity 90% and false-positive rate 10%. Explain both a probability result and the conditions required to trust it.

## Connections
- [Working Backwards](../product/working-backwards.md) — challenge anecdotes and uncertain demand.
- [Diversification](../finance/diversification.md) — exposure and uncertainty matter; probability alone does not settle a risk decision.

## Sources
- [Penn State STAT 414, Lesson 6, Bayes' Theorem](https://online.stat.psu.edu/stat414/Lesson06): conditional-probability reversal and partitions. The detector example is synthetic arithmetic, not performance evidence.
