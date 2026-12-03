"""Inzerko.cz - search (?search=) works and robots.txt allows everything.
The audience is mostly Russian/Ukrainian-speaking, so titles are often in Russian
("Айфон 13 128 ГБ"); the normalizer handles that."""
from __future__ import annotations

import re
from datetime import date, timedelta
from urllib.parse import quote

from bs4 import BeautifulSoup

from .base import CrawlResult, PoliteSession, RawListing

QUERIES = [
    ("iphone", "phone"), ("айфон", "phone"),
    ("macbook", "laptop"), ("макбук", "laptop"),
    ("ipad", "tablet"), ("apple watch", "watch"), ("airpods", "audio"), ("imac", "desktop"),
]
MAX_PAGES = 30
SLUG_RE = re.compile(r"/show/([^/?#]+)")


def relative_to_date(txt: str, today: date) -> date | None:
    """Czech relative time ('před 15 hodinami' = 15 hours ago, 'před 3 dny' = 3 days ago, ...) -> date."""
    t = txt.lower()
    n = re.search(r"(\d+)", t)
    k = int(n.group(1)) if n else 1
    if "minut" in t or "hodin" in t or "sekund" in t:
        return today
    if "den" in t or "dny" in t or "dn" in t:
        return today - timedelta(days=k)
    if "týd" in t:
        return today - timedelta(weeks=k)
    if "měs" in t:
        return today - timedelta(days=30 * k)
    if "rok" in t or "let" in t:
        return today - timedelta(days=365 * k)
    return None


def parse_page(html: str, hint: str, today: date) -> list[RawListing]:
    soup = BeautifulSoup(html, "lxml")
    out = []
    for card in soup.select("div.announcement-card"):
        a = card.select_one('a[href*="/show/"]')
        if not a:
            continue
        for t in card.select("script, style, template"):
            t.decompose()
        parts = [p for p in card.stripped_strings if p.strip()]
        # expected order: title | 'CZ, Prague' | 'před N ...' | '8 000 Kč'
        price = next((p for p in reversed(parts) if "Kč" in p or "CZK" in p), "")
        when = next((p for p in parts if p.lower().startswith("před")), "")
        loc = next((p for p in parts if p.startswith("CZ,")), "")
        title = parts[0] if parts else ""
        out.append(RawListing(
            source="inzerko",
            external_id=SLUG_RE.search(a["href"]).group(1),
            url=a["href"],
            title=title,
            price_text=price,
            location=loc.replace("CZ,", "").strip(),
            posted_date=relative_to_date(when, today) if when else None,
            category_hint=hint,
        ))
    return out


def crawl(session: PoliteSession, max_pages_override: int | None = None) -> CrawlResult:
    res = CrawlResult()
    today = date.today()
    seen: set[str] = set()
    limit = min(MAX_PAGES, max_pages_override) if max_pages_override else MAX_PAGES
    for q, hint in QUERIES:
        for page in range(1, limit + 1):
            url = f"https://inzerko.cz/all?search={quote(q)}" + (f"&page={page}" if page > 1 else "")
            html = session.get(url)
            if html is None:
                break
            page_items = parse_page(html, hint, today)
            items = [x for x in page_items if x.external_id not in seen]
            print(f"  inzerko '{q}' page {page}: {len(items)} new / {len(page_items)}")
            seen.update(x.external_id for x in items)
            res.listings.extend(items)
            if len(page_items) < 30 or not items:
                break
    # search results are not a category, so never 'complete': disappearing here does not mean 'sold'
    return res
