"""Daily ETL run.

    python run.py                 # full run, all marketplaces
    python run.py --pages 2       # quick test: at most 2 pages per category
    python run.py --only bazos    # a single marketplace
    python run.py --export        # also export CSV files for Power BI
    python run.py --raw-dir data/raw --no-load   # CI mode: only save the raw daily snapshot

Run it once a day (GitHub Actions / Windows Task Scheduler / cron) for at least 3-4 weeks
to capture price dynamics and listing lifetimes.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

from etl.load import connect, load  # noqa: E402
from scrapers import bazos, hyperinzerce, inzerko  # noqa: E402
from scrapers.base import CrawlResult, PoliteSession  # noqa: E402

ROOT = Path(__file__).resolve().parent
SOURCES = {"bazos": bazos, "hyperinzerce": hyperinzerce, "inzerko": inzerko}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, help="limit pages per category (for testing)")
    ap.add_argument("--only", choices=SOURCES, action="append")
    ap.add_argument("--db", default=str(ROOT / "data" / "apple_bi.sqlite"))
    ap.add_argument("--export", action="store_true")
    ap.add_argument("--raw-dir", help="save the raw daily snapshot to this folder (e.g. data/raw)")
    ap.add_argument("--no-load", action="store_true", help="only crawl and save the raw snapshot (CI mode)")
    args = ap.parse_args()

    session = PoliteSession()
    total = CrawlResult()
    for name in args.only or SOURCES:
        print(f"== {name}")
        try:
            r = SOURCES[name].crawl(session, args.pages)
        except Exception as e:  # one failing marketplace must not break the whole run
            print(f"  !! {name} failed: {e!r}")
            continue
        total.listings.extend(r.listings)
        # with a test page limit, categories are never considered complete
        if not args.pages:
            total.complete_categories |= r.complete_categories

    if args.raw_dir:
        from etl.raw_store import save_day
        path = save_day(Path(args.raw_dir), date.today(), total.listings, total.complete_categories)
        print(f"Raw snapshot: {path} ({len(total.listings)} listings)")
    if args.no_load:
        return

    Path(args.db).parent.mkdir(parents=True, exist_ok=True)
    con = connect(Path(args.db))
    stats = load(con, total.listings, total.complete_categories)
    print(f"\nDone: run #{stats['run_id']}, collected {stats['raw']}, "
          f"valid {stats['valid']}, ended listings {stats['ended']}")
    if args.export:
        from export_powerbi import export
        export(con, ROOT / "output" / "powerbi")


if __name__ == "__main__":
    main()
