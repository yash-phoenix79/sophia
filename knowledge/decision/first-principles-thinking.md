---
id: first-principles-thinking
title: First-principles thinking
kind: framework
domains: [reasoning, engineering, strategy]
aliases: [reasoning from fundamentals, first-principles reasoning, reasoning from first principles rather than by analogy]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual reasoning framework with philosophical roots; one documented self-reported practitioner case; no controlled evidence that it improves outcomes
summary: Separate what must be true (requirements, constraints, mechanisms, measured facts) from what is merely customary, then derive a candidate solution from the essentials and test it against proven alternatives.
---

# First-principles thinking

## Essence

Identify the essential requirements, constraints, mechanisms and justified assumptions behind a problem. Then derive a candidate solution from them, instead of assuming that existing implementations are necessary.

## Origins and first principles

**Attribution.** In Aristotle's account of demonstrative science, a demonstration must rest on premises that are true, primary and immediate. The regress of "why?" has to stop at starting points that are known without being demonstrated themselves. Aristotle calls the grasp of those starting points *nous*, reached through perception, memory and experience ([Stanford Encyclopedia of Philosophy, "Aristotle's Logic", §6](https://plato.stanford.edu/entries/aristotle-logic/)). Popular modern accounts trace the idea through Plato, Aristotle and Descartes and illustrate it with Elon Musk's examples ([Farnam Street](https://fs.blog/first-principles/)). They loosen it: the aim is to find what is irreducible *for the problem at hand*, not absolute truth.

**What kind of idea it is.** This is an approach to reasoning, a conceptual and normative framework, not a single universally validated intervention. Separate what must hold from what happens to be customary. In a real engineering or life problem, the fundamentals might be physical constraints, arithmetic, contractual requirements, observed facts or explicit values. Human preferences, uncertain measurements and laws are not interchangeable with physical laws. The required depth depends on the problem: stop when the uncertain assumption that matters has been exposed.

## How it works

The procedure below is an original synthesis (a recommended loop, not a tested mechanism):

1. State the job and what observable success looks like.
2. List hard constraints and known facts. Label assumptions and unresolved uncertainties separately.
3. Ask which mechanism must achieve the job.
4. Derive at least the simplest candidate. Compare it with a proven existing approach (the baseline).
5. Test the assumption that has the greatest effect on the decision. Consider failure modes, then revise.

```mermaid
flowchart LR
 A["Desired outcome"] --> B["Separate requirements, facts and assumptions"]
 B --> C["Identify mechanisms and constraints"]
 C --> D["Derive candidate approaches"]
 D --> E["Compare baseline; test decisive assumption"]
 E -->|Evidence conflicts| B
```

A useful special case is the **floor check**: compute what the result would cost or take if only the irreducible inputs counted, such as materials, physics or arithmetic. Then compare that floor with the current price or effort. A large gap is a hypothesis that habit or overhead is involved, not proof. The explanation is falsifiable only when the assumptions and expected observations are specific enough.

## Case study (documented)

**Case type:** documented

**Situation.** In an October 2012 *Wired* interview with Chris Anderson, Elon Musk explained how SpaceX approached launch prices ([Anderson, 2012](https://www.wired.com/2012/10/ff-elon-musk-qa/)). Here the actor himself used the term "first principles". He contrasted it with reasoning by analogy.

**How the idea applied.** Musk described listing what a rocket is made of: aerospace-grade aluminium alloys, titanium, copper and carbon fibre. He then asked what those materials were worth on commodity markets. By his estimate, materials were about 2% of a typical rocket's price. He said that for Tesla cars the share was perhaps 20–25%. He read the gap as a sign of avoidable cost in the industry, and named risk aversion and legacy components at large aerospace firms as causes. He also described manufacturing choices, such as a joining process that cut wasted material, as ways to close the gap.

**Outcome (self-reported).** In the same interview Musk said that Falcon 1 reached orbit in 2008, six years after the company started, at a total customer price of roughly $7 million per launch.

**Counterfactual and caveats.** Reasoning by analogy ("rockets have always cost this much") would have treated the historical price as a fixed constraint. The materials floor only showed that a gap existed. It did not show how to close it, and the remaining 98% includes real costs: engineering, testing, labour and the cost of failures. The figures are Musk's own estimates in an interview, not audited cost data. This note does not claim that the method, rather than capital, talent or timing, caused SpaceX's results.

## Real-world examples

- **Engineering (illustrative, synthetic):** Requirement: never apply the same approved request twice after a network retry. Instead of choosing a framework first, identify the invariant (one intended state transition), a durable identity for the request, the failure window between applying and acknowledging, and how retries are observed. Compare a transactional uniqueness constraint plus a durable stored result against a larger workflow engine. Test concurrent duplicate requests and crash-then-retry behaviour. Do not claim correctness until those failure cases are verified. Where it breaks: if a mature, well-tested library already enforces the invariant, deriving your own adds risk.
- **Engineering capacity (illustrative):** derive invariants, capacity limits and failure modes before choosing infrastructure.
- **Product (illustrative):** distinguish the job the user actually needs done from the features being proposed. Where it breaks: what users value is empirical and has to be observed, not derived.
- **Manufacturing cost (documented, self-reported):** the rocket materials-floor comparison above ([Anderson, 2012](https://www.wired.com/2012/10/ff-elon-musk-qa/)).
- **Learning (illustrative):** reconstruct why a mechanism works before memorising its label.
- **Everyday decisions (illustrative):** separate constraints from preferences ("we must live within 30 minutes of work" versus "we have always lived downtown") and test the one assumption that decides the choice.

## When to use it

- "Why does this cost so much? Is that price actually necessary?"
- "Everyone does it this way, but does it have to be done this way?"
- "This design feels overcomplicated. What is the minimum that has to be true?"
- "We keep arguing about requirements. Which ones are real constraints?"
- "The usual approach keeps failing for us."
- "Someone justified this with 'Team X does it' or 'that's best practice'. Does that reason hold here?"
- Symptoms: an analogy is being stretched beyond its scope; precedent is the only justification offered; the price or effort is far above any plausible floor; requirements conflict.
- Necessary conditions: the mechanism is at least partly knowable, and you can test the decisive assumption.
- **Not when:** the task is routine and a proven method exists; the domain rests on hard-won empirical knowledge you cannot re-derive (medicine, law, safety codes); or the cost of re-deriving is larger than the stakes. Do not re-derive established knowledge unnecessarily.

## Common mistakes

- Treating an assumption, preference or regulation as if it were a physical law, or the reverse.
- Reasoning to unnecessary depth when the decisive uncertainty is already exposed.
- Inventing a solution without benchmarking current alternatives.
- Dismissing domain knowledge and standards as "mere convention".
- Mistaking a floor estimate (raw materials, ideal throughput) for an achievable target.
- Using the label without testing anything: a first-principles story that is never checked is just a confident analogy.

## Try it now

Under 15 minutes.

1. Pick a small problem, for example duplicate notifications being sent to users.
2. Before reading any solutions, write: one invariant that must hold, two unknowns, one existing baseline solution, and one concrete example that would fail.
3. Write the simplest mechanism that would keep the invariant. Name the single assumption that, if false, would break it.

**How to check:** a peer, or you after a break, should be able to point to each line and say whether it is a fact, a requirement or an assumption. If any "fact" is really a habit or a guess, relabel it. The aim is independent reasoning, not fluent answers.

**Changed case:** now events can arrive out of order. Which assumption changed? What test must be added? For example, does a later "cancel" arriving before the original "send" still hold the invariant?

## Limits and counterexamples

- A medical finding, legal requirement or mature engineering standard may depend on expertise and empirical evidence that cannot be derived from intuition.
- An elegant first-principles story may rest on a false premise. The derivation is only as good as its weakest "fundamental".
- Do not replace evidence, specialists or established standards with speculation. Use analogy and existing solutions where they fit, since a reference class can be a better guide than an inside-view derivation when mechanisms are poorly understood (a judgment, not a measured claim here).
- Survivorship: celebrated cases (like the rocket example) are visible because they succeeded. Many re-derivations end up rediscovering why the convention existed.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Demonstrative knowledge rests on undemonstrated first principles | Philosophical account (Aristotle, as explained in the SEP) | Philosophy, not empirical evidence. Modern usage is looser than Aristotle's. |
| Musk applied materials-cost reasoning to rocket prices; materials ≈ 2% of price | Self-report in a 2012 interview | Unaudited estimate. Not independent evidence that the method caused the outcome. |
| Battery cells historically cost about $600/kWh against about $80/kWh in raw materials | Repeated by Farnam Street, attributed to a Musk interview with Kevin Rose | **Unverified:** the primary video was not checked, so this note does not use it as evidence. |
| The recommended loop improves decisions | Original synthesis; no study | No numeric claim of better performance is made. Contextual judgment and empirical checks remain essential. |

## Connections

- **applies-in** [Invariants](../engineering/invariants.md) — explicit requirements become invariants that constrain every valid state, which is the "must be true" layer this method extracts.
- **applies-in** [Idempotency and safe retries](../engineering/idempotency.md) — derive replay behaviour from the invariant and the failure window between applying and acknowledging, instead of starting from a framework.
- **complements** [Working Backwards](../product/working-backwards.md) — Working Backwards establishes the customer problem and observable value; first principles then derives a minimal mechanism to deliver it.
- **complements** [Technology and feature judgment](../engineering/technology-selection.md) — deriving from fundamentals must be checked against the smallest proven baseline before building something new.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — tests of the decisive assumption can overturn a derivation, so the loop needs a rule for updating.
- **applies-in** [Bottlenecks and constraints](../systems/bottlenecks.md) — computing the throughput floor as the minimum stage capacity is a first-principles bound that shows which "obvious" speed-ups cannot raise output.
- **limits** [Survivorship bias](../probability/survivorship-bias.md) — celebrated re-derivations are visible because they succeeded, so judging the method by famous wins needs the failed attempts that rediscovered why the convention existed.` Better reading: survivorship limits first-principles, so the predicate could be swapped to `complements`. The source note's own "Survivorship" limit bullet supports the link.
- **complements** [Margin of safety](../risk/margin-of-safety.md) — first principles derives the floor or limit from measured facts, and a margin covers the estimation error that remains in those measurements, so the two together give a bound that survives being slightly wrong.
- **complements** [Little's Law](../engineering/littles-law.md) — an exact identity between work in progress, throughput and time is a ground truth to reason up from, and it exposes requirements or metrics that cannot all be true at once.
- **complements** [Sunk-cost fallacy](../learning/sunk-cost-fallacy.md) — restating a decision from what must be true today, not from the inherited plan, is the same move as excluding sunk spending and comparing only forward costs and value.

## Sources

- Anderson, C. (2012, 21 October). [Elon Musk's Mission to Mars](https://www.wired.com/2012/10/ff-elon-musk-qa/). *Wired*. Primary interview: Musk's own description of reasoning from first principles rather than by analogy, the ~2% materials-to-price ratio, the 20–25% figure for Tesla, and the self-reported Falcon 1 price.
- Stanford Encyclopedia of Philosophy. [Aristotle's Logic](https://plato.stanford.edu/entries/aristotle-logic/), §§6.1–6.4. Supports Aristotle's account of demonstration resting on primary, indemonstrable starting points known through *nous*.
- Parrish, S. (Farnam Street). [First Principles Thinking](https://fs.blog/first-principles/). Conceptual discovery and popular framing (lineage through Aristotle and Descartes; Socratic questioning; Five Whys). Not an effectiveness study.
- Internal cross-references: [Working Backwards](../product/working-backwards.md) and [Invariants](../engineering/invariants.md). Each identifies its own sources.
