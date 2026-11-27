"""DiagnosticsService — HealthReport + tag + content-hash local mods (007)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from lemo.application.health import CLOUD_DISCLOSURE, HealthService
from lemo.application.security.scrub import scrub_obj
from lemo.application.updates.service import UpdateService
from lemo.domain.ops.models import LocalModification


class DiagnosticsService:
    def __init__(
        self,
        *,
        health: HealthService,
        updates: UpdateService | None = None,
        framework_tag: str = "unpinned",
        framework_commit: str = "unknown",
        recent_errors: list[dict[str, Any]] | None = None,
    ) -> None:
        self.health = health
        self.updates = updates or UpdateService()
        self.framework_tag = framework_tag
        self.framework_commit = framework_commit
        self.recent_errors = list(recent_errors or [])

    def local_modifications(self) -> list[LocalModification]:
        if self.framework_tag in ("", "unpinned"):
            return []
        manifest = self.updates.load_manifest(self.framework_tag)
        if manifest is None:
            return []
        return self.updates.inventory(self.health.framework_path, manifest)

    def report(self) -> dict[str, Any]:
        mods = self.local_modifications()
        base = self.health.report().to_dict()
        return scrub_obj(
            {
                **base,
                "framework_tag": self.framework_tag,
                "framework_commit": self.framework_commit,
                "local_modifications": [m.to_dict() for m in mods],
                "config_paths": {
                    "framework": str(self.health.framework_path),
                    "data": "assistant/data",
                    "outputs": "assistant/outputs",
                    "logs": "assistant/logs",
                },
                "recent_errors": self.recent_errors,
                "eval_last_run": None,
                "retention_policy": "keep-until-user-deletes",
                "cloud_disclosure": CLOUD_DISCLOSURE,
                "update_channel": "release_tags",
                "desktop_mcp_registration": "document_only",
                "confidential_mcp_policy": "redact",
            }
        )


def assert_framework_readonly(target: Path, framework_root: Path) -> None:
    """Raise PermissionError if target resolves under framework_root (write deny)."""
    try:
        target.resolve().relative_to(framework_root.resolve())
    except ValueError:
        return
    raise PermissionError(f"framework_readonly: refuse write to {target}")
