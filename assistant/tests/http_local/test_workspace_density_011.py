"""011 US1 — workspace density; chat-first keeps tools via rail + parked panels."""

from __future__ import annotations

from pathlib import Path

CLIENT_PUBLIC = Path(__file__).resolve().parents[2] / "client" / "public"


def test_secondary_markers_present() -> None:
    html = (CLIENT_PUBLIC / "index.html").read_text(encoding="utf-8")
    # Chat-first: left rail owns tool entry; drawer holds artefact
    assert 'id="lemo-rail"' in html
    assert "lemo-chat-first" in html
    assert 'id="artefact-body"' in html
    assert 'id="sec-map"' in html
    assert 'id="sec-catalogue"' in html
    assert 'id="sec-journeys"' in html
    assert 'id="sec-generate"' in html
    assert 'id="sec-packet"' in html
    assert 'id="sec-packet-import"' in html
    assert 'id="sec-unknowns"' in html
    assert 'data-rail="map"' in html
    assert 'data-rail="drawer"' in html
    assert 'id="rail-resizer"' in html


def test_mid_workspace_css_rules() -> None:
    tokens = (CLIENT_PUBLIC / "tokens.css").read_text(encoding="utf-8")
    assert "body.lemo-workspace-open .lemo-workspace" in tokens
    assert "body.lemo-chat-first" in tokens
    assert "body.lemo-first-paint:not(.lemo-workspace-open)" in tokens
    assert "--lemo-rail-w" in tokens
