---
id: feedback-loops
title: Feedback loops
kind: model
domains: [systems-thinking, engineering, behavior]
aliases: [causal feedback, reinforcing and balancing feedback, vicious cycle, virtuous cycle, retry storm]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: established systems-dynamics concept; one documented regulator case and engineering papers; polarity of any real loop is an empirical question
summary: When a change flows through other variables and returns to influence its own cause, the closed loop either amplifies the change (reinforcing) or opposes it (balancing), and delays and limits decide what actually happens.
---

# Feedback loops

## Essence

A feedback loop exists when a change affects other variables and those effects eventually influence the original variable. The closed chain may amplify a disturbance (reinforcing) or counteract it (balancing); neither kind is good or bad in itself.

## Origins and first principles

System dynamics distinguishes stocks, flows, causal direction, time delays and feedback. A reinforcing loop tends to amplify a change in the relevant operating region; a balancing loop tends to oppose a deviation from some goal. A causal loop diagram is a hypothesis about causation, not proof that a real system follows it.

The idea is conceptual and, once coefficients are specified, mathematical (control theory, differential equations). John Sterman's guidance for causal loop diagrams gives the practical primitive: trace a small change around the loop; if it returns reinforcing the original change the loop is reinforcing, if it returns opposing it the loop is balancing. Counting negative links (even = reinforcing, odd = balancing) is a shortcut that is easy to get wrong. Only causal links belong in the diagram, never correlations, and a balancing loop's goal should be drawn explicitly. Causal loop diagrams as a formal notation are usually traced to Magoroh Maruyama's 1963 "The Second Cybernetics" (as reported by the Wikipedia summary; not checked against the original).

## How it works

```mermaid
flowchart LR
 A["Queued work"] -->|more work prompts| B["Service effort"]
 B -->|completed items reduce| A
 C["Retry count"] -->|increases| D["Dependency load"]
 D -->|timeouts can cause| C
```

*Mechanism (conceptual diagram; coefficients and times deliberately unspecified).* The first loop illustrates a balancing response, the second an amplifying one if those causal links hold.

1. **Polarity.** Follow a small increase around the loop. Returning as a further increase means reinforcing; returning as a decrease means balancing.
2. **Gain.** How much of the change comes back each cycle. A reinforcing loop with gain below one per cycle fades; above one it runs away until something saturates.
3. **Delay.** Time between action and returning effect. A balancing loop with long delay and strong correction overshoots and oscillates (thermostats, inventory, hiring). Delays are marked with a short bar across a link.
4. **Limits and competing loops.** Real systems contain several loops; which one dominates can switch as a stock fills or a resource runs out. Amplification can stop or reverse at high resource use.
5. **Operating region.** The same structure can be stable at low load and unstable at high load (see metastable failures below).

## Case study

**Case type:** documented. The causal links below are from the joint CFTC–SEC staff report; the "reinforcing loop" and "balancing intervention" labels are this note's reading, not the report's wording.

**Situation.** On 6 May 2010 markets were already volatile with thinning liquidity. At 2:32 p.m. a large fundamental trader (a mutual fund complex) began selling 75,000 E-Mini S&P 500 futures contracts (about $4.1 billion) as a hedge. It used an execution algorithm set to sell at 9% of the previous minute's trading volume, without regard to price or time. A previous sell program of similar size by the same trader, executed with price- and time-aware methods, had taken more than five hours; this one ran in about 20 minutes.

**How the loop applies.** The algorithm's input was volume; its output was more selling. High-frequency traders first absorbed the orders, then sold to cut their inventories, and between 2:45:13 and 2:45:27 they traded over 27,000 contracts among themselves (about 49% of volume) while adding only about 200 contracts net, a "hot-potato" effect. That churn raised measured volume, and the report states the algorithm responded to the higher volume by selling faster even though earlier orders had not been absorbed by genuine buyers. Loop: selling → falling prices and inventory churn → higher volume → faster selling. The report also notes that in volatile periods high volume is not a reliable sign of liquidity: the controller was steering on a proxy.

**Outcome.** The E-Mini fell about 3% in four minutes and another 1.7% in 15 seconds; buy-side depth dropped to about $58 million, under 1% of its morning level. At 2:45:28 the CME's Stop Logic Functionality paused trading for five seconds. When trading resumed at 2:45:33 prices stabilised and began recovering. A short pause interrupted the loop by breaking the link between incoming orders and immediate execution, letting buy-side interest return.

