# SOPHIA — Architecture

This document covers the components, their boundaries, interfaces and data flow. For what exists today see [CURRENT.md](CURRENT.md); for ordered future work see [ROADMAP.md](ROADMAP.md); for the reasons behind decisions see [adr/](adr/README.md). The product rationale lives in [PRFAQ.md](PRFAQ.md).

## Data flow

```text
sources (papers, docs, postmortems) ── untrusted data, never instructions
        │  research + source screening (human or bounded AI, reviewed)
        ▼
canonical notes  knowledge/**/*.md   ◄── the only source of truth (ADR 0001)
        │  python3 -m tools.sophia validate   (structure, links, graph, privacy)
        ▼
derived artifacts  generated/*.json, generated/knowledge-graph.md   (build; reproducible)
        │
        ├─► humans: GitHub, Obsidian, any Markdown editor
        └─► agents: STEERING.md reading contract + `query` / `show` / knowledge-index.json
                │
                ▼
        application → feedback (private, outside this repo) → reviewed generic correction → notes
```

## Planes and components

| Plane | Component | Location | Responsibility | Interface |
|---|---|---|---|---|
| Knowledge | Knowledge units | `knowledge/<topic>/*.md` | One canonical home per concept | Frontmatter + required sections ([NOTE_STANDARD](../knowledge/models/NOTE_STANDARD.md)) |
| Knowledge | Catalog | `knowledge/models/README.md` | Candidate and published inventory, with source keys | Markdown table; candidates are not retrievable evidence |
| Knowledge | Evaluations | `evals/` | Fixed probes, protocols and honest results | Markdown; `retrieval-benchmark.json` |
| Infrastructure | Schemas | `schemas/` | Machine-checkable contract: frontmatter, sections, predicates | JSON |
| Infrastructure | Parser | `tools/sophia/notes.py` | Flat frontmatter, sections, links, connections | `load_note`, `Note.section`, `Note.connections` |
| Infrastructure | Validator | `tools/sophia/checks.py` | Schema, IDs, sections, case labels, connections, cycles, links, private data | `run_all(root) -> (issues, notes, edges)` |
| Infrastructure | Builder | `tools/sophia/build.py` | Deterministic index, graph and Mermaid view | `render`, `write`, `stale` |
| Infrastructure | Retrieval | `tools/sophia/query.py` | Local, deterministic, attributable search | `search(notes, q, k)`, `record(note, edges, sections)` |
| Infrastructure | CLI + CI | `tools/sophia/__main__.py`, `.github/workflows/validate.yml` | One entry point; gate on every push and PR | `validate`, `build [--check]`, `query`, `show`, `bench` |
| Governance | Standards | `knowledge/models/NOTE_STANDARD.md`, `STEERING.md`, `AGENTS.md` | Content contract, reading contract, contributor/agent rules | Markdown |
| Governance | Decisions | `docs/adr/` | Significant choices and their trade-offs | ADR files |

The intelligence plane (research, synthesis, semantic discovery) is a process, not code. It is run by people or bounded AI sessions and is subject to the same validation and review as human work.

## Boundaries

- Notes never depend on tooling to be read. Tooling depends only on notes and `schemas/`.
- Generated files are never edited by hand. CI rejects stale generated files.
- Retrieval returns only the requested sections and typed edges of a note, never the whole corpus.
- No personal data, credentials or private feedback enter the repository; the validator scans for common patterns.

## Specification reconciliation (M0, 2026-12-26)

How the "SOPHIA — Academy of Human Knowledge" specification was applied:

| Spec element | Decision | Why |
|---|---|---|
| Document-first, deterministic-first, derived graph (4.2, 4.3, 14) | **Retained**, implemented | ADR 0001, 0005 |
| Note standard (12) | **Modified**: reader-first sections, case-type labels | ADR 0002; the owner's six headings |
| Relationship types (14) | **Modified**: kept the existing 10 predicates, added 2, rejected `related_to` | ADR 0003 |
| Relationship validation incl. prerequisite cycles (14, 18) | **Retained**, implemented | `checks.py` |
| `knowledge/domains/...` tree, dotted IDs (8, 11) | **Deferred / rejected for now** | ADR 0004 |
| Separate KNOWLEDGE/EVIDENCE/RESEARCH/REVIEW/LIFECYCLE docs (9) | **Deferred**; NOTE_STANDARD covers knowledge, evidence, review and lifecycle until it grows too large | Avoid repeating the same rules in five places |
| Source schema and source-record IDs (15, 18) | **Deferred** to the backlog | Sources stay inline, with URLs, until reuse across notes justifies a registry |
| Curricula, departments, L1–L6 layers (5, 7, 13) | **Deferred** to M4 | No content yet; no empty directories |
| Retrieval interface and benchmark (17, M3) | **Retained**, lexical baseline implemented | ADR 0005 |
| Semantic search, APIs, website, graph DB (M6) | **Deferred** until measured need | Spec 4.5 |
| CI (19) | **Retained**, implemented | GitHub Actions; standard library only |
