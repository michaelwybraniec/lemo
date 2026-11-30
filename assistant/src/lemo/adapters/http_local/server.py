"""Serve Lemo Client on 127.0.0.1 only."""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Lemo Client (localhost HTTP)")
    parser.add_argument("--host", default="127.0.0.1", help="Must be loopback")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args(argv)

    host = args.host
    if host not in ("127.0.0.1", "localhost", "::1"):
        print(
            "Refusing non-loopback bind. Use --host 127.0.0.1",
            file=sys.stderr,
        )
        raise SystemExit(2)

    try:
        import uvicorn
    except ImportError as e:
        print(
            "Install client extra: pip install 'lemo[client]'",
            file=sys.stderr,
        )
        raise SystemExit(1) from e

    from lemo.adapters.http_local.app import create_http_app

    app = create_http_app()
    print(f"Lemo Client: http://{host}:{args.port}/  (health: /health)")
    uvicorn.run(app, host=host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
