"""Thin CLI: lemo-catalogue rebuild."""

from __future__ import annotations

import argparse
import json

from lemo.application.catalogue.service import CatalogueService


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="lemo-catalogue")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rebuild", help="Rebuild concepts/relationships from MANIFEST+002")
    r.add_argument("--framework", default=None)
    r.add_argument("--out-dir", default=None)
    args = p.parse_args(argv)

    if args.cmd == "rebuild":
        from lemo.adapters.catalogue_json.store import CatalogueJsonStore

        store = CatalogueJsonStore(args.out_dir) if args.out_dir else CatalogueJsonStore()
        svc = CatalogueService(store=store)
        report = svc.rebuild(framework_root=args.framework)
        print(json.dumps(report.to_dict(), indent=2))
        return 1 if report.code == "seed_blocked" else 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
