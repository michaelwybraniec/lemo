"""HTTP adapter dependencies (010)."""

from __future__ import annotations

from dataclasses import dataclass

from lemo.application.conversation.llm_store import LlmSettingsStore
from lemo.application.conversation.service import ConversationService
from lemo.main import LemoApp


@dataclass
class HttpDeps:
    lemo: LemoApp
    conversation: ConversationService
    llm: LlmSettingsStore

    @classmethod
    def from_lemo(cls, lemo: LemoApp) -> HttpDeps:
        llm = LlmSettingsStore(lemo.app_db)
        conversation = ConversationService(
            lemo.app_db,
            explain=lemo.explain,
            capabilities=lemo.capabilities,
            health=lemo.health,
            llm=llm,
        )
        return cls(lemo=lemo, conversation=conversation, llm=llm)