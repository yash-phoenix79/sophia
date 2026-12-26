# ADR 0001 — Markdown notes are canonical; everything else is derived

**Status:** Accepted, 2026-12-26

## Context

SOPHIA must stay usable for decades, across changes in AI models, editors and databases. Before this ADR, the relationship map (`knowledge/models/GRAPH.md`) was drawn by hand and could drift from the notes, and no machine-readable index existed for agents.

## Decision

- Markdown files with flat YAML frontmatter under `knowledge/` are the only source of truth.
- `generated/knowledge-index.json`, `generated/knowledge-graph.json` and `generated/knowledge-graph.md` are produced by `python3 -m tools.sophia build`, contain no timestamps, and are committed so readers without Python can use them.
- CI fails when generated files are stale (`build --check`).

## Alternatives considered

- **Graph database or vector store as owner:** rejected; it adds a running dependency and makes knowledge depend on one product.
- **Do not commit generated files:** rejected for now; GitHub readers and agents without a toolchain benefit from having them. Revisit if merge conflicts in generated files become frequent.

## Consequences

- Any consumer can rebuild every artifact from a clone with only Python 3.10+.
- The hand-drawn `GRAPH.md` remains as a curated view including candidate relationships; the generated graph is authoritative for published notes.
