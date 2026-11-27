"""Outputs filesystem adapter."""

from __future__ import annotations

from pathlib import Path

from lemo.adapters.outputs_fs.store import DEFAULT_OUTPUTS, OutputsFsStore


def default_outputs_dir() -> Path:
    return DEFAULT_OUTPUTS


__all__ = ["DEFAULT_OUTPUTS", "OutputsFsStore", "default_outputs_dir"]
