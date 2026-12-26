---
id: invariants
title: Invariants
kind: concept
domains: [engineering]
status: starter-reviewed
reviewed: 2026-12-26
evidence: source-screened original synthesis; not user-validated
---

# Invariants

## Essence and mechanism
An invariant specifies a property that must hold at designated boundaries of a system's valid state. It turns correctness from checking examples into preserving a condition across every permitted transition. A representation invariant concerns an internal data representation; a domain invariant concerns what the business or problem permits.

## Recognition and application
When several operations modify shared or encapsulated state, articulate valid state first. Define the state, invariant, initial validity and allowed transitions. Encapsulate mutation, validate external input, test success/failure and consider concurrency: an invariant checked before a mutation is not necessarily preserved by concurrent mutations.

## Worked example and boundary
A fixed-size room booking system permits at most 10 confirmed seats. A check that admits one more reservation while count is 9 seems valid, but two overlapping checks might both admit a reservation. Enforce the constraint at the appropriate transaction/coordination boundary. Different layers may have different consistency contracts; do not require instantaneous global consistency without a real need.

## Practice
Design the seat booking rule. List valid states, permitted transitions, failure behavior, and two interleavings that should be rejected or serialized. Test the boundary at zero and ten and distinguish domain correctness from successful API responses.

## Connections
- [Idempotency](idempotency.md) — repeated intent must preserve the invariant.
- [Bounded flow](bounded-flow.md) — a queue capacity can be an invariant.
- [Technology selection](technology-selection.md) — prefer enforceable deterministic checks over model judgment.

## Sources
- [MIT Software Construction, Abstraction Functions & Rep Invariants](https://web.mit.edu/6.005/www/fa16/classes/12-abstraction-functions-rep-invariants/), 2016: valid abstract representations, checking and preservation. The booking example and concurrent-state application are original synthesis; actual consistency depends on implementation.
