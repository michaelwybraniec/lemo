# Quickstart: Capabilities & Deliverables (006)

## Goal

Curated capability matrix; **GapAnalysisReport** E2E; MCP generate/validate/list; append-only INDEX discovery.

## Prerequisites

- Speckit `005` shipped (catalogue/skills + MCP registry)
- `assistant/.venv` with `pip install -e ".[dev,mcp]"`
- Framework path readable (RO)

## Artifacts at ship

| Artifact | Path |
|----------|------|
| Curated matrix | `assistant/data/capabilities/matrix.json` |
| Human matrix doc | `assistant/docs/capability-matrix.md` |
| GapAnalysis schema | `assistant/schemas/deliverables/gap_analysis.schema.json` |
| Exports | `assistant/outputs/` (+ `INDEX.json`) |
| ADR | `assistant/docs/adr/ADR-0005-initial-deliverable-types.md` |

## Execute

AWP **`6.1` → `6.4`** (parent **`6.0`**). Speckit defines; AWP ships — no `/speckit-implement`.

## Verify

```bash
cd assistant
.venv/bin/python -m pytest -q
# MCP (after tools wired)
npx @modelcontextprotocol/inspector --cli \
  -e PYTHONPATH=src \
  .venv/bin/python -m lemo.adapters.mcp_stdio.server \
  --method tools/list
```

Checklist:

1. `capability_list` → only enabled matrix rows  
2. Disabled / unknown type → structured refuse (`unsupported_capability` / `unsupported_type`)  
3. `generate_deliverable(type=gap_analysis, …)` → schema-valid JSON + MD under `outputs/`  
4. `validate_deliverable` separates structural vs grounding  
5. INDEX appends; prior entries remain; `lemo://outputs/index` mirrors  
6. `git status -- framework presentation` clean of Phase 5 writes  
7. ADR-0005 + OPEN-QUESTIONS 8.x/9.x updated  

## References

[contracts/deliverables-jsonschema.md](./contracts/deliverables-jsonschema.md) · [data-model.md](./data-model.md) · [plan.md](./plan.md) · AWP `6.1`–`6.4`
