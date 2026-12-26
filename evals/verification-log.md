# Verification log

One entry per batch. Validation proves structure; this log records what was checked against sources, by whom, and with what result.

## Batch 1 (17 notes, commit 3a84383)

- **V1, validator:** 0 issues.
- **V2, fresh-context review (3 Claude reviewers):** 253 claims re-checked against their sources: 237 supported, 12 partial, 1 not found, 3 unreachable, 0 contradicted. They also found 17 statements with no source and no label. All of these were corrected or labelled before commit.
- **V3, cross-model check (GPT 5.6 Terra, via kiro-cli; 2026-12-26):** a random 10% sample, 25 claims (seed 20261226), each judged from its claim and source excerpt.
  - The judge agreed with V2 on 20 of 25 and rated the other 5 PARTIAL. It rated none NOT_SUPPORTED.
  - Settled against the source: 2 of the 5 are fully supported by the full source text (Peters & Adamou on linear vs logarithmic utility; Fedak et al. "may not lead to observable disease"). The other 3 were PARTIAL because the excerpt sent to the judge was cut short, not because the note was wrong.
  - **Result: 0 errors found in the notes.** Since then, reviewer excerpts must be 25–60 words.

## Batches 2–6

Not started. Their held-out retrieval probes for batches 2–4 are in `pending-probes.json`. They are not scored until each batch's notes land.
