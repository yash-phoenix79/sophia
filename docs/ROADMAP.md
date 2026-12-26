# SOPHIA — Roadmap

Ordered milestones. Each one ends with the reporting format in the specification: objective, implementation, files, decisions, tests and results, acceptance, limitations, risks, references, next milestone. Verified state lives in [CURRENT.md](CURRENT.md). Actionable items live in [BACKLOG.md](BACKLOG.md).

| Milestone | Objective | Acceptance criteria | State |
|---|---|---|---|
| **M0** Discovery and reconciliation | Assess the repo and reconcile the specification | Current-state facts, gap analysis, retain/modify/defer table ([ARCHITECTURE.md](ARCHITECTURE.md#specification-reconciliation-m0-2026-12-26)) | Done 2026-12-26 |
| **M1** Foundation | Schemas, validator, ADRs, agent instructions, CI | Valid and invalid units are tested; validation runs locally and in CI; a contributor can tell where new knowledge belongs | Done locally 2026-12-26; CI first run pending a push |
| **M1.5** Enrich all published notes | 17 notes in v2 format with typed graph | 17/17 pass validation; 0 broken links; ≥3 reasoned edges each; every case labelled; retrieval top-3 ≥ 0.85 | Structure done 2026-12-26 (retrieval 0.83: target missed); owner claim review pending |
| **M2** Vertical slice: reasoning under uncertainty | Probability → Bayesian updating → uncertainty → entropy → information → decisions under uncertainty | Every unit validates; important claims cite verifiable sources; a learner can follow one curriculum end to end; an agent can retrieve concepts with their provenance | Not started |
| **M3** Knowledge infrastructure | Source registry, prerequisite analysis, duplicate detection, retrieval tested on non-author questions | Re-generation is byte-identical; broken source IDs are detected; held-out retrieval benchmark written by someone other than the note authors | Partially done (index, graph, lexical retrieval, cycle checks) |
| **M4** Academy expansion | Departments created as their first real notes arrive | Per-department map, prerequisites and learning path; quality review before expanding | Not started |
| **M5** Research and maintenance workflows | Bounded, auditable AI-assisted research, contradiction and staleness checks | Each workflow produces reviewable diffs; nothing publishes without review | Not started |
| **M6** Advanced consumption | Semantic or hybrid search, site, API, agent tools | Built only if M3 benchmarks show lexical retrieval failing on real questions | Not started |
