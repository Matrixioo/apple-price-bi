"""Load step of the ETL: staging -> dimensions -> fact."""
from __future__ import annotations

import csv
import sqlite3
from datetime import date, datetime
from pathlib import Path

from scrapers.base import RawListing
from .normalize import parse, parse_price
from .regions import region_for

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = ROOT / "sql" / "schema.sql"
REFERENCE = ROOT / "data" / "reference_products.csv"
CONDITION_KEY = {"new": 1, "like_new": 2, "used": 3}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def connect(db_path: Path) -> sqlite3.Connection:
    con = sqlite3.connect(db_path)
    con.executescript(SCHEMA.read_text(encoding="utf-8"))
    return con


def ensure_date(con: sqlite3.Connection, d: date) -> int:
    key = int(d.strftime("%Y%m%d"))
    con.execute(
        "INSERT OR IGNORE INTO dim_date VALUES (?,?,?,?,?,?,?,?,?,?,?)",
        (key, d.isoformat(), d.year, (d.month - 1) // 3 + 1, d.month, MONTHS[d.month - 1],
         d.isocalendar()[1], d.day, d.isoweekday(), WEEKDAYS[d.weekday()], int(d.weekday() >= 5)),
    )
    return key


def _key(con, sql_select, sql_insert, params):
    row = con.execute(sql_select, params).fetchone()
    if row:
        return row[0]
    return con.execute(sql_insert, params).lastrowid


def region_key(con, name: str) -> int:
    return _key(con, "SELECT region_key FROM dim_region WHERE region_name=?",
                "INSERT INTO dim_region(region_name) VALUES (?)", (name,))


def product_key(con, family: str, model: str, storage: int) -> int:
    return _key(con, "SELECT product_key FROM dim_product WHERE family=? AND model=? AND storage_gb=?",
                "INSERT INTO dim_product(family, model, storage_gb) VALUES (?,?,?)", (family, model, storage))


def apply_reference(con: sqlite3.Connection) -> None:
    """Fill in release year and new-device price from data/reference_products.csv."""
    if not REFERENCE.exists():
        return
    with REFERENCE.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r.get("release_year"):
            con.execute("UPDATE dim_product SET release_year=? WHERE model=?", (int(r["release_year"]), r["model"]))
        if r.get("new_price_czk") and r.get("storage_gb"):
            con.execute("UPDATE dim_product SET new_price_czk=? WHERE model=? AND storage_gb=?",
                        (int(r["new_price_czk"]), r["model"], int(r["storage_gb"])))


def load(con: sqlite3.Connection, raws: list[RawListing], complete_categories: set[str],
         replay_run: tuple[int, date] | None = None) -> dict:
    """replay_run=(run_id, day) re-processes already stored rows (used by rebuild.py / reprocess.py)."""
    now = datetime.now()
    mp = dict(con.execute("SELECT code, marketplace_key FROM dim_marketplace"))
    if replay_run:
        run_id, today = replay_run
    else:
        today = now.date()
        run_id = con.execute("INSERT INTO etl_run(started_at, n_raw, complete_categories) VALUES (?,?,?)",
                             (now.isoformat(timespec="seconds"), len(raws),
                              ",".join(sorted(complete_categories)))).lastrowid
        # 1) staging: raw rows are always kept, so Transform can be re-run with improved rules
        con.executemany(
            "INSERT INTO stg_listing VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [(run_id, r.source, r.external_id, r.url, r.title, r.description, r.price_text, r.location,
              r.postal_code, r.posted_date.isoformat() if r.posted_date else None, r.views, r.category_hint,
              int(r.is_top), now.isoformat(timespec="seconds")) for r in raws])
    date_key = ensure_date(con, today)

    # 2) transform + dim_listing + fact
    n_valid = 0
    for r in raws:
        price = parse_price(r.price_text)
        p = parse(r.title, r.description, r.category_hint, price)
        mkey = mp[r.source]
        con.execute("""
            INSERT INTO dim_listing(marketplace_key, external_id, url, title, category_hint, posted_date,
                                    first_seen, last_seen, is_active, chip, battery_pct, is_valid, invalid_reason)
            VALUES (?,?,?,?,?,?,?,?,1,?,?,?,?)
            ON CONFLICT(marketplace_key, external_id) DO UPDATE SET
                last_seen=excluded.last_seen, is_active=1, ended_date=NULL, title=excluded.title,
                url=excluded.url, chip=excluded.chip, battery_pct=excluded.battery_pct,
                is_valid=excluded.is_valid, invalid_reason=excluded.invalid_reason
        """, (mkey, r.external_id, r.url, r.title, r.category_hint,
              r.posted_date.isoformat() if r.posted_date else None, today.isoformat(), today.isoformat(),
              p.chip, p.battery_pct, int(p.is_valid), p.invalid_reason))
        if not p.is_valid:
            continue
        lkey = con.execute("SELECT listing_key FROM dim_listing WHERE marketplace_key=? AND external_id=?",
                           (mkey, r.external_id)).fetchone()[0]
        con.execute("INSERT OR REPLACE INTO fact_listing_snapshot VALUES (?,?,?,?,?,?,?,?,?)", (
            date_key, lkey, product_key(con, p.family, p.model, p.storage_gb or 0), mkey,
            region_key(con, region_for(r.postal_code, r.location)), CONDITION_KEY[p.condition],
            price, r.views, int(r.is_top)))
        n_valid += 1

    # 3) listings that disappeared from a fully crawled category => ended (sold or withdrawn)
    n_ended = 0
    for cat in complete_categories:
        source, hint = cat.split(":")
        n_ended += con.execute("""
            UPDATE dim_listing SET is_active=0, ended_date=?
            WHERE is_active=1 AND last_seen < ? AND category_hint=? AND marketplace_key=?
        """, (today.isoformat(), today.isoformat(), hint, mp[source])).rowcount

    apply_reference(con)
    if not replay_run:
        con.execute("UPDATE etl_run SET finished_at=?, n_valid=? WHERE run_id=?",
                    (datetime.now().isoformat(timespec="seconds"), n_valid, run_id))
    con.commit()
    return {"run_id": run_id, "raw": len(raws), "valid": n_valid, "ended": n_ended}
