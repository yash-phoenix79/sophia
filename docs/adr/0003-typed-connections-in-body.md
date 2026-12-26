# ADR 0003 — Typed relationships are written once, in the Connections section

**Status:** Accepted, 2026-12-26

## Context

Relationships need three properties: a human-readable rationale, a machine-readable type, and one canonical home. The M0 proposal was to store them as frontmatter properties. That would have meant writing each relation twice (a property for machines and a sentence for people), because flat frontmatter cannot hold a rationale cleanly.

## Decision

- Each relationship is one Markdown bullet in the source note's Connections section, in a strict, parseable form: `- **predicate** [Title](relative/path.md) — rationale`.
- The predicate comes from the closed vocabulary in [relationship-vocabulary.json](../../schemas/relationship-vocabulary.json). The 10 v1 predicates are kept, `part-of` and `analogous-to` are added, and `related-to` is deliberately excluded.
- The validator rejects unknown predicates, targets that are not knowledge units, self-references, duplicates, short rationales, fewer than 3 connections per note, and cycles among `requires`, `specializes`, `part-of` and `supersedes`.
- Inverse edges are never hand-written; consumers derive them from `generated/knowledge-graph.json`.

## Alternatives considered

- **Frontmatter relation lists:** rejected because each relation would be written twice and the two copies could drift. Obsidian Bases filtering by relation is the main loss; regenerate typed properties from the graph if that need is demonstrated.
- **Spec's 12 predicates (`prerequisite_of`, `related_to`, ...):** rejected; it would rewrite existing links, and `related_to` encourages links without meaning.

## Consequences

- Obsidian's Graph View shows the same links (they are ordinary Markdown links), without predicate labels.
- Each predicate has a class (formal, associative, analogy, evidence, lifecycle) so consumers can separate formal relations from analogies.
