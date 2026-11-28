"""Local repo evidence helpers (008) — URL detect + thin allowlist reads."""

from lemo.application.repo_evidence.service import RepoEvidenceService
from lemo.application.repo_evidence.url_detect import detect_remote_repo_url

__all__ = ["RepoEvidenceService", "detect_remote_repo_url"]