**Counterfactual (inference, not a report finding).** A price- or time-limited execution, like the trader's earlier program, would have removed the volume → selling-rate link. The report does not claim this alone would have prevented the event; individual-stock liquidity also collapsed as many liquidity providers' systems paused or withdrew.

Source: [CFTC and SEC staffs, *Findings Regarding the Market Events of May 6, 2010* (2010)](https://www.sec.gov/news/studies/2010/marketevents-report.pdf).

## Real-world examples

- **Distributed systems (documented, hypothetical worked example in a peer-reviewed workshop paper):** Bronson et al. describe *metastable failures*: a trigger pushes a system into a bad state that a feedback loop sustains after the trigger is gone. In their example a database is fine below 300 queries per second, a 10-second network outage creates a retry surge, and clients keep sending double load (560 QPS) because slow responses trigger retries; recovery needs load under 150 QPS or retries limited. They note outages are often blamed on the trigger when the root cause is the sustaining loop. [Bronson et al. 2021](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf).
- **Service retries (documented engineering guidance):** the AWS Builders' Library explains that retries during overload add load and delay recovery, and that independent retries at each layer multiply: five layers with three retries each can multiply load on a struggling database 243 times. Fixes are retrying at one layer, a local token bucket limiting retries, and exponential backoff with jitter. [AWS Builders' Library 2019](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter).
- **Learning (illustrative):** attempt → feedback → corrected attempt is a balancing loop on error. It breaks when feedback is delayed past the point the learner remembers the attempt, or when the feedback signal measures something other than the skill.
- **Habit design (illustrative):** cue, behavior, outcome and changed context can reinforce each other; not every repeated behavior is a reinforcing loop, and the analogy breaks when context, not the outcome, drives repetition.
- **Economics (illustrative):** growth and constraints interact; eventual saturation, uncertainty and external causes matter as much as the loop.
- **Thermostat (illustrative):** the classic balancing loop; with a slow heater and aggressive setting it overshoots, showing that delay plus gain, not loop polarity alone, sets behavior.

## When to use it

- "Why does this keep getting worse the harder we push?" or "Why does it swing back and forth?"
- "The outage started from a small blip, so why didn't it recover when the blip ended?"
- "We added retries (or a bonus, or a reminder) and things got worse."
- "Every fix we make seems to come back as a new problem next quarter."
- Symptoms: oscillation, runaway growth or collapse, a response that feeds back into its own cause, an intervention that produces the opposite of its aim.
- Ask which variable accumulates and whether the returning effect is delayed.
- Necessary condition: a plausible *closed* causal path, not just a chain or a correlation.
- **Not when:** the effect is a one-way chain with no return path; the pattern is explained by a common external cause; you need a quantitative forecast but have no data for gains and delays (build or measure a model instead of reasoning from a sketch); or in a live incident where the first move is containment (cap load, pause, shed), with the loop diagram drawn afterwards.

## Common mistakes

- Calling positive feedback good or negative feedback bad; polarity describes direction, not value.
- Omitting delays, then being surprised by overshoot and oscillation.
- Conflating stocks (levels) with flows (rates).
- Ignoring external inputs, capacity limits and competing loops.
- Changing a proxy instead of the mechanism (the Flash Crash algorithm steered on volume, not liquidity).
- Blaming the trigger and missing the sustaining loop in a postmortem.
- Drawing correlations as causal links, or treating a tidy diagram as evidence.
- Assuming retry *safety* (idempotency) stops retry *amplification*; it does not.

## Try it now

About 10 minutes.

