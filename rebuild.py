"""Build the SQLite warehouse from scratch out of the raw layer data/raw/*.json.gz.

    python rebuild.py
    python rebuild.py --db path/to/apple_bi.sqlite

Used by GitHub Actions: one raw file is added per day and the warehouse is rebuilt
completely (deterministic, takes a minute or two).
"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

from etl.load import connect, load  # noqa: E402
from etl.raw_store import load_days  # noqa: E402

ROOT = Path(__file__).resolve().parent


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", default=str(ROOT / "data" / "raw"))
    ap.add_argument("--db", default=str(ROOT / "data" / "apple_bi.sqlite"))
    args = ap.parse_args()

    db = Path(args.db)
    db.parent.mkdir(parents=True, exist_ok=True)
    if db.exists():
        db.unlink()
    con = connect(db)
    for day, listings, complete in load_days(Path(args.raw_dir)):
        started = datetime.combine(day, datetime.min.time()).isoformat(timespec="seconds")
        run_id = con.execute("INSERT INTO etl_run(started_at, n_raw, complete_categories) VALUES (?,?,?)",
                             (started, len(listings), ",".join(sorted(complete)))).lastrowid
        con.executemany(
            "INSERT INTO stg_listing VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [(run_id, r.source, r.external_id, r.url, r.title, r.description, r.price_text, r.location,
              r.postal_code, r.posted_date.isoformat() if r.posted_date else None, r.views, r.category_hint,
              int(r.is_top), started) for r in listings])
        stats = load(con, listings, complete, replay_run=(run_id, day))
        con.execute("UPDATE etl_run SET finished_at=?, n_valid=? WHERE run_id=?", (started, stats["valid"], run_id))
        print(f"{day}: {stats['raw']} listings -> {stats['valid']} valid, {stats['ended']} ended")
    con.commit()
    con.execute("VACUUM")
    print(f"Warehouse: {db}")


if __name__ == "__main__":
    main()
