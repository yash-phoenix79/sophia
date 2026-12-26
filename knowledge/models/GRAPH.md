# SOPHIA — Typed knowledge relationship graph

> **Note (2026-12-26):** for published notes, the authoritative typed graph is now generated from the notes' Connections sections: see [generated/knowledge-graph.md](../../generated/knowledge-graph.md). The core network below is the earlier hand-drawn view and may differ. The candidate network remains curated here.

**Scope:** a human-readable semantic navigation map alongside the [catalog](README.md); 17 published notes covered. Edges below are selected explicit links or manually typed interpretations of existing starter-note connections. They are not causal assertions, all possible relationships, or a graph retrieval implementation. New v1 notes contain canonical typed links with explanations; older starter notes retain their original text. This graph is a derived/manual view with the catalog and note content as canonical; don't maintain an independent graph database. Open with Markdown/Mermaid or use Obsidian native Graph View for the actual note links. The native graph shows link connectivity, not predicate semantics.

## Core published-note network

```mermaid
flowchart LR
  FP["First-principles thinking"] -->|applies-in| INV["Invariants"]
  FP -->|applies-in| ID["Idempotency"]
  FP -->|complements| WB["Working Backwards"]
  FP -->|complements| TS["Technology judgment"]
  FP -->|complements| EB["Evidence-responsive judgment"]
  EB -->|complements| BR["Base rates"]
  EB -->|complements| SAT["Satisficing"]
  EB -->|applies-in| WB
  EB -->|complements| FL["Feedback loops"]
  SAT -->|complements| OC["Opportunity cost"]
  SAT -->|complements| FP
  SAT -->|applies-in| TS
  SAT -->|complements| EB
  FL -->|applies-in| BF["Bounded flow"]
  FL -->|complements| CR["Compounding and real value"]
  FL -->|complements| CB["COM-B"]
  CB -->|complements| II["Implementation intentions"]
  CB -->|limits| RP["Retrieval practice"]
  CB -->|complements| SL["Sleep"]
  ID -->|complements| INV
  ID -->|complements| BF
  BR -->|complements| DV["Diversification"]
  BF -->|complements| OC
  RP -->|complements| II
  SL -->|limits| RP
  CR -->|complements| DV
  CR -->|complements| OC
```

Click the actual notes below; an available node does not mean that its v1 format or learning effectiveness is validated.

| Published node | Connected to | Why the edge matters |
|---|---|---|
| [First-principles thinking](../decision/first-principles-thinking.md) | [Invariants](../engineering/invariants.md), [Idempotency](../engineering/idempotency.md), [Working Backwards](../product/working-backwards.md) | Derive mechanism/constraints, then compare existing solutions. |
| [Evidence-responsive judgment](../principles/revise-beliefs-with-evidence.md) | [Base rates](../decision/base-rates.md), [Working Backwards](../product/working-backwards.md), [Feedback loops](../systems/feedback-loops.md) | Use prior evidence and actual observations to revise assumptions. |
| [Satisficing](../decision/satisficing.md) | [Opportunity cost](../decision/opportunity-cost.md), [Technology judgment](../engineering/technology-selection.md), [First principles](../decision/first-principles-thinking.md) | Compare search cost, hard requirements and feasible alternatives. |
| [Feedback loops](../systems/feedback-loops.md) | [Bounded flow](../engineering/bounded-flow.md), [Compounding and real value](../finance/compounding-real-value.md), [COM-B](../learning/com-b.md) | Relate feedback, accumulation and context while preserving distinct mechanisms. |
| [COM-B](../learning/com-b.md) | [Implementation intentions](../learning/implementation-intentions.md), [Retrieval practice](../learning/retrieval-practice.md), [Sleep](../health/sleep.md) | Diagnose capacity/opportunity/motivation before choosing a practice. |
| [Idempotency](../engineering/idempotency.md) / [Invariants](../engineering/invariants.md) | [Bounded flow](../engineering/bounded-flow.md) | Correct duplicate handling does not guarantee resource safety. |
| [Base rates](../decision/base-rates.md) | [Diversification](../finance/diversification.md) | Consider uncertain outcomes and shared exposures; probabilities do not settle every risk choice. |
| [Compounding and real value](../finance/compounding-real-value.md) | [Opportunity cost](../decision/opportunity-cost.md), [Diversification](../finance/diversification.md) | Projections must not eclipse feasible alternatives and uncertainty. |
| [Retrieval practice](../learning/retrieval-practice.md) | [Implementation intentions](../learning/implementation-intentions.md), [Sleep](../health/sleep.md) | Start feasible practice in an appropriate context; capacity constrains learning. |

## Candidate network (proposed, not published guidance)

```mermaid
flowchart LR
  P["First principles (published)"] -.->|complements| I["Inversion (candidate)"]
  I -.->|complements| PM["Pre-mortem (candidate)"]
  PM -.->|complements| MS["Margin of safety (candidate)"]
  P -.->|complements| IT["Issue trees (candidate)"]
  ST["Systems thinking (candidate)"] -.->|requires understanding of| SF["Stocks and flows (candidate)"]
  ST -.->|complements| FL["Feedback loops (published)"]
  RL["Reinforcing loop (candidate)"] -.->|specializes| FL
  BL["Balancing loop (candidate)"] -.->|specializes| FL
  FL -.->|complements| SO["Second-order thinking (candidate)"]
  BR["Base rates (published)"] -.->|complements| BU["Bayesian updating (candidate)"]
  BU -.->|complements| CA["Calibration (candidate)"]
  O["Opportunity cost (published)"] -.->|complements| EM["Impact-effort matrix (candidate)"]
  S["Satisficing (published)"] -.->|complements| DM["Decision matrix (candidate)"]
  C["COM-B (published)"] -.->|complements| AP["Action planning BCT (candidate)"]
  AP -.->|not-equivalent-to| II["Implementation intentions (published)"]
  LD["Ladder of inference (candidate)"] -.->|complements| EB["Evidence-responsive judgment (published)"]
  CM["Concept map (candidate)"] -.->|complements| RP["Retrieval practice (published)"]
```

Dashed edges are discovery hypotheses, not released content or validated causal relations. Candidate models remain catalog entries until a real use and evidence/rights review justify an original note; do not create empty files just to look dense in Obsidian.

## Situation-first retrieval
| Situation | Start here | Extend only as needed |
|---|---|---|
| Repeated planning without finishing | [Satisficing](../decision/satisficing.md) | [COM-B](../learning/com-b.md), [Implementation intentions](../learning/implementation-intentions.md) |
| Unclear implementation requirements | [First principles](../decision/first-principles-thinking.md) | [Invariants](../engineering/invariants.md), [Technology selection](../engineering/technology-selection.md) |
| Recurring overload or unexpected system behavior | [Feedback loops](../systems/feedback-loops.md) | [Bounded flow](../engineering/bounded-flow.md) |
| Conflicting evidence or changing assumptions | [Evidence-responsive judgment](../principles/revise-beliefs-with-evidence.md) | [Base rates](../decision/base-rates.md) |
| Study without independent skill | [Retrieval practice](../learning/retrieval-practice.md) | [COM-B](../learning/com-b.md), [Sleep](../health/sleep.md) |

**Graph rule:** relative Markdown links target published notes; graph nodes are not stand-alone copies. When a model is promoted, add meaningful typed edges in the note with direction, rationale and qualification; update this representative navigation view only where useful. Do not count edges as validated facts; confirm with actual use.
