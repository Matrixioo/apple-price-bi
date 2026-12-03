"""Bazoš.cz - crawls category pages (search, /search.php, is disallowed by robots.txt)."""
from __future__ import annotations

import re
from datetime import date

from bs4 import BeautifulSoup

from .base import CrawlResult, PoliteSession, RawListing

PAGE_SIZE = 40

# (category base URL, category hint, max pages, keep only Apple titles?)
# mobil/apple is an Apple-only category, crawled to the end (complete).
# In the laptop / tablet / PC categories Apple is a minority: only the newest pages are crawled
# and only listings with Apple keywords in the title are kept.
CATEGORIES = [
    ("https://mobil.bazos.cz/apple/", "phone", 400, False),
    ("https://pc.bazos.cz/notebook/", "laptop", 30, True),
    ("https://pc.bazos.cz/tablet/", "tablet", 15, True),
    ("https://pc.bazos.cz/pc/", "desktop", 10, True),
]

APPLE_RE = re.compile(r"apple|iphone|ipad|mac\s?book|imac|mac\s?mini|mac\s?studio|airpods|watch", re.I)
DATE_RE = re.compile(r"\[(\d{1,2})\.(\d{1,2})\.\s*(\d{4})\]")
ID_RE = re.compile(r"/inzerat/(\d+)/")
PSC_RE = re.compile(r"\b(\d{3})\s?(\d{2})\b")


def parse_page(html: str, base: str, hint: str, apple_only: bool) -> list[RawListing]:
    soup = BeautifulSoup(html, "lxml")
    out = []
    for ad in soup.select("div.inzeraty"):
        a = ad.select_one("h2.nadpis a")
        if not a:
            continue
        title = a.get_text(strip=True)
        if apple_only and not APPLE_RE.search(title):
            continue
        href = a["href"]
        m = ID_RE.search(href)
        if not m:
            continue
        meta = ad.select_one("span.velikost10")
        meta_txt = meta.get_text(" ", strip=True) if meta else ""
        d = DATE_RE.search(meta_txt)
        loc_el = ad.select_one("div.inzeratylok")
        loc_parts = list(loc_el.stripped_strings) if loc_el else []
        psc = PSC_RE.search(" ".join(loc_parts))
        views_el = ad.select_one("div.inzeratyview")
        views = re.sub(r"\D", "", views_el.get_text()) if views_el else ""
        price_el = ad.select_one("div.inzeratycena")
        desc_el = ad.select_one("div.popis")
        out.append(RawListing(
            source="bazos",
            external_id=m.group(1),
            url=requests_join(base, href),
            title=title,
            price_text=price_el.get_text(" ", strip=True) if price_el else "",
            location=loc_parts[0] if loc_parts else "",
            postal_code=(psc.group(1) + psc.group(2)) if psc else "",
            posted_date=date(int(d.group(3)), int(d.group(2)), int(d.group(1))) if d else None,
            views=int(views) if views else None,
            description=desc_el.get_text(" ", strip=True)[:500] if desc_el else "",
            category_hint=hint,
            is_top=bool(ad.select_one(".ztop")),
        ))
    return out


def requests_join(base: str, href: str) -> str:
    if href.startswith("http"):
        return href
    root = re.match(r"https?://[^/]+", base).group(0)
    return root + href


def crawl(session: PoliteSession, max_pages_override: int | None = None) -> CrawlResult:
    res = CrawlResult()
    for base, hint, max_pages, apple_only in CATEGORIES:
        limit = min(max_pages, max_pages_override) if max_pages_override else max_pages
        seen: set[str] = set()
        complete = False
        for page in range(limit):
            url = base if page == 0 else f"{base}{page * PAGE_SIZE}/"
            html = session.get(url)
            if html is None:
                break
            # count every listing on the page, including non-Apple ones
            total_on_page = len(re.findall(r'class="inzeraty inzeratyflex"', html))
            items = [x for x in parse_page(html, base, hint, apple_only) if x.external_id not in seen]
            seen.update(x.external_id for x in items)
            res.listings.extend(items)
            print(f"  bazos {hint} page {page + 1}: {len(items)} Apple / {total_on_page} total")
            # End of category = no "Další" (next) link. Counting listings per page is not reliable:
            # pages with 39 instead of 40 listings occur in the middle of a category.
            if total_on_page == 0 or "<b>Další</b>" not in html:
                complete = True
                break
        if complete and not apple_only:
            res.complete_categories.add(f"bazos:{hint}")
    return res
