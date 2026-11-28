"""Trajectory helper — compare discover results to fixture expectations (012)."""

from __future__ import annotations

from typing import Any

from lemo.application.skills.service import SkillsService


def evaluate_trajectory(
    fixture: dict[str, Any],
    *,
    service: SkillsService | None = None,
) -> tuple[bool, str]:
    """Return (ok, detail). Fabricate/negative fixtures must not invent ids."""
    svc = service or SkillsService()
    situation = str(fixture.get("situation") or "")
    negative = bool(fixture.get("negative"))
    expect_ids = list(fixture.get("expect_skill_ids") or [])
    expect_top = fixture.get("expect_top_skill")
    expect_required = fixture.get("expect_required_tools")

    if negative:
        # Ensure fabricated ids never appear in discover results
        fabricate = fixture.get("fabricate_id") or "skill-fabricated-never"
        found = svc.discover(situation, top_k=10)
        ids = {s.id for s in found}
        if fabricate in ids:
            return False, f"fabricated id {fabricate} appeared in discover"
        if expect_ids and any(i in ids for i in expect_ids):
            return False, "negative fixture unexpectedly matched expected ids"
        return True, "negative ok"

    found = svc.discover(situation, top_k=10)
    ids = [s.id for s in found]
    if not found and expect_ids:
        return False, "discover returned empty"
    for eid in expect_ids:
        if eid not in ids:
            return False, f"missing expected skill {eid} in {ids}"
    if expect_top:
        if not ids or ids[0] != expect_top:
            return False, f"top skill {ids[:1]} != {expect_top}"
    if expect_required is not None and found:
        # Check first matching expected skill's required_tools
        by_id = {s.id: s for s in found}
        for eid in expect_ids or ids:
            if eid in by_id:
                if list(by_id[eid].required_tools) != list(expect_required):
                    return False, f"required_tools mismatch for {eid}"
                break
    return True, "ok"
