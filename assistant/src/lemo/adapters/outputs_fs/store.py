"""Write deliverable exports under assistant/outputs only; append-only INDEX."""

from __future__ import annotations

import json
from pathlib import Path

from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.domain.deliverables.models import Deliverable, OutputsIndexEntry

DEFAULT_OUTPUTS = ASSISTANT_ROOT / "outputs"


class OutputsFsStore:
    def __init__(self, root: str | Path | None = None) -> None:
        self.root = Path(root) if root else DEFAULT_OUTPUTS

    def assert_allowed(self, path: Path) -> None:
        resolved = path.resolve()
        root = self.root.resolve()
        try:
            resolved.relative_to(root)
        except ValueError as exc:
            raise PermissionError(
                f"export_path_forbidden: {path} not under {self.root}"
            ) from exc
        s = str(resolved).replace("\\", "/")
        if "/framework/" in s or s.endswith("/framework") or "/presentation/" in s:
            raise PermissionError(f"export_path_forbidden: {path}")

    def write_deliverable(
        self,
        deliverable: Deliverable,
        *,
        markdown: str,
        schema_id: str,
    ) -> dict[str, str]:
        type_dir = self.root / deliverable.type
        type_dir.mkdir(parents=True, exist_ok=True)
        json_path = type_dir / f"{deliverable.id}.json"
        md_path = type_dir / f"{deliverable.id}.md"
        self.assert_allowed(json_path)
        self.assert_allowed(md_path)
        json_path.write_text(
            json.dumps(deliverable.to_dict(), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        md_path.write_text(markdown, encoding="utf-8")
        entry = OutputsIndexEntry(
            id=deliverable.id,
            type=deliverable.type,
            title=deliverable.title,
            created_at=deliverable.created_at,
            path_json=str(json_path.relative_to(self.root.parent))
            if self.root.parent.name == "assistant" or "assistant" in str(self.root)
            else str(json_path),
            path_md=str(md_path.relative_to(self.root.parent))
            if self.root.parent.name == "assistant" or "assistant" in str(self.root)
            else str(md_path),
            schema_id=schema_id,
            sensitivity=deliverable.sensitivity,
        )
        # Prefer assistant-relative paths when under ASSISTANT_ROOT/outputs
        try:
            from lemo.application.retrieval.paths import ASSISTANT_ROOT

            if self.root.resolve() == (ASSISTANT_ROOT / "outputs").resolve():
                entry.path_json = str(json_path.relative_to(ASSISTANT_ROOT))
                entry.path_md = str(md_path.relative_to(ASSISTANT_ROOT))
        except Exception:  # noqa: BLE001
            pass
        self.append_index(entry)
        return {"json": str(json_path), "md": str(md_path)}

    def index_path(self) -> Path:
        return self.root / "INDEX.json"

    def load_index(self) -> list[OutputsIndexEntry]:
        path = self.index_path()
        if not path.is_file():
            return []
        raw = json.loads(path.read_text(encoding="utf-8"))
        entries = raw.get("entries") if isinstance(raw, dict) else raw
        return [OutputsIndexEntry.from_dict(x) for x in (entries or [])]

    def append_index(self, entry: OutputsIndexEntry) -> None:
        path = self.index_path()
        self.root.mkdir(parents=True, exist_ok=True)
        self.assert_allowed(path)
        entries = [e.to_dict() for e in self.load_index()]
        entries.append(entry.to_dict())
        path.write_text(
            json.dumps({"entries": entries}, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
