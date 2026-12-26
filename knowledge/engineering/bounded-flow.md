---
id: bounded-flow
title: Bounded flow and backpressure
kind: model
domains: [engineering, systems]
status: starter-reviewed
reviewed: 2026-12-26
evidence: source-screened original synthesis; not user-validated
---

# Bounded flow and backpressure

## Essence and mechanism
When arrivals persistently exceed sustainable processing capacity, unfinished work accumulates. A larger queue can absorb a brief burst, but cannot fix a sustained rate mismatch. Backpressure is feedback from a constrained receiver toward the upstream producer to limit demand. Admission control, bounded queues and load shedding are complementary ways to protect a service.

## Recognition and application
Look for growing backlog, high tail latency, retries, memory pressure or unfinished work. Measure rate, service capacity, queue age, resource limits and the bottleneck before adding workers. Make the overflow policy explicit: wait within limits, reject, shed, degrade or persist reliably as appropriate. Critical durable work must not be silently dropped.

## Worked example and boundary
A producer emits 120 jobs/s while workers finish 100 jobs/s. Under steady assumptions, backlog grows by 20/s (1,200 per minute). A buffer of 1,000 starts empty and fills after 50 seconds. Doubling it delays rather than prevents overload. Real systems have bursts, variation, dependencies and timeouts; the constant-rate estimate is an illustration, not a throughput benchmark.

## Practice
Choose a bounded admission/retry policy for these rates. Test full queues, downstream delay, retries and recovery. Explain when scaling capacity or reducing incoming work is preferable.

## Connections
- [Idempotency](idempotency.md) — safe retries still consume capacity.
- [Invariants](invariants.md) — bounded queues have explicit resource constraints.
- [Opportunity cost](../decision/opportunity-cost.md) — processing one task consumes scarce capacity.

## Sources
- [Reactive Streams](https://www.reactive-streams.org/): coordination across asynchronous boundaries with nonblocking backpressure.
- [Google SRE, Handling Overload](https://sre.google/sre-book/handling-overload/): resource saturation, throttling and degraded responses. Numeric example is derived from a simplified rate balance.
