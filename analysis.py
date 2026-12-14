"""KPI report on the current state of the warehouse -> output/report.md

    python analysis.py

A quick analysis without Power BI: useful for checking the data and as an appendix.
The main visualization lives in Power BI (see docs/powerbi_guide.md) and output/charts.html.
"""
from __future__ import annotations

import sqlite3
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from statistics import median

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
DB = ROOT / "data" / "apple_bi.sqlite"
OUT = ROOT / "output" / "report.md"
MIN_N = 5          # minimum number of listings for a median to be meaningful
DEAL_THRESHOLD = 0.8


def fmt(n) -> str:
    return "-" if n is None else f"{int(round(n)):,}".replace(",", " ")


def table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def main() -> None:
    con = sqlite3.connect(DB)
    rows = con.execute("""SELECT marketplace, family, model, storage_gb, condition, region, price_czk,
                                 release_year, new_price_czk, url, battery_pct FROM v_listing_current""").fetchall()
    L = [dict(zip(["mp", "family", "model", "gb", "cond", "region", "price", "year", "new", "url", "bat"], r)) for r in rows]
    days = con.execute("SELECT COUNT(*), MIN(date), MAX(date) FROM dim_date").fetchone()
    md = [f"# Apple BI - report as of {date.today():%Y-%m-%d}\n",
          f"Active valid listings: **{len(L)}**, days of data: **{days[0]}** ({days[1]} - {days[2]})\n"]

    # 1. Marketplaces + data quality
    dq = defaultdict(lambda: defaultdict(int))
    for mp, status, n in con.execute("SELECT * FROM v_data_quality"):
        dq[mp][status] += n
    reasons = sorted({s for d in dq.values() for s in d})
    md.append("## 1. Marketplaces and data quality\n")
    md.append("All listings ever seen, by validation result.\n")
    md.append(table(["Marketplace", "Total"] + reasons + ["% valid"],
                    [[mp, sum(d.values())] + [d.get(r, 0) for r in reasons]
                     + [f"{100 * d.get('OK', 0) / sum(d.values()):.0f} %"] for mp, d in dq.items()]))

    # 1b. Field coverage: how often a field could be filled at all (no hand labels needed)
    cov = defaultdict(lambda: defaultdict(int))
    for x in L:
        c = cov[x["mp"]]
        c["n"] += 1
        c["gb"] += bool(x["gb"])
        c["bat"] += x["bat"] is not None
        c["region"] += x["region"] != "Neznámý"
        c["cond"] += x["cond"] != "used"
    md.append("\n### Field coverage (active valid listings)\n")
    md.append("Share of listings where the field was found. A low value means the listing does not say it "
              "or the parser missed it; how often the found values are *correct* is measured on a "
              "hand-labelled sample in `output/quality.md`.\n")
    md.append(table(["Marketplace", "n", "Storage stated", "Region known", "Battery stated", "Condition other than used"],
                    [[mp, c["n"]] + [f"{100 * c[k] / c['n']:.0f} %" for k in ("gb", "region", "bat", "cond")]
                     for mp, c in sorted(cov.items())]))

    # 2. Medians per model x marketplace
    groups = defaultdict(list)
    for x in L:
        groups[(x["model"], x["gb"])].append(x)
    top = sorted(groups.items(), key=lambda kv: -len(kv[1]))[:25]
    mps = sorted({x["mp"] for x in L})
    md.append("\n## 2. Median price (CZK): model x marketplace\n")
    md.append("Top 25 most frequent configurations, listing counts in brackets. "
              "Spread = difference between the cheapest and the most expensive marketplace.\n")
    rws = []
    for (model, gb), xs in top:
        by_mp = {m: [x["price"] for x in xs if x["mp"] == m] for m in mps}
        meds = {m: median(v) for m, v in by_mp.items() if v}
        spread = (max(meds.values()) / min(meds.values()) - 1) * 100 if len(meds) > 1 else None
        rws.append([model, gb or "?", len(xs)] + [f"{fmt(meds.get(m))} ({len(by_mp[m])})" if by_mp[m] else "-" for m in mps]
                   + [f"{spread:.0f} %" if spread is not None else "-"])
    md.append(table(["Model", "GB", "n"] + mps + ["Spread"], rws))

    # 3. Price by release year (iPhone depreciation)
    by_year = defaultdict(list)
    for x in L:
        if x["family"] == "iPhone" and x["year"] and x["cond"] != "new":
            by_year[x["year"]].append(x["price"])
    if by_year:
        md.append("\n## 3. iPhone depreciation: median used price by model release year\n")
        md.append(table(["Release year", "Age (years)", "n", "Median CZK"],
                        [[y, date.today().year - y, len(v), fmt(median(v))] for y, v in sorted(by_year.items(), reverse=True)]))

    # 4. Condition premium relative to "used" for the same configuration
    prem = defaultdict(list)
    for key, xs in groups.items():
        used = [x["price"] for x in xs if x["cond"] == "used"]
        if len(used) < 3:
            continue
        mu = median(used)
        for c in ("like_new", "new"):
            v = [x["price"] for x in xs if x["cond"] == c]
            if v:
                prem[c].append(median(v) / mu - 1)
    if prem:
        md.append("\n## 4. Condition premium (median across configurations, relative to \"used\")\n")
        md.append(table(["Condition", "Configurations", "Premium"],
                        [[c, len(v), f"{100 * median(v):+.0f} %"] for c, v in prem.items()]))

    # 5. Regions: price index = price / national median of the same configuration
    reg = defaultdict(list)
    for key, xs in groups.items():
        if len(xs) < MIN_N:
            continue
        m = median(x["price"] for x in xs)
        for x in xs:
            reg[x["region"]].append(x["price"] / m)
    md.append("\n## 5. Regional price index (100 = national median for the same configuration)\n")
    md.append(table(["Region", "n", "Index"],
                    [[r, len(v), f"{100 * median(v):.0f}"] for r, v in sorted(reg.items(), key=lambda kv: -len(kv[1]))]))

    # 6. Deals
    deals = []
    for key, xs in groups.items():
        if len(xs) < MIN_N:
            continue
        m = median(x["price"] for x in xs)
        deals += [(x["price"] / m, x, m) for x in xs if x["price"] <= DEAL_THRESHOLD * m]
    deals.sort(key=lambda d: d[0])
    md.append(f"\n## 6. Deals (price <= {int(DEAL_THRESHOLD * 100)} % of the configuration median)\n")
    md.append("A price that is too low is a common sign of fraud or a hidden defect - a business insight in itself.\n")
    md.append(table(["Model", "GB", "Marketplace", "Region", "Price", "Median", "% of median", "Link"],
                    [[x["model"], x["gb"] or "?", x["mp"], x["region"], fmt(x["price"]), fmt(m), f"{100 * r:.0f} %",
                      f"[link]({x['url']})"] for r, x, m in deals[:20]]))

    # 7. Listing lifetime (needs several days of data)
    life = con.execute("""SELECT model, COUNT(*), AVG(days_listed) FROM v_listing_lifetime
                          GROUP BY model HAVING COUNT(*) >= 3 ORDER BY 3""").fetchall()
    md.append("\n## 7. Liquidity: days a listing stays online before it is removed\n")
    md.append(table(["Model", "Ended listings", "Avg days"], [[m, n, f"{d:.1f}"] for m, n, d in life])
              if life else "_Not enough data yet: needs several days of daily collection._")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Report: {OUT}")


if __name__ == "__main__":
    main()
