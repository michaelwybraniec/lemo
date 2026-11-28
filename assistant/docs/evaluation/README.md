# Evaluation / ship gate (v1)

**Clarify (2026-11-27):** the v1 ship gate is the **pytest seeded suite**. Human review of inferred catalogue edges is optional and not required to ship.

## Suite kinds (`tests/evaluation/` + security)

| Kind | Coverage |
|------|----------|
| retrieval | known queries / empty-index degraded |
| grounding | covered / partial / abstain paths |
| abstain | OOD / unrelated situations |
| deliverable | GapAnalysis schema OK + refuse unsupported |
| security | framework write-deny; confidential MCP redaction |
| skills_trajectory (012) | discover → expected skill id / tool policy; fabricate negatives |
| mcp_readonly_012 | ≥5 verifiable Q→tool-name answers; no framework writes |

Run:

```bash
cd assistant
source .venv/bin/activate
pytest tests/evaluation tests/security -q
# 012 portable skills:
pytest tests/evaluation/test_skills_trajectory_012.py tests/evaluation/test_mcp_readonly_012.py -q
# or full gate:
pytest -q
```

CI / local gate: `--cov-fail-under=80` in `pyproject.toml`.
