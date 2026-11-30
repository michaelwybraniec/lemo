"""MCP package import smoke (fast regression guard)."""

from __future__ import annotations

import importlib


def test_lemo_mcp_server_importable():
    importlib.import_module("lemo.adapters.mcp_stdio.server")