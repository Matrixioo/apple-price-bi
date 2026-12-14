"""Measure how often the pipeline gets listings wrong.

    python quality.py sample --set test [--n 70] [--day YYYY-MM-DD]   # draw a random sample to label by hand
    python quality.py evaluate --set test                             # compare the pipeline with the hand labels

Two samples are kept apart, like in machine learning:
- dev:  used to find errors and fix the rules (so its accuracy after the fixes is optimistic);
- test: drawn later, never looked at while fixing; this is the honest accuracy.

A sample file data/quality/<set>.csv holds the raw listing as it was scraped plus
empty "true_*" columns. The pipeline's own answers are NOT in the file, so the person
labelling it is not influenced by them (blind labelling). `evaluate` runs the current
parser on the same raw fields and compares field by field, so the numbers can be
recomputed after every change to the rules.

Labelling rules: docs/quality_labelling.md
"""
from __future__ import annotations

import argparse
import csv
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from etl.normalize import parse, parse_price
from etl.raw_store import load_days
from etl.regions import region_for

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
QDIR = ROOT / "data" / "quality"
SEEDS = {"dev": 42, "test": 7}
# the sample file is public, so contacts that sellers put into the text are masked
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RE = re.compile(r"(?:\+?420\s?)?\b\d{3}\s?\d{3}\s?\d{3}\b")


def mask(s: str) -> str:
    return PHONE_RE.sub("[phone]", EMAIL_RE.sub("[email]", s or ""))

INPUT_COLS = ["id", "marketplace", "url", "category_hint", "title", "description",
              "price_text", "location", "postal_code"]
LABEL_COLS = ["true_valid", "true_family", "true_model", "true_storage_gb", "true_condition",
              "true_battery_pct", "true_price_czk", "true_region", "notes"]


# ---------------------------------------------------------------- sample
def cmd_sample(name: str, n_per_marketplace: int, day: str | None) -> None:
    SAMPLE = QDIR / f"{name}.csv"
    if SAMPLE.exists():
        sys.exit(f"{SAMPLE} already exists - delete it first if you really want a new sample.")
    days = list(load_days(ROOT / "data" / "raw"))
    d, listings, _ = next((x for x in days if str(x[0]) == day), days[-1]) if day else days[-1]
    used = set()  # listings already in another sample are left out
    for other in QDIR.glob("*.csv"):
        with other.open(encoding="utf-8-sig", newline="") as f:
            used |= {r["id"] for r in csv.DictReader(f, delimiter=";")}
    by_mp = defaultdict(list)
    for r in listings:
        if f"{r.source}:{r.external_id}" not in used:
            by_mp[r.source].append(r)
    rng = random.Random(SEEDS.get(name, 1))
    rows = []
    for mp in sorted(by_mp):
        for r in rng.sample(by_mp[mp], min(n_per_marketplace, len(by_mp[mp]))):
            rows.append({"id": f"{r.source}:{r.external_id}", "marketplace": r.source, "url": r.url,
                         "category_hint": r.category_hint, "title": mask(r.title), "description": mask(r.description),
                         "price_text": r.price_text, "location": r.location or "",
                         "postal_code": r.postal_code or ""} | {c: "" for c in LABEL_COLS})
    rng.shuffle(rows)  # mixed order, so the labeller does not get tired on one marketplace
    SAMPLE.parent.mkdir(parents=True, exist_ok=True)
    # ';' + BOM so that Excel with Czech settings opens it correctly
    with SAMPLE.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, INPUT_COLS + LABEL_COLS, delimiter=";")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} listings from {d} -> {SAMPLE}")


# ---------------------------------------------------------------- evaluate
def wilson(k: int, n: int) -> tuple[float, float]:
    """95 % confidence interval for a proportion (Wilson score)."""
    if n == 0:
        return 0.0, 0.0
    z, p = 1.96, k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return c - h, c + h


def norm(v) -> str:
    return " ".join(str(v).lower().replace(",", ".").split()) if v not in (None, "") else ""


def predict(row: dict) -> dict:
    price = parse_price(row["price_text"])
    p = parse(row["title"], row["description"], row["category_hint"], price)
    return {"valid": "1" if p.is_valid else "0", "family": p.family or "", "model": p.model or "",
            "storage_gb": p.storage_gb or "", "condition": p.condition, "battery_pct": p.battery_pct or "",
            "price_czk": price or "", "region": region_for(row["postal_code"], row["location"]),
            "reason": p.invalid_reason or ""}


def pct(k: int, n: int) -> str:
    if n == 0:
        return "-"
    lo, hi = wilson(k, n)
    return f"{100 * k / n:.1f} % ({100 * lo:.0f}-{100 * hi:.0f} %)"


def cmd_evaluate(name: str, out: Path | None) -> None:
    SAMPLE = QDIR / f"{name}.csv"
    OUT = out or ROOT / "output" / f"quality_{name}.md"
    with SAMPLE.open(encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter=";") if r["true_valid"].strip() in ("0", "1")]
    if not rows:
        sys.exit("No labelled rows yet (fill in true_valid = 1 or 0).")
    md = [f"# Pipeline accuracy: {name} sample\n",
          f"Hand-labelled random sample `data/quality/{name}.csv`: **{len(rows)} listings**, stratified by marketplace. "
          "Accuracy is shown with a 95 % confidence interval (Wilson). "
          "Labelling rules are in `docs/quality_labelling.md`.\n"]

    # 1) the filter: does the listing belong in the price analysis?
    cm = Counter()
    by_mp = defaultdict(Counter)
    errors = []
    for r in rows:
        pr = predict(r)
        key = (r["true_valid"], pr["valid"])
        cm[key] += 1
        by_mp[r["marketplace"]][key] += 1
        if key[0] != key[1]:
            errors.append((r, "valid", pr["valid"] + (f" ({pr['reason']})" if pr["reason"] else ""), r["true_valid"]))
    tp, fp, fn, tn = cm[("1", "1")], cm[("0", "1")], cm[("1", "0")], cm[("0", "0")]
    md.append("## 1. Filter: is the listing a sale of a working Apple device?\n")
    md.append("| | Pipeline: keep | Pipeline: reject |\n|---|---|---|\n"
              f"| **Really a sale** | {tp} | {fn} (lost) |\n| **Really noise** | {fp} (leaked in) | {tn} |\n")
    md.append("| Metric | Value | Meaning |\n|---|---|---|\n"
              f"| Accuracy | {pct(tp + tn, len(rows))} | share of listings classified correctly |\n"
              f"| Precision | {pct(tp, tp + fp)} | of the kept listings, how many are real sales |\n"
              f"| Recall | {pct(tp, tp + fn)} | of the real sales, how many were kept |\n")
    md.append("| Marketplace | n | Accuracy |\n|---|---|---|\n" + "\n".join(
        f"| {mp} | {sum(c.values())} | {pct(c[('1', '1')] + c[('0', '0')], sum(c.values()))} |"
        for mp, c in sorted(by_mp.items())) + "\n")

    # 2) attributes, on listings that are real sales and were kept
    fields = [("family", "Family"), ("model", "Model"), ("storage_gb", "Storage"), ("condition", "Condition"),
              ("battery_pct", "Battery %"), ("price_czk", "Price"), ("region", "Region")]
    stats = {f: Counter() for f, _ in fields}
    stats_mp = {f: defaultdict(Counter) for f, _ in fields}
    for r in rows:
        if r["true_valid"] != "1":
            continue
        pr = predict(r)
        for f, _ in fields:
            truth = r[f"true_{f}"].strip()
            if f in ("price_czk", "region"):        # scraped fields: judged on every real sale
                if truth == "":
                    continue
            elif pr["valid"] != "1":                # parsed fields: only where the listing was kept
                continue
            ok = norm(pr[f]) == norm(truth)         # empty == empty means "not stated" was right
            stats[f][ok] += 1
            stats_mp[f][r["marketplace"]][ok] += 1
            if not ok:
                errors.append((r, f, pr[f] or "(none)", truth or "(not stated)"))
    mps = sorted(by_mp)
    md.append("## 2. Attributes (real sales the pipeline kept)\n")
    md.append("Price and region come straight from the scraped page; the rest is parsed from the title "
              "and description. An empty value counts as correct only if the listing really does not state it.\n")
    md.append("| Field | n | Accuracy | " + " | ".join(mps) + " |\n|" + "---|" * (3 + len(mps)) + "\n" + "\n".join(
        f"| {name} | {sum(stats[f].values())} | {pct(stats[f][True], sum(stats[f].values()))} | "
        + " | ".join(pct(stats_mp[f][m][True], sum(stats_mp[f][m].values())) for m in mps) + " |"
        for f, name in fields) + "\n")

    # 3) every error, so the rules can be fixed
    md.append(f"## 3. All errors ({len(errors)})\n")
    md.append("| Field | Pipeline | Truth | Marketplace | Title |\n|---|---|---|---|---|\n" + "\n".join(
        f"| {f} | {p} | {t} | {r['marketplace']} | [{r['title'][:70].replace('|', '/')}]({r['url']}) |"
        for r, f, p, t in sorted(errors, key=lambda e: e[1])) + "\n")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"{len(rows)} labelled rows, {len(errors)} errors -> {OUT}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample")
    s.add_argument("--set", default="test", help="sample name: dev or test")
    s.add_argument("--n", type=int, default=70, help="listings per marketplace")
    s.add_argument("--day", help="raw day to sample from (default: latest)")
    e = sub.add_parser("evaluate")
    e.add_argument("--set", default="test", help="sample name: dev or test")
    e.add_argument("--out", type=Path, help="report path (default output/quality_<set>.md)")
    a = ap.parse_args()
    cmd_sample(a.set, a.n, a.day) if a.cmd == "sample" else cmd_evaluate(a.set, a.out)
