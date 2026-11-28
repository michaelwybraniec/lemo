# Quickstart: Catalogue & Skills (005)

## Goal

Rebuild navigable catalogue from MANIFEST/`002`; curated skills discover; inferred edges labelled; no invented skills/concepts.

## Prerequisites

- Speckit `002` artifacts: `docs/framework-inspection.md` + `docs/framework-inventory/`
- Speckit `004` shipped: `lemo` hex + MCP stdio
- Curated starter `assistant/data/catalogue/skills.json` (authored at ship; every entry has `framework_refs`)

## Execute

AWP **`5.1` → `5.4`** (parent **5.0**). Speckit defines; no `/speckit-implement`.

Typical local checks after ship cards:

```bash
cd assistant
# rebuild concepts/relationships (CLI or use-case entry — defined at ship)
PYTHONPATH=src .venv/bin/python -m pytest tests/catalogue tests/skills tests/mcp -q
```

## Verify

| Check | Expect |
|-------|--------|
| Rebuild | `concepts.json` / `relationships.json` non-empty; sample has `source_path` + `manifest_kind` |
| Browse | MCP/`CataloguePort.browse` returns `id`, `type`, `label`, `source_path` |
| Related | Inferred edges: `provenance=inferred` and `label_for_ui` contains “inferred” |
| Skills load | Entry without `framework_refs` → `invalid_skill` / rejected |
| Discover | Results ⊆ curated catalogue; no fabricated ids |
| Docs | `docs/skills-catalogue.md` states §4.4 v1 (no maintainer gate) |
| Registry | New tools in live MCP registry; catalogue match CI green |
| RO | No writes under `framework/` / `presentation/` |

## References

[contracts/catalogue-and-skills.md](./contracts/catalogue-and-skills.md) · [data-model.md](./data-model.md) · [plan.md](./plan.md) · AWP `5.1`–`5.4`
