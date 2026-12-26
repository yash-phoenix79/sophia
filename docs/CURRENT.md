# SOPHIA — Current verified state

This file states what exists and was actually checked. It does not state plans; those are in [ROADMAP.md](ROADMAP.md). Last updated 2026-12-26 on `main`.

## Content

- **34 knowledge units** under `knowledge/` (32 knowledge units, 2 playbooks), all in note standard v2 and all **`status: draft`** (AI-assisted, not yet owner-reviewed).
  - 17 original notes, rewritten 2026-12-26.
  - **Batch 1 (17 new notes, 2026-12-26):** inversion, second-order thinking, map vs territory, circle of competence, Occam's razor, Hanlon's razor, incentives, Goodhart's law, bottlenecks, margin of safety, Little's Law, expected value, regression to the mean, survivorship bias, sunk-cost fallacy, absolute vs relative risk, dose-response. Four of these (Hanlon's razor, Little's Law, absolute vs relative risk, dose-response) were added to the catalog as new entries.
- **Catalog:** 113 entries; 34 have notes; **79 candidates** remain, planned in batches 2–6 ([BACKLOG.md](BACKLOG.md)).
- **Case studies:** 21 documented, 6 interpretation, 5 synthetic; the 2 playbooks have none.
- **Graph:** 180 typed edges, at least 3 outgoing from every note, every note has at least 1 incoming edge, 0 cycles. `complements` is 44% of edges (24% among batch-1 authored edges; reviewer-proposed incoming edges raised it).
- **Verification of batch 1 (fresh-context V2 review, 3 Claude reviewers, reports not committed):** 253 claims re-checked against their sources: 237 supported, 12 partial, 1 not found, 3 unreachable, 0 contradicted; plus 17 untracked statements (no source, no label). Every partial, not-found and untracked item was corrected or explicitly labelled. One example was removed (a Just & Wansink 2011 buffet study, whose lab later faced extensive retractions). A cross-model check (GPT, 25-claim sample) found 0 errors; see [evals/verification-log.md](../evals/verification-log.md).

## Work in progress

- Batches 2–6 (79 notes) are paused. No note from them has been committed.
- Held-out probes for batches 2–4 (48 questions) are in `evals/pending-probes.json`. They were written before any of those notes were drafted and are not scored yet.
- The writer and reviewer briefs used for each batch are in [docs/pipeline/](pipeline/).

## Tooling and checks (all run locally on 2026-12-26)

| Check | Command | Result |
|---|---|---|
| Unit tests | `python3 -m unittest discover -s tests` | 19 tests pass |
| Integrity | `python3 -m tools.sophia validate` | 34 units, 180 edges, 0 issues (includes catalog-to-note consistency) |
| Generated artifacts | `python3 -m tools.sophia build --check` | current |
| Retrieval | `python3 -m tools.sophia bench` | top-3 35/41 (0.85), top-1 33/41. Original 24 probes: 19/24; batch-1 held-out probes written before drafting: 16/17. CI floor 0.80. |
| Independent spot check | manual, by the integrating session against the cited sources | 13/13 claims confirmed across 3 sources (D-Day timing per Pogue 1954; Manrai et al. 2014 figures; CFTC/SEC Flash Crash report figures) |
| CI | `.github/workflows/validate.yml` | Passed on first push of commit `fd4b19a` ([run 51928079294](https://github.com/yash-phoenix79/sophia/actions/runs/51928079294)) |

## Not present

There is no license file, no source registry, no curricula, no new departments, no Markdown or Python style linter, no semantic search, and no Obsidian acceptance test. See [BACKLOG.md](BACKLOG.md).

## Known limits

- Validation proves structure, not truth.
- The retrieval benchmark was written by the same session that integrated the notes, and the retriever was checked against it, so it is a regression signal, not a held-out measure.
- Several claims rest on abstracts only (for example Van Dongen 2003, Rowland 2014, Adesope 2017, Gollwitzer & Sheeran 2006), or on author names written from memory (Yanacek, Brooker). Each is flagged in its note.
- `complements` makes up 44% of edges. Owner review should replace it with a more specific predicate wherever one fits.

## Earlier documents (still current, not linked from the README)

- [Product PRFAQ and discovery charter](PRFAQ.md)
- [Knowledge map](../knowledge/README.md), [model catalog of 109 entries](../knowledge/models/README.md), [hand-drawn relationship graph with the candidate network](../knowledge/models/GRAPH.md)
- [M1 cases](../evals/m1-cases.md), [M1 protocol](../evals/m1-protocol.md), [M1 smoke review](../evals/m1-manual-smoke.md), [M1 pilot results](../evals/m1-pilot-results.md)
- [M2 protocol](../evals/m2-targeted-protocol.md), [M2 results](../evals/m2-targeted-results.md)
- [Evidence and open-source landscape](research/evidence-and-open-source-landscape.md), [mental-model sources and tooling](research/mental-model-sources-and-tooling.md)
- Owner status note carried over from the previous README: M1 and M2 justify keeping a simple, versioned, scoped knowledge pack, and do not justify more infrastructure. No measurable user benefit has been demonstrated.
