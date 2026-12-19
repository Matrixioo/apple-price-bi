"""Interactive page comparing prices across marketplaces -> output/charts.html

    python charts.py

The page is self-contained (data embedded, no internet / CDN needed), so it can be opened
in a browser or attached to a report. Regenerate it after every data collection.
"""
from __future__ import annotations

import json
import sqlite3
import sys
from datetime import date
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parent
DB = ROOT / "data" / "apple_bi.sqlite"
OUT = ROOT / "output" / "charts.html"

QUERY = """
SELECT m.name, p.family, p.model, p.storage_gb, c.code, r.region_name, f.price_czk, l.url, l.title
FROM dim_listing l
JOIN fact_listing_snapshot f ON f.listing_key = l.listing_key
 AND f.date_key = (SELECT MAX(date_key) FROM fact_listing_snapshot x WHERE x.listing_key = l.listing_key)
JOIN dim_marketplace m ON m.marketplace_key = f.marketplace_key
JOIN dim_product p     ON p.product_key     = f.product_key
JOIN dim_condition c   ON c.condition_key   = f.condition_key
JOIN dim_region r      ON r.region_key      = f.region_key
WHERE l.is_active = 1 AND l.is_valid = 1
  AND l.last_seen = (SELECT MAX(x.last_seen) FROM dim_listing x WHERE x.marketplace_key = l.marketplace_key)
"""


def main() -> None:
    con = sqlite3.connect(DB)
    rows = [dict(zip(["mp", "family", "model", "gb", "cond", "region", "price", "url", "title"], r))
            for r in con.execute(QUERY)]
    dates = con.execute("SELECT MIN(date), MAX(date) FROM dim_date").fetchone()
    html = TEMPLATE.replace("/*DATA*/null", json.dumps(rows, ensure_ascii=False)) \
                   .replace("{{GENERATED}}", f"{date.today():%d.%m.%Y}") \
                   .replace("{{PERIOD}}", f"{dates[0]} - {dates[1]}")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"Charts: {OUT}  ({len(rows)} listings)")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Apple BI - price comparison across marketplaces</title>
<style>
.viz-root {
  color-scheme: light;
  --surface-0: #f5f4f1; --surface-1: #fcfcfb; --border: #e4e3de; --grid: #ecebe7;
  --text-primary: #0b0b0b; --text-secondary: #52514e; --text-muted: #77766f;
  --series-1: #2a78d6; --series-2: #eb6834; --series-3: #1baf7a;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-0: #121211; --surface-1: #1a1a19; --border: #2e2e2c; --grid: #262624;
    --text-primary: #f0efec; --text-secondary: #c3c2b7; --text-muted: #8f8e86;
    --series-1: #3987e5; --series-2: #d95926; --series-3: #199e70;
  }
}
* { box-sizing: border-box; }
body { margin: 0; }
.viz-root { background: var(--surface-0); color: var(--text-primary); min-height: 100vh;
  font: 14px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; padding: 28px 20px 60px; }
.wrap { max-width: 1080px; margin: 0 auto; }
h1 { font-size: 24px; margin: 0 0 4px; font-weight: 650; letter-spacing: -0.01em; }
h2 { font-size: 17px; margin: 0 0 2px; font-weight: 600; }
.sub { color: var(--text-secondary); margin: 0 0 20px; }
.note { color: var(--text-muted); font-size: 12.5px; margin: 2px 0 14px; }
.card { background: var(--surface-1); border: 1px solid var(--border); border-radius: 12px; padding: 20px 22px; margin-bottom: 20px; }
.filters { display: flex; flex-wrap: wrap; gap: 10px 14px; align-items: end; margin: 14px 0 6px; }
.filters label { display: flex; flex-direction: column; gap: 4px; font-size: 12px; color: var(--text-secondary); }
select { font: inherit; padding: 6px 28px 6px 10px; border: 1px solid var(--border); border-radius: 8px;
  background: var(--surface-1); color: var(--text-primary); min-width: 120px; }
