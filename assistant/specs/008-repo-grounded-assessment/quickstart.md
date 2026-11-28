# Quickstart validation: 008 Repo-grounded assessment

Validate **one user story at a time**. Prerequisites: `assistant/.venv` installed (`pip install -e ".[mcp,dev]"`), framework ingested (existing index OK), cwd = `assistant/`.

## US1 — Refuse bare remote URL

```bash
source .venv/bin/activate
python - <<'PY'
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Assess https://github.com/michaelwybraniec/one-front-nuxt for today's markets",
    options={},
)
assert out.get("code") == "remote_repo_url_without_path", out
assert "repo_path" in out.get("message", "").lower() or "local" in out.get("message", "").lower()
print("US1 OK", out["code"])
PY
```

**Expect**: refuse code; no new file under `outputs/` for this call.

## US2 — Local `repo_path`

```bash
# Use fixture once added under tests/fixtures/mini_repo
FIX="$(pwd)/tests/fixtures/mini_repo"
python - <<PY
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Engineering readiness to compete; use Phase 1 current state",
    options={"repo_path": "$FIX"},
)
assert "deliverable" in out, out
body = out["deliverable"]["body"]
assert "local_evidence" in body
assert body["local_evidence"], body
print("US2 OK", len(body["local_evidence"]), "evidence refs")
PY
```

**Expect**: schema-valid deliverable; ≥1 local evidence; fixture tree unchanged (`git status` clean under fixture).

## US3 — Skill discover

```bash
python - <<'PY'
from lemo.adapters.mcp_stdio.tools import CatalogueHandlers  # or public skills API used in tests
# Prefer the same entrypoint as tests/skills —
from lemo.application.skills.service import SkillsService
svc = SkillsService()
ranked = svc.discover("assess local product codebase for market readiness", top_k=5)
ids = [s.id for s in ranked] if hasattr(ranked[0], "id") else [s["id"] for s in ranked["skills"]]
assert "skill-codebase-current-state" in ids
print("US3 OK", ids)
PY
```

Adjust import to the live SkillsService API from `005` tests if names differ.

## US4 — Docs

```bash
rg -n "repo_path|remote_repo_url_without_path|Clone or open" README.md docs/install.md ../README.md
```

**Expect**: at least one operator-facing snippet documenting local path + URL refuse.

## US5 — Market abstain spot-check

Generate with market-trend-only situation (optional thin `repo_path`). Review JSON: no invented competitor/market-size claims without framework `sources`. Prefer pytest eval fixture once added.

## US6

Skip — deferred.

## Pytest focus (after tasks)

```bash
pytest tests/deliverables/test_repo_path.py tests/deliverables/test_remote_url_refuse.py -q
```
