---
id: technology-feature-judgment
title: Technology and Feature Judgment — When to Use What
aliases: [Technology selection, Architecture decision, Feature prioritization]
kind: playbook
domains: [engineering, AI engineering, product, decision-making]
status: reviewed-draft
reviewed: 2026-12-26
---

# Technology and Feature Judgment — When to Use What

## Essence

Do not choose technologies by fashion or feature lists. Start with the customer outcome and bottleneck; compare the smallest sufficient alternative; add complexity only when the benefit is observable, relevant and sustainable. Deterministic code validates policy, data and calculations. A model handles meaning and uncertainty where it can improve an evaluated outcome. Models never become the authority for permissions, records or consequential actions.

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
