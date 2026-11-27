"""DiagnosticsService — stub extended in AWP 7.3."""

from __future__ import annotations

from typing import Any

from lemo.application.health import CLOUD_DISCLOSURE, HealthService
from lemo.domain.ops.models import LocalModification


class DiagnosticsService:
    def __init__(
        self,
        *,
        health: HealthService,
        framework_tag: str = "unpinned",
        framework_commit: str = "unknown",
        local_modifications: list[LocalModification] | None = None,
    ) -> None:
        self.health = health
        self.framework_tag = framework_tag
        self.framework_commit = framework_commit
        self.local_modifications = list(local_modifications or [])

    def report(self) -> dict[str, Any]:
        base = self.health.report().to_dict()
        return {
            **base,
            "framework_tag": self.framework_tag,
            "framework_commit": self.framework_commit,
            "local_modifications": [m.to_dict() for m in self.local_modifications],
            "config_paths": {
                "framework": str(self.health.framework_path),
                "data": "assistant/data",
                "outputs": "assistant/outputs",
                "logs": "assistant/logs",
            },
            "recent_errors": [],
            "eval_last_run": None,
            "retention_policy": "keep-until-user-deletes",
            "cloud_disclosure": CLOUD_DISCLOSURE,
        }
