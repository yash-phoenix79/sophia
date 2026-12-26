# ADR 0004 — Keep existing IDs and paths; defer the department folder migration

**Status:** Accepted, 2026-12-26

## Context

The SOPHIA specification proposes `knowledge/domains/<department>/...` plus top-level `mental-models/`, `principles/` and similar folders, and example IDs such as `physics.entropy`. The repository already has 17 notes in topic folders (`decision/`, `engineering/`, ...) with stable kebab-case IDs. The M0 proposal suggested dotted `domain.slug` IDs.

## Decision

- Existing IDs stay unchanged. The note standard already promises that IDs never change on rename, and changing all 17 to dotted form would break that promise for no retrieval gain: IDs are unique without a prefix and `domains` already carries classification. This corrects the M0 proposal.
- Files are not moved. Moving them would break every relative link and the existing Obsidian vault, while the current folders already answer "where does this belong?".
- New departments from the specification (mathematics, physics, biology, cognition, philosophy, history, scientific reasoning) are created only when their first real note exists. No empty folders.

## Alternatives considered

- **Migrate now:** rejected; high churn, broken links and no demonstrated user need.
- **Dotted IDs:** rejected; see above.

## Consequences

- A later ADR may migrate folders. If it does, IDs stay, and the validator's link checks will catch every broken path.
