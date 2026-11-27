"""CapabilityPort / DeliverablePort protocols."""

from __future__ import annotations

from typing import Any, Protocol

from lemo.domain.capabilities.models import CapabilityDescriptor
from lemo.domain.deliverables.models import Deliverable, ValidationResult


class CapabilityPort(Protocol):
    def list_enabled(self) -> list[CapabilityDescriptor]: ...

    def get(self, capability_id: str) -> CapabilityDescriptor | None: ...

    def refuse(self, capability_id: str) -> dict[str, Any] | None: ...


class DeliverablePort(Protocol):
    def generate(
        self,
        *,
        type: str,
        situation: str,
        options: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...

    def validate(
        self,
        *,
        path: str | None = None,
        json_obj: dict[str, Any] | None = None,
    ) -> ValidationResult: ...
