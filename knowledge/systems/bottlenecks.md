---
id: bottlenecks
title: Bottlenecks and constraints
kind: model
domains: [systems-thinking, engineering, operations, health, finance]
aliases: [theory of constraints, TOC, constraint, limiting factor, weakest link, five focusing steps, Amdahl's law, drum-buffer-rope]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: throughput arithmetic and Amdahl's bound are mathematical; TOC practice rests on practitioner accounts and case reports, with academic critics noting weak controlled evidence
summary: The output of a flow system is set by its tightest constraint, so find that constraint, keep it busy on the right work, subordinate everything else to it, and only then add capacity, expecting the constraint to move.
---

# Bottlenecks and constraints

## Essence

Work that must pass through several steps in sequence can leave the system no faster than its slowest step. Improving any other step adds inventory, waiting or idle time, not output. So the first question for any "make it faster" problem is: where is the constraint right now, and is this change aimed at it?

## Origins and first principles

- **Arithmetic (mathematical constraint).** In a serial line with stage capacities c1, c2, ..., cn (units per hour), sustained throughput cannot exceed min(ci). Everything upstream of that stage that runs faster only piles up work in front of it; everything downstream waits for it.
- **Queueing near the constraint (mathematical result for a model).** As arrivals at a stage approach its capacity, waiting grows non-linearly. In the textbook single-server M/M/1 model, mean time in system is 1/(μ − λ) and the queue is stable only while λ < μ ([Wikipedia, M/M/1 queue](https://en.wikipedia.org/wiki/M/M/1_queue), tertiary). With μ = 100 jobs/s: λ = 50 gives 20 ms, λ = 90 gives 100 ms, λ = 99 gives 1 s. Real stages are not M/M/1, but the shape (waiting explodes near full utilisation) is what makes the constraint visible as the place where queues form.
- **Theory of Constraints (management method).** Eliyahu Goldratt introduced the Theory of Constraints (TOC) in the business novel *The Goal* (1984; later editions co-written with Jeff Cox, per the [Wikipedia summary](https://en.wikipedia.org/wiki/Theory_of_constraints), whose own references list 1984 and 1986 dates inconsistently; not checked against the book). The TOC Institute states the five focusing steps as: identify the constraint; exploit it; subordinate everything else to it; elevate it; prevent inertia from becoming the constraint ([TOC Institute](https://www.tocinstitute.org/five-focusing-steps.html)). Exploit means maximise the constraint's productive use, "NOT utilization and productivity of non-constraints", and elevate (buy capacity) comes only after exploit and subordinate.
- **Amdahl's argument (computing analogue).** Gene Amdahl argued in 1967 that the sequential part of a workload caps the benefit of parallel hardware: effort on parallel speed is "wasted unless it is accompanied by achievements in sequential processing rates of very nearly the same magnitude" ([Amdahl 1967, reprinted 2007](https://www3.cs.stonybrook.edu/~rezaul/Spring-2012/CSE613/reading/Amdahl-1967.pdf)). The paper itself has no equations; the familiar form, speedup = 1 / (s + p/N) with serial fraction s and parallel fraction p = 1 − s on N processors, is as later stated by Gustafson (1988).

## How it works

1. **Identify.** Look where work queues up and where items wait longest, not where people look busiest. Measure each stage's capacity in the same unit, under the real mix of work.
2. **Exploit.** Stop losing time at the constraint: no idle time at breaks or shift changes, no setups that could be done off-line, no defective input reaching it, no low-value work using its time. An hour lost at the constraint is an hour lost for the whole system; an hour saved elsewhere is not.
3. **Subordinate.** Pace the rest of the system to the constraint: release work at the rate it can absorb (TOC calls this drum-buffer-rope: the constraint sets the drum beat, a time buffer protects it from starving, and a "rope" ties material release to it). Non-constraints will then sometimes be idle; that is correct, not waste.
4. **Elevate.** Only then add capacity at the constraint (more servers, a second machine, a hire, a faster algorithm).
5. **Repeat.** After elevation the constraint often moves (to another stage, to demand, or to a policy). Re-identify instead of continuing to invest in the old one.

```mermaid
flowchart LR
  A["Intake 120/h"] --> B["Review 80/h (constraint)"]
  B --> C["Packing 150/h"]
  B -. "queue grows here" .- Q(("WIP"))
```

*Illustrative arithmetic.* Output is 80/h. Upgrading packing to 300/h changes nothing; feeding intake faster only grows the queue in front of review. Raising review to 110/h lifts output to 110/h, and intake (120/h) is now close to becoming the next constraint.

**Amdahl's bound, worked.** With serial fraction s = 0.1, 16 processors give 1/(0.1 + 0.9/16) = 6.4x speedup, and no number of processors can exceed 1/s = 10x. The serial part is the bottleneck.

## Case study

**Case type:** documented

**Situation.** In the mid-1960s many argued that single computers had reached their limits and that big gains would come from interconnecting many processors. Gene Amdahl, then at IBM, responded at a 1967 AFIPS conference ([Amdahl 1967](https://www3.cs.stonybrook.edu/~rezaul/Spring-2012/CSE613/reading/Amdahl-1967.pdf)).

**How the idea applied.** Amdahl identified the constraint: "data management housekeeping", which he reported had been nearly constant for about ten years at 40% of executed instructions in production runs, and which "appears to be sequential". He argued this overhead alone would cap throughput at five to seven times the sequential rate, so parallel hardware would pay off only alongside comparable gains in sequential speed. In TOC terms he was refusing to elevate a non-constraint.

**Outcome.** The argument became known as Amdahl's law and was widely cited against massive parallelism (how long that view dominated is not established by the sources here). In 1988 John Gustafson reported speedups of 1016 to 1021 on a 1024-processor hypercube at Sandia for three real applications with serial fractions of 0.4 to 0.8 percent ([Gustafson 1988](http://www.johngustafson.net/pubs/pub13/amdahl.htm)). His explanation: Amdahl's form assumes a fixed problem size, but in practice "the problem size scales with the number of processors", so the parallel part grows while serial costs such as program loading and I/O do not.

**Counterfactual and lesson.** Both were right under different assumptions. Amdahl's bound holds for a fixed-size job; Gustafson changed the system so that the old constraint mattered less (the serial fraction shrank relative to growing work). That is step 5 in action: the constraint is a property of the system and its workload, not a permanent fact about one component.

## Real-world examples

- **Software performance (illustrative).** A request spends 40 ms in a database call and 5 ms in application code; doubling application CPU saves at most 2.5 ms. Profile first, then optimise the dominant term. The analogy to a serial line breaks when stages run concurrently or when the "slow" call is waiting on a lock held elsewhere: then the constraint is the lock, not the call.
- **Server overload (documented).** In a load test of an Intel server reported by Little, average queue rose roughly linearly with arrival rate and then climbed steeply near about 18 requests per second, after which further requests were essentially dropped; Little's interpretation is that large queues consumed memory and slowed service, a "deleterious feedback" ([Little 2011](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf)). Near a constraint, the constraint can get worse under its own queue.
- **Hospital emergency departments (documented framework, abstract only).** Asplin and colleagues proposed modelling ED crowding as three interdependent components, input, throughput and output, which lets a hospital ask whether its constraint is arrivals, work inside the department or the ability to move patients out ([Asplin et al. 2003](https://doi.org/10.1067/mem.2003.302)). The abstract does not say which is usually binding; that is an empirical question per hospital. The analogy breaks because patients cannot be held in an upstream "buffer" the way parts can, and some cannot be turned away.
- **Finance operations (illustrative).** A month-end close waits on one controller who approves every reconciliation. Faster bookkeeping software upstream adds a pile of items awaiting approval. Exploiting the constraint means pre-checking items so the controller only sees complete ones; elevating means delegating approval below a threshold. Where it breaks: some controls exist to be a deliberate constraint (segregation of duties), and removing them trades throughput for risk.
- **Personal learning (illustrative).** If practice time is the scarce input, buying more courses (a non-constraint) adds unread material. The analogy breaks when the real limit is motivation or sleep, which do not behave like a stage with fixed capacity.

## When to use it

- "We added more people (servers, tools) and it didn't get faster."
- "Everyone is busy but nothing ships." "Work piles up in front of one team or one approver."
- "Which part should we optimise first?" "Is it worth parallelising this?"
- "The queue keeps growing at the same step every week."
- "After we fixed X, the slowdown moved to Y."
- Symptoms: long waits at one stage, idle time downstream of it, high utilisation at one resource while others have slack, local efficiency metrics improving while end-to-end lead time does not.
- Necessary condition: work flows through dependent steps and you can measure each step's rate or waiting time.
- **Not when:** the system is limited by demand, not capacity (nobody wants more output); work items are fully independent with no shared stage; quality or safety, not speed, is the problem; or the constraint is a deliberate control whose removal would add unacceptable risk. In a live outage, contain first (shed load, roll back) and analyse the constraint afterwards.

## Common mistakes

- Optimising the stage that is easiest to improve or most visible, not the one that limits output.
- Measuring utilisation everywhere and treating idle non-constraints as waste; forcing them to stay busy just builds inventory.
- Elevating (buying capacity) before exploiting: the constraint was losing time to setups, defects or low-priority work.
- Assuming the constraint is fixed. After a fix, it moves, sometimes outside the system (market demand, a regulation, a policy).
- Confusing a slow step with the constraint: a slow step that is rarely used or runs in parallel may not limit output.
- Applying Amdahl's fixed-size bound when the workload actually grows with capacity, or the reverse.
- Treating the five focusing steps as proven by controlled studies; the evidence is mostly cases.

## Try it now

About 10 minutes.

1. Pick a recurring process you can observe (a code review pipeline, a hiring loop, your weekly chores).
2. List its stages in order. For each, estimate items finished per week and how many items are waiting in front of it right now.
3. Mark the stage with the largest waiting pile or longest wait as the candidate constraint.
4. Write one "exploit" change that costs no new capacity (remove low-value work from it, check inputs before they reach it, protect its time) and one "subordinate" change (stop releasing work faster than it can absorb).
5. Predict what happens to end-to-end time if you instead speed up a different stage.

**Check:** the constraint's rate should be the lowest (or close to the observed output rate). If output is much lower than every stage's rate, the constraint is somewhere you did not list (demand, a policy, a hand-off).

**Changed case:** the review stage now runs at 2x. Recompute: which stage limits output, and what did you learn about the next investment?

## Limits and counterexamples

- Real systems have variability. A stage with enough average capacity can still be the constraint at peaks; buffers and averages matter (see Little's Law).
- Some constraints are good: rate limits, approval gates and safety checks exist on purpose.
- In networks with parallel paths, re-entrant flows or shared resources, "the" constraint may shift with product mix; TOC's product-mix rules are not guaranteed optimal (critics cited on [Wikipedia](https://en.wikipedia.org/wiki/Theory_of_constraints) argue this, not checked against the originals).
- Amdahl's bound assumes a fixed workload; Gustafson's scaled-speedup view assumes the workload grows with capacity. Pick the assumption that matches the actual decision.
- In health care and finance, constraints often involve safety, regulation and people's rights; an operations framing does not settle those trade-offs, and qualified professionals should make individual decisions.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| A serial line cannot output faster than its slowest stage | Arithmetic; certain for a strict series | Concurrency, rework loops and shared resources complicate identification |
| Waiting grows sharply as utilisation nears 1 | Queueing theory (M/M/1 result, tertiary source here); one measured server curve in Little 2011 | Exact curve depends on variability and service discipline |
| Sequential work caps parallel speedup for fixed-size problems | Amdahl 1967 argument (no formula in the original); Gustafson 1988 formula statement | Gustafson shows scaled workloads escape the bound |
| The five focusing steps improve organisational performance | Practitioner and case evidence; Wikipedia reports critics (Gupta and Snyder 2009) saying effectiveness is not demonstrated in academic literature | Not checked against the primary critiques; treat as a structured heuristic |

## Connections

- **complements** [Bounded flow and backpressure](../engineering/bounded-flow.md) — bounded flow protects a fixed-capacity stage by limiting what it admits, while constraint thinking raises output by exploiting and then elevating that stage; you usually need the bound now and the elevation later.
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — time at the constraint has an opportunity cost equal to lost system output, whereas spare time at a non-constraint is nearly free, which changes where effort is worth spending.
- **applies-in** [Technology and feature judgment](../engineering/technology-selection.md) — choosing a technology should start from the measured bottleneck; a tool that speeds a non-constraint adds cost without adding output.
- **complements** [Second-order thinking](../decision/second-order-thinking.md) — elevating a constraint moves it, so the downstream question "what limits us next?" is the step-5 check against inertia.
- **limits** [Feedback loops](feedback-loops.md) — near a saturated constraint, queues can degrade service and retries add load, so a balancing loop that worked at low load can turn reinforcing once the constraint is hit.

## Sources

- Amdahl, G. M. (1967). [Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities](https://www3.cs.stonybrook.edu/~rezaul/Spring-2012/CSE613/reading/Amdahl-1967.pdf). AFIPS Conference Proceedings vol. 30, pp. 483–485; reprinted in IEEE SSCS News, Summer 2007. Read in full: 40% housekeeping figure, sequential-overhead argument, five-to-seven-times limit, no equations in the paper.
- Gustafson, J. L. (1988). [Reevaluating Amdahl's Law](http://www.johngustafson.net/pubs/pub13/amdahl.htm). Author-hosted text (journal details not checked). Formula statement of Amdahl's law, 1016–1021 speedups on 1024 processors, scaled-speedup argument.
- TOC Institute (2021). [Five Focusing Steps](https://www.tocinstitute.org/five-focusing-steps.html). Wording of the five steps; exploit-before-elevate. Practitioner source.
- Wikipedia (accessed 2026-12-26). [Theory of constraints](https://en.wikipedia.org/wiki/Theory_of_constraints). Tertiary: Goldratt and *The Goal* (1984), drum-buffer-rope description, summary of criticisms (Trietsch, Linhares, Gupta and Snyder).
- Wikipedia (accessed 2026-12-26). [M/M/1 queue](https://en.wikipedia.org/wiki/M/M/1_queue). Tertiary: ρ = λ/μ, mean time in system 1/(μ − λ), stability λ < μ.
- Little, J. D. C. (2011). [Little's Law as Viewed on Its 50th Anniversary](https://people.cs.umass.edu/~emery/classes/cmpsci691st/readings/OS/Littles-Law-50-Years-Later.pdf). Operations Research 59(3):536–549, doi:10.1287/opre.1110.0940. Intel server load-test curve and queue-overhead feedback.
- Asplin, B. R. et al. (2003). [A conceptual model of emergency department crowding](https://doi.org/10.1067/mem.2003.302). Annals of Emergency Medicine 42(2):173–180. **Abstract only:** input–throughput–output framework.
- Farnam Street is a popularizer of "bottlenecks" as a mental model; used for discovery only. No text or examples reproduced.
