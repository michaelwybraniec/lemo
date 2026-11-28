"""Health use case — HealthReport for MCP health tool / lemo://health."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from lemo.adapters.chroma.store import ChromaFacade
from lemo.adapters.sqlite.app_db import AppDatabase
from lemo.adapters.sqlite.store import IndexStore
from lemo.application.retrieval.paths import ASSISTANT_ROOT, index_root
from lemo.domain.health.models import HealthCheck, HealthReport

def _package_version() -> str:
    try:
        from importlib.metadata import version

        return version("lemo")
    except Exception:  # noqa: BLE001 — editable / missing dist
        return "0.0.0-dev"


APP_VERSION = _package_version()

CLOUD_DISCLOSURE = (
    "Claude's model runs in Anthropic's cloud; prompts and retrieved passages "
    "may be sent to Anthropic even when the MCP server, framework files, "
    "databases, and generated outputs remain local."
)

DEFAULT_FRAMEWORK = ASSISTANT_ROOT.parent / "framework"

# Implemented MCP tools — must match TOOL_REGISTRY (CI + health catalogue_match).
IMPLEMENTED_TOOLS = (
    "health",
    "search_framework",
    "explain_topic",
    "catalogue_browse",
    "catalogue_get_related",
    "skills_discover",
    "capability_list",
    "generate_deliverable",
    "validate_deliverable",
    "diagnostics",
)


class HealthService:
    def __init__(
        self,
        *,
        app_db: AppDatabase | None = None,
        index_dir: str | Path | None = None,
        framework_path: str | Path | None = None,
        catalogue_names: frozenset[str] | None = None,
        app_version: str = APP_VERSION,
    ) -> None:
        self.app_db = app_db or AppDatabase()
        self.index_dir = index_root(str(index_dir) if index_dir else None)
        self.framework_path = Path(framework_path) if framework_path else DEFAULT_FRAMEWORK
        self.catalogue_names = catalogue_names
        self.app_version = app_version

    def report(self) -> HealthReport:
        checks: list[HealthCheck] = []
        fw_ok = self.framework_path.is_dir()
        checks.append(
            HealthCheck(
                name="framework_reachable",
                status="ok" if fw_ok else "error",
                detail=str(self.framework_path),
                code=None if fw_ok else "framework_unreachable",
            )
        )

        sqlite_ok = self.app_db.ok()
        checks.append(
            HealthCheck(
                name="sqlite_app",
                status="ok" if sqlite_ok else "error",
                detail=str(self.app_db.path),
            )
        )

        chunk_count = 0
        index_ok = False
        chroma_ok = False
        try:
            store = IndexStore(self.index_dir)
            chunk_count = store.chunk_count()
            index_ok = True
            ChromaFacade(store)  # ensures chroma/ marker exists
            chroma_ok = (self.index_dir / "chroma").is_dir()
            store.conn.close()
        except Exception as exc:  # noqa: BLE001 — surface as health check
            checks.append(
                HealthCheck(name="index", status="error", detail=str(exc)[:200])
            )
            index_ok = False
            chroma_ok = False

        if index_ok:
            status_idx = "ok" if chunk_count > 0 else "degraded"
            checks.append(
                HealthCheck(
                    name="index",
                    status=status_idx,
                    detail=f"chunks={chunk_count}",
                )
            )
            checks.append(
                HealthCheck(
                    name="chroma",
                    status="ok" if chroma_ok else "degraded",
                    detail=str(self.index_dir / "chroma"),
                )
            )

        # catalogue_match — stub registry until 4.3 generator; always compare sets
        live = frozenset(IMPLEMENTED_TOOLS)
        doc = self.catalogue_names if self.catalogue_names is not None else live
        catalogue_ok = live == doc
        checks.append(
            HealthCheck(
                name="catalogue_match",
                status="ok" if catalogue_ok else "error",
                detail="live=" + ",".join(sorted(live)) + " doc=" + ",".join(sorted(doc)),
            )
        )

        checks.append(
            HealthCheck(
                name="local_mod",
                status="ok",
                detail="not wired until 007; local_mod_visible=false",
            )
        )

        aggregate = self._aggregate(checks, empty_index=chunk_count == 0 and index_ok)
        code: str | None = None
        if not fw_ok:
            code = "framework_unreachable"
        elif not catalogue_ok:
            code = "catalogue_mismatch"
        elif aggregate == "degraded":
            code = "degraded"
        return HealthReport(
            status=aggregate,
            app_version=self.app_version,
            framework_path=str(self.framework_path),
            framework_reachable=fw_ok,
            chroma_ok=chroma_ok,
            sqlite_ok=sqlite_ok,
            catalogue_ok=catalogue_ok,
            local_mod_visible=False,
            cloud_disclosure=CLOUD_DISCLOSURE,
            checks=checks,
            generated_at=datetime.now(timezone.utc).isoformat(),
            index_ok=index_ok,
            index_chunk_count=chunk_count,
            code=code,
        )

    def framework_reachable(self) -> bool:
        return self.framework_path.is_dir()

    @staticmethod
    def _aggregate(checks: list[HealthCheck], *, empty_index: bool) -> str:
        statuses = {c.status for c in checks}
        if "error" in statuses:
            return "error"
        if "degraded" in statuses or empty_index:
            return "degraded"
        return "ok"
