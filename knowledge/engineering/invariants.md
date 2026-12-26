---
id: invariants
title: Invariants
kind: concept
domains: [engineering, software-design]
aliases: [rep invariant, representation invariant, domain invariant, business rule, consistency constraint, safety property]
level: foundation
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual foundation from software-construction teaching material and database documentation; one accident investigation read as interpretation; no comparative outcome data
summary: An invariant is a property that must hold at every designated boundary of a system's valid state, so correctness means every permitted transition, including concurrent ones, preserves it.
---

# Invariants

## Essence

An invariant specifies a property that must hold at designated boundaries of a system's valid state. It turns correctness from checking examples into preserving a condition across every permitted transition. A representation invariant concerns an internal data representation; a domain invariant concerns what the business or problem permits ("at most 10 confirmed seats", "account balance never below zero", "beam never on unless the hardware is configured for that mode").

## Origins and first principles

- **Induction (mathematical).** If the initial state satisfies property P, and every allowed transition maps a P-state to a P-state, then every reachable state satisfies P. That is the whole argument; everything else is about making "every allowed transition" true in practice.
- **Abstract data types (software-construction teaching).** MIT 6.005 defines an invariant as a property that is always true of an object for its whole lifetime, and argues a good abstract data type enforces its own invariants rather than relying on clients. A rep invariant says which representation values are legal; an abstraction function maps legal representations to the abstract values they mean. An invariant holds for all instances if creators and producers establish it, mutators and observers preserve it, and there is no *rep exposure* (outside code holding a reference to mutable internals) ([MIT 6.005, Reading 12](https://web.mit.edu/6.005/www/fa16/classes/12-abstraction-functions-rep-invariants/)).
- **Concurrency breaks the induction step.** The proof assumes transitions happen one at a time. Two transitions that each preserve P alone can interleave into a state violating P. Databases address this with isolation levels and locks.

This is a conceptual and mathematical tool, not an empirical finding: its value lies in turning a vague "should be correct" into a checkable property.

## How it works

1. **State the valid states** in one sentence each: what must always be true (e.g., `0 ≤ confirmed ≤ capacity`; "each booking references an existing show").
2. **Establish at creation.** Constructors and migrations produce only valid states. Validate external input at the boundary.
3. **Encapsulate mutation.** Allow changes only through operations that check and preserve the invariant; prevent rep exposure (private fields, defensive copies).
4. **Check at the right boundary.** Assert the invariant after each mutation (`checkRep()` in MIT 6.005's terms) in tests and, where cheap, at runtime, so bugs surface near their cause.
5. **Make the check atomic with the change under concurrency.** "Check then act" across two steps is unsafe if another actor can act in between. Use a transaction at an isolation level that prevents the anomaly, an explicit lock, a conditional write, or a database constraint. PostgreSQL's documentation warns that transactions at Repeatable Read that try to enforce business rules are unlikely to work correctly without explicit locks, and shows two concurrent transactions each reading a sum and inserting a row so that the committed result matches no serial order; at Serializable, one of them fails with a serialization error and must be retried ([PostgreSQL docs, Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)).
6. **Enforce in more than one independent layer for safety-critical properties,** so a single software defect cannot violate the invariant.

**Worked example (original).** A room permits at most 10 confirmed seats. The rule "admit a reservation if count < 10" looks correct, but two overlapping requests that both read count = 9 can both admit, giving 11. Enforce the constraint where the write happens: a conditional update (`UPDATE ... SET count = count + 1 WHERE count < 10`), a serializable transaction with retry, or a uniqueness/capacity constraint. Different layers may have different consistency contracts; do not require instantaneous global consistency without a real need.

## Case study

**Case type:** interpretation

**Source:** [Nancy G. Leveson and Clark S. Turner, "An Investigation of the Therac-25 Accidents", IEEE Computer 26(7), July 1993](https://web.stanford.edu/class/cs240/old/sp2014/readings/therac-25.pdf). The authors frame the accidents as system-safety and software-engineering failures; they do not use "invariant" as their organising term. Reading the case as a violated invariant is my interpretation.

- **Situation.** The Therac-25 was a computer-controlled radiation therapy machine. Between June 1985 and January 1987, six known accidents involved massive overdoses, with deaths and serious injuries. Compared with earlier models, the Therac-25's software carried more responsibility for safety: the manufacturer chose not to duplicate the existing hardware safety mechanisms and interlocks.
- **How the model applies.** The safety-critical invariant can be stated as: *whenever the beam is on, the machine's physical configuration matches the selected mode and energy*. In the Tyler accidents (including East Texas Cancer Center, April 1986), the operator entered a prescription, then quickly edited the mode. The paper explains that a shared variable held the mode/energy; one concurrently running task used part of it to position the collimator/turntable while another used the other part to set operating parameters, and the software had no check for incompatibility between them. Edits made during the roughly 8-second magnet-setting phase were not detected. Each task was locally reasonable; their interleaving produced a state outside the invariant, and nothing independent enforced it.
- **Outcome.** Patients received massive overdoses; the April 1986 patient died on 1 May 1986. The specific bug was fixed by changing when a flag was cleared. The authors' wider lesson is that focusing on particular software bugs is not the way to make a safe system: the general design relied on software alone for safety.
- **Counterfactual (documented contrast).** The earlier Therac-20 shared related software, and a physicist found the same class of editing error there, but on that machine it only blew fuses and shut the unit down, because the Therac-20 had independent hardware protective circuits and mechanical interlocks. The same software defect met an independently enforced invariant and failed safe.

## Real-world examples

- **Abstract data types (documented).** MIT 6.005's rep invariants and `checkRep()` show invariants established by creators and preserved by mutators, with rep exposure as the main leak ([MIT 6.005](https://web.mit.edu/6.005/www/fa16/classes/12-abstraction-functions-rep-invariants/)).
- **Database business rules (documented).** PostgreSQL's class/value example shows a serialization anomaly at Repeatable Read; Serializable makes a set of individually correct transactions behave as if run one at a time, at the cost of retries ([PostgreSQL docs](https://www.postgresql.org/docs/current/transaction-iso.html)).
- **Idempotency (documented in its own note).** "At most one durable effect per intent key" is an invariant that must be checked atomically with the mutation.
- **Double-entry bookkeeping (illustrative).** Debits equal credits after every posting; a single invariant catches whole classes of errors without inspecting each transaction's meaning. It does not catch an entry posted to the wrong account with the right amount.
- **Content validators (illustrative).** A linter that checks every note has stable IDs and valid links enforces representation invariants on a knowledge base; passing it proves structure, not truth.
- **Physics conservation laws (illustrative analogy).** Conservation of energy constrains every allowed transition in the same way. The analogy breaks because nature enforces physical laws, whereas software invariants hold only if code enforces them.

## When to use it

Recognition cues, in an engineer's words:

- "We somehow ended up with 11 bookings for 10 seats." "The balance went negative even though we check it."
- "This bug only happens under load / when two users click at the same time."
- "Where should this validation live: the API, the service, or the database?"
- "Several code paths update this object; how do I make sure they don't corrupt it?"
- "What should a property-based test or assertion actually assert?"
- "The data is in a state that 'can't happen'." "How do I review this state machine?"
- Designing a domain model, state machine, ledger, inventory, scheduler or any safety interlock; reviewing concurrent code; writing property-based tests.
- Necessary condition: there is state that multiple operations change, and you can say what valid state means.

**Not when:**

- The system is a stateless transformation; tests of input/output examples may be enough.
- The "rule" is a preference that legitimately varies (ranking quality); then it is an objective to optimise, not an invariant to enforce.
- You cannot yet define valid state; first clarify requirements rather than freezing a guess into hard constraints.

## Common mistakes

- **Checking before the mutation, not atomically with it,** so concurrent writers both pass (check-then-act race).
- **Enforcing only in the UI or API layer** while background jobs, migrations or other services write directly.
- **Rep exposure:** returning a mutable internal list lets callers break the invariant without going through your methods.
- **Confusing a successful API response with domain correctness.** A 200 OK does not mean the state is valid.
- **Demanding global, instantaneous consistency** everywhere when a weaker contract per layer would do, which adds cost and coordination.
- **Relying on a single software layer for a safety-critical invariant** (the Therac-25 lesson).
- **Writing invariants so weak they always hold** (e.g. "count is an integer") or so strong they block legitimate states.

## Try it now

**Prompt (about 12 minutes).** Design the booking rule for a 10-seat room.

1. Write the invariant(s) in one line each.
2. List the operations (book, cancel, change seat, admin override) and, for each, why it preserves the invariant.
3. Write two interleavings of concurrent operations that would violate the invariant if checks are not atomic, and state how your design rejects or serialises each.
4. Name the boundary values to test.

**How to check.** A good answer includes `0 ≤ confirmed ≤ 10` and "no seat booked twice". Interleavings: two bookings both reading 9; a cancel and a book interleaved so the count is updated from a stale read. The design uses a conditional write, a constraint or a serializable transaction with retry, not a read followed by a separate write. Boundaries: 0, 9, 10, and an attempt at 11; cancel at 0. Check that admin override either preserves the invariant or is explicitly allowed to change it (and then the invariant must say so). Also state what the API returns when a booking is rejected; failure behaviour is part of the design.

**Changed case.** Now bookings are taken in two regions that may lose contact with each other for minutes. Can you still guarantee `≤ 10` without coordination? (Expected: not without pre-allocating seats to each region or accepting a reconcile/overbook policy; this is a consistency trade-off, not a coding fix.)

## Limits and counterexamples

- **Invariants are only as good as their statement.** Therac-25-style failures need the right invariant (physical configuration matches mode), not just internal data validity.
- **Enforcement can be costly.** Serializable isolation needs retries; distributed invariants need coordination that reduces availability or latency. Sometimes a compensating process (detect and repair) is the better trade.
- **Checks at runtime can be expensive** for large structures; MIT 6.005's `checkRep()` is often a test-time or debug-time tool.
- **Not every rule should be hard.** Business rules change; encoding a temporary policy as a database constraint can make legitimate exceptions impossible.
- **Static validation proves structure, not truth.** A record can satisfy every invariant and still be wrong about the world.
- **For safety-critical systems, invariants in code are not enough;** independent hardware interlocks, hazard analysis and expert review are needed.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Invariants established at creation and preserved by every transition hold for all reachable states | Mathematical induction; standard software-construction teaching (MIT 6.005) | Assumes no rep exposure and sequential transitions |
| Lower isolation levels permit anomalies that break business rules unless locks or Serializable are used | Official database documentation (PostgreSQL) with a worked example | Specific to PostgreSQL semantics; other databases differ |
| Therac-25 overdoses arose from a concurrency defect with no independent enforcement, while the Therac-20's hardware interlocks made a related defect fail safe | Detailed accident investigation from public documents (Leveson and Turner, 1993) | Authors note they could not verify some facts first-hand; the invariant framing is my interpretation |
| Bookkeeping, validator and physics examples | Illustrative | Not evidence |

## Connections

- **applies-in** [Bounded flow and backpressure](bounded-flow.md) — a queue bound or in-flight limit is a resource invariant, and it holds only if every enqueue path, including retries, checks it atomically.
- **applies-in** [Technology and Feature Judgment](technology-selection.md) — policy, permissions and records need invariants enforced by deterministic code or database constraints, which is why the playbook keeps models out of that authority.
- **analogous-to** [Feedback loops](../systems/feedback-loops.md) — a balancing loop pulls a system back toward a set point after drift; the analogy breaks because an invariant forbids the violating transition instead of correcting it afterwards.
- **complements** [First-principles thinking](../decision/first-principles-thinking.md) — stating what must always be true of a system is reasoning from its axioms; invariants then make those axioms checkable on every change.
- **contrasts** [Goodhart's law](../systems/goodhart-law.md) — an invariant is checked directly against the property that must hold, so there is no proxy to drift, whereas Goodhart's law bites when a target is set on an indirect measure; prefer an invariant check where the goal itself is observable.
- **analogous-to** [Little's Law](../engineering/littles-law.md) — both are relations that must hold at a defined boundary, and a violation signals an error; the analogy breaks because an invariant is a design rule the system must enforce, while Little's Law holds automatically and a mismatch points to bad measurement, not a broken system.
- **complements** [Map versus territory](../reasoning/map-vs-territory.md) — an invariant check is a scheduled comparison of the system's actual state against what the design assumes, the direct territory check that a diagram or spec cannot give.

## Sources

- MIT 6.005 Software Construction (Fall 2016). [Reading 12: Abstraction Functions & Rep Invariants](https://web.mit.edu/6.005/www/fa16/classes/12-abstraction-functions-rep-invariants/). Definitions of invariant, rep invariant and abstraction function; `checkRep()`; rep exposure; preservation by creators, producers and mutators. The booking example and concurrent-state application are original synthesis; actual consistency depends on implementation.
- PostgreSQL Global Development Group. [Documentation: Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) (current version, read 2026-12-26). Serialization anomalies at Repeatable Read, the class/value example, warning about enforcing business rules without locks, Serializable with retries.
- Nancy G. Leveson and Clark S. Turner (1993). [An Investigation of the Therac-25 Accidents](https://web.stanford.edu/class/cs240/old/sp2014/readings/therac-25.pdf), IEEE Computer 26(7), pp. 18–41 (reprint). Case study facts: six accidents 1985–1987, reduced hardware interlocks, the shared-variable editing race, Therac-20 contrast, and the lesson about system design over individual bugs.
