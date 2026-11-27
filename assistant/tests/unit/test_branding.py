"""Brand assets for README + MCP icons."""

from __future__ import annotations

from lemo.branding import icon_path, logo_path, mcp_icon_data_uri, mcp_icons


def test_logo_and_icon_files_exist() -> None:
    assert logo_path() is not None and logo_path().is_file()
    assert icon_path() is not None and icon_path().is_file()


def test_mcp_icon_data_uri() -> None:
    uri = mcp_icon_data_uri()
    assert uri is not None
    assert uri.startswith("data:image/png;base64,")
    assert len(uri) > 100


def test_mcp_icons_for_sdk() -> None:
    icons = mcp_icons()
    assert len(icons) == 1
    assert icons[0].src.startswith("data:image/png;base64,")
    assert icons[0].mime_type == "image/png"
    assert icons[0].sizes == ["256x256"]
