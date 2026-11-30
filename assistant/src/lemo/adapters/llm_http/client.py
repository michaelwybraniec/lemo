"""HTTP OpenAI-compatible LLM client."""

from __future__ import annotations

from typing import Any

import httpx

from lemo.application.llm.port import LlmPort


class HttpLlmClient:
    """OpenAI-style POST {base_url}/chat/completions via httpx."""

    def chat_completion(
        self,
        *,
        messages: list[dict[str, str]],
        model: str,
        base_url: str,
        api_key: str | None = None,
        max_tokens: int = 1024,
    ) -> str:
        root = (base_url or "").rstrip("/")
        if not root:
            raise ValueError("base_url_required")
        url = f"{root}/chat/completions"
        headers: dict[str, str] = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        payload: dict[str, Any] = {
            "model": model or "gpt-4o-mini",
            "messages": messages,
            "max_tokens": max_tokens,
        }
        with httpx.Client(timeout=60.0) as client:
            resp = client.post(url, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
        choices = data.get("choices") or []
        if not choices:
            raise ValueError("empty_llm_response")
        message = choices[0].get("message") or {}
        content = message.get("content")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("empty_llm_content")
        return content.strip()


def default_llm_client() -> LlmPort:
    return HttpLlmClient()