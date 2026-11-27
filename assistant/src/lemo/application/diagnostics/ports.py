"""DiagnosticsPort protocol (007)."""

from __future__ import annotations

from typing import Any, Protocol


class DiagnosticsPort(Protocol):
    def report(self) -> dict[str, Any]: ...