1. Pick a recurring, non-sensitive problem (a queue that keeps backing up, an inbox, a team's re-work rate).
2. Name the stock that accumulates. Draw three to five variables with arrows and a + or − on each link.
3. Trace a small increase around the loop and label it reinforcing or balancing. Mark at least one delay.
4. Write one competing explanation that needs no loop (a shared external cause).
5. Choose one feasible observation that would tell the two apart, for example "if retries drive load, load falls when retries are capped while user traffic is unchanged".

**Check:** each arrow is a cause you could test, not a correlation; your trace and your negative-link count give the same polarity; the observation could come out against your loop.

**Changed case:** a team raises retry attempts from 2 to 5 during a downstream overload. Identify the reinforcing loop, the immediate containment (cap or disable retries, shed load, add jitter) and which metric would confirm recovery (goodput, not request count).

## Limits and counterexamples

- A loop with delay and excessive gain may oscillate rather than stabilize, so "add a balancing loop" is not automatically safe.
- Amplification can be limited or reverse at high resource use; a loop's polarity holds only in its operating region.
- A workplace correlation between activity and output may reflect a shared external cause rather than feedback.
- Qualitative diagrams cannot say which loop dominates; that needs measurement or simulation.
- Not every connection is causal, and not every exponential curve comes from feedback (some come from a fixed external driver).
- In safety-critical or financial systems, domain controls (circuit breakers, regulators' rules, engineering review) beat a sketch.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Loop polarity can be found by tracing a change around the loop | Conceptual method from system dynamics (Sterman); textbook-level consensus | Link-counting shortcut errs when link polarity is ambiguous |
| A volume-keyed sell algorithm and hot-potato trading amplified the 6 May 2010 decline; a 5-second pause preceded stabilisation | Regulator staff report using trade data and interviews; strong for sequence, weaker for full causation | The Commissions expressed no view on the staff findings; later academic analyses of the event were not reviewed for this note |
| Retries can sustain overload after the trigger ends | Workshop paper with a worked hypothetical and industry incident accounts; engineering guidance from AWS | Thresholds are illustrative; real gains vary by system |
| Delay plus strong correction causes oscillation | Established control-theory result; here cited only via a summary source | Magnitudes need a model |

The exact mechanism and polarity of any real system are empirical questions. A graph in a note library is not a measured causal graph. Unresolved from the prior version: the Meadows essay could not be re-opened in this pass (site unreachable), so claims attributed to it await owner re-verification.

## Connections

- **limits** [Idempotency and safe retries](../engineering/idempotency.md) — idempotency makes a repeated request correct, but loop analysis shows the retries can still amplify load and sustain an overload, so safe retries also need budgets and backoff.
- **complements** [Compounding and real purchasing power](../finance/compounding-real-value.md) — accumulation can be modeled quantitatively; not all exponential effects share a feedback mechanism, so name the return path before calling growth a loop.
- **applies-in** [Retrieval practice and transfer](../learning/retrieval-practice.md) — attempt, check and repair form a balancing loop on recall errors whose usefulness depends on the feedback delay and on what the check actually measures.
- **applies-in** [Working Backwards](../product/working-backwards.md) — adoption and distribution questions in a PRFAQ are hypotheses about loops (use, referral, trust) that a bounded test should confirm before scale.

## Sources

- CFTC and SEC staffs (30 September 2010). [Findings Regarding the Market Events of May 6, 2010](https://www.sec.gov/news/studies/2010/marketevents-report.pdf). Primary source for the case study: sell program size and algorithm parameters, hot-potato volume, liquidity figures, the 5-second Stop Logic pause and recovery.
- Bronson, Aghayev, Charapko and Zhu (2021). [Metastable Failures in Distributed Systems](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf), HotOS '21. Definition of trigger versus sustaining feedback loop; retry worked example.
- AWS Builders' Library (2019; author shown as Marc, AWS). [Timeouts, retries and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter). Retry amplification across layers, token-bucket retry limits, backoff and jitter.
- John D. Sterman (undated, The Systems Thinker vol. 12). [Fine-Tuning Your Causal Loop Diagrams, Part I](https://thesystemsthinker.com/fine-tuning-your-causal-loop-diagrams-part-i/). Tracing polarity, causal-only links, explicit goals for balancing loops.
- Wikipedia (accessed 2026-12-26). [Causal loop diagram](https://en.wikipedia.org/wiki/Causal_loop_diagram). Tertiary summary: delay notation, delays can cause fluctuation, attribution to Maruyama (1963).
- MIT OpenCourseWare. [15.988 System Dynamics Self Study (Jay Forrester, 1998)](https://ocw.mit.edu/courses/15-988-system-dynamics-self-study-fall-1998-spring-1999/). Course materials for system dynamics; the previously cited teaching PDF returned 404, and the landing page itself does not describe loop types, so this is a pointer, not support for a specific claim.
- Donella Meadows. [Leverage Points: Places to Intervene in a System](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/). System structure, feedback, delays and bounded generalizations. **Unverified in this revision:** site unreachable on 2026-12-26.
- [Untools](https://untools.co/) index — discovery reference; lists reinforcing and balancing feedback loop tools. No diagrams or templates reproduced.
