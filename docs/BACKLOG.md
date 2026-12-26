# SOPHIA — Backlog

Actionable pending work, highest priority first. Each item names the check that shows it is done.

1. **Owner review of the 17 v2 notes.** Check each case study, every number, and that each source supports the claim attributed to it; promote notes from `draft` one at a time. *Done when:* each reviewed note's `status` and `reviewed` date are updated by the owner.
2. **First CI run.** Push the branch and confirm the `validate` workflow passes on GitHub. *Done when:* a green run is linked from CURRENT.md.
3. **Choose a content license** (for example CC BY 4.0 for notes and MIT for tools) and add `LICENSE`. This is an owner decision. *Done when:* LICENSE exists and README states it.
4. **Held-out retrieval benchmark.** The current 24 probes were written by the same author as the notes. Collect 20 or more real questions from other people. *Done when:* `evals/` holds the new set with results, including misses.
5. **Source registry** (`research/sources/*.md` plus a source schema) once at least 3 notes share a source. *Done when:* the validator resolves source IDs.
6. **Regenerate `knowledge/models/GRAPH.md` core network from the generated graph**, or reduce that file to the candidate network only. *Done when:* no hand-maintained duplicate of published edges remains.
7. **M2 vertical slice** (reasoning under uncertainty). *Done when:* the ROADMAP M2 acceptance criteria pass.
8. **Obsidian acceptance check** on a clean vault: links, Graph View, Bases. *Done when:* the result is recorded, including failures.
