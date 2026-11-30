"""Localhost-only HTTP inbound adapter for Lemo Client (010)."""

from __future__ import annotations

__all__ = ["create_http_app", "main"]


def __getattr__(name: str):
    if name == "create_http_app":
        from lemo.adapters.http_local.app import create_http_app

        return create_http_app
    if name == "main":
        from lemo.adapters.http_local.server import main

        return main
    raise AttributeError(name)
