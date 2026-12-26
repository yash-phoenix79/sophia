---
id: littles-law
title: Little's Law
kind: formal-model
domains: [engineering, operations, queueing, health, product]
aliases: [L = λW, L equals lambda W, WIP = throughput × cycle time, Littles law, queue length formula, work in progress law]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: proven theorem (Little 1961; sample-path proofs); exact over any finite window with consistent counting; practical value shown in field cases reported by Little 2011
summary: Average number of items in a system equals their average arrival (or throughput) rate times their average time in the system, so knowing any two of work in progress, throughput and wait time fixes the third.
---

# Little's Law

## Essence

L = λW. The average number of items inside a system (L) equals the average rate at which they arrive (λ) multiplied by the average time each spends inside (W). It holds for queues, warehouses, hospital wards, thread pools and to-do lists alike, and it does not care how arrivals are distributed or in what order items are served.

## Origins and first principles

- **Origin.** John D. C. Little published "A Proof for the Queuing Formula: L = λW" in *Operations Research* 9(3):383–387, June 1961 (metadata confirmed via Crossref; original not read). On its 50th anniversary he wrote a retrospective covering theory and practice ([Little 2011](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf), read in full).
- **Why it is true (mathematical).** Plot the number of items in the system, n(t), over an observation window [0, T]. Let A be the area under the curve (item-hours). Then L = A/T (average number present), λ = N/T (arrivals per hour) and W = A/N (average hours per item). Multiply: λW = (N/T)(A/N) = A/T = L. Little's own physical explanation: an item in the queue is counted and is accumulating waiting time at the same moment, so the same area is counted twice.
- **Assumptions.** For a window that starts and ends empty, the identity is exact and needs no stationarity, no particular arrival or service distribution and no particular queue discipline (FIFO, LIFO, priority). Little 2011 also proves a version for windows with items present at the start and end (counting those items too), and notes the classic long-run version needs the three averages to exist and converge. It applies to sub-classes of items and to networks and sub-networks.
- **What it is not.** It is a measurement identity about averages, "in the measurement business, not the forecasting business" (Little 2011). It does not tell you how W will change if λ rises; that needs a queueing model or data.

## How it works

The three forms used in practice (all the same equation):

| Field | Form | Units |
|---|---|---|
| Queueing | L = λW | items = items/time × time |
| Operations (Hopp and Spearman, as quoted in Little 2011) | TH = WIP / CT | throughput = work in process ÷ cycle time |
| Computer systems | concurrency = request rate × latency | requests in flight |

Operations people usually state it with output rate (throughput) rather than arrival rate; in a stable system over a long enough window they are equal.

**Worked example 1: connection pool (my computation).** A service handles λ = 400 requests/s; each request holds a database connection for W = 25 ms on average. Average connections in use: L = 400 × 0.025 = 10. A pool of 10 would run at 100% average occupancy and queue on every burst, so pool size must sit above 10 with headroom for variance. If a slow query raises hold time to 100 ms at the same traffic, L becomes 40: a pool of 20 is now exhausted and requests wait for connections, which adds to latency and can push hold times higher still.

**Worked example 2: kanban WIP limit (my computation).** A team finishes TH = 5 items/week with WIP = 30 items started but not done. Cycle time CT = WIP/TH = 30/5 = 6 weeks. Capping WIP at 10 while throughput stays at 5/week gives CT = 2 weeks. Throughput did not rise; items simply spend less time waiting. If capping WIP starves the team's constraint and throughput falls to 4/week, CT = 10/4 = 2.5 weeks.

**Worked example 3: checking a dashboard (my computation).** A queue dashboard reports average depth 2,000 messages, consumption 50 messages/s, and average message age 10 s. Little's Law says depth should be about 50 × 10 = 500. A 4x mismatch means one metric uses a different window, boundary or definition (for example age measured only on delivered messages). Lovejoy, quoted by Little, calls this use "a reality check" on raw data.

## Case study

**Case type:** documented

**Situation.** Congested hospitals often find observation-care patients (short-stay patients being assessed before a decision to admit or discharge) occupying expensive inpatient beds. Bill Lovejoy (University of Michigan) and a colleague studied whether a large hospital should build a lower-cost observation unit inside its emergency department, as Little summarises the Lovejoy and Desmond study (Little also reports, from correspondence, how the hospital used it) ([Little 2011, §4.2.3(c)](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf)).

**How the law applied.** Lovejoy listed three uses: (1) checking that hospital data add up, because decentralised data collection often produced spreadsheets that did not; (2) computing "backfill" when the patients freed from inpatient beds differ in length of stay from those who replace them; (3) rough-cut sizing: observation patients stayed 1.14 days on average, so for any flow rate the average census follows from L = λW, and dividing by a target utilisation (for example 90%) suggests a bed count.

*Arithmetic of step 3 (illustration, not the study's inputs):* at 10 observation patients per day, average occupied beds = 10 × 1.14 = 11.4; at 90% target utilisation, 11.4 / 0.9 ≈ 12.7, so about 13 beds.

**Outcome.** The analysis indicated a 14-bed observation unit would be warranted, with net annual revenue attributable to it on the order of $5.8 million (study figures as reported by Little; the study itself was not read). Lovejoy also said the three-parameter simplicity made it easy for physicians to see where results came from.

**Counterfactual.** Without the identity, sizing would need direct measurement of bed occupancy over time or a full simulation. The law cannot say how variable daily arrivals are, so 90% utilisation is a judgement about headroom, not an output of the law. Individual clinical decisions are not made this way, and hospital capacity decisions involve clinical, staffing and regulatory factors beyond this arithmetic.

## Real-world examples

- **Server performance (documented).** In an Intel server load test Little describes, latency (W) was easy to measure and average queue (L) was obtained from it via L = λW rather than tracking the queue directly ([Little 2011](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf)). Where it breaks: near saturation the large queue slowed service, so W was not independent of L; the law still held but did not predict the cliff.
- **Manufacturing and lean (documented).** Little reports that Michael George's lean consulting used "Process Lead Time = Number of things in process / Completions per hour" as one of its laws, with improvements validated by re-measuring the same three quantities. Where it breaks: the law does not reduce cycle time itself; removing delays at specific stations does.
- **Software delivery (illustrative).** Many open pull requests with a steady merge rate imply long review lead time; limiting work in progress shortens it only if throughput holds.
- **Personal finance (illustrative).** Average balance in a cash buffer equals inflow rate times average days money sits there; a household spending 3,000 per month that keeps cash for 15 days on average holds about 1,500. Where it breaks: money is fungible and arrives in lumps (a monthly salary), so the "items" and their individual residence times are a modelling choice. This is arithmetic, not financial advice.
- **Health services (illustrative).** A clinic seeing 20 patients per hour with an average 45-minute visit has on average 15 patients on site, which sizes the waiting room. Where it breaks: peaks matter more than averages for crowding and infection control.

## When to use it

- "How many connections (threads, workers, beds, desks) do we need?"
- "Our lead time is long but the team seems productive; why?" "Will a WIP limit actually help?"
- "The queue depth, throughput and latency numbers on this dashboard don't seem to agree."
- "Latency doubled at the same traffic; how many requests are in flight now?"
- "We can measure two of these easily but not the third."
- Symptoms: a resource pool exhausted at constant traffic (hold time grew), long cycle times with many items started, metrics that contradict each other.
- Necessary conditions: a clear system boundary, consistent definitions of when an item enters and leaves, and the same observation window for all three averages.
- **Not when:** you need a forecast of how wait time will change with load (use a queueing model, simulation or load test); you care about tail latency or peak occupancy rather than averages; the boundary is fuzzy (items re-enter, split or merge without consistent counting); or a short window catches a transient (a backlog draining) and you read it as steady state.

## Common mistakes

- Mixing windows or boundaries: throughput from one day, WIP from another, wait time measured only on finished items.
- Using averages to size for peaks; average L = 10 does not mean 10 is enough.
- Treating it as causal: lowering WIP shortens cycle time only if throughput does not fall.
- Confusing arrival rate with throughput during a backlog build-up or drain, when they differ.
- Using it to predict latency under new load; it relates current averages and is silent on dynamics.
- Forgetting that work items differ in size; a count-based L hides that one item can be a week and another an hour (Little 2011 shows it holds per class, so split by class when sizes differ).

## Try it now

About 10 minutes.

1. Pick a system you can observe: your inbox, open tickets, a CI queue, a service's request metrics.
2. Choose a window (a week, an hour) and a boundary (when an item enters and leaves).
3. Measure or estimate two of: average items present (L), arrivals or completions per unit time (λ), average time per item (W).
4. Compute the third with L = λW, then measure it directly if you can.
5. Ask: if you halve WIP, what happens to W, assuming λ is unchanged? What might make λ fall instead?

**Check:** units must cancel (items = items/time × time). If the computed and measured values differ by more than about 20%, look for a boundary, window or definition mismatch before doubting the law.

**Changed case:** traffic stays at 400 requests/s but average connection hold time rises from 25 ms to 60 ms. How many connections are in use on average, and what pool size would you now need to keep about 30% headroom? (24 in use on average; about 35.)

## Limits and counterexamples

- It is an identity on averages. It says nothing about distributions, percentiles or peaks.
- It does not predict how W responds to λ; near saturation, W rises non-linearly and can feed back on service rate (Little 2011's server example).
- Edge effects: over a short window that starts or ends with items inside, the result depends on counting those items consistently; Little's LL.2 handles this, informal dashboard math often does not.
- Some systems have no stable meaning for "in the system" (items that split, merge or re-enter); define the item first.
- For health or finance capacity decisions about real people, the law is a sizing check, not a decision rule; qualified professionals and domain constraints (safety, regulation) govern the decision.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| L = λW holds without distributional or stationarity assumptions over a finite window | Mathematical proof (sample path), Little 2011 §2 | Requires consistent counting at window edges; long-run version requires the averages to exist |
| Independent of queue discipline and holds per class of item and for sub-networks | Proof, Little 2011 §2–3 | None material |
| Useful for hospital sizing and data checking | Field case summarised second-hand by Little from the Lovejoy and Desmond study; study not read | Single case; revenue figure not independently verified |
| WIP limits shorten cycle time | Follows from the identity if throughput is held constant | Empirical effect on throughput varies; not evidenced here |

## Connections

- **explains** [Bounded flow and backpressure](bounded-flow.md) — with throughput fixed by capacity, bounding the number of items admitted (L) directly bounds average time in system (W), which is why bounded queues keep latency bounded.
- **applies-in** [Bottlenecks and constraints](../systems/bottlenecks.md) — throughput is set by the constraint, so extra work in progress in front of it raises cycle time without raising output; WIP limits are how you subordinate release to the constraint.
- **complements** [Feedback loops](../systems/feedback-loops.md) — Little's Law relates current averages but cannot predict dynamics; loop analysis explains how growing queues slow service and raise wait time further near saturation.
- **applies-in** [Goodhart's law](../systems/goodhart-law.md) — because the three measures are locked together, a cycle-time target can be met by quietly cutting throughput or rejecting arrivals, so check all three before claiming improvement.

## Sources

- Little, J. D. C. (1961). A Proof for the Queuing Formula: L = λW. *Operations Research* 9(3):383–387. [doi:10.1287/opre.9.3.383](https://doi.org/10.1287/opre.9.3.383). Bibliographic details confirmed via Crossref; paper not read.
- Little, J. D. C. (2011). [Little's Law as Viewed on Its 50th Anniversary](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf). *Operations Research* 59(3):536–549, doi:10.1287/opre.1110.0940. Read in full: finite-window proofs (LL.1, LL.2), assumptions, per-class result, "measurement not forecasting", TH = WIP/CT form, Intel server example, George lean case, Lovejoy hospital observation-unit case (14 beds, about $5.8M, 1.14-day stay, 90% utilisation sizing).
- Farnam Street and similar mental-model libraries list queueing ideas; used for discovery only. Worked examples above are original.
