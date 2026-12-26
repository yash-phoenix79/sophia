---
id: idempotency
title: Idempotency and safe retries
kind: concept
domains: [engineering]
status: starter-reviewed
reviewed: 2026-12-26
evidence: source-screened original synthesis; not user-validated
---

# Idempotency and safe retries

## Essence and mechanism
The effect of repeating the same logical operation should match performing it once. A client may lose the response even though the server completed a mutation. Retrying blindly can duplicate the mutation. Idempotency is a property of the intended effect, not necessarily identical response bytes or exactly-once network delivery.

## Recognition and application
Look for retries, timeouts, duplicate events, resuming work and uncertain completion. For a creation API, consider a caller-scoped unique intent key, validation of matching request parameters and atomic recording of the operation's durable result with its mutation. A repeated key with different parameters is a conflict, not a new intent. Define retention and behavior after key expiry. Inspect the actual storage and downstream transaction boundaries; a local key alone does not make external effects exactly once.

## Worked example and boundary
A reservation API gets intent key R1 and creates one booking. Its reply is lost; a repeat of R1 with the same parameters yields the prior outcome instead of creating another booking. Two genuinely different reservations need different keys. A request hash alone may mistakenly collapse two intentional identical purchases. A crash between ledger update and side effect can still create inconsistency unless the design handles recovery.

## Practice
Sketch a retry-safe seat booking flow, then test duplicate requests, changed parameters, a lost response, concurrent retries, key expiry and a crash at each durable boundary. Explain what guarantee the system actually provides.

## Connections
- [Invariants](invariants.md) — constrain the valid durable state.
- [Bounded flow](bounded-flow.md) — retry storms can overload dependencies.
- [Technology selection](technology-selection.md) — start with a deterministic tested mechanism.

## Sources
- [RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), 2022: HTTP method effect semantics. Method guarantees do not imply all application side effects are deduplicated.
- [AWS Builders' Library, Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/): caller identifiers, atomicity, parameter conflicts and late requests. An engineering pattern, not proof of a specific implementation.
