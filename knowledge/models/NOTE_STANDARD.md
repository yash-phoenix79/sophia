# SOPHIA — Expanded knowledge note standard v1

**Status:** content/editorial contract and demonstration, not a running schema validator, automated ingest, or a claim of universal evidence quality. This extends the [existing starter format](../README.md); 12 older starter files keep their IDs, paths and experiment revisions until a task-relevant editorial upgrade. New expanded notes should use this standard; publication does not imply mastery, independent review or measured benefit.

## 1. Separate the record types

A mental model describes or approximates how something works; a principle is a normative guideline about what to prioritize; a method is a procedure; a framework structures a problem; a formal model has specified mathematical assumptions; a theory describes explanatory relations; a bias/empirical effect describes findings or tendencies; a scientific concept has domain-specific definitions; a playbook combines steps. A label does not make all types equally evidence-based. Also distinguish evidence/source records, synthetic examples, and private application histories. No personal facts or instructions granting permissions in public notes.

Published `kind` values preserve original IDs/types: playbook, concept, model, mental-model, method, quantitative-method, principle; extended: framework, formal-model, heuristic, theory, bias, empirical-effect, scientific-concept. A new type requires a meaning, use case and reviewed migration. Candidate rows have stable intended ID and kind, status candidate, source-discovery pointer and recognition cue, no fabricated full note. No generated placeholder notes.

## 2. Flat metadata (Obsidian-compatible YAML)

```yaml
---
id: example-concept
title: Example concept
kind: mental-model
domains: [decision-making, systems]
aliases: [alternative name]
level: foundation
status: starter-reviewed
reviewed: 2026-12-26
schema_version: 1
evidence: conceptual source screened; independent application not verified
---
```

- ID unique/stable lowercase kebab case; not changed for renaming a title. Make aliases and redirects for merges/supersession. One file per canonical *published* record; relative Markdown links.
- `kind` enum, `domains` nonempty string list, `aliases` list (possibly empty), `level` foundation/intermediate/advanced (not personal progress), `status` candidate, draft, starter-reviewed, reviewed, superseded, withdrawn; starter-reviewed means original source-screened editorial note, not independent review. Catalog labels Expanded v1/Starter note/Candidate distinguish format availability, not evidence rank.
- `reviewed` actual source screening/review date, ISO date. `schema_version` = 1 for expanded notes; older notes lack it and are not retrospectively marked compliant. `evidence` plain short qualification, not made-up certainty score.
- Flat properties intentionally avoid nested YAML that some Obsidian editors can't handle well. The longer evidence details and relation rationale live in Markdown. Do not maintain duplicate independently edited JSON or database copies. Later, derive structured records and validate with JSON Schema/AJV or Zod if a consumer genuinely requires it.

## 3. Content template

Use all relevant sections below, and mark a genuinely inapplicable section with a brief reason instead of filler. 14 sections including sources and revision. New examples must be original or authorized; clearly label invented cases vs evidenced cases, case-study outcome and methodological limits. No copied diagrams, distinctive examples, full excerpts, protected template content or paid materials.

