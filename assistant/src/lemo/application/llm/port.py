"""LlmPort — outbound chat completion (010 US40)."""

from __future__ import annotations

from typing import Any, Protocol


class LlmPort(Protocol):
    def chat_completion(
        self,
        *,
        messages: list[dict[str, str]],
        model: str,
        base_url: str,
        api_key: str | None = None,
        max_tokens: int = 1024,
    ) -> str:
        """OpenAI-compatible chat; returns assistant message text."""