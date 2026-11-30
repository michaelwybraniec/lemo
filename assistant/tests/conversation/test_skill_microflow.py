"""011 US3 — skill micro-flow does not mark abstain override."""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.application.conversation.service import ConversationService


@pytest.fixture()
def conv(tmp_path):
    db = AppDatabase(tmp_path / "app.sqlite")
    return ConversationService(app_db=db)


def test_microflow_does_not_mark_abstain_override(conv: ConversationService) -> None:
    sess = conv.create_session(title="skill")
    skill = SimpleNamespace(
        id="skill-fixture",
        title="Fixture skill",
        purpose="Review Dimension 2 current state",
        situations=["When mapping current-state gaps"],
        framework_refs=[{"path": "framework/dimensions/dimension-02.md"}],
        steps=["Propose scope", "Open passage"],
        evidence_only=True,
    )
    result = conv.invoke_skill_microflow(sess["id"], skill)
    assert result["outcome"] == "step_completed"
    assert result.get("refuse") is None
    assert not any(
        s.get("effect") == "abstain_override" for s in result.get("steps_done") or []
    )
    assert not any(
        s.get("effect") == "passage_opened" for s in result.get("steps_done") or []
    )
    assert result.get("open_passage") == "framework/dimensions/dimension-02.md"
    assert any(
        s.get("effect") == "passage_open_requested" for s in result["steps_done"]
    )
    assert result.get("scope_state") == "proposed"


def test_ungrounded_skill_refuses(conv: ConversationService) -> None:
    sess = conv.create_session(title="ungrounded")
    skill = SimpleNamespace(
        id="skill-empty-refs",
        title="Empty refs",
        purpose="Should refuse",
        situations=["x"],
        framework_refs=[],
        steps=[],
        evidence_only=True,
    )
    result = conv.invoke_skill_microflow(sess["id"], skill)
    assert result["outcome"] == "refused"
    assert result["refuse"]["code"] == "ungrounded_skill"
    assert result["steps_done"] == []


def test_required_tool_unavailable_refuses(conv: ConversationService) -> None:
    """012 handoff — non-empty required_tools not in live allowlist → refuse."""
    sess = conv.create_session(title="tools")
    skill = SimpleNamespace(
        id="skill-needs-missing-tool",
        title="Needs missing tool",
        purpose="Should refuse hard",
        situations=["When a required tool is offline"],
        framework_refs=[{"path": "framework/dimensions/dimension-02.md"}],
        steps=["Call missing tool"],
        required_tools=["not_a_real_lemo_tool"],
        optional_tools=[],
        forbidden_tools=[],
        success_outcome="n/a",
        success_trajectory="n/a",
        evidence_only=True,
    )
    result = conv.invoke_skill_microflow(sess["id"], skill)
    assert result["outcome"] == "refused"
    assert result["refuse"]["code"] == "required_tool_unavailable"
    assert result["steps_done"] == []


def test_microflow_returns_012_contract_fields(conv: ConversationService) -> None:
    sess = conv.create_session(title="contract")
    skill = SimpleNamespace(
        id="skill-contract-fields",
        title="Contract fields",
        purpose="Surface portable fields",
        situations=["When Client needs playbook copy"],
        framework_refs=[{"path": "framework/dimensions/dimension-08.md"}],
        steps=["Seed situation", "Propose scope", "Open passage"],
        required_tools=[],
        optional_tools=["search_framework"],
        forbidden_tools=["run_skill"],
        success_outcome="Scope proposed and passage requested",
        success_trajectory="situation → scope → passage",
        evidence_only=True,
    )
    result = conv.invoke_skill_microflow(sess["id"], skill)
    assert result["outcome"] == "step_completed"
    assert result["purpose"] == "Surface portable fields"
    assert result["steps"] == ["Seed situation", "Propose scope", "Open passage"]
    assert result["required_tools"] == []
    assert result["optional_tools"] == ["search_framework"]
    assert result["forbidden_tools"] == ["run_skill"]
    assert result["success_outcome"] == "Scope proposed and passage requested"
    assert result["success_trajectory"] == "situation → scope → passage"


def test_skill_propose_caps_mega_scope(conv: ConversationService) -> None:
    """SC-010 — skill micro-flow propose holds ≤3 dims / ≤2 phases."""
    sess = conv.create_session(title="mega")
    skill = SimpleNamespace(
        id="skill-mega",
        title="Mega skill",
        purpose=(
            "Cover Dimension 1 Dimension 2 Dimension 3 Dimension 4 Dimension 5 "
            "and Phase 1 Phase 2 Phase 3 Phase 4 for current-state review"
        ),
        situations=["When mapping too many dimensions at once"],
        framework_refs=[
            {"path": "framework/dimensions/dimension-01.md"},
            {"path": "framework/dimensions/dimension-02.md"},
            {"path": "framework/dimensions/dimension-03.md"},
            {"path": "framework/dimensions/dimension-04.md"},
            {"path": "framework/phases/phase-01.md"},
            {"path": "framework/phases/phase-02.md"},
            {"path": "framework/phases/phase-03.md"},
        ],
        steps=["Propose scope"],
        evidence_only=True,
    )
    result = conv.invoke_skill_microflow(sess["id"], skill)
    assert result["outcome"] == "step_completed"
    areas = (result.get("scope_proposal") or {}).get("areas") or []
    dims = [a for a in areas if a.get("kind") == "dimension"]
    phases = [a for a in areas if a.get("kind") == "phase"]
    assert len(dims) <= 3
    assert len(phases) <= 2
    assert result.get("scope_state") == "proposed"