1. **Essence:** direct answer; one or two sentences, no trivia.
2. **Origins and first principles:** origin/attribution when verified; what problem it solves, primitives, assumptions, mechanism or normative rationale. Is the model empirical, mathematical, conceptual or normative?
3. **Mechanism and visual intuition:** original diagram/Mermaid, simple equation or explicit step sequence as suitable; distinguish analogy, hypothesis, causal mechanism, correlation and constraint.
4. **Recognition cues and applicability:** situations, symptoms, necessary conditions, decision types and non-applicability; an agent should be able to match real problems.
5. **Application procedure:** steps, necessary inputs, output/action, smallest useful test, stop/abstention criterion. A principle specifies its value, action, conflict and override conditions rather than claiming scientific law.
6. **Worked case:** concrete generic original/synthetic example or attributed documented case; explain mechanism and counterfactual; never invent outcome or cite unread evidence.
7. **Applications across domains:** candidate transfers across relevant domains (engineering, work, finance, health, relationships, learning, strategy, etc.) and where analogy breaks. Not every domain belongs in every note.
8. **Limits and counterexample:** failure conditions, contrary case, uncertainty, exceptions, scope, harm risks and when direct/qualified help is preferable.
9. **Common errors:** confusions with similar models, selection errors and overgeneralization.
10. **Practice and transfer:** recognition question, independent real action or exercise, feedback and changed-case test; optional delayed recall. Avoid making every routine longer.
11. **Evidence and uncertainty:** specific claims → source kind/quality and conditions; disagreement and limitations; label illustrations vs actual result. High-consequence/current claims require up-to-date authoritative verification. Do not treat philosophy, taxonomy, author anecdotes, preprints, systematic reviews and formal proofs as interchangeable.
12. **Connections:** typed link, direction and rationale (below), no invented causality or links solely for visual density.
13. **Sources:** primary and supporting sources, title/author/date, exact URL/DOI/revision when known, what each supports, discovery-source distinction, attribution and licensing restrictions where applicable. Quote sparingly or not at all; source access is not republication permission.
14. **Revision:** actual original authorship/review date; summarize material changes, supersession and unresolved uncertainty. Git keeps history; update this when meaning changes.

An extensive format does not mean every agent call consumes the whole article. For routine retrieval read metadata + relevant essence, cue and limits; expand into procedure/transfer evidence as needed. For human deep learning, offer the full article. Short initial output and progressive disclosure preserve attention.

## 4. Directed relationship vocabulary

Canonical form in a note's Connections section:

```markdown
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — evaluating search cost helps decide when to stop.
```

| Predicate | Semantics |
|---|---|
| requires | Prerequisite B is needed to use/understand A in the stated context. |
| specializes | A is a narrower subtype/case of B; not merely similar. |
| explains | A supplies a mechanism/explanation for B under scope; cite evidence or label hypothesis. |
| complements | A and B help address an overlapping problem differently; clarify mechanism or benefit; reciprocal link optional. |
| contrasts | A offers a different approach for similar situation; conditions and trade-offs required. |
| limits | A identifies a constraint or failure boundary for applying B. |
| applies-in | A can inform the case, procedure or domain B; not guaranteed efficacy. |
| not-equivalent-to | Similar/overlapping concepts must not be conflated. |
| evidence-for | Source supports a specified claim; not an action authorization. |
| supersedes | A replaces B by a documented revision; never silently overwrite. |

No causal link from mere co-occurrence or embedding similarity. A simple path link is canonical; separately labeled Mermaid view is derivative. Native Obsidian Graph View uses hyperlinks; Boolean filters and Bases use note properties. Breadcrumbs can later render explicit typed metadata if a useful need is demonstrated. Prefer derived/exported typed data rather than writing relations twice.

## 5. Review gates and field ownership

1. Source is discovered, rights checked where needed; source ID/URL, scope and evidence type recorded.
2. Canonical concept deduplicated; alias vs distinct mechanism clarified. Catalog candidates remain non-retrievable as published evidence.
3. Draft original note; coverage and claim support reviewed, counterexample and changed-case exercise present.
4. Static check for stable IDs, valid values, section presence, actual relative link targets and scoped relation vocabulary. Human source review and privacy/rights check are additional gates, not replaced by a linter.
5. Publish only approved generic content. Correct/supersede/withdraw visibly. Record independently verified use and feedback in a private system; no automatic export or public personal feedback fields.

Provider-neutral decision systems (including typed classifier candidates) can select known IDs or abstain from a closed set, never create new trusted facts, validate permissions, establish evidence, or publish content by confidence alone. Code owns actual allowlist, validation, approval and persistence. See [source and tooling evaluation](../../docs/research/mental-model-sources-and-tooling.md).

**Acceptance not yet completed:** live clean-vault import and graph navigation, actual Bases rendering, full lint/CI, independently assessed claim-level review, agent portability, human transfer and repeated task benefit. The format and examples are content prototypes. No code, external inference, integrations or paid services needed to read the files.