.kpis { display: flex; flex-wrap: wrap; gap: 12px; margin: 14px 0 8px; }
.kpi { flex: 1 1 150px; border: 1px solid var(--border); border-radius: 10px; padding: 10px 14px; }
.kpi .lbl { font-size: 12px; color: var(--text-secondary); display: flex; align-items: center; gap: 6px; }
.kpi .val { font-size: 22px; font-weight: 650; font-variant-numeric: tabular-nums; margin-top: 2px; }
.kpi .meta { font-size: 12px; color: var(--text-muted); font-variant-numeric: tabular-nums; }
.sw { width: 10px; height: 10px; border-radius: 3px; display: inline-block; flex: none; }
.legend { display: flex; gap: 16px; flex-wrap: wrap; font-size: 12.5px; color: var(--text-secondary); margin: 8px 0 4px; }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
svg text { fill: var(--text-secondary); font-size: 12px; font-variant-numeric: tabular-nums; }
svg .axis-label { fill: var(--text-muted); font-size: 11px; }
svg .val-label { fill: var(--text-primary); font-size: 12px; font-weight: 600; }
svg .row-label { fill: var(--text-primary); font-size: 12.5px; }
.tip { position: fixed; pointer-events: none; background: var(--surface-1); color: var(--text-primary);
  border: 1px solid var(--border); border-radius: 8px; padding: 8px 10px; font-size: 12.5px; max-width: 320px;
  box-shadow: 0 6px 20px rgba(0,0,0,.14); display: none; z-index: 10; }
.tip b { font-variant-numeric: tabular-nums; }
.tip .t-muted { color: var(--text-muted); }
details { margin-top: 10px; }
summary { cursor: pointer; color: var(--text-secondary); font-size: 13px; }
table { border-collapse: collapse; width: 100%; margin-top: 8px; font-size: 13px; font-variant-numeric: tabular-nums; }
th, td { text-align: left; padding: 6px 10px; border-bottom: 1px solid var(--border); }
th { color: var(--text-secondary); font-weight: 600; }
td.num, th.num { text-align: right; }
.empty { color: var(--text-muted); padding: 30px 0; text-align: center; }
a { color: var(--series-1); }
</style>
</head>
<body>
<div class="viz-root">
<div class="wrap">
  <h1>Used Apple devices: price comparison across Czech marketplaces</h1>
  <p class="sub">Bazoš.cz, Hyperinzerce.cz and Inzerko.cz, data for {{PERIOD}}, generated {{GENERATED}}</p>

  <div class="card">
    <h2>Price of the selected configuration on each marketplace</h2>
    <p class="note">Each dot is one listing (hover for details, click to open it). Vertical bar = median, diamond = mean.</p>
    <div class="filters">
      <label>Family <select id="f-family"></select></label>
      <label>Model <select id="f-model"></select></label>
      <label>Storage <select id="f-gb"></select></label>
      <label>Condition <select id="f-cond"></select></label>
    </div>
    <div class="kpis" id="kpis"></div>
    <div id="strip"></div>
    <details><summary>Table</summary><div id="strip-table"></div></details>
  </div>

  <div class="card">
    <h2>Median price of configurations listed on at least two marketplaces</h2>
    <p class="note">Only configurations with >= 2 listings on each marketplace. The lowest median in each group is labelled; the others show on hover and in the table. Sorted by total number of listings. The "Family" filter above applies here too.</p>
    <div class="legend" id="legend2"></div>
    <div id="grouped"></div>
    <details><summary>Table</summary><div id="grouped-table"></div></details>
  </div>
</div>
<div class="tip" id="tip"></div>
</div>

