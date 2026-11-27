"""Lemo brand assets (logo / MCP icons).

Canonical swap path: ``assistant/assets/lemo.png`` (see ``assistant/assets/README.md``).
MCP prefers ``lemo-icon-256.png`` in the same folder; falls back to ``lemo.png``.
"""

from __future__ import annotations

import base64
import os
from functools import lru_cache
from pathlib import Path

_ICON_NAME = "lemo-icon-256.png"
_LOGO_NAME = "lemo.png"


def _assistant_root() -> Path:
    # lemo/branding.py → src/lemo → src → assistant
    return Path(__file__).resolve().parents[2]


def assets_dir() -> Path:
    """Directory that owns brand files. Override with ``LEMO_ASSETS_DIR``."""
    override = os.environ.get("LEMO_ASSETS_DIR")
    if override:
        return Path(override)
    return _assistant_root() / "assets"


def logo_path() -> Path | None:
    """Full logo — prefer ``assistant/assets/lemo.png``, then repo ``assets/lemo.png``."""
    for candidate in (
        assets_dir() / _LOGO_NAME,
        _assistant_root().parent / "assets" / _LOGO_NAME,
    ):
        if candidate.is_file():
            return candidate
    return None


def icon_path() -> Path | None:
    """MCP icon — ``lemo-icon-256.png`` first, else full logo paths."""
    for candidate in (
        assets_dir() / _ICON_NAME,
        assets_dir() / _LOGO_NAME,
        _assistant_root().parent / "assets" / _LOGO_NAME,
    ):
        if candidate.is_file():
            return candidate
    return None


@lru_cache(maxsize=1)
def mcp_icon_data_uri() -> str | None:
    """PNG as `data:` URI for MCP `Implementation.icons` (stdio-safe)."""
    path = icon_path()
    if path is None:
        return None
    raw = path.read_bytes()
    b64 = base64.standard_b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"


def mcp_icons() -> list:
    """Return MCP SDK `Icon` list, or empty if assets / SDK unavailable."""
    uri = mcp_icon_data_uri()
    if not uri:
        return []
    try:
        from mcp.types import Icon
    except ImportError:  # pragma: no cover
        return []
    return [
        Icon(
            src=uri,
            mimeType="image/png",
            sizes=["256x256"],
        )
    ]
