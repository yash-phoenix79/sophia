# SOPHIA

**Durable knowledge for human judgment and AI-assisted application.**

SOPHIA is a public, human-readable knowledge project with an intended agent-readable interface. Its goal is to collect reliable foundational knowledge, explain its mechanisms and limits, connect related ideas, and make it easier for people to apply them in real situations.

## Start here

- [Product PRFAQ and discovery charter](docs/PRFAQ.md) — what SOPHIA aims to solve, for whom, why, what it is not, and how to test whether it is useful.
- [Working Backwards playbook](knowledge/product/working-backwards.md) — a reusable first-principles approach to product discovery, research, skeptical review and stage gates.
- [Technology and feature judgment](knowledge/engineering/technology-selection.md) — when to use or avoid particular features, architectures and AI engineering techniques.

Read the notes directly as Markdown. A future library is intended to work in Obsidian and through a documented reading contract for compatible AI agents. For a manual trial, point an authorized agent to a relevant note and ask it to explain the applicable principle, limits, evidence and a feasible next step, or read it yourself. Compare with an ordinary answer on the same task. Do not upload personal context to this repository.

## Structure, tooling and governance (2026-12-26)

- [Architecture](docs/ARCHITECTURE.md), [current verified state](docs/CURRENT.md), [roadmap](docs/ROADMAP.md), [backlog](docs/BACKLOG.md) and [decision records](docs/adr/README.md).
- [Note standard v2](knowledge/models/NOTE_STANDARD.md): every note answers *How it works, Case study, Real-world examples, When to use it, Common mistakes, Try it now*, plus limits, evidence, typed connections and sources.
- [Generated knowledge graph](generated/knowledge-graph.md) ([JSON](generated/knowledge-graph.json)) and [index](generated/knowledge-index.json), rebuilt from the notes.
- Local tooling (Python 3.10+, standard library only):

```bash
python3 -m tools.sophia validate                     # integrity checks
python3 -m tools.sophia query "client retried and charged twice"
python3 -m tools.sophia show idempotency             # focused sections + typed links
python3 -m tools.sophia build                        # regenerate generated/
```

- Agents that change the repo follow [AGENTS.md](AGENTS.md). Agents that read it follow [STEERING.md](STEERING.md).

## M1 starter pack

- [12-note knowledge map](knowledge/README.md) — bounded original material with mechanisms, recognition cues, worked examples, counterexamples, practice and sources.
- [Manual AI steering](STEERING.md) — a human-invoked, minimal-context reading contract; no integration claimed.
- [20 fixed synthetic comparison prompts](evals/m1-cases.md), [evaluation protocol and key](evals/m1-protocol.md), [author manual source-application smoke review](evals/m1-manual-smoke.md). Do not confuse authored cases or file checks with proof of improved AI.
- [Four-case isolated A/B pilot results and actual answers](evals/m1-pilot-results.md) — both arms tied on core answer quality; SOPHIA added explicit source traceability, with extra context. Unblinded author scoring, in-distribution synthetic probes and one run per arm; not evidence of a product-wide benefit. Blind scoring, actual Obsidian/client acceptance and real human benefit remain pending.

## M2 targeted context and steering experiments

- [Pre-registered six-case protocol and synthetic fixtures](evals/m2-targeted-protocol.md) and [three-arm results, actual answers and scoped-selection diagnostic](evals/m2-targeted-results.md). Eighteen real synthetic model responses. Ordinary and steering-only safely abstained from missing fictional project records; manually supplied versioned knowledge recovered 12/12 defined context facts. No demonstrated generic reasoning improvement; overloaded-queue answer regressed on immediate protection. A seven-record, three-query toy check found scope/status filtering removed stale/irrelevant candidate records compared with lexical alone. No integrated retrieval or verified human outcome.

## Research foundations and upstream alternatives

- [Evidence foundations and open-source reuse landscape](docs/research/evidence-and-open-source-landscape.md) — 43 research references, standards, project/alternative comparisons, 24 lifecycle capabilities, 12 domain groups and eight generic use surfaces, reuse/deferral judgments and proposed evaluation gates. Documentation-level screening only; not a dependency decision, systematic review or evidence of SOPHIA outcomes.

## Model, principle and method catalog

- [109-entry catalog](knowledge/models/README.md): 17 published notes and 92 candidates, all 25 supplied Untools topic names mapped; this is not complete content or mastery. Five expanded v1 examples are Satisficing, First-principles thinking, Feedback loops, COM-B and Evidence-responsive judgment.
- [Expanded knowledge note standard](knowledge/models/NOTE_STANDARD.md) — metadata, mechanism, visual intuition, origin/evidence, scope, cases, errors, independent transfer, typed connections and revision.
- [Typed knowledge relationship graph](knowledge/models/GRAPH.md) — published links plus explicitly proposed candidate relationships. Optional [Obsidian Bases view](knowledge/models/Published%20models.base) for local use with the vault root; actual client acceptance not yet verified.
- [Source and tool judgments](docs/research/mental-model-sources-and-tooling.md) — Principles.com, Farnam Street, HBCP/BCIO, Untools, ThinkingKit, Model a Day, Society Explained and Clearer Thinking; rights-aware source discovery, Gloss, Obsidian, and Jev decision model with deterministic baseline. No bulk import, paid API, plugin or runtime integration.

## Status

Founder-approved product direction; original starter pack and manual proof setup. Broad domain coverage, Obsidian graph/import acceptance, agent compatibility, automated retrieval, full/held-out comparative evaluation, CI, automatic synchronization and measurable user benefit have **not** been demonstrated. No backend, hosted service, personal-data store or paid subscription is required to read these files. No automatic actions are authorized by the notes.

Public visibility is not by itself an open-source or open-content license. A redistribution/reuse license and contribution process are pending owner approval; follow applicable rights for third-party links and do not assume a license has been granted. A clean public release begins with original, non-personal synthesis, not a copied private archive.

The M1 and M2 bounded comparisons justify retaining a simple versioned, scoped knowledge pack, not further infrastructure or scaling. Next, only if useful and approved: a real task with prior knowledge and measurable outcome, and independent changed-case transfer/quality review. Prefer the ordinary model when sufficient.
