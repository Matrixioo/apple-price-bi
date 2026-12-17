"""Raw layer (raw zone): one compressed JSON file per day - data/raw/YYYY-MM-DD.json.gz.

Files are only ever added, never rewritten retroactively, which makes them easy to keep in git
(unlike a SQLite database). The warehouse (SQLite) is a derived artifact that can always be
rebuilt from the raw files: python rebuild.py
"""
from __future__ import annotations

import gzip
import json
from dataclasses import asdict
from datetime import date
from pathlib import Path

from scrapers.base import RawListing

from .contacts import mask_contacts


def _to_dict(r: RawListing) -> dict:
    d = asdict(r)
    d["posted_date"] = r.posted_date.isoformat() if r.posted_date else None
    d["title"], d["description"] = mask_contacts(r.title), mask_contacts(r.description)
    return d


def _from_dict(d: dict) -> RawListing:
    d = dict(d)
    d["posted_date"] = date.fromisoformat(d["posted_date"]) if d.get("posted_date") else None
    return RawListing(**d)


def save_day(raw_dir: Path, day: date, listings: list[RawListing], complete: set[str]) -> Path:
    """Save the snapshot of a day. If a file for that day already exists (second run on the same day),
    merge them: the newer version of a listing wins and complete categories are united."""
    raw_dir.mkdir(parents=True, exist_ok=True)
    path = raw_dir / f"{day.isoformat()}.json.gz"
    merged: dict[tuple[str, str], dict] = {}
    cats: set[str] = set()
    if path.exists():
        old = json.loads(gzip.decompress(path.read_bytes()))
        merged = {(x["source"], x["external_id"]): x for x in old["listings"]}
        cats = set(old["complete_categories"])
    for r in listings:
        merged[(r.source, r.external_id)] = _to_dict(r)
    cats |= complete
    payload = {"date": day.isoformat(), "complete_categories": sorted(cats), "listings": list(merged.values())}
    # mtime=0 -> identical data gives identical bytes (clean git diffs)
    path.write_bytes(gzip.compress(json.dumps(payload, ensure_ascii=False).encode("utf-8"), mtime=0))
    return path


def load_days(raw_dir: Path):
    """Yield (day, listings, complete categories) for every stored day in chronological order."""
    for path in sorted(raw_dir.glob("*.json.gz")):
        p = json.loads(gzip.decompress(path.read_bytes()))
        yield date.fromisoformat(p["date"]), [_from_dict(x) for x in p["listings"]], set(p["complete_categories"])
