"""011 US1 — artefact-primary mid-workspace composition."""

from __future__ import annotations

from pathlib import Path

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"


def test_secondary_markers_present() -> None:
    html = (CLIENT_PUBLIC / "index.html").read_text(encoding="utf-8")
    assert "lemo-workspace-secondary" in html
    assert 'id="artefact-body"' in html
    assert 'id="sec-map"' in html
    assert 'id="sec-catalogue"' in html
    assert 'id="sec-journeys"' in html
    assert 'id="sec-generate"' in html
    assert 'id="sec-packet"' in html
    assert 'id="sec-packet-import"' in html
    # Secondary sections use details (collapsed by default); packet demoted too
    assert html.count("lemo-workspace-secondary") >= 7
    assert '<details class="lemo-pane lemo-details-secondary lemo-workspace-secondary" id="sec-packet"' in html
    assert '<details class="lemo-pane lemo-details-secondary lemo-workspace-secondary" id="sec-packet-import"' in html
    # Unknowns stay first-class within secondary column (default open)
    assert 'id="sec-unknowns" open' in html or 'id="sec-unknowns" open>' in html


def test_mid_workspace_css_rules() -> None:
    tokens = (CLIENT_PUBLIC / "tokens.css").read_text(encoding="utf-8")
    assert "body.lemo-workspace-open .lemo-workspace" in tokens
    assert "lemo-workspace-secondary" in tokens
    assert "body.lemo-first-paint:not(.lemo-workspace-open)" in tokens
