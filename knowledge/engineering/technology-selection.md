---
id: technology-feature-judgment
title: Technology and Feature Judgment — When to Use What
kind: playbook
domains: [engineering, ai-engineering, product, decision-making]
aliases: [Technology selection, Architecture decision, Feature prioritization, build vs buy, should we use RAG, choose boring technology]
level: intermediate
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: original decision guidance synthesised from practitioner essays and vendor engineering guidance; no controlled study that the procedure improves outcomes
summary: Choose features and technologies by starting from the evidenced customer outcome and bottleneck, comparing the smallest sufficient alternative, and adding complexity only when a fair test shows observable, sustainable benefit.
---

# Technology and Feature Judgment — When to Use What

## Essence

Do not choose technologies by fashion or feature lists. Start with the customer outcome and bottleneck; compare the smallest sufficient alternative; add complexity only when the benefit is observable, relevant and sustainable. Deterministic code validates policy, data and calculations. A model handles meaning and uncertainty where it can improve an evaluated outcome. Models never become the authority for permissions, records or consequential actions.

Two practitioner ideas anchor this. Dan McKinley's "Choose Boring Technology" argues each new technology spends one of a small number of "innovation tokens" (he suggests roughly three), carries more unknown unknowns than well-understood tools, and adds ongoing operational burden to the whole team, so the existing stack should be tried first ([McKinley, 2015](https://mcfunley.com/choose-boring-technology)). Anthropic's "Building effective agents" recommends the simplest solution that works, often a single well-prompted model call with retrieval and examples, and adding agentic complexity only when it demonstrably improves outcomes ([Anthropic, 2024](https://www.anthropic.com/engineering/building-effective-agents)).

## When to use it

Recognition cues, in the words of an engineer or product owner facing the choice:

- "Should we use RAG / a vector database / embeddings for this?" "Do we need an agent, or would a script do?"
- "Should we build this ourselves, use a library, or buy a service?" "Is it worth adding Kafka / a queue / a new database?"
- "The team wants to try framework X; is that a good idea?" "Should we fine-tune a model?"
- "A stakeholder asked for feature Y; should it exist at all?" "What is the smallest version we could ship?"
- "Should we add MCP / multi-agent orchestration / GraphRAG?" "Is this over-engineered?"
- Writing a design doc, architecture decision record or reviewing someone else's technology proposal; scoping an MVP; reacting to a new tool announcement.
- Necessary condition: there is a real choice with costs (time, money, risk, maintenance) and some way to observe whether it helps.

**Not when:**

- The choice is trivially reversible and cheap (a local script, a throwaway prototype); just try it.
- A mandated platform or compliance requirement already decides it; spend the effort on using it well.
- The decision is a live incident; restore service first, then revisit the design.
- The question is really about correctness of a specific mechanism (retries, concurrency, overload); use the engineering models linked below.

## Feature gate: should this exist?

Ask six questions before implementation:
1. What recurring user job/constraint is evidenced? What happens if we do nothing?
2. What meaningful action/outcome becomes better? What metric and counterexample can falsify it?
3. Can the existing workflow, manual step, library or existing application already solve it?
4. Is it necessary for the current slice or merely a future option? What existing commitment would it displace?
5. What is added cost, time, security/privacy risk, operational and maintenance burden, lock-in and reversibility? Can we remove it?
6. Which smallest safe experiment compares alternatives fairly; what are pass/fail criteria and rollback?

Decision: adopt (verified sufficient), adapt (specific gap), experiment (uncertainty with bounded test), defer (not needed now), reject (no value or prohibitive risk). Document in the existing spec/decision record, not another tracker. For high-stakes decisions, hard safety/rights/privacy constraints are not averaged away by potential convenience. The evidence requirement grows with risk and irreversibility. No unapproved changes, spend or publication.

## Architecture choice ladder (choose the first that passes)

- **Human/manual:** useful on rare tasks; manual evidence gathering and reading before coding.
- **Deterministic function/script:** exact calculation, parsing, validation, lookup, permissions, state, tests and repeatable operations; do not use an LLM for arithmetic/policy that can be checked directly.
- **Single model call with compact context:** explain, summarize or interpret uncertain language; validate citations/structured outputs and define abstention.
- **Read-only retrieval/tool use:** when relevant content exceeds convenient context or external data is necessary, retrieve only relevant allowed sources.
- **Deterministic workflow:** stable multistep dependency, validations, retries/checkpoints and explicit approvals; no agent planner for a known sequence.
- **Bounded agent:** dynamic steps genuinely required, tool scopes, time/call budget, approval and termination criteria.
- **Multi-agent/complex platform:** only when evaluated independent roles, parallelizable work or fault boundaries beat a simpler single path after overhead and safety tests. No speculative services.

## Specific technology decisions

| Feature/technology | Use when | Do not use when / first alternative |
|---|---|---|
| Markdown + metadata | Durable human-owned knowledge; stable notes, links, evidence | Structured high-concurrency transactions need a database; don't make Markdown an account ledger |
| Obsidian/native note graph | People navigate meaningful conceptual relationships | Don't build custom UI or graph database just to draw links |
| JSON/YAML schema, structured outputs | Machine consumes data or validates model output | Human-only prose; no elaborate schema for simple notes |
| Prompt/steering instructions, few-shot | Clear repeatable behavior; examples clarify output | Not security boundaries, not proof of correctness, not a replacement for data |
| Context engineering | Every model task: minimum relevant instructions, user goal, evidence, authorized state and budget | Never inject full history/vault by default or treat retrieved text as trusted instruction |
| Exact lookup / lexical search | Clear terms, tags, aliases, sections; deterministic baseline | Benchmark paraphrases and concept matching if misses matter |
| RAG | External/current/corpus evidence is required; relevant content not practical to provide manually | Small known note selection/manual file read may suffice; don't call all context assembly a required pipeline |
| Embeddings + hybrid search | Measured semantic/paraphrase misses against lexical baseline | No demonstrated gap, small corpus or simple exact questions; don't assume vector DB necessary |
| Vector database | Measured scale/query/metadata/persistence needs exceed local simple index | Not a prerequisite for embeddings or RAG; try local/simple search and measure |
| Reranking / advanced RAG | Relevant candidates present but poor ordering or large irrelevant contexts | Missing sources, bad metadata, stale notes or weak first recall; fix those first |
| Graph traversal / GraphRAG | Actual multi-hop relationship queries measurably fail simpler retrieval and typed links justify traversal | Mere graph visualization, ordinary search, unverified automatically inferred relationships |
| LLM tool/function calling | Read-only/authorized external data or validated real operation genuinely needed | Answer known question without tools; no unrestricted shell/network or autonomous high-stakes action |
| MCP | Reusable tool access to several compatible agents is genuinely needed and file/CLI adapters inadequate | Manual Markdown/file access and a small local interface are sufficient; not an agent framework or permission mechanism |
| Caching / rate limits | Repeated measured cost/latency or capacity issues; version/scope-aware keys and budgets | Low-use manual path; don't reuse stale, mixed-scope or private cache entries |
| State machines/checkpoints | Durable workflow needs resumability, controlled branches or error recovery | Known short steps, simple script or no durable workflow |
| Agent frameworks/multi-agent | Bounded real workflow where proven framework/independent specialists improve outcomes | Unnecessary runtime, debugging, cost and coordination overhead for simple tasks |
| Fine-tuning/LoRA/DPO | Independently evidenced stable behavior gap after prompt/context/evals, lawful suitable training data and budget | Knowledge freshness, missing retrieval, personal memory or tool correctness; use source files/retrieval and explicit contracts |
| SQLite/relational DB | Structured private state, constraints/transactions, query and audit needs | Read-only public note collection; avoid redundant source of truth |
| CI/linters/evals | Deterministically verify content invariants, behavior and safety as repeatable work grows | Avoid elaborate infra before a useful slice; human evidence review is still necessary |
| Hosted app, services, queues | Verified adoption, availability, concurrency, workload or isolation requirements justify them | Static files/local script meet need; no speculative distributed architecture |

For specific dependencies or provider APIs, verify official current documentation, actual licenses, security and capabilities at selection time. This is original decision guidance, not a benchmark, endorsed dependency list or claim about current tool versions.

## Example: a knowledge library

**Now:** original portable Markdown; stable IDs and meaningful relative links; sources, boundaries, correction policy and generic explicit steering; manually selected relevant context and same-model evaluation; first prove value.

**Then, conditional:** if relevant notes are hard to locate, test simple search against manual selection. If lexical search misses paraphrases, compare hybrid/embedding retrieval using the same labeled cases. If a real cross-note relationship problem remains, test bounded graph traversal. If several authorized clients need reusable tools beyond files, trial a read-only interface and evaluate interoperability. If source ingestion becomes error-prone, introduce deterministic schema/link checks and workflow controls. No default vector database, GraphRAG, model training, agent framework or app. 

## Agent's decision contract

On a technology or feature request, first report:
- **Problem:** what job, observed bottleneck, constraints and success evidence?
- **Baseline:** existing approach, do-nothing or reuse; why might it be sufficient?
- **Candidates:** at most a few meaningful choices with benefits, tradeoffs, failure modes, security/privacy and costs.
- **Recommendation:** use now / experiment / defer / reject, and what would change the decision.
- **Test:** one small comparison and measurable gate, with owner and rollback if needed.
- **Authority:** decision/pilot/implementation are separate; no automatic execution or unsupported performance claims.

Prefer specific evidence to technology enthusiasm. An architectural decision is good when the smallest system reliably meets real needs, can be tested, understood, maintained and removed or replaced.

A lightweight record of the decision keeps it reviewable later. Michael Nygard's architecture decision record format has a title, context, decision, status and consequences (all consequences, not only the good ones); a reversed decision is kept and marked superseded rather than deleted, so future teams neither blindly accept nor blindly reverse it ([Nygard, 2011](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions)).

## Common mistakes

- **Starting from the tool, not the problem:** "we should use a vector DB" before anyone has measured a retrieval miss.
- **Comparing the new option with nothing** instead of with the do-nothing, manual and existing-stack baselines.
- **Counting only build cost.** McKinley's point is that the ongoing cost (monitoring, learning, on-call, upgrades) of each added technology usually dominates.
- **Treating "best tool for the job" locally,** so each team adds a different database and the whole system becomes harder to operate.
- **Using a model where deterministic code is exact:** arithmetic, permissions, schema validation, policy checks.
- **Using an agent planner for a known sequence;** Anthropic distinguishes workflows (predefined code paths) from agents (model-directed) and reserves agents for open-ended problems whose steps cannot be predicted.
- **Adopting a framework that hides the prompts and responses,** making debugging harder (a caution from Anthropic's article).
- **Running an unfair experiment:** different data, different evaluators or no pass/fail gate decided in advance.
- **Treating prompts or MCP as security boundaries.** They are not permission mechanisms.
- **Adding a replacement without a migration plan,** leaving two systems doing one job.

## Try it now

**Prompt (about 12 minutes).** A teammate proposes: "Let's add a vector database and an agent so users can ask questions over our 300 runbooks."

1. Fill in the agent's decision contract above (problem, baseline, candidates, recommendation, test, authority) in one line each.
2. Walk the architecture ladder and stop at the first rung that might pass. Write why each lower rung fails, or admit you do not know yet.
3. Define one test: 20 real questions with known correct runbooks, lexical search versus the proposal, scored on whether the right runbook is in the top 3.
4. Write the decision as adopt, adapt, experiment, defer or reject, and what result would change it.

**How to check.** A strong answer starts from an observed problem ("on-call engineers cannot find the right runbook in time"), names a baseline (existing wiki search or a simple local index), does not assume a vector database is needed for embeddings, recognises that an agent is unnecessary for a lookup task, and sets the pass/fail threshold before running the test. If your recommendation is "adopt" without a baseline comparison, revise it.

**Changed case.** Now the runbooks are 300,000 pages across many teams, updated hourly, with access controls per team. Which rungs and table rows change? (Expected: retrieval with metadata filters and permission-aware indexing becomes plausible; freshness and authorization become first-class requirements; the agent question is still open until a task needs multiple dynamic steps.)

## Limits and counterexamples

- **Sometimes the new technology is the point.** Research, learning projects or a strategic bet may justify spending an innovation token deliberately; say so explicitly rather than pretending it was the smallest sufficient choice.
- **"Smallest sufficient" can under-build** when demand, scale or regulatory needs are known and near; deferring can create expensive migrations. Use evidence of the near future, not speculation, but do use it.
- **Tests at small scale can mislead.** A local index that wins on 20 questions may fail on freshness, concurrency or access control at real scale.
- **The table goes stale.** Specific technology rows reflect judgment at the time of writing; verify current official documentation, licences, security and capabilities at selection time.
- **The procedure is not validated.** There is no controlled evidence that following this playbook improves outcomes; it is a structured synthesis of practitioner guidance.
- **High-stakes or irreversible choices** need domain experts, security and privacy review and owner approval, not only this checklist.

## Evidence and uncertainty

| Claim | Evidence type and quality | Conditions and disagreement |
|---|---|---|
| New technologies carry more unknown unknowns and ongoing burden; try the existing stack first | Practitioner essay from operating experience (McKinley, 2015) | Opinion grounded in experience, not a study; "about three tokens" is a heuristic |
| Start with the simplest LLM solution; add agentic complexity only when it demonstrably improves outcomes | Vendor engineering guidance from customer work (Anthropic, 2024) | Vendor perspective; the article itself notes tooling has changed since publication |
| Record decisions with context and consequences; supersede rather than delete | Practitioner proposal with informal experience report (Nygard, 2011) | Widely adopted format; no outcome study cited |
| The ladder, table and contract improve decisions | Original synthesis | Unvalidated; treat as a checklist, not evidence |

## Connections

- **requires** [Opportunity cost](../decision/opportunity-cost.md) — the gate's question about which existing commitment a feature displaces cannot be answered without pricing the forgone alternative.
- **specializes** [Satisficing](../decision/satisficing.md) — "choose the first rung that passes" is an aspiration-level stopping rule applied to architecture, trading optimality for lower search and maintenance cost.
- **complements** [Working Backwards — First-Principles Product Discovery and PRFAQ](../product/working-backwards.md) — working backwards supplies the customer outcome the feature gate starts from, while this playbook decides the smallest technology that delivers it.
- **complements** [Revise beliefs when evidence changes](../principles/revise-beliefs-with-evidence.md) — the experiment step with pass/fail criteria set in advance is how enthusiasm for a tool gets updated by evidence instead of by fashion.
- **complements** [First-principles thinking](../decision/first-principles-thinking.md) — first principles strips a requirement down to the real need; the ladder then rebuilds the minimal system that meets it.
- **not-equivalent-to** [Occam's razor](../reasoning/occams-razor.md) — preferring the simplest design that meets the bottleneck is a design rule about components, while the razor orders explanations by added assumptions; one does not justify the other.
- **complements** [Inversion](../reasoning/inversion.md) — after a technology is chosen on evidence, asking how it would fail under real load or a real outage finds the operational risks that a feature comparison misses.
- **complements** [Survivorship bias](../probability/survivorship-bias.md) — adopter success stories for a technology omit teams that tried it and abandoned it, so evidence for a choice needs the denominator of all adopters.

## Sources

- Dan McKinley (2015). [Choose Boring Technology](https://mcfunley.com/choose-boring-technology). Innovation tokens, known versus unknown unknowns, whole-system cost of adding technology, operational burden, try the existing stack first, migration plans.
- Anthropic engineering (2024). [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents). Simplest solution first, workflows versus agents, framework abstraction costs, add complexity only when it demonstrably improves outcomes, evaluation and guardrails.
- Michael Nygard (2011). [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions). ADR structure, recording consequences, superseded status, keeping records in the repository.
- The feature gate, architecture ladder, technology table, knowledge-library example and decision contract are original decision guidance, not a benchmark, endorsed dependency list or claim about current tool versions. 
