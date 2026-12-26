---
id: bounded-flow
title: Bounded flow and backpressure
kind: model
domains: [engineering, systems]
aliases: [backpressure, load shedding, admission control, bounded queues, overload protection]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: rate-balance arithmetic plus practitioner guidance from Google SRE and AWS Builders' Library; one published AWS incident summary; no controlled comparison
summary: When arrivals persistently exceed capacity, backlog grows without limit, so every queue needs an explicit bound and an overflow policy (backpressure, rejection, shedding or degradation) rather than a bigger buffer.
---

# Bounded flow and backpressure

## Essence

When arrivals persistently exceed sustainable processing capacity, unfinished work accumulates. A larger queue can absorb a brief burst, but it cannot fix a sustained rate mismatch. Backpressure is feedback from a constrained receiver toward the upstream producer to limit demand; admission control, bounded queues and load shedding are complementary ways to protect a service so that the work it does accept still finishes in time to be useful.

## Origins and first principles

- **Conservation (mathematical constraint).** Work that arrives and is not finished is still somewhere: in a queue, a thread, a socket buffer or a client retry loop. If arrival rate λ exceeds service rate μ for a period T, backlog grows by about (λ − μ)·T. No buffer size changes the sign of λ − μ.
- **Useful work has a deadline (operational fact).** A response that arrives after the client gave up is wasted. AWS distinguishes *throughput* (all requests served) from *goodput* (requests served without error and fast enough to be useful); under overload, throughput can keep rising while goodput falls ([Yanacek, AWS Builders' Library](https://builder.aws.com/content/3Eun1EEyX6p2e3VYNyRLSJzLuMV/using-load-shedding-to-avoid-overload)).
- **Retries add load exactly when capacity is shortest (causal).** A failed request that is retried arrives again, so overload can feed itself.
- **Backpressure as a standard.** Reactive Streams standardises asynchronous stream processing with non-blocking backpressure so that a receiver is not forced to buffer unbounded data across an asynchronous boundary; JDK 9's `java.util.concurrent.Flow` interfaces are described as semantically equivalent ([Reactive Streams](https://www.reactive-streams.org/)).

The model is a constraint plus a control idea: the constraint is arithmetic; which overflow policy is right is an engineering judgement about the value of each unit of work.

## How it works

1. **Measure the real bottleneck.** Capacity is a resource (CPU, threads, connections, a downstream quota), not a request count. Google SRE argues queries-per-second is a poor capacity measure because request costs vary, and prefers measuring the resource directly ([Google SRE book, Handling Overload](https://sre.google/sre-book/handling-overload/)).
2. **Bound every buffer.** Queues, thread pools, in-flight requests and retry counts each get a limit. An unbounded queue just converts overload into memory pressure and latency.
3. **Choose an overflow policy per class of work** (mechanism, not a single answer):
   - *Backpressure*: slow the producer (credit/demand signals, blocking with a timeout, reducing inbound limits as backlog grows).
   - *Admission control / rejection*: fail fast with a clear "overloaded" signal while there is still capacity to say no cheaply.
   - *Load shedding by priority*: drop the least valuable work first. Google SRE describes request criticality levels (from `CRITICAL_PLUS` down to `SHEDDABLE`) where overloaded tasks reject lower criticalities sooner.
   - *Degrade*: serve a cheaper or staler answer.
   - *Persist and defer*: accept durable work but process it later (delay queues, spillover queues), accepting longer recovery.
4. **Bound retries.** Google SRE describes a per-request limit of three attempts and a per-client retry budget of about 10% of requests, which caps worst-case growth to about 1.1x instead of nearly 3x; retries happen only at the layer directly above the one that rejected. AWS shows why: three retries at each of five layers multiplies load on the bottom layer by 3^5 = 243 ([Brooker, AWS Builders' Library](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter)). Capped exponential backoff with jitter spreads synchronised retries.
5. **Watch age, not just depth.** For asynchronous systems, the age of the oldest unprocessed message shows whether consumers are falling behind; dead-letter-queue volume is useful but too late to be the only alarm ([Yanacek, Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)).

```mermaid
flowchart LR
  P[Producer] -->|demand| A{Admission check}
  A -->|accept| Q[(Bounded queue)]
  A -->|reject / shed / degrade| R[Explicit overflow response]
  Q --> W[Workers at capacity mu]
  W -->|queue age, utilisation| A
  R -->|backoff + retry budget| P
```

The arrow from workers back to admission is the balancing loop; an unbounded retry path from rejection back to the producer, without backoff or budget, turns it into a reinforcing loop.

**Worked arithmetic (illustrative, constant rates).** A producer emits 120 jobs/s while workers finish 100 jobs/s. Backlog grows by 20/s (1,200 per minute). A buffer of 1,000 that starts empty fills after 50 seconds; doubling it to 2,000 only delays overflow to 100 seconds. Real systems have bursts, variation, dependencies and timeouts; this illustrates the sign of λ − μ, not a throughput benchmark.

## Case study

**Case type:** interpretation

**Source:** [AWS, Summary of the AWS Service Event in the Northern Virginia (US-EAST-1) Region, December 2021](https://aws.amazon.com/message/12721/). AWS described the event in terms of a connection surge, retries, back-off and congestion; it did not use the "bounded flow" framing. Reading it through this model is my interpretation.

- **Situation.** On 7 December 2021 at 7:30 AM PST, an automated activity to scale capacity for a service in AWS's main network triggered unexpected behaviour in a large number of clients on the internal network. The resulting surge of connection activity overwhelmed the networking devices between the internal and main networks.
- **How the model applies.** The devices were the bottleneck (μ). Rising latency and errors caused services to make more connection attempts and retries, which added load to the same bottleneck; AWS describes this as a feedback loop producing persistent congestion. AWS states its networking clients had well-tested back-off behaviour, but a latent issue prevented them from backing off adequately in this event. In model terms, the designed backpressure path (back-off) failed, so arrival rate stayed above capacity however long the system waited.
- **Outcome.** Operators moved internal DNS traffic off the congested paths (completed 9:28 AM PST), isolated top traffic sources onto dedicated devices, disabled some heavy network-traffic services and added capacity. Congestion improved significantly by 1:34 PM PST and all network devices had recovered by 2:22 PM PST. Recovery was slowed because monitoring and deployment systems were themselves affected. Follow-ups: the triggering scaling activities were disabled, a fix for the back-off issue was scheduled, and additional network configuration was deployed to protect the devices.
- **Counterfactual (reasoning, not an AWS claim).** Every effective mitigation either reduced λ (disable traffic, isolate sources) or raised μ (add capacity); waiting alone did not help. Had back-off worked as designed, the surge would likely have been more self-limiting, but the summary gives no basis to estimate how much shorter the event would have been.

## Real-world examples

- **Multitenant queue backlog (documented).** AWS's backlog article gives an example where a 10x traffic spike left unthrottled for 30 minutes could take around 300 minutes to drain, and notes that recovering from an hour-long outage can need roughly double normal capacity for about another hour ([Yanacek](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)). Queues buy durability at the cost of recovery time.
- **Fresh-first during backlog (documented).** The same article suggests sidelining old messages to a separate queue so fresh work is served first (LIFO-like behaviour), or dropping old deltas when a later full sync will supersede them.
- **Client-side adaptive throttling (documented).** Google SRE describes clients that track requests versus accepts over two minutes and start rejecting locally once requests exceed K times accepts (K = 2 typically), so the backend does not spend capacity rejecting ([Google SRE](https://sre.google/sre-book/handling-overload/)).
- **Stream processing (documented).** Reactive Streams receivers signal demand so inter-thread queues stay bounded ([Reactive Streams](https://www.reactive-streams.org/)).
- **Hospital emergency triage (illustrative analogy).** Triage is priority shedding of attention. The analogy breaks because patients cannot be "rejected" and told to retry later; the overflow policy must be divert or wait, never drop.
- **Personal task intake (illustrative analogy).** Accepting every request into a to-do list is an unbounded queue: the list grows, items age past usefulness, and the oldest commitments silently fail. The analogy breaks because people re-prioritise implicitly in ways a FIFO queue does not.

## When to use it

Recognition cues, in the words engineers actually use:

- "Latency is fine at normal load but p99 goes vertical during peaks." "Memory keeps climbing until the process gets OOM-killed."
- "The queue depth / consumer lag keeps growing and never drains." "How big should this buffer be?"
- "Our dependency slowed down and now we're timing out and retrying, and it's getting worse."
- "We recovered from the outage but it took hours to work through the backlog."
- "Should I add more workers, a bigger queue, or rate limiting?" "How many retries should the client do?"
- "One noisy customer is starving everyone else." "Should we put a queue in front of this service?"
- Designing producer/consumer pipelines, streaming systems, async job processors, API gateways, connection pools or agent loops that fan out tool calls.
- Necessary condition: there is a finite resource and a demand rate that can exceed it, at least in bursts. Before adding workers, measure arrival rate, service capacity, queue age, resource limits and the actual bottleneck.

**Not when:**

- Demand is reliably and comfortably below capacity with no burst or dependency risk; a simple buffer suffices.
- The work must never be dropped and can wait arbitrarily (some batch reconciliation); then the problem is durable storage and recovery time, not shedding.
- The bottleneck is correctness (duplicates, lost updates), not capacity; see idempotency and invariants instead.

## Common mistakes

- **Treating a bigger queue as a capacity fix.** It only delays overflow and lengthens latency and recovery.
- **Measuring QPS instead of the constrained resource,** so the limit is wrong for expensive requests.
- **Retrying at every layer,** multiplying load geometrically (3^5 = 243 in the AWS example).
- **Retries without backoff, jitter or a budget,** producing synchronised waves.
- **Shedding late,** after work has already been spent; rejection must be cheap and early to protect goodput.
- **Silently dropping critical durable work** (orders, payments) instead of persisting it or returning an explicit error the caller can act on. Make the overflow policy explicit: wait within limits, reject, shed, degrade or persist reliably.
- **Looking only at server-side latency.** Fast rejections can make median latency look good while availability falls; AWS recommends measuring client-side and excluding fast failures from latency metrics.
- **Conflicting control loops.** AWS notes load shedding can stop reactive autoscaling from triggering if both key on the same CPU threshold.

## Try it now

**Prompt (about 10 minutes, paper or spreadsheet).** A service handles 100 req/s. Traffic rises to 120 req/s for 2 minutes, then returns to 80 req/s. Clients time out after 2 s and retry up to 3 times immediately.

1. With an unbounded FIFO queue and no retries, compute the backlog at the end of the spike and how long it takes to drain once arrivals fall to 80 req/s.
2. Compute the queue wait at the end of the spike (backlog ÷ 100 req/s). Is it above the 2 s timeout? If so, which queued requests are already useless?
3. Add the retries: what happens to the effective arrival rate once waits exceed 2 s?
4. Pick a queue bound and an overflow policy (reject, shed by priority, or serve fresh work first) and say why. Then say when scaling capacity or reducing incoming work would be the better fix.

**How to check.** Backlog = 20 req/s × 120 s = 2,400. Drain rate = 100 − 80 = 20 req/s, so about 120 s to drain. Queue wait ≈ 2,400 ÷ 100 = 24 s, far above the 2 s timeout, so almost everything queued is served after its client gave up (goodput near zero), and each timed-out request can come back up to 3 more times. A good answer bounds the queue to roughly what can be served within the timeout (about 200 requests at 100 req/s) and rejects the rest early with a "back off" signal. Test the design with a full queue, a slow downstream, retries and recovery.

**Changed case.** Now the work is durable order submissions that must never be lost and have no client deadline. Which policy changes? (Expected: persist and defer instead of shedding; alarm on age of oldest message; plan recovery capacity.)

## Limits and counterexamples

- **Steady-rate arithmetic is a sketch.** Real arrivals are bursty and service times vary, so queues build even when average utilisation is below 100%. Load test past the breaking point, as AWS recommends, rather than relying on the formula.
- **Backpressure needs a producer that can slow down.** Human users, external webhooks and sensors often cannot; then only rejection, shedding or durable buffering remain.
- **Shedding is not free.** Rejecting costs CPU too; AWS notes goodput eventually falls even with shedding.
- **Running near the rejection point reduces headroom** for failures such as losing an availability zone.
- **Isolation can matter more than limits.** If one tenant causes overload, per-tenant limits or shuffle sharding fix fairness where a single global bound would hurt everyone.
- **When the cause is a design defect** (an N+1 query, a hot key), adding limits treats the symptom; fix the work itself.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Sustained λ > μ causes unbounded backlog regardless of buffer size | Mathematical constraint (conservation) | Exact under steady rates; with variability, queues grow even below saturation |
| Retry budgets and single-layer retries limit amplification | Practitioner guidance from Google SRE and AWS, with worked arithmetic (3^5 = 243; ~1.1x with 10% budget) | Large-scale operator experience, not controlled studies; budget values are examples, not universal constants |
| Throughput can rise while goodput falls under overload | AWS Builders' Library practitioner article | Mechanism (timeouts, contention) is well argued; the article gives few quantitative benchmarks |
| Backlogs lengthen recovery (10x spike for 30 min ≈ 300 min to drain) | AWS worked example | Depends on spare capacity during recovery; illustrative, not measured |
| The December 2021 event was a failure of backpressure | Interpretation of an official incident summary | AWS's own framing is retries and back-off; the model mapping is mine |
| Hospital and personal-task examples | Illustrative analogy only | Not evidence |

## Connections

- **specializes** [Feedback loops](../systems/feedback-loops.md) — backpressure is a balancing loop from receiver to producer; unbudgeted retries turn overload into a reinforcing loop, as in the AWS 2021 congestion.
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — every unit of capacity spent on doomed or low-priority work is unavailable for goodput, which is why shedding by criticality is a value decision.
- **analogous-to** [Diversification and shared exposure](../finance/diversification.md) — shuffle sharding and per-tenant isolation limit correlated blast radius like spreading holdings; the analogy breaks because shards can share hidden dependencies (hosts, networks) that engineers can inspect and redesign.
- **applies-in** [Technology and Feature Judgment](technology-selection.md) — when deciding to add a queue, remember it absorbs bursts but cannot fix sustained mismatch and lengthens recovery after outages.

## Sources

- Google (2016). [Site Reliability Engineering, chapter "Handling Overload"](https://sre.google/sre-book/handling-overload/). Resource-based capacity, per-customer limits, client-side adaptive throttling, criticality, retry budgets (3 attempts, 10% ratio), retry only at the layer above the rejecting one, degraded responses.
- David Yanacek, AWS Builders' Library (2019). [Using load shedding to avoid overload](https://builder.aws.com/content/3Eun1EEyX6p2e3VYNyRLSJzLuMV/using-load-shedding-to-avoid-overload). Throughput vs goodput, wasted work after client timeouts, early rejection, prioritisation, measurement pitfalls, autoscaling interaction.
- David Yanacek, AWS Builders' Library (2019). [Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs). Backlogs lengthen recovery, queue age metrics, LIFO-like sidelining, shuffle sharding, backpressure by reducing inbound limits.
- Marc Brooker, AWS Builders' Library (2019). [Timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter). Retry amplification (243x across five layers), single-layer retries, token-bucket retry limits, capped backoff with jitter.
- AWS (2021). [Summary of the AWS Service Event in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/12721/). Case study facts: connection surge, retries sustaining congestion, latent back-off issue, timeline and remediations.
- Reactive Streams initiative. [reactive-streams.org](https://www.reactive-streams.org/). Non-blocking backpressure across asynchronous boundaries keeps inter-thread queues bounded; JDK 9 Flow equivalence.
- The 120/100 jobs/s example and the Try-it-now exercise are original, derived from a simplified rate balance.
