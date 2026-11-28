"""Local evidence refs for gap_analysis body (008)."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class LocalEvidenceRef:
    path: str
    kind: str
    absolute_path: str | None = None
    excerpt: str | None = None
    note: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class RepoEvidenceBundle:
    repo_path: str
    files_considered: list[str] = field(default_factory=list)
    evidence: list[LocalEvidenceRef] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "repo_path": self.repo_path,
            "files_considered": list(self.files_considered),
            "evidence": [e.to_dict() for e in self.evidence],
            "errors": list(self.errors),
        }
