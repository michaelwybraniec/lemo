"""Local embeddings — MiniLM when available, else hashing bag-of-words (dim 384)."""

from __future__ import annotations

import hashlib
import math
import re
from collections.abc import Iterable

DIM = 384
_TOKEN = re.compile(r"[a-z0-9]+", re.I)


class Embedder:
    def __init__(self) -> None:
        self.model_name = "hashing-bow-v0"
        self._st = None
        try:
            from sentence_transformers import SentenceTransformer  # type: ignore

            self._st = SentenceTransformer("all-MiniLM-L6-v2")
            self.model_name = "all-MiniLM-L6-v2"
        except Exception:
            self._st = None

    def embed(self, texts: Iterable[str]) -> list[list[float]]:
        items = list(texts)
        if self._st is not None:
            vecs = self._st.encode(items, normalize_embeddings=True)
            return [v.tolist() for v in vecs]
        return [self._hash_embed(t) for t in items]

    def _hash_embed(self, text: str) -> list[float]:
        vec = [0.0] * DIM
        for tok in _TOKEN.findall(text.lower()):
            h = int(hashlib.md5(tok.encode()).hexdigest(), 16)
            idx = h % DIM
            sign = 1.0 if (h >> 8) & 1 else -1.0
            vec[idx] += sign
        norm = math.sqrt(sum(x * x for x in vec)) or 1.0
        return [x / norm for x in vec]


def cosine(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b, strict=False))