<script>
const DATA = /*DATA*/null;
const MPS = ["Bazoš.cz", "Hyperinzerce.cz", "Inzerko.cz"];          // fixed order -> fixed color
const COLOR = { "Bazoš.cz": "var(--series-1)", "Hyperinzerce.cz": "var(--series-2)", "Inzerko.cz": "var(--series-3)" };
const COND = { all: "Any", used: "Used", like_new: "Like new", new: "New" };
const NS = "http://www.w3.org/2000/svg";
const fmt = n => Math.round(n).toLocaleString("en-US").replace(/,/g, " ") + " CZK";
const gbTxt = g => g ? (g >= 1024 ? g / 1024 + " TB" : g + " GB") : "not stated";
const median = a => { const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
const mean = a => a.reduce((x, y) => x + y, 0) / a.length;
const el = (tag, attrs = {}, parent) => { const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; };
const $ = id => document.getElementById(id);
const tip = $("tip");
function showTip(ev, html) { tip.innerHTML = html; tip.style.display = "block";
  const x = Math.min(ev.clientX + 14, innerWidth - tip.offsetWidth - 8), y = ev.clientY + 14;
  tip.style.left = x + "px"; tip.style.top = (y + tip.offsetHeight > innerHeight ? ev.clientY - tip.offsetHeight - 10 : y) + "px"; }
const hideTip = () => tip.style.display = "none";
function niceTicks(lo, hi, n = 5) {
  const step0 = (hi - lo) / n, mag = 10 ** Math.floor(Math.log10(step0)), r = step0 / mag;
  const step = (r < 1.5 ? 1 : r < 3 ? 2 : r < 7 ? 5 : 10) * mag;
  const out = []; for (let v = Math.floor(lo / step) * step; v <= hi + 1e-9; v += step) out.push(v); return out; }

// ---------- filters ----------
const fam = $("f-family"), mod = $("f-model"), gbs = $("f-gb"), cnd = $("f-cond");
const count = (arr, key) => arr.reduce((m, r) => (m[r[key]] = (m[r[key]] || 0) + 1, m), {});
function fill(sel, entries, keep) {
  const prev = keep ? sel.value : null;
  sel.innerHTML = entries.map(([v, t]) => `<option value="${v}">${t}</option>`).join("");
  if (prev !== null && entries.some(([v]) => String(v) === prev)) sel.value = prev;
}
function multiSiteFirst(rows, key) {   // options present on several marketplaces first
  const by = {}; rows.forEach(r => { (by[r[key]] ||= { n: 0, mps: new Set() }); by[r[key]].n++; by[r[key]].mps.add(r.mp); });
  return Object.entries(by).sort((a, b) => (b[1].mps.size > 1) - (a[1].mps.size > 1) || b[1].n - a[1].n);
}
function initFamily() {
  fill(fam, Object.entries(count(DATA, "family")).sort((a, b) => b[1] - a[1]).map(([f, n]) => [f, `${f} (${n})`]));
  fill(cnd, Object.entries(COND));
}
function onFamily() {
  const rows = DATA.filter(r => r.family === fam.value);
  fill(mod, multiSiteFirst(rows, "model").map(([m, o]) => [m, `${m} (${o.n}${o.mps.size > 1 ? ", " + o.mps.size + " sites" : ""})`]));
  onModel(); drawGrouped();
}
function onModel() {
  const rows = DATA.filter(r => r.family === fam.value && r.model === mod.value);
  fill(gbs, [["all", "Any"], ...multiSiteFirst(rows, "gb").map(([g, o]) => [g, `${gbTxt(+g)} (${o.n})`])]);
  if (gbs.options.length > 1) gbs.selectedIndex = 1;
  drawStrip();
}
fam.onchange = onFamily; mod.onchange = onModel; gbs.onchange = drawStrip; cnd.onchange = drawStrip;

// ---------- chart 1: dots + median per marketplace ----------
function selection() {
  return DATA.filter(r => r.family === fam.value && r.model === mod.value &&
    (gbs.value === "all" || String(r.gb) === gbs.value) && (cnd.value === "all" || r.cond === cnd.value));
}
function drawStrip() {
  const rows = selection(), box = $("strip"); box.innerHTML = "";
  const stats = MPS.map(mp => { const p = rows.filter(r => r.mp === mp).map(r => r.price);
    return { mp, n: p.length, med: p.length ? median(p) : null, avg: p.length ? mean(p) : null,
             min: p.length ? Math.min(...p) : null, max: p.length ? Math.max(...p) : null }; });
  const present = stats.filter(s => s.n >= 3);   // "cheapest" only with a large enough sample
  const best = present.length > 1 ? present.reduce((a, b) => a.med <= b.med ? a : b) : null;
  $("kpis").innerHTML = stats.map(s => `<div class="kpi"><div class="lbl"><span class="sw" style="background:${COLOR[s.mp]}"></span>${s.mp}</div>
    <div class="val">${s.n ? fmt(s.med) : "-"}</div>
    <div class="meta">${s.n ? `median, mean ${fmt(s.avg)}, n = ${s.n}` : "no listings"}${best && best.mp === s.mp ? ", <b>cheapest</b>" : ""}</div></div>`).join("");
  $("strip-table").innerHTML = `<table><tr><th>Marketplace</th><th class="num">n</th><th class="num">Median</th><th class="num">Mean</th><th class="num">Min</th><th class="num">Max</th></tr>${
    stats.map(s => `<tr><td>${s.mp}</td><td class="num">${s.n}</td>${["med", "avg", "min", "max"].map(k => `<td class="num">${s[k] == null ? "-" : fmt(s[k])}</td>`).join("")}</tr>`).join("")}</table>`;
  if (!rows.length) { box.innerHTML = `<div class="empty">No listings for this filter combination</div>`; return; }

  const W = box.clientWidth || 1000, L = 130, R = 24, rowH = 64, T = 8, B = 34, H = T + rowH * MPS.length + B;
  const prices = rows.map(r => r.price), lo0 = Math.min(...prices), hi0 = Math.max(...prices), pad = (hi0 - lo0) * 0.06 || hi0 * 0.1;
  const ticks = niceTicks(Math.max(0, lo0 - pad), hi0 + pad), lo = ticks[0], hi = ticks[ticks.length - 1];
  const x = v => L + (v - lo) / (hi - lo) * (W - L - R);
  const svg = el("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
    "aria-label": `${mod.value} prices by marketplace` }, box);
  ticks.forEach(t => { el("line", { x1: x(t), x2: x(t), y1: T, y2: T + rowH * MPS.length, stroke: "var(--grid)" }, svg);
    el("text", { x: x(t), y: H - 12, "text-anchor": "middle", class: "axis-label" }, svg).textContent = fmt(t); });
  MPS.forEach((mp, i) => {
    const cy = T + rowH * i + rowH / 2, mine = rows.filter(r => r.mp === mp), s = stats[i];
    el("text", { x: 0, y: cy + 4, class: "row-label" }, svg).textContent = mp;
    if (!mine.length) { el("text", { x: L, y: cy + 4, class: "axis-label" }, svg).textContent = "no listings"; return; }
    mine.forEach((r, j) => {
      const jit = ((j * 0.618) % 1 - 0.5) * (rowH * 0.5);
      const c = el("circle", { cx: x(r.price), cy: cy + jit, r: 5, fill: COLOR[mp], "fill-opacity": .78,
        stroke: "var(--surface-1)", "stroke-width": 1.5, style: "cursor:pointer" }, svg);
      c.onmousemove = ev => showTip(ev, `<b>${fmt(r.price)}</b>, ${mp}<br>${r.title.replace(/</g, "&lt;")}<br><span class="t-muted">${gbTxt(r.gb)}, ${COND[r.cond]}, ${r.region}</span>`);
      c.onmouseleave = hideTip; c.onclick = () => window.open(r.url, "_blank", "noopener");
    });
    el("line", { x1: x(s.med), x2: x(s.med), y1: cy - rowH * 0.36, y2: cy + rowH * 0.36, stroke: "var(--text-primary)", "stroke-width": 2.5, "stroke-linecap": "round" }, svg);
    const d = 5; el("path", { d: `M${x(s.avg)} ${cy + rowH * 0.36 + 2}l${d} ${d}l-${d} ${d}l-${d} -${d}z`, fill: "var(--text-primary)" }, svg);
    const lx = x(s.med), right = lx < W - 150;
    el("text", { x: right ? lx + 8 : lx - 8, y: cy - rowH * 0.36 + 2, "text-anchor": right ? "start" : "end", class: "val-label" }, svg).textContent = fmt(s.med);
  });
}

