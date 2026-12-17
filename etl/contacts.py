"""Mask phone numbers and emails that sellers write into the listing text.

Applied before anything is written to the raw layer, because the raw files are public.
"""
from __future__ import annotations

import re

EMAIL_RE = re.compile(r"[\w.+-]+\s?@\s?[\w-]+(?:\.[\w-]+)+")
SEP = r"[  .\-/]?"
PHONE_RE = re.compile(
    # international: +420 777 123 456, 00420777123456, +380...
    r"(?:\+\s?|(?<!\d)00)\d(?:[  .\-()]{0,2}\d){8,13}(?!\d)"
    # Czech / Slovak: 777 123 456, 777123456, 420 777 123 456, 777 12 34 56
    rf"|(?<![\d/.,+])(?:42[01]{SEP})?[2-9]\d\d{SEP}(?:\d{{3}}{SEP}\d{{3}}|\d\d{SEP}\d\d{SEP}\d\d)(?![\d/])"
)


def mask_contacts(text: str | None) -> str:
    return PHONE_RE.sub("[phone]", EMAIL_RE.sub("[email]", text or ""))
