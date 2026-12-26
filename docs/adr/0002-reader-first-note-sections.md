# ADR 0002 — Reader-first required note sections (note standard v2)

**Status:** Accepted, 2026-12-26. Supersedes the section list of note standard v1.

## Context

v1 defined 14 sections, but only 5 of 17 notes used them; 12 starter notes had 6 different sections. The owner asked that every mental-model and principle note answer six reader questions: *How it works, Case study, Real-world examples, When to use it, Common mistakes, Try it now*. Six of those overlap v1 sections almost one-to-one (Mechanism, Worked case, Applications across domains, Recognition cues, Common errors, Practice and transfer). Keeping both sets would duplicate content.

## Decision

The six reader headings replace their v1 equivalents. Required order for knowledge units: Essence, How it works, Case study, Real-world examples, When to use it, Common mistakes, Try it now, Limits and counterexamples, Evidence and uncertainty, Connections, Sources. "Origins and first principles" is recommended, not required. Playbooks have a shorter required set around their own procedure.

- A case study declares `**Case type:** documented | synthetic | interpretation`. Documented and interpretation cases must link a source. *Interpretation* exists because readers value real historical cases (for example, a wartime decision read as satisficing) whose actors never used the model's vocabulary; labelling prevents presenting an analysis as a historical fact.
- The v1 *Revision* section is dropped; git history is the version record. Unresolved uncertainty moves to *Evidence and uncertainty*.
- Every requirement above is checked by `tools/sophia` ([note-sections.json](../../schemas/note-sections.json)).

## Alternatives considered

- **Keep 14 sections and add 6:** rejected; duplicated content drifts.
- **Make the six headings optional:** rejected; retrieval depends on *When to use it* being present everywhere.

## Consequences

- All 17 notes were rewritten to v2 on 2026-12-26 with AI assistance; they are `status: draft` until the owner reviews them.
- Validation proves the structure exists, not that its content is right.
