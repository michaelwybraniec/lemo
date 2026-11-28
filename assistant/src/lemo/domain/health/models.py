"""Health-domain models (004 data-model)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class HealthCheck:
    name: str
    status: str  # ok | degraded | error
    detail: str | None = None
    code: str | None = None  # e.g. framework_unreachable | degraded

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class HealthReport:
    status: str  # ok | degraded | error
    app_version: str
    framework_path: str
    framework_reachable: bool
    chroma_ok: bool
    sqlite_ok: bool
    catalogue_ok: bool
    local_mod_visible: bool
    cloud_disclosure: str
    checks: list[HealthCheck] = field(default_factory=list)
    generated_at: str = ""
    index_ok: bool = True
    index_chunk_count: int = 0
    code: str | None = None  # aggregate contract code when applicable

    def to_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "app_version": self.app_version,
            "framework_path": self.framework_path,
            "framework_reachable": self.framework_reachable,
            "chroma_ok": self.chroma_ok,
            "sqlite_ok": self.sqlite_ok,
            "index_ok": self.index_ok,
            "catalogue_ok": self.catalogue_ok,
            "index_chunk_count": self.index_chunk_count,
            "local_mod_visible": self.local_mod_visible,
            "cloud_disclosure": self.cloud_disclosure,
            "checks": [c.to_dict() for c in self.checks],
            "generated_at": self.generated_at,
            "code": self.code,
        }
