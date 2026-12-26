---
id: idempotency
title: Idempotency and safe retries
kind: concept
domains: [engineering, distributed-systems]
aliases: [idempotent API, idempotency key, safe retries, client token, deduplication]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: defined in the HTTP standard (RFC 9110); design guidance and documented behaviour from AWS and Stripe; no comparative outcome data
summary: An operation is idempotent when repeating the same logical request has the same intended effect as doing it once, which is what makes retrying after a timeout or lost response safe.
---

# Idempotency and safe retries

## Essence

The effect of repeating the same logical operation should match performing it once. A client may lose the response even though the server completed a mutation; retrying blindly can then duplicate it. Idempotency is a property of the *intended effect*, not identical response bytes and not exactly-once network delivery.

## Origins and first principles

- **Mathematical root.** A function f is idempotent when f(f(x)) = f(x): applying it again changes nothing.
- **Standard definition for HTTP (normative).** RFC 9110 defines a method as idempotent when multiple identical requests have the same intended effect on the server as a single one; PUT, DELETE and the safe methods (GET, HEAD, OPTIONS, TRACE) are idempotent. The property applies only to what the user requested; the server may still log each request or keep revision history ([RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)).
- **The irreducible ambiguity (causal).** A request between two nodes can fail before it reaches the server, partway through processing, or after the server succeeded but before the reply arrived. In the last two cases the client cannot tell whether the effect happened ([Leach, Stripe, 2017](https://stripe.com/blog/idempotency)). Timeouts make this ambiguity routine, not exotic.
- **Retries are necessary.** Many transient faults clear on retry, so SDKs retry by default ([Featonby, AWS Builders' Library](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)). Given necessary retries plus unavoidable ambiguity, the only safe mutations are ones whose repetition is harmless.

## How it works

1. **Name the intent.** The caller attaches a unique, caller-scoped key to one logical operation (Stripe `Idempotency-Key`, EC2 `ClientToken`) and reuses that same key on every retry. AWS rejects hashing the request parameters as the identity, because two identical requests can be legitimately distinct (launching two identical instances; buying the same item twice).
2. **Record the outcome atomically with the effect.** The server stores the key, the original parameters and the result in the same durable transaction as the mutation. If the key and the effect can be committed separately, a crash between them recreates the problem.
3. **On a repeat with matching parameters, return an equivalent outcome** rather than performing the work again. AWS favours a response with the same meaning as the original over an error such as "ResourceAlreadyExists", which leaves the caller uncertain.
4. **On a repeat with different parameters, return a conflict/validation error.** The caller probably meant a different intent; this requires storing the original parameters.
5. **Handle concurrency.** Two copies of the same request in flight at once must not both execute; one waits or gets a retryable conflict.
6. **Define retention and expiry.** Keys cannot be kept forever. After expiry, a repeat is treated as new, so the guarantee is bounded in time.
7. **Check downstream boundaries.** A local idempotency table does not make external effects (emails, partner calls, payments) exactly-once unless each downstream call is also idempotent or the workflow can recover from a crash at each durable step.

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Service
  participant DB as Store (key + effect, one transaction)
  C->>S: Create(key=R1, params)
  S->>DB: insert key R1, params, perform effect, save result
  S--xC: response lost (timeout)
  C->>S: Create(key=R1, params) retry
  S->>DB: R1 exists, params match
  S-->>C: original result, no second effect
```

## Case study

**Case type:** documented

**Sources:** [Stripe API reference, Idempotent requests](https://docs.stripe.com/api/idempotent_requests) and [Brandur Leach, "Designing robust and predictable APIs with idempotency", Stripe blog, 2017](https://stripe.com/blog/idempotency).

- **Situation.** A payments API is the canonical case where a duplicate effect is costly: a client that times out on "charge the customer" cannot know whether the charge happened, but must eventually succeed. Leach's post frames the three failure points and says operations that must happen exactly once, such as charging a customer, need idempotency keys.
- **How the idea is applied (documented behaviour).** For API v1, the client sends an `Idempotency-Key` (up to 255 characters; Stripe suggests V4 UUIDs and warns against using sensitive data such as emails as keys). Once endpoint execution begins, Stripe saves the status code and body of the first request with that key and returns the saved response to retries, including `500` errors. The idempotency layer compares incoming parameters with the original and errors if they differ. If parameters fail validation or the request conflicts with another concurrently executing request, no result is saved and the request can be retried. Keys are removed after they are at least 24 hours old, after which a reused key is treated as a new request. All v1 `POST` requests accept keys; `GET` and `DELETE` do not need them because they are idempotent by definition. Stripe's docs describe API v2 as going further: retries do not repeat successful operations, and failed or partially failed work is retried to completion where possible. Leach also recommends clients retry with exponential backoff and jitter to avoid a thundering herd against a recovering server.
- **Outcome.** The sources document the design and behaviour, not measured duplicate-charge rates; no outcome statistics are claimed here.
- **Counterfactual.** Without a key, a client that times out has only bad options: retry and risk a double charge, or give up and risk no charge. Note the design choices that bound the guarantee: replaying a saved `500` means the key fixes the *outcome*, so a client wanting a fresh attempt must use a new key; and the 24-hour window means a retry after a day is a new operation.

## Real-world examples

- **Cloud resource creation (documented).** EC2 `RunInstances` uses a `ClientToken`; AWS SDKs and CLI generate a token when the caller omits one and reuse it on retries. AWS keeps idempotency records for the resource's lifetime plus a buffer, and a late retry after termination still gets an equivalent response ([Featonby](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)).
- **HTTP methods (documented).** PUT "set the resource to this state" is idempotent; POST "append" is not. RFC 9110 says a client should not automatically retry a non-idempotent request unless it knows the request is effectively idempotent or can tell the original was never applied, and a proxy must not automatically retry it ([RFC 9110 §9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)).
- **Message consumers (illustrative).** At-least-once queues redeliver messages; consumers stay correct by recording processed message IDs in the same transaction as the effect, or by making the effect a state-setting upsert. AWS's backlog article notes that visibility timeouts can cause duplicate processing of long-running messages ([Yanacek](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs)).
- **AI agents calling tools (illustrative).** An agent loop that retries a "create ticket" or "send payment" tool call after a timeout needs the same key discipline; model reasoning does not make a side effect safe to repeat.
- **Elevator call button (illustrative analogy).** Pressing it again does not summon a second elevator. The analogy breaks because the button is naturally idempotent state, whereas most business operations must be made idempotent by design.

## When to use it

Recognition cues, in an engineer's words:

- "The client timed out, but did the order go through?" "We got a duplicate charge / duplicate booking / two tickets."
- "Is it safe to turn on retries in the SDK for this call?" "Should this endpoint be POST or PUT?"
- "Our queue is at-least-once; how do we avoid processing a message twice?"
- "The job crashed halfway; can we just rerun it?" "We're replaying events after an outage."
- "How long do we keep the dedup table?" "What should we return when the same request comes in again?"
- Designing payment, provisioning, booking, messaging or workflow APIs; any mutation that crosses a network.
- Necessary condition: a mutation can be attempted more than once (retries, redelivery, resume, user double-click).

**Not when:**

- The operation is read-only or already naturally idempotent (setting a value, deleting by ID), and you only need to confirm it.
- You genuinely want each request to be a new effect and duplicates are impossible or harmless (append-only analytics events where counts are approximate).
- The problem is overload from retries; idempotency makes retries correct, not cheap (see bounded flow).

## Common mistakes

- **Using a hash of the request as the key,** which collapses two intentional identical purchases into one.
- **Generating a new key on each retry,** which defeats the mechanism; the key must be created once per intent and reused.
- **Storing the key separately from the effect,** so a crash between them leaves a key with no effect or an effect with no key.
- **Treating a repeated key with different parameters as a new intent** instead of a conflict.
- **Returning "already exists" errors to retries,** leaving the caller unsure whether it succeeded.
- **Assuming HTTP method semantics deduplicate application side effects.** RFC 9110's property covers the requested effect only; a downstream email or partner call is not covered.
- **Forgetting expiry and concurrency:** no defined behaviour after the key is deleted, or two concurrent copies both executing.
- **Confusing idempotency with exactly-once delivery.** Delivery can be at-least-once; the effect is made at-most-once by deduplication.
- **Using personal data as keys;** Stripe advises against it.

## Try it now

**Prompt (about 12 minutes).** Sketch a retry-safe seat-booking endpoint `POST /bookings {user, show, seat}`.

1. Decide who generates the idempotency key and when, and where it is stored relative to the booking row.
2. Walk through six cases and write the response for each: (a) duplicate request, same parameters; (b) same key, different seat; (c) response lost, client retries; (d) two copies of the same request arrive concurrently; (e) retry after the key has expired; (f) the server crashes after the booking commits but before the confirmation email is sent.
3. State in one sentence the guarantee your system actually provides.

**How to check.** (a) and (c) return the original booking, no second row. (b) returns a conflict error. (d) one executes, the other waits or gets a retryable conflict; a unique constraint on the key enforces it. (e) is treated as new; your guarantee must say "within N hours". (f) is the trap: the booking is safe, but the email is a separate effect; you need an outbox or a resumable step whose own retries are deduplicated. If your guarantee sentence claims "exactly once" without naming the time window and the email boundary, revise it.

**Changed case.** The same user intentionally books two identical seats in two separate requests a minute apart. Does your design allow it? (It must, which is why the key identifies the intent, not the parameters.)

## Limits and counterexamples

- **Bounded in time.** Every practical implementation expires keys (Stripe v1: removed after at least 24 hours; AWS: resource lifetime plus a buffer). Late retries outside the window are new operations.
- **Bounded in space.** A key protects only the effects committed within the same atomic boundary. Cross-service effects need their own idempotency or a saga/outbox design.
- **Cost and complexity.** AWS notes idempotent, ACID-compliant services add cost and complexity and recommends choosing the rigor that fits the solution.
- **Replay can freeze a failure.** Replaying a saved error (Stripe v1 replays `500`s) is consistent but means recovery needs a new key or a design like Stripe's v2 that retries to completion.
- **Does not address overload.** Safe retries still consume capacity; without backoff and budgets, idempotent retries can still cause a retry storm.
- **Non-deterministic operations** ("assign the next available seat") need the outcome stored, not recomputed, on retry.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| Idempotent = same intended effect for repeated identical requests; PUT/DELETE/safe methods qualify | Normative standard (RFC 9110, 2022) | Covers requested effect only, not logs or side effects |
| Caller-supplied keys, parameter checks, equivalent responses and bounded retention make retries safe | Practitioner design guidance (AWS Builders' Library) and documented production API behaviour (Stripe) | Pattern descriptions, not proofs; correctness depends on atomic storage in a specific implementation |
| Stripe v1 specifics (255 chars, 24 h removal, replay incl. 500s, no save on validation failure or concurrent conflict) | Official vendor documentation, read 2026-12-26 | Vendor behaviour can change; v2 differs |
| Idempotency reduces duplicate effects in practice | Not measured in these sources | No outcome data claimed |
| Agent tool-call and elevator examples | Illustrative | Not evidence |

## Connections

- **specializes** [Invariants](invariants.md) — an idempotency key enforces one specific invariant, at most one durable effect per caller-scoped intent, and it holds only if checked in the same atomic step as the mutation.
- **complements** [Bounded flow and backpressure](bounded-flow.md) — idempotency makes a retry correct while retry budgets, backoff and jitter make it affordable; a system needs both to survive timeouts under load.
- **applies-in** [Technology and Feature Judgment](technology-selection.md) — deterministic workflows and bounded agents with retries and checkpoints are only safe when each side-effecting step or tool call is idempotent.

## Sources

- R. Fielding, M. Nottingham, J. Reschke (eds.), IETF (2022). [RFC 9110: HTTP Semantics, §9.2.2 Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2). Definition, which methods are idempotent, automatic-retry rules, scope limited to the requested effect.
- Malcolm Featonby, AWS Builders' Library. [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). Caller-provided client tokens, rejection of parameter hashing, equivalent responses, late requests and retention, parameter-mismatch errors, cost trade-off. An engineering pattern, not proof of any specific implementation.
- Stripe. [API reference: Idempotent requests](https://docs.stripe.com/api/idempotent_requests). Documented key behaviour for API v1 and v2 used in the case study.
- Brandur Leach, Stripe (2017). [Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency). Three failure points, keys for exactly-once operations such as charges, exponential backoff with jitter.
- David Yanacek, AWS Builders' Library (2019). [Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs). Visibility timeouts can cause duplicate processing.
- The seat-booking exercise, the reservation and agent examples are original synthesis.
