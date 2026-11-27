"""SkillsService — curated load/validate/discover (no fabricate)."""

from __future__ import annotations

import re
from pathlib import Path

from lemo.adapters.catalogue_json.store import CatalogueJsonStore
from lemo.application.retrieval.search import RetrievalService
from lemo.domain.catalogue.models import SkillEntry

_TOKEN = re.compile(r"[a-z0-9]{3,}", re.I)
_STOP = {
    "the",
    "and",
    "for",
    "with",
    "from",
    "that",
    "this",
    "are",
    "how",
    "what",
    "when",
    "need",
    "want",
}


class SkillsService:
    def __init__(
        self,
        store: CatalogueJsonStore | None = None,
        retrieval: RetrievalService | None = None,
    ) -> None:
        self.store = store or CatalogueJsonStore()
        self.retrieval = retrieval

    def validate(self, entry: SkillEntry) -> tuple[bool, str | None]:
        if not entry.id or not entry.title or not entry.purpose:
            return False, "missing required id/title/purpose"
        if not entry.situations:
            return False, "situations required"
        if not entry.framework_refs:
            return False, "invalid_skill: framework_refs required"
        for ref in entry.framework_refs:
            if not isinstance(ref, dict) or not (ref.get("path") or ref.get("manifest_id")):
                return False, "invalid_skill: each framework_ref needs path or manifest_id"
        if entry.evidence_only is not True:
            return False, "evidence_only must be true for v1"
        return True, None

    def load_catalogue(self, path: str | Path | None = None) -> list[SkillEntry]:
        if path is not None:
            store = CatalogueJsonStore(Path(path).parent if Path(path).suffix else path)
            # if path is a file, load only that file via store root parent
            if Path(path).is_file():
                import json

                data = json.loads(Path(path).read_text(encoding="utf-8"))
                raw = [SkillEntry.from_dict(x) for x in data]
            else:
                raw = store.load_skills()
        else:
            raw = self.store.load_skills()
        valid: list[SkillEntry] = []
        for entry in raw:
            ok, _ = self.validate(entry)
            if ok:
                valid.append(entry)
        return valid

    def list(self) -> list[SkillEntry]:
        return self.load_catalogue()

    def get(self, skill_id: str) -> SkillEntry | None:
        for s in self.list():
            if s.id == skill_id:
                return s
        return None

    def discover(self, situation_nl: str, *, top_k: int = 5) -> list[SkillEntry]:
        """Rank curated skills only — never create SkillEntry from retrieval hits."""
        curated = self.list()
        if not curated:
            return []
        q = situation_nl.lower()
        q_tokens = {t.lower() for t in _TOKEN.findall(q) if t.lower() not in _STOP}

        # Optional retrieval signal: boost skills whose framework_refs paths appear in hits
        hit_paths: set[str] = set()
        if self.retrieval is not None and q.strip():
            try:
                hits = self.retrieval.search(situation_nl, top_k=8)
                hit_paths = {h.path for h in hits}
            except Exception:  # noqa: BLE001 — discover must not fail closed on index issues
                hit_paths = set()

        scored: list[tuple[float, SkillEntry]] = []
        for skill in curated:
            blob = " ".join(
                [skill.title, skill.purpose, " ".join(skill.situations), " ".join(skill.steps)]
            ).lower()
            s_tokens = {t.lower() for t in _TOKEN.findall(blob) if t.lower() not in _STOP}
            overlap = len(q_tokens & s_tokens)
            score = float(overlap)
            for ref in skill.framework_refs:
                path = str(ref.get("path") or "")
                if path and any(path in hp or hp.endswith(path) or path in hp for hp in hit_paths):
                    score += 2.0
                if path and path.lower() in q:
                    score += 1.0
            if score > 0:
                scored.append((score, skill))

        scored.sort(key=lambda x: x[0], reverse=True)
        if scored:
            return [s for _, s in scored[:top_k]]
        # No lexical match: return empty rather than fabricating — curated-only policy
        return []
