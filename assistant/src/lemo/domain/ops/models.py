"""Ops domain models (007) — install, local-mod, update preview."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class ManifestEntry:
    path: str
    content_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ManifestEntry:
        return cls(path=data["path"], content_hash=data["content_hash"])


@dataclass
class ReleaseManifest:
    tag: str
    commit: str
    generated_at: str
    entries: list[ManifestEntry] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "tag": self.tag,
            "commit": self.commit,
            "generated_at": self.generated_at,
            "entries": [e.to_dict() for e in self.entries],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ReleaseManifest:
        return cls(
            tag=data["tag"],
            commit=data["commit"],
            generated_at=data["generated_at"],
            entries=[ManifestEntry.from_dict(x) for x in (data.get("entries") or [])],
        )


@dataclass
class LocalModification:
    path: str
    change_type: str  # modified | added | deleted
    content_hash_local: str | None = None
    content_hash_upstream: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> LocalModification:
        return cls(
            path=data["path"],
            change_type=data["change_type"],
            content_hash_local=data.get("content_hash_local"),
            content_hash_upstream=data.get("content_hash_upstream"),
        )


@dataclass
class InstallationRecord:
    app_version: str
    framework_path: str
    framework_tag: str
    framework_commit: str
    runtime: str  # docker | native
    os: str
    arch: str
    last_update_check: str = ""
    local_mod_count: int = 0
    cloud_disclosure_ack: bool = False

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class UpdatePreview:
    from_tag: str
    to_tag: str
    modifications: list[LocalModification] = field(default_factory=list)
    requires_confirmation: bool = True
    backup_suggested: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {
            "from_tag": self.from_tag,
            "to_tag": self.to_tag,
            "modifications": [m.to_dict() for m in self.modifications],
            "requires_confirmation": self.requires_confirmation,
            "backup_suggested": self.backup_suggested,
        }
