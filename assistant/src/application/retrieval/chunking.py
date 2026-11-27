"""Heading-first hybrid chunking."""

from __future__ import annotations

import hashlib
import re

HEADING = re.compile(r"^(#{1,6})\s+(.+)$", re.M)
MAX_CHARS = 2800  # ~512–1024 tokens ballpark for English


def chunk_markdown(path: str, text: str) -> list[dict]:
    """Return list of {heading_path, text, ordinal, parent_context}."""
    lines = text.splitlines(keepends=True)
    sections: list[tuple[list[str], list[str]]] = []
    stack: list[tuple[int, str]] = []
    buf: list[str] = []
    current_path: list[str] = []

    def flush() -> None:
        nonlocal buf, current_path
        body = "".join(buf).strip()
        if body:
            sections.append((list(current_path), [body]))
        buf = []

    for line in lines:
        m = HEADING.match(line.rstrip("\n"))
        if m:
            flush()
            level = len(m.group(1))
            title = m.group(2).strip()
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack.append((level, title))
            current_path = [t for _, t in stack]
            buf = [line]
        else:
            buf.append(line)
    flush()

    if not sections:
        sections = [([], [text.strip() or path])]

    out: list[dict] = []
    ordinal = 0
    for heading_path, parts in sections:
        body = parts[0]
        parent = heading_path[-2] if len(heading_path) >= 2 else (heading_path[0] if heading_path else None)
        for piece in _split_long(body):
            if not piece.strip():
                continue
            cid = hashlib.sha256(f"{path}|{'/'.join(heading_path)}|{ordinal}".encode()).hexdigest()[:24]
            out.append(
                {
                    "id": cid,
                    "heading_path": heading_path,
                    "text": piece.strip(),
                    "ordinal": ordinal,
                    "parent_context": parent,
                    "token_estimate": max(1, len(piece.split())),
                }
            )
            ordinal += 1
    return out


def _split_long(body: str) -> list[str]:
    if len(body) <= MAX_CHARS:
        return [body]
    paras = re.split(r"\n\s*\n", body)
    chunks: list[str] = []
    cur = ""
    for p in paras:
        if len(cur) + len(p) + 2 <= MAX_CHARS:
            cur = f"{cur}\n\n{p}".strip()
        else:
            if cur:
                chunks.append(cur)
            if len(p) <= MAX_CHARS:
                cur = p
            else:
                for i in range(0, len(p), MAX_CHARS):
                    chunks.append(p[i : i + MAX_CHARS])
                cur = ""
    if cur:
        chunks.append(cur)
    return chunks or [body[:MAX_CHARS]]
