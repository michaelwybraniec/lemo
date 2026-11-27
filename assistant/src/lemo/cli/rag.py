"""Thin CLI: ingest | search | ground."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2]  # …/src
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="lemo-rag", description="Lemo RAG CLI (Phase 2)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_ing = sub.add_parser("ingest", help="Ingest framework Markdown")
    p_ing.add_argument("--framework-root", required=True)
    p_ing.add_argument("--full-rebuild", action="store_true")
    p_ing.add_argument("--index-root", default=None)

    p_s = sub.add_parser("search", help="Hybrid RRF search")
    p_s.add_argument("--query", required=True)
    p_s.add_argument("--path-prefix", default=None)
    p_s.add_argument("--top-k", type=int, default=8)
    p_s.add_argument("--index-root", default=None)

    p_g = sub.add_parser("ground", help="Ground query with covered/partial/abstain")
    p_g.add_argument("--query", required=True)
    p_g.add_argument("--top-k", type=int, default=8)
    p_g.add_argument("--index-root", default=None)

    args = parser.parse_args(argv)

    if args.cmd == "ingest":
        from lemo.application.retrieval.ingest import IngestService

        svc = IngestService(index_dir=args.index_root)
        report = svc.ingest(args.framework_root, full_rebuild=args.full_rebuild)
        print(json.dumps(report.to_dict(), indent=2))
        return 0 if report.chunks_upserted > 0 or not report.errors else 1

    if args.cmd == "search":
        from lemo.application.retrieval.search import RetrievalService

        svc = RetrievalService(index_dir=args.index_root)
        filters = {"path_prefix": args.path_prefix} if args.path_prefix else None
        hits = svc.search(args.query, filters=filters, top_k=args.top_k)
        print(json.dumps([h.to_dict() for h in hits], indent=2))
        return 0

    if args.cmd == "ground":
        from lemo.application.retrieval.search import RetrievalService
        from lemo.domain.grounding.policy import GroundingService

        ret = RetrievalService(index_dir=args.index_root)
        gnd = GroundingService(retrieval=ret)
        result = gnd.ground(args.query, top_k=args.top_k)
        print(json.dumps(result.to_dict(), indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
