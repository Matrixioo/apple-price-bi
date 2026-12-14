"""Transform step of the ETL: turn a messy listing title into
family / model / storage / condition, and filter out noise.

Example: 'iPhone 15 Pro White Titanium BATERIE 100% TOP', 14 490 Kč
      -> family=iPhone, model='iPhone 15 Pro', storage_gb=128 (from description), battery=100, condition='like_new'

Listings come in Czech, Russian and Ukrainian, so the patterns below intentionally
contain Czech and Cyrillic keywords.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

# --- Russian/Ukrainian spellings -> Latin keywords (common on Inzerko) ---
CYR = [
    (r"айфон|iфон", "iphone"), (r"макбук", "macbook"), (r"айпад", "ipad"),
    (r"аирподс|эйрподс", "airpods"), (r"эпл|епл", "apple"), (r"вотч|часы", "watch"),
    # \b so that "продам" ("I sell") does not turn into "proдам"
    (r"\bпро\b", "pro"), (r"\bмакс\b", "max"), (r"\bмини\b", "mini"), (r"\bплюс\b", "plus"),
    (r"\bэйр\b|\bаир\b", "air"), (r"гб\b", "gb"), (r"тб\b", "tb"),
]

# --- Listings that are NOT a sale of a working device ---
EXCLUDE = [
    ("buy_request", r"\bkoup[ií]m\b|\bsh[aá]n[ií]m\b|\bpoptávk|\bкуплю\b|\bищу\b"),
    ("accessory", r"\bkryt|\bobal\b|\bobaly\b|pouzdr|\bsklo\b|\bfólie|nab[ií]je[čc]|\bkabel|adapt[eé]r|"
                  r"\bdr[žz][aá]k|\bstojan|\b[řr]e[mn][ií]nek|\bpásek|\bstrap\b|\bcase\b|чехол|стекло|зарядк|"
                  r"\bkrabice\b|\bkrabička\b|\bbox only|"
                  # "for iPhone": 'Displej pro iPhone 16 Pro', 'Kryt na iPhone'
                  r"\b(?:pro|na) (?:apple )?iphone|^(?:nov\w* |origin\w* )?displ(?:ej|ay)\b"),
    ("parts_or_broken", r"na d[ií]ly|n[aá]hradn[ií] d[ií]l|nefunk[čc]n|rozbit|praskl|\bvadn|"
                        r"(?<!ne)(?<!od)blokov|zablok|icloud lock|\blocked\b|"
                        r"zam[čc]en|заблок|на запчаст|разбит|сломан|\bbez displeje"),
    ("exchange", r"\bvym[eě]n[ií]m\b|обмен"),
    ("other_brand", r"xiaomi|redmi|samsung|huawei|garmin|amazfit|honor\b|realme|oneplus|motorola|"
                    r"google pixel|lenovo|asus|\bhp\b|dell|acer|galaxy"),
    ("fake_or_partial", r"neorigin|replik|\bkopie\b|копия|реплик|неоригинал|\b1:1\b|p[řr][ií]slu[šs]enstv[ií]|"
                        r"jedn[oa] sluch|lev[eé] sluch|prav[eé] sluch|один наушник|odin nausnik|аксессуар|aksessuar"),
]
EXCLUDE_RE = [(k, re.compile(p, re.I)) for k, p in EXCLUDE]

CONDITION_RULES = [  # order matters: "jako nový" (like new) must become like_new, not new
    ("like_new", r"z[aá]novn|jako nov|ve stavu nov|\btop stav|perfektn\w* stav|bez [šs]kr[aá]b[ae]nc|"
                 r"bez od[eě]rek|bez zn[aá]mek|nenese [žz][aá]dn|stav a\+|"
                 r"как нов|идеальн|отличн"),
    # "nová baterie" / "nový kabel" (new battery / cable) does not make the device new
    ("new", r"nerozbalen|zabalen[ýy]|\bnov[ýyáé]\b(?!\s+(?:bater|displ|sklo|ochrann|kabel|obal|kryt|nab[ií]j|"
            r"pouzd|[řr]em[ií]n|origin[aá]ln[ií] (?:bater|nab[ií]j|kabel)))|\bnew\b|\bsealed\b|\bновый\b|запечатан"),
]
CONDITION_RE = [(k, re.compile(p, re.I)) for k, p in CONDITION_RULES]

BATTERY_RE = re.compile(r"(?:bat\w*|kondic\w*|zdrav\w*|батаре\w*|акб|health|bh)\D{0,20}?(\d{2,3})\s*%", re.I)
BATTERY_AFTER_RE = re.compile(r"(\d{2,3})\s*%\s*(?:kondic\w*\s*)?(?:bat\w*|kondic\w*|батаре\w*|акб)", re.I)  # '100% baterie'
STORAGE_RE =re.compile(r"(\d{2,4})\s*(?:gb|g\b|giga)|(\d)\s*tb\b", re.I)
RAM_SSD_RE = re.compile(r"\b(\d{1,2})\s*/\s*(\d{3,4})\b")
VALID_STORAGE = {16, 32, 64, 128, 256, 512, 1024, 2048}
CHIP_RE = re.compile(r"\bm([1-5])\s*(pro|max|ultra)?\b", re.I)
SCREEN_RE = re.compile(r"\b(11|12[.,]9|13(?:[.,][36])?|14(?:[.,]2)?|15(?:[.,]3)?|16(?:[.,]2)?|24|27)\s*(?:\"|”|''|palc|inch)", re.I)

# Plausible min/max price per family (CZK) - a coarse outlier filter
PRICE_BOUNDS = {
    "iPhone": (800, 60000), "iPad": (800, 60000), "MacBook": (2500, 150000),
    "iMac": (2000, 150000), "Mac mini": (2000, 100000), "Mac Studio": (15000, 200000),
    "Apple Watch": (400, 40000), "AirPods": (300, 20000),
}


def fold(s: str) -> str:
    """Lowercase, map Cyrillic keywords to Latin, collapse whitespace."""
    s = s.lower()
    for pat, rep in CYR:
        s = re.sub(pat, rep, s)
    s = s.replace("i phone", "iphone").replace("mac book", "macbook")
    # Czech slang / typos: iPhony, iphon, Airpody, 'Apple 17 Pro'
    s = re.sub(r"\biphon[ydaeu]?\b", "iphone", s)
    s = re.sub(r"\bair\s?pod[yse]?\b", "airpods", s)
    s = re.sub(r"\bapple\s+(1[1-8])\b", r"iphone \1", s)
    # glued words: 'iPhone 15Pro', '12 Pro128GB'
    s = re.sub(r"(\d)(pro|max|plus|mini)\b", r"\1 \2", s)
    s = re.sub(r"\b(pro|max|plus|mini)(\d)", r"\1 \2", s)
    return re.sub(r"\s+", " ", s).strip()


@dataclass
class Parsed:
    family: str | None = None
    model: str | None = None        # 'iPhone 15 Pro', 'MacBook Air 13" M2', 'iPad Pro 11', ...
    storage_gb: int | None = None
    chip: str | None = None
    condition: str = "used"         # new | like_new | used
    battery_pct: int | None = None
    is_valid: bool = True
    invalid_reason: str | None = None


def parse_price(txt: str) -> int | None:
    t = txt.replace("\xa0", " ")
    if re.search(r"dohodou|nabídněte|v textu|zdarma|договор", t, re.I):
        return None
    m = re.search(r"(\d[\d .]*)\s*(?:Kč|CZK|,-)", t) or re.search(r"(\d[\d .]*)", t)
    if not m:
        return None
    digits = re.sub(r"\D", "", m.group(1))
    return int(digits) if digits else None


def _iphone(t: str, hint: str) -> str | None:
    m = re.search(r"iphone\s*(se|xs max|xs|xr|x|\d{1,2})\s*(pro\s*max|pro|plus|mini|max|air|e)?\b", t)
    if not m and hint == "phone":
        # titles without the word iPhone: '15 pro max 1t', '13 mini'
        m = re.match(r"\s*(1[1-8]|x[rs]?)\s*(pro\s*max|pro|plus|mini|e)?\b", t)
    if not m:
        return "iPhone" if "iphone" in t else None
    gen = m.group(1).upper().replace("XS MAX", "XS Max")
    if gen == "SE":
        g = re.search(r"se\s*\(?20(16|20|22)\b|se\s*\(?([1-3])\b", t)
        if g:
            gen = "SE " + (g.group(2) or {"16": "1", "20": "2", "22": "3"}[g.group(1)])
    elif gen.isdigit() and not (4 <= int(gen) <= 18):
        return "iPhone"
    variant = re.sub(r"\s+", " ", m.group(2) or "").title()
    if gen == "SE" or gen.startswith("SE "):
        variant = ""
    if variant == "E":
        return f"iPhone {gen}e"
    return f"iPhone {gen} {variant.replace('Mini', 'mini')}".strip()


def _ipad(t: str) -> str:
    m = re.search(r"ipad\s*(pro|air|mini)?", t)
    line = (m.group(1) or "").title() if m else ""
    if line == "Pro":
        size = SCREEN_RE.search(t) or re.search(r"pro\s*(11|12[.,]9|13)\b", t)
        return f"iPad Pro {size.group(1).replace(',', '.')}" if size else "iPad Pro"
    gen = re.search(r"(\d{1,2})\.?\s*(?:gen|generace|generation|th|rd|nd|поколен)", t)
    if not line and not gen:
        if re.search(r"\ba16\b", t):
            return "iPad (11. gen)"
        # 'iPad 11 (2025)', but not a screen size like 'iPad 10.9'
        g = re.search(r"ipad (\d{1,2})\b(?![.,]\d|\s*(?:\"|”|palc|inch))", t)
        if g and 5 <= int(g.group(1)) <= 11:
            return f"iPad ({g.group(1)}. gen)"
    name = f"iPad {line}".strip()
    return f"{name} ({gen.group(1)}. gen)" if gen else name


def _macbook(t: str) -> str:
    line = "Air" if "air" in t else "Pro" if "pro" in t else ""
    chip = CHIP_RE.search(t)
    if chip:
        c = f"M{chip.group(1)}" + (f" {chip.group(2).title()}" if chip.group(2) else "")
    elif re.search(r"\bintel|\bi[3579]\b|core", t):
        c = "Intel"
    else:
        c = ""
    size = SCREEN_RE.search(t)
    s = size.group(1).replace(",", ".").split(".")[0] if size else ""
    return " ".join(x for x in ["MacBook", line, s and f'{s}"', c] if x)


def _watch(t: str) -> str:
    if "ultra" in t:
        g = re.search(r"ultra\s*(\d)\b", t)
        return f"Apple Watch Ultra {g.group(1) if g else ''}".strip()
    if re.search(r"watch\s*se\b", t):
        return "Apple Watch SE"
    g = re.search(r"(?:series|\bs|ser\.?)\s*(\d{1,2})\b", t)
    return f"Apple Watch Series {g.group(1)}" if g else "Apple Watch"


def _airpods(t: str) -> str:
    if "max" in t:
        return "AirPods Max"
    if "pro" in t:
        return "AirPods Pro 2" if re.search(r"pro\s*2|2\.?\s*gen", t) else "AirPods Pro"
    g = re.search(r"airpods\s*([1-4])\b", t)
    return f"AirPods {g.group(1)}" if g else "AirPods"


def parse(title: str, description: str = "", hint: str = "", price: int | None = None) -> Parsed:
    t = fold(title)
    full = fold(title + " " + description)
    p = Parsed()

    # 1) noise
    # accessories / exchange / buy requests are checked in the title only (descriptions often say
    # "+ obal zdarma" = free case included), and only before the first "+": 'iPhone 12 + 2 kabely'
    t_main = t.split("+")[0]
    # a cracked screen protector is not a broken phone
    full_broken = re.sub(r"ochrann\w* sk\w*[^.]{0,40}?praskl\w*", "", full)
    for reason, rx in EXCLUDE_RE:
        target = full_broken if reason == "parts_or_broken" else t_main
        if rx.search(target):
            p.is_valid, p.invalid_reason = False, reason
            break

    # 2) family + model
    if "iphone" in t or (hint == "phone" and re.match(r"\s*(1[1-8]|x[rs]?)\b", t)):
        p.family, p.model = "iPhone", _iphone(t, hint)
        if p.model == "iPhone":  # title is just 'iPhone' - the model is often in the description
            p.model = _iphone(fold(description), "") or "iPhone"
    elif "ipad" in t:
        p.family, p.model = "iPad", _ipad(t)
    elif "macbook" in t:
        p.family, p.model = "MacBook", _macbook(t)
    elif "imac" in t:
        p.family = p.model = "iMac"
    elif re.search(r"mac\s?mini", t):
        p.family = p.model = "Mac mini"
    elif re.search(r"mac\s?studio", t):
        p.family = p.model = "Mac Studio"
    elif "airpods" in t:
        p.family, p.model = "AirPods", _airpods(t)
    elif "watch" in t and ("apple" in t or hint == "watch" or re.search(r"\bwatch\s*(se|ultra|series|s\d)", t)):
        p.family, p.model = "Apple Watch", _watch(t)

    if p.family is None and p.is_valid:
        p.is_valid, p.invalid_reason = False, "not_apple_device"
    elif p.model in ("iPhone", "MacBook", "AirPods") and p.is_valid:
        # "iPhone 256 GB" without a generation - nothing to compare the price with
        p.is_valid, p.invalid_reason = False, "model_unknown"

    # 3) attributes
    found = [int(m.group(1)) if m.group(1) else int(m.group(2)) * 1024 for m in STORAGE_RE.finditer(full)]
    found = [gb for gb in found if gb in VALID_STORAGE]
    if p.family in ("MacBook", "iMac", "Mac mini", "Mac Studio") and found:
        # '16 GB / 512 GB SSD': the first number is RAM, the disk is the largest one
        p.storage_gb = max(found)
    elif found:
        p.storage_gb = found[0]
    if p.storage_gb is None:  # RAM/SSD notation: '8/256', '16/512'
        rs = RAM_SSD_RE.search(full)
        if rs and int(rs.group(2)) in VALID_STORAGE:
            p.storage_gb = int(rs.group(2))
    if p.family == "iPhone" and p.storage_gb is None and re.search(r"\b1\s*t\b", t):
        p.storage_gb = 1024
    if p.family == "iPhone" and p.storage_gb is None:  # bare number, e.g. 'Айфон 16 256'
        bare = re.search(r"\b(64|128|256|512)\b", t)
        if bare:
            p.storage_gb = int(bare.group(1))
    chip = CHIP_RE.search(t)
    p.chip = f"M{chip.group(1)}" if chip and p.family in ("MacBook", "iMac", "Mac mini", "Mac Studio", "iPad") else None

    b = BATTERY_RE.search(full) or BATTERY_AFTER_RE.search(full)
    if b and 50 <= int(b.group(1)) <= 100:
        p.battery_pct = int(b.group(1))

    for cond, rx in CONDITION_RE:
        if rx.search(full):
            p.condition = cond
            break

    # 4) price
    if p.is_valid:
        if price is None:
            p.is_valid, p.invalid_reason = False, "no_price"
        elif p.family in PRICE_BOUNDS:
            lo, hi = PRICE_BOUNDS[p.family]
            if not lo <= price <= hi:
                p.is_valid, p.invalid_reason = False, "price_out_of_range"
    return p
