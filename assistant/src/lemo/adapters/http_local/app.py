"""Starlette app — bind 127.0.0.1 only at serve time (010)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from lemo.adapters.http_local.deps import HttpDeps
from lemo.adapters.http_local.routes import build_routes
from lemo.application.retrieval.paths import ASSISTANT_ROOT
from lemo.main import LemoApp, create_app

try:
    from starlette.applications import Starlette
    from starlette.middleware.base import BaseHTTPMiddleware
    from starlette.routing import Mount, Route
    from starlette.staticfiles import StaticFiles
except ImportError as e:  # pragma: no cover
    raise ImportError(
        "Lemo Client HTTP adapter requires the 'client' extra: "
        "pip install 'lemo[client]'"
    ) from e


class _ClientAssetCacheMiddleware(BaseHTTPMiddleware):
    """Avoid sticky ES-module caches: util/api imports omit the parent ?v= buster."""

    async def dispatch(self, request, call_next):  # type: ignore[no-untyped-def]
        response = await call_next(request)
        path = request.url.path
        if path.endswith((".js", ".css", ".html")) or path in ("/", "/index.html"):
            response.headers["Cache-Control"] = "no-cache"
        return response


def _client_dist_dir() -> Path:
    root = Path(ASSISTANT_ROOT)
    dist = root / "client" / "dist"
    if dist.is_dir() and any(dist.iterdir()):
        return dist
    pub = root / "client" / "public"
    pub.mkdir(parents=True, exist_ok=True)
    return pub


def create_http_app(lemo: LemoApp | None = None) -> Starlette:
    app_services = lemo or create_app()
    deps = HttpDeps.from_lemo(app_services)
    routes: list[Any] = list(build_routes(deps))

    static_dir = _client_dist_dir()
    routes.append(Mount("/", app=StaticFiles(directory=str(static_dir), html=True)))

    app = Starlette(routes=routes)
    app.add_middleware(_ClientAssetCacheMiddleware)
    return app