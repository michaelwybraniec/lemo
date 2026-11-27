"""CapabilityService — curated matrix list/refuse (no auto-enable)."""

from __future__ import annotations

from typing import Any

from lemo.adapters.capabilities_json.store import CapabilitiesJsonStore
from lemo.domain.capabilities.models import CapabilityDescriptor


class CapabilityService:
    def __init__(self, store: CapabilitiesJsonStore | None = None) -> None:
        self.store = store or CapabilitiesJsonStore()

    def all(self) -> list[CapabilityDescriptor]:
        return self.store.load()

    def list_enabled(self) -> list[CapabilityDescriptor]:
        return [c for c in self.all() if c.enabled]

    def get(self, capability_id: str) -> CapabilityDescriptor | None:
        for c in self.all():
            if c.id == capability_id:
                return c
        return None

    def refuse(self, capability_id: str) -> dict[str, Any] | None:
        """Return structured refuse payload if capability missing or disabled."""
        cap = self.get(capability_id)
        if cap is None:
            return {
                "code": "unsupported_capability",
                "capability_id": capability_id,
                "message": f"Unknown capability: {capability_id}",
            }
        if not cap.enabled:
            return {
                "code": "unsupported_capability",
                "capability_id": capability_id,
                "message": cap.refuse_reason
                or f"Capability disabled: {capability_id}",
            }
        return None

    def type_allowed(self, deliverable_type: str) -> bool:
        for c in self.list_enabled():
            if deliverable_type in c.deliverable_types:
                return True
        return False
