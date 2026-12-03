"""Hyperinzerce.cz - has dedicated Apple categories for phones and laptops."""
from __future__ import annotations

import re

from bs4 import BeautifulSoup

from .base import CrawlResult, PoliteSession, RawListing

CATEGORIES = [
    ("https://mobily.hyperinzerce.cz/mobilni-telefony-apple", "phone", 50),
    ("https://pocitace.hyperinzerce.cz/notebooky-apple", "laptop", 30),
]
ID_RE = re.compile(r"/inzerat/(\d+)-")


def parse_page(html: str, hint: str) -> list[RawListing]:
    soup = BeautifulSoup(html, "lxml")
    out = []
    for item in soup.select("div.c-ad-list__item"):
        a = item.select_one("a.c-ad-list__item-name")
        if not a:
            continue
        m = ID_RE.search(a["href"])
        if not m:
            continue
        price = item.select_one(".c-ad-list__item-price")
        loc = item.select_one(".c-ad-list__item-location")
        desc = item.select_one(".c-ad-list__item-description")
        out.append(RawListing(
            source="hyperinzerce",
            external_id=m.group(1),
            url=a["href"],
            title=a.get_text(strip=True),
            price_text=price.get_text(" ", strip=True) if price else "",
            location=loc.get_text(strip=True) if loc else "",
            description=desc.get_text(" ", strip=True)[:500] if desc else "",
            category_hint=hint,
            is_top="c-ad-list__item--top" in item.get("class", []),
        ))
    return out


def crawl(session: PoliteSession, max_pages_override: int | None = None) -> CrawlResult:
    res = CrawlResult()
    for base, hint, max_pages in CATEGORIES:
        limit = min(max_pages, max_pages_override) if max_pages_override else max_pages
        seen: set[str] = set()
        complete = False
        for page in range(1, limit + 1):
            html = session.get(base if page == 1 else f"{base}?page={page}")
            if html is None:
                complete = True
                break
            items = [x for x in parse_page(html, hint) if x.external_id not in seen]
            print(f"  hyperinzerce {hint} page {page}: {len(items)}")
            if not items:
                complete = True
                break
            seen.update(x.external_id for x in items)
            res.listings.extend(items)
        if complete:
            res.complete_categories.add(f"hyperinzerce:{hint}")
    return res
