# Quickstart validation: 009 Gap evidence fidelity

Validate **one user story at a time**. Prerequisites: `assistant/.venv` installed (`pip install -e ".[mcp,dev]"`), framework ingested, cwd = `assistant/`.

## US1 — No Docker → Dim 12

```bash
source .venv/bin/activate
FIX="$(pwd)/tests/fixtures/mini_repo"   # README + manifest, no Docker
python - <<PY
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Phase 1 current state; Dimension 12 technical operations",
    options={"repo_path": "$FIX"},
)
assert "deliverable" in out, out
gaps = out["deliverable"]["body"]["gaps"]
for g in gaps:
    refs = " ".join(g.get("framework_refs") or [])
    desc = (g.get("description") or "").lower()
    if "docker" in desc or "compose" in desc:
        assert "12-technical-operations" not in refs and "dimensions/12" not in refs, g
print("US1 OK", len(gaps), "gaps")
PY
```

**Expect**: no gap that pairs packaging absence with Dim 12 refs.

## US2 — Covered vs framework context

```bash
python - <<PY
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Phase 1 understand current state",
    options={"repo_path": "$(pwd)/tests/fixtures/mini_repo"},
)
body = out["deliverable"]["body"]
assert "framework_context" in body
# covered items that look like scorecard dumps should not appear
for c in body["covered"]:
    assert "Level | Example evidence" not in (c.get("description") or "")
print("US2 OK covered=", len(body["covered"]), "ctx=", len(body["framework_context"]))
PY
```

**Expect**: `framework_context` present; scorecard/phase dump text not under `covered`.

## US3 — Nested allowlist

```bash
NEST="$(pwd)/tests/fixtures/mono_nested"  # root README + assistant/docker-compose.yml
python - <<PY
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Phase 1 current state packaging evidence",
    options={"repo_path": "$NEST"},
)
paths = [e["path"] for e in out["deliverable"]["body"]["local_evidence"]]
assert any("compose" in p.lower() or "dockerfile" in p.lower() for p in paths), paths
print("US3 OK", paths)
PY
```

**Expect**: nested compose/Dockerfile path in `local_evidence`; fixture unchanged on disk.

## US4 — Framework version + concepts

```bash
python - <<'PY'
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Phase 1 and Dimension 12 technical operations readiness",
    options={"repo_path": __import__("os").getcwd() + "/tests/fixtures/mini_repo"},
)
d = out["deliverable"]
assert d["framework_version"] != "unknown", d["framework_version"]
concepts = d["body"].get("in_scope_concepts") or []
assert concepts, concepts
print("US4 OK", d["framework_version"], concepts)
PY
```

**Expect**: concrete version (e.g. `2.1`); non-empty in-scope concepts for Phase 1 / Dim 12 situation.

## US5 — Local-only N/A

```bash
LOC="$(pwd)/tests/fixtures/local_only_tool"
python - <<PY
from lemo.application.deliverables.service import DeliverableService
svc = DeliverableService()
out = svc.generate(
    type="gap_analysis",
    situation="Dimension 12 and Phase 5 operational readiness",
    options={"repo_path": "$LOC"},
)
body = out["deliverable"]["body"]
apps = body.get("applicability") or []
assert any(
    a.get("status") == "out_of_scope"
    and ("12" in str(a.get("scope")) or "5" in str(a.get("scope")))
    for a in apps
), apps
for g in body["gaps"]:
    refs = " ".join(g.get("framework_refs") or [])
    desc = (g.get("description") or "").lower()
    assert not (
        ("docker" in desc or "compose" in desc)
        and ("12-technical" in refs or "dimensions/12" in refs)
    ), g
print("US5 OK", apps)
PY
```

**Expect**: applicability out_of_scope for Dim 12 and/or Phase 5; no Docker→Dim 12 gap.

## US6 — Docs smoke

```bash
rg -n "framework context|Dimension 12|depth|allowlist|out of scope|N/A" docs/install.md README.md ../CHANGELOG.md || true
```

**Expect**: fidelity notes present; behaviour matches US1–US5.

## Regression

Re-run 008 US1 refuse + US2 local cite quickstarts — must still pass.
