# SOPHIA — Current verified state

This file states what exists and was actually checked. It does not state plans; those are in [ROADMAP.md](ROADMAP.md). Last updated 2026-12-26 on branch `foundation-and-enrichment`; pushed, not merged into `main`.

## Content

- **17 knowledge units** under `knowledge/` (15 knowledge units, 2 playbooks), all in note standard v2. The **92 catalog candidates** in `knowledge/models/README.md` are unchanged and have no notes.
- All 17 were rewritten with AI assistance on 2026-12-26 and are **`status: draft`**. No note has had independent claim-level review.
- Case studies: 11 `documented`, 3 `interpretation` (satisficing: the June 1944 D-Day go/no-go decision; bounded flow: the AWS us-east-1 event of 7 December 2021; invariants: Therac-25), 1 `synthetic` (diversification). The 2 playbooks have no required case. See each note's Evidence and uncertainty section for claims resting on abstracts only or left unverified.
- **Graph:** 70 typed edges, at least 3 outgoing from every note, 0 cycles among acyclic predicates. Predicate mix: complements 39, applies-in 17, analogous-to 5, limits 4, specializes 3, contrasts 1, requires 1. Generated at [generated/knowledge-graph.md](../generated/knowledge-graph.md).

## Tooling and checks (all run locally on 2026-12-26)

| Check | Command | Result |
|---|---|---|
| Unit tests | `python3 -m unittest discover -s tests` | 18 tests pass |
| Integrity | `python3 -m tools.sophia validate` | 17 units, 70 edges, 0 issues (baseline before enrichment: 237 issues) |
| Generated artifacts | `python3 -m tools.sophia build --check` | current |
| Retrieval | `python3 -m tools.sophia bench` | top-1 19/24 (0.79), top-3 20/24 (0.83); baseline before enrichment top-3 9/24 (0.38). **Target 0.85 not met.** The 4 misses are vocabulary gaps (for example "startups" vs "outside view", "study" vs "learning"). CI floor set at 0.80. |
| Independent spot check | manual, by the integrating session against the cited sources | 13/13 claims confirmed across 3 sources (D-Day timing per Pogue 1954; Manrai et al. 2014 figures; CFTC/SEC Flash Crash report figures) |
| CI | `.github/workflows/validate.yml` | Passed on first push of commit `fd4b19a` ([run 51928079294](https://github.com/yash-phoenix79/sophia/actions/runs/51928079294)) |

## Not present

There is no license file, no source registry, no curricula, no new departments, no Markdown or Python style linter, no semantic search, and no Obsidian acceptance test. See [BACKLOG.md](BACKLOG.md).

## Known limits

- Validation proves structure, not truth.
- The retrieval benchmark was written by the same session that integrated the notes, and the retriever was checked against it, so it is a regression signal, not a held-out measure.
- Several claims rest on abstracts only (for example Van Dongen 2003, Rowland 2014, Adesope 2017, Gollwitzer & Sheeran 2006), or on author names written from memory (Yanacek, Brooker). Each is flagged in its note.
- `complements` makes up 56% of edges. Owner review should replace it with a more specific predicate wherever one fits.

## Earlier documents (still current, not linked from the README)

- [Product PRFAQ and discovery charter](PRFAQ.md)
- [Knowledge map](../knowledge/README.md), [model catalog of 109 entries](../knowledge/models/README.md), [hand-drawn relationship graph with the candidate network](../knowledge/models/GRAPH.md)
- [M1 cases](../evals/m1-cases.md), [M1 protocol](../evals/m1-protocol.md), [M1 smoke review](../evals/m1-manual-smoke.md), [M1 pilot results](../evals/m1-pilot-results.md)
- [M2 protocol](../evals/m2-targeted-protocol.md), [M2 results](../evals/m2-targeted-results.md)
- [Evidence and open-source landscape](research/evidence-and-open-source-landscape.md), [mental-model sources and tooling](research/mental-model-sources-and-tooling.md)
- Owner status note carried over from the previous README: M1 and M2 justify keeping a simple, versioned, scoped knowledge pack, and do not justify more infrastructure. No measurable user benefit has been demonstrated.
