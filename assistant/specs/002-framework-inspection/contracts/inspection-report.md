# Contract: Inspection report (002)

## Consumers

Humans; Speckit `003` (chunk/metadata design); Speckit `005` (catalogue/skills); AWP Phase 1 tasks; OPEN-QUESTIONS status updates.

## Producer

AWP execution of `002` — outputs **only** under `assistant/docs/` (and optional `assistant/scripts/` read-only helpers).

## Primary deliverable

`assistant/docs/framework-inspection.md`

### Required sections (ordered)

| # | Section | MUST include |
|---|---------|--------------|
| 1 | Scope and method | Read-only; tools; date; framework root path |
| 2 | Tree / MANIFEST summary | Version, node counts by kind, parent stats; link inventory |
| 3 | Explicit relationships | ≥3 concrete path examples; ≥2 mechanisms |
| 4 | Implicit relationships | ≥3 concrete path examples; **strict-useful** (not MANIFEST parent / map-relations / explicit md-TOC link); labelled inferred/non-official |
| 5 | Overall classification | **mixed** + rationale citing `base.md` §21/§19 |
| 6 | Catalogue / ID strategy | **Recommend hybrid** (MANIFEST id + anchors); alternatives only as candidates unless human approves deviation; inferred labelling rule |
| 7 | Deferred open questions | OQ ids still open; do not invent answers |
| 8 | Read-only attestation | Statement + how verified (`git`) |
| 9 | Handoffs | Explicit bullets for `003` and `005` |
| 10 | Acceptance gate | Note that **human acceptance** is required before `003` / AWP `3.x` (FR-P1-007 / SC-006) |

## Supporting artifacts

| Path | Requirement |
|------|-------------|
| `assistant/docs/framework-inventory/tree.json` | **Required** — machine path list for `003` handoff |
| `…/tree.txt` (or equivalent human listing) | **Required** — human-readable tree/TOC listing |
| `…/manifest-summary.md` | **Required** — kind counts + parent info (extra JSON optional) |
| `…/relationship-samples.md` | **Required** — copied evidence from map relations |

## Quality bar (excellent)

- Paths are real and spot-checkable.
- Numbers in MANIFEST summary match file.
- No claim that later phases are implemented.
- Inferred never presented as official.

## Forbidden

- Writes to `framework/` or `presentation/`
- Rewriting/replacing `assistant/base.md` as the report
- Inventing framework edges not evidenced in sources