// ---------- chart 2: grouped bars, median per marketplace ----------
function drawGrouped() {
  const rows = DATA.filter(r => r.family === fam.value), groups = {};
  rows.forEach(r => { const k = r.model + "|" + r.gb; (groups[k] ||= []).push(r); });
  const cfgs = Object.entries(groups).map(([k, rs]) => {
    const per = MPS.map(mp => { const p = rs.filter(r => r.mp === mp).map(r => r.price); return p.length >= 2 ? { mp, n: p.length, med: median(p), avg: mean(p) } : null; }).filter(Boolean);
    const [model, gb] = k.split("|"); return { model, gb: +gb, n: rs.length, per };
  }).filter(c => c.per.length >= 2).sort((a, b) => b.n - a.n).slice(0, 15);
  const usedMps = MPS.filter(mp => cfgs.some(c => c.per.some(p => p.mp === mp)));
  $("legend2").innerHTML = usedMps.map(mp => `<span><span class="sw" style="background:${COLOR[mp]}"></span>${mp}</span>`).join("");
  const box = $("grouped"); box.innerHTML = "";
  $("grouped-table").innerHTML = cfgs.length ? `<table><tr><th>Model</th><th>Storage</th>${usedMps.map(m => `<th class="num">${m}</th>`).join("")}<th class="num">Spread</th></tr>${
    cfgs.map(c => { const meds = c.per.map(p => p.med);
      return `<tr><td>${c.model}</td><td>${gbTxt(c.gb)}</td>${usedMps.map(mp => { const p = c.per.find(q => q.mp === mp);
        return `<td class="num">${p ? fmt(p.med) + ` <span style="color:var(--text-muted)">(${p.n})</span>` : "-"}</td>`; }).join("")}<td class="num">${Math.round((Math.max(...meds) / Math.min(...meds) - 1) * 100)} %</td></tr>`; }).join("")}</table>` : "";
  if (!cfgs.length) { box.innerHTML = `<div class="empty">No ${fam.value} configuration is listed on two marketplaces yet</div>`; return; }

  const W = box.clientWidth || 1000, L = 200, R = 104, T = 6, B = 30, barH = 12, gap = 2;
  const groupH = c => c.per.length * (barH + gap) - gap, groupGap = 16;
  const H = T + cfgs.reduce((s, c) => s + groupH(c) + groupGap, 0) + B;
  const hi = niceTicks(0, Math.max(...cfgs.flatMap(c => c.per.map(p => p.med))) * 1.05).pop();
  const x = v => L + v / hi * (W - L - R);
  const svg = el("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Median price by configuration and marketplace" }, box);
  niceTicks(0, hi).forEach(t => { el("line", { x1: x(t), x2: x(t), y1: T, y2: H - B, stroke: "var(--grid)" }, svg);
    el("text", { x: x(t), y: H - 10, "text-anchor": "middle", class: "axis-label" }, svg).textContent = t ? (t / 1000) + "k" : "0"; });
  let y = T;
  cfgs.forEach(c => {
    const gh = groupH(c);
    el("text", { x: 0, y: y + gh / 2 + 4, class: "row-label" }, svg).textContent = `${c.model}, ${c.gb ? gbTxt(c.gb) : "?"}`;
    const minMed = Math.min(...c.per.map(p => p.med));
    MPS.forEach(mp => { const p = c.per.find(q => q.mp === mp); if (!p) return;
      const w = Math.max(2, x(p.med) - L);
      el("path", { d: `M${L} ${y}h${w - 4}a4 4 0 0 1 4 4v${barH - 8}a4 4 0 0 1 -4 4h-${w - 4}z`, fill: COLOR[mp] }, svg);
      if (p.med === minMed) el("text", { x: L + w + 6, y: y + barH - 2, class: "val-label" }, svg).textContent = fmt(p.med);
      const hit = el("rect", { x: L, y: y - 1, width: W - L - R + 60, height: barH + gap, fill: "transparent" }, svg);
      hit.onmousemove = ev => showTip(ev, `<b>${c.model}, ${gbTxt(c.gb)}</b><br>${mp}: median <b>${fmt(p.med)}</b><br><span class="t-muted">mean ${fmt(p.avg)}, n = ${p.n}</span>`);
      hit.onmouseleave = hideTip;
      y += barH + gap; });
    y += groupGap - gap;
  });
}

initFamily(); onFamily();
let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(() => { drawStrip(); drawGrouped(); }, 150); });
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
