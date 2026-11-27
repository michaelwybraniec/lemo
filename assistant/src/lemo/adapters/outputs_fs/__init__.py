"""Outputs filesystem adapter — implemented in AWP 6.2+."""

from __future__ import annotations

from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT

DEFAULT_OUTPUTS = ASSISTANT_ROOT / "outputs"


def default_outputs_dir() -> Path:
    return DEFAULT_OUTPUTS
