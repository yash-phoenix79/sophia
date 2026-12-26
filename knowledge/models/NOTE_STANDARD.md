# SOPHIA — Knowledge note standard v2

**Status:** canonical content contract for every knowledge unit under `knowledge/` (except `knowledge/models/`, which holds catalog and standard material). The machine-checkable subset is enforced by `python3 -m tools.sophia validate` using [the frontmatter schema](../../schemas/knowledge-unit.schema.json), [required sections](../../schemas/note-sections.json) and [relationship vocabulary](../../schemas/relationship-vocabulary.json). Passing validation proves structure, not truth: claim accuracy, evidence quality and rights still need human review (section 5). v2 replaced v1 on 2026-12-26; see [ADR 0002](../../docs/adr/0002-reader-first-note-sections.md) and [ADR 0003](../../docs/adr/0003-typed-connections-in-body.md).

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
status: draft
reviewed: 2026-12-26
schema_version: 2
evidence: conceptual model; research references screened; no measured outcome
summary: One sentence stating the essence, used by indexes and retrieval.
---
```

- `id`: unique, stable lowercase kebab case; never changed when a title or path changes ([ADR 0004](../../docs/adr/0004-stable-ids-no-file-moves.md)). Use aliases and `supersedes` for merges.
- `kind`: enum in the schema. `domains`: non-empty kebab-case list. `aliases`: list, may be empty. `level`: foundation, intermediate or advanced (difficulty, not personal progress).
- `status` is document maturity: candidate, draft, starter-reviewed, reviewed, superseded, withdrawn. `draft` = written or materially changed and not yet reviewed by the owner; `starter-reviewed` = owner source-screened; `reviewed` = independent claim-level review. Maturity is separate from evidence strength.
- `evidence`: plain qualification of evidence type and strength (for example, "replicated experimental findings; effect size varies by setting"). Never a made-up numeric certainty.
- `summary`: one sentence, 20–300 characters.
- No other keys (the schema rejects them). No nested YAML. Relationships are not stored in frontmatter; they live once, in Connections.

## 3. Content template

Copy [the template](../../templates/knowledge-unit.md). Required H2 sections, in this order (extra sections may sit between them; a trailing parenthetical such as `(documented)` is allowed):

| # | Section | Answers | Notes |
|---|---|---|---|
| 1 | **Essence** | What is the idea, in one or two sentences? | No trivia. |
| — | Origins and first principles *(recommended)* | Where it came from; primitives, assumptions; empirical, mathematical, conceptual or normative? | Verified attribution only. |
| 2 | **How it works** | Mechanism: causal steps, equation or diagram (original Mermaid welcome). | Label analogy vs hypothesis vs mechanism vs correlation vs constraint. |
| 3 | **Case study** | One concrete case worked through: situation → how the idea applied → outcome → counterfactual. | Must start with `**Case type:** documented`, `synthetic` or `interpretation`. Documented and interpretation cases must link a source. An *interpretation* applies the model to a real event the actors did not describe in these terms (for example, reading a historical decision as satisficing); say so explicitly. Never invent outcomes or quotes. |
| 4 | **Real-world examples** | 3–6 short examples across domains, and where the analogy breaks. | Mark each as documented (with link) or illustrative. |
| 5 | **When to use it** | Recognition cues: situations, symptoms, questions people actually ask, necessary conditions; and when **not** to use it. | Written in the words of someone facing the problem; this section drives retrieval. |
| 6 | **Common mistakes** | Misapplications, confusions with neighbouring models, overgeneralization. | |
| 7 | **Try it now** | One exercise doable in under 15 minutes: prompt, steps, how to check the result, and a changed-case variant. | Practice, not a quiz of definitions. |
| 8 | **Limits and counterexamples** | Failure conditions, contrary cases, harms, when expert or direct help beats the model. | |
| 9 | **Evidence and uncertainty** | Claim → evidence type and quality → conditions → disagreement. | Do not treat philosophy, anecdote, preprint, review and proof as interchangeable. |
| 10 | **Connections** | Typed links (section 4). At least 3. | Each with a rationale. |
| 11 | **Sources** | Primary first; author, title, year, URL/DOI; what each supports. | At least one external link. Cite only what was actually read. Quote sparingly; access is not republication permission. |

`playbook` notes require only Essence, When to use it, Common mistakes, Try it now, Limits and counterexamples, Connections and Sources, around their own procedure sections.

Revision history lives in git, not in the note body ([ADR 0002](../../docs/adr/0002-reader-first-note-sections.md)). New examples must be original or authorized; no copied diagrams, distinctive examples, long excerpts or paid material.

Progressive disclosure: routine agent retrieval reads `summary`, Essence, When to use it and Limits (`python3 -m tools.sophia show <id>`); the full note is for deep human learning.

## 4. Directed relationship vocabulary

Canonical form in a note's Connections section:

```markdown
- **complements** [Opportunity cost](../decision/opportunity-cost.md) — evaluating search cost helps decide when to stop.
```

Exact form, parsed by the validator: `- **<predicate>** [<title>](<relative path to another unit>) — <rationale of at least 25 characters>`. Write each relationship once, in the source note. Inverses are not written by hand; consumers derive them from `generated/knowledge-graph.json`. The closed vocabulary is [relationship-vocabulary.json](../../schemas/relationship-vocabulary.json).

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
| part-of | A is a component or step of B. |
| analogous-to | A and B share structure by analogy only; the rationale must say where the analogy breaks. |

`requires`, `specializes`, `part-of` and `supersedes` must form no cycles (validated). Other predicates may form cycles. `related-to` is deliberately absent: name the actual relation or do not link.

No causal link from mere co-occurrence or embedding similarity. The Connections bullet is canonical; [generated/knowledge-graph.json](../../generated/knowledge-graph.json) and its Mermaid view are derived by `python3 -m tools.sophia build`. Native Obsidian Graph View uses hyperlinks; Boolean filters and Bases use note properties. Breadcrumbs can later render explicit typed metadata if a useful need is demonstrated. Prefer derived/exported typed data rather than writing relations twice.

## 5. Review gates and field ownership

1. Source is discovered, rights checked where needed; source ID/URL, scope and evidence type recorded.
2. Canonical concept deduplicated; alias vs distinct mechanism clarified. Catalog candidates remain non-retrievable as published evidence.
3. Draft original note; coverage and claim support reviewed, counterexample and changed-case exercise present.
4. Static check for stable IDs, valid values, section presence, actual relative link targets and scoped relation vocabulary. Human source review and privacy/rights check are additional gates, not replaced by a linter.
5. Publish only approved generic content. Correct/supersede/withdraw visibly. Record independently verified use and feedback in a private system; no automatic export or public personal feedback fields.

Provider-neutral decision systems (including typed classifier candidates) can select known IDs or abstain from a closed set, never create new trusted facts, validate permissions, establish evidence, or publish content by confidence alone. Code owns actual allowlist, validation, approval and persistence. See [source and tooling evaluation](../../docs/research/mental-model-sources-and-tooling.md).

Gate 4 is now automated by `python3 -m tools.sophia validate` and CI. **Acceptance not yet completed:** live clean-vault import and graph navigation, actual Bases rendering, resolvable source-record identifiers, independently assessed claim-level review, agent portability, human transfer and repeated task benefit. The format and examples are content prototypes. No code, external inference, integrations or paid services needed to read the files.
