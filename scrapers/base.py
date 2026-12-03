"""Shared scraper infrastructure: a polite HTTP session + robots.txt checks."""
from __future__ import annotations

import time
import urllib.robotparser
from dataclasses import dataclass, field
from datetime import date
from urllib.parse import urlparse

import requests

USER_AGENT = "AppleBI-student-project/1.0 (university Business Intelligence course; low-rate crawler)"
DELAY_SECONDS = 2.0  # pause between two requests to the same host


@dataclass
class RawListing:
    """One listing exactly as it came from the marketplace (staging layer)."""
    source: str             # 'bazos' | 'hyperinzerce' | 'inzerko'
    external_id: str        # listing ID on the marketplace
    url: str
    title: str
    price_text: str         # raw price text, parsed later in the ETL
    location: str = ""
    postal_code: str = ""
    posted_date: date | None = None
    views: int | None = None
    description: str = ""
    category_hint: str = ""  # which category it came from (helps normalization)
    is_top: bool = False     # paid promotion


@dataclass
class CrawlResult:
    listings: list[RawListing] = field(default_factory=list)
    # A category is "complete" only if it was crawled to the very last page.
    # Only then can "the listing disappeared" be interpreted as "sold / withdrawn".
    complete_categories: set[str] = field(default_factory=set)


class PoliteSession:
    def __init__(self, delay: float = DELAY_SECONDS):
        self.s = requests.Session()
        self.s.headers["User-Agent"] = USER_AGENT
        self.delay = delay
        self._last: dict[str, float] = {}
        self._robots: dict[str, urllib.robotparser.RobotFileParser] = {}

    def allowed(self, url: str) -> bool:
        host = urlparse(url)
        base = f"{host.scheme}://{host.netloc}"
        rp = self._robots.get(base)
        if rp is None:
            rp = urllib.robotparser.RobotFileParser()
            try:
                r = self.s.get(base + "/robots.txt", timeout=20)
                rp.parse(r.text.splitlines() if r.ok else [])
            except requests.RequestException:
                rp.parse([])
            self._robots[base] = rp
        return rp.can_fetch(USER_AGENT, url)

    def get(self, url: str) -> str | None:
        if not self.allowed(url):
            print(f"  [robots.txt] disallowed: {url}")
            return None
        host = urlparse(url).netloc
        wait = self.delay - (time.monotonic() - self._last.get(host, 0))
        if wait > 0:
            time.sleep(wait)
        for attempt in range(3):
            try:
                r = self.s.get(url, timeout=30)
                self._last[host] = time.monotonic()
                if r.status_code == 200:
                    r.encoding = r.encoding or "utf-8"
                    return r.text
                if r.status_code in (404, 410):
                    return None
            except requests.RequestException as e:
                print(f"  error {e!r}, attempt {attempt + 1}")
            time.sleep(5 * (attempt + 1))
        return None
