# ADR 0005 — Standard-library Python tooling

**Status:** Accepted, 2026-12-26

## Context

The specification asks for minimal dependencies, local-first operation and JSON Schema validation. The note standard requires flat frontmatter that Obsidian handles well.

## Decision

- `tools/sophia` uses only the Python 3.10+ standard library. There is no `pip install` step.
- Frontmatter is parsed by a restricted parser that accepts only flat scalars and lists, and rejects nesting and duplicate keys. Because it is a restricted parser, the flat-property rule is enforced as a side effect.
- `schemas/knowledge-unit.schema.json` is standard JSON Schema (draft 2020-12). It is checked by a small subset validator (`jsonschema_lite.py`) that raises an error on any keyword it does not support, so the schema can never claim a rule that is not enforced. Any external JSON Schema tool can validate the same schema.
- Retrieval (`query`) is deterministic, field-weighted TF-IDF. Embeddings are deferred until the benchmark shows lexical retrieval failing on real questions.

## Alternatives considered

- **PyYAML + jsonschema:** rejected for now. It adds an install step, and full YAML accepts nested structures that the standard forbids.
- **Node/AJV:** rejected; it adds a second toolchain.

## Consequences

- Adding a schema keyword requires implementing it in `jsonschema_lite.py`. The tests cover the supported keywords.
