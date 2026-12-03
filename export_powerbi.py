"""Export dimensions, the fact table and views to CSV (UTF-8 with BOM, so Power BI / Excel read it cleanly).

    python export_powerbi.py

In Power BI: Get Data -> Text/CSV for each file in output/powerbi, then in Model view relate
fact_listing_snapshot to the dim_* tables via the *_key columns (many-to-one).
"""
from __future__ import annotations

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLES = ["dim_date", "dim_marketplace", "dim_region", "dim_product", "dim_condition", "dim_listing",
          "fact_listing_snapshot", "v_listing_current", "v_listing_lifetime", "v_data_quality"]


def export(con: sqlite3.Connection, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for t in TABLES:
        cur = con.execute(f"SELECT * FROM {t}")
        with (out / f"{t}.csv").open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow([c[0] for c in cur.description])
            w.writerows(cur)
    print(f"CSV for Power BI: {out}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    export(sqlite3.connect(ROOT / "data" / "apple_bi.sqlite"), ROOT / "output" / "powerbi")
