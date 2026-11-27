"""Read-only framework filesystem adapter."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass
class FrameworkFile:
    path: str  # relative posix path under framework root
    absolute: Path
    text: str
    content_hash: str
    mtime: str
    byte_size: int


class FrameworkReader:
    def __init__(self, framework_root: str | Path) -> None:
        self.root = Path(framework_root).resolve()
        if not self.root.is_dir():
            raise FileNotFoundError(f"framework root not found or not a directory: {self.root}")
        # Refuse accidental writes by exposing only read helpers
        self.manifest_by_path = self._load_manifest()

    def _load_manifest(self) -> dict[str, dict]:
        mf = self.root / "MANIFEST.json"
        out: dict[str, dict] = {}
        if not mf.is_file():
            return out
        data = json.loads(mf.read_text(encoding="utf-8"))
        nodes = data.get("nodes") or data.get("items") or []
        if not isinstance(nodes, list):
            for v in data.values():
                if isinstance(v, list) and v and isinstance(v[0], dict) and "path" in v[0]:
                    nodes = v
                    break
        for n in nodes:
            if not isinstance(n, dict):
                continue
            p = n.get("path") or n.get("file")
            if p:
                out[str(p).lstrip("./")] = n
        return out

    def iter_markdown(self) -> list[FrameworkFile]:
        files: list[FrameworkFile] = []
        for p in sorted(self.root.rglob("*.md")):
            if not p.is_file():
                continue
            rel = p.relative_to(self.root).as_posix()
            raw = p.read_bytes()
            text = raw.decode("utf-8", errors="replace")
            digest = hashlib.sha256(raw).hexdigest()
            st = p.stat()
            mtime = datetime.fromtimestamp(st.st_mtime, tz=timezone.utc).isoformat()
            files.append(
                FrameworkFile(
                    path=rel,
                    absolute=p,
                    text=text,
                    content_hash=digest,
                    mtime=mtime,
                    byte_size=st.st_size,
                )
            )
        return files

    def meta_for(self, rel_path: str) -> dict:
        return self.manifest_by_path.get(rel_path, {})
