"""UpdatePort protocol (007) — tags-only consumer updates."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from lemo.domain.ops.models import LocalModification, ReleaseManifest, UpdatePreview


class UpdatePort(Protocol):
    def load_manifest(self, tag: str) -> ReleaseManifest | None: ...

    def inventory(
        self, framework_root: str | Path, manifest: ReleaseManifest
    ) -> list[LocalModification]: ...

    def preview(self, *, from_tag: str, to_tag: str) -> UpdatePreview: ...
