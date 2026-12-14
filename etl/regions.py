"""Map a listing to a Czech region (kraj) by postal code (PSČ) or city name.
The PSČ -> region mapping is approximate (postal districts do not match region
borders 100 %), which is listed as a known limitation."""
from __future__ import annotations

import re
import unicodedata

PSC2_TO_KRAJ = {
    **{f"{i}": "Praha" for i in range(10, 20)},
    **{f"{i}": "Středočeský" for i in range(25, 30)},
    **{f"{i}": "Plzeňský" for i in range(30, 35)},
    "35": "Karlovarský", "36": "Karlovarský",
    "37": "Jihočeský", "38": "Jihočeský", "39": "Jihočeský",
    "40": "Ústecký", "41": "Ústecký", "43": "Ústecký", "44": "Ústecký",
    "46": "Liberecký", "47": "Liberecký", "51": "Liberecký",
    "50": "Královéhradecký", "54": "Královéhradecký", "55": "Královéhradecký",
    "53": "Pardubický", "56": "Pardubický", "57": "Pardubický",
    "58": "Vysočina", "59": "Vysočina",
    **{f"{i}": "Jihomoravský" for i in range(60, 70)},
    **{f"{i}": "Moravskoslezský" for i in range(70, 75)},
    "75": "Zlínský", "76": "Zlínský",
    "77": "Olomoucký", "78": "Olomoucký", "79": "Moravskoslezský",
}

# Postal districts that cross region borders (first 3 digits of the PSČ)
PSC3_TO_KRAJ = {
    **{f"{i}": "Vysočina" for i in range(393, 397)},          # Pelhřimov, Pacov, Humpolec
    **{f"{i}": "Vysočina" for i in range(674, 677)},          # Třebíč, Moravské Budějovice
    **{f"{i}": "Královéhradecký" for i in range(516, 519)},   # Rychnov nad Kněžnou, Dobruška
    "790": "Olomoucký",                                       # Jeseník
}

# Larger cities - for marketplaces without a postal code (Hyperinzerce, Inzerko)
CITY_TO_KRAJ = {
    "praha": "Praha", "prague": "Praha", "brno": "Jihomoravský", "ostrava": "Moravskoslezský",
    "plzen": "Plzeňský", "liberec": "Liberecký", "olomouc": "Olomoucký",
    "ceske budejovice": "Jihočeský", "hradec kralove": "Královéhradecký", "usti nad labem": "Ústecký",
    "pardubice": "Pardubický", "zlin": "Zlínský", "havirov": "Moravskoslezský", "kladno": "Středočeský",
    "most": "Ústecký", "opava": "Moravskoslezský", "frydek-mistek": "Moravskoslezský", "karvina": "Moravskoslezský",
    "jihlava": "Vysočina", "teplice": "Ústecký", "decin": "Ústecký", "karlovy vary": "Karlovarský",
    "chomutov": "Ústecký", "jablonec nad nisou": "Liberecký", "mlada boleslav": "Středočeský",
    "prostejov": "Olomoucký", "prerov": "Olomoucký", "ceska lipa": "Liberecký", "trebic": "Vysočina",
    "trinec": "Moravskoslezský", "tabor": "Jihočeský", "znojmo": "Jihomoravský", "pribram": "Středočeský",
    "cheb": "Karlovarský", "kolin": "Středočeský", "trutnov": "Královéhradecký", "pisek": "Jihočeský",
    "kromeriz": "Zlínský", "uherske hradiste": "Zlínský", "vsetin": "Zlínský", "sumperk": "Olomoucký",
    "beroun": "Středočeský", "nymburk": "Středočeský", "melnik": "Středočeský", "benesov": "Středočeský",
    "zabehlice": "Praha", "chodov": "Praha", "smichov": "Praha", "zizkov": "Praha", "vinohrady": "Praha",
}

KRAJ_NAMES = sorted(set(PSC2_TO_KRAJ.values()))
KRAJ_FOLDED = {unicodedata.normalize("NFD", k).encode("ascii", "ignore").decode().lower(): k for k in KRAJ_NAMES}


def _fold(s: str) -> str:
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().strip()


def region_for(postal_code: str, location: str) -> str:
    if postal_code and postal_code[:3] in PSC3_TO_KRAJ:
        return PSC3_TO_KRAJ[postal_code[:3]]
    if postal_code and len(postal_code) >= 2 and postal_code[:2] in PSC2_TO_KRAJ:
        return PSC2_TO_KRAJ[postal_code[:2]]
    loc = _fold(location)
    loc = re.sub(r"\s*\d+$", "", loc)          # 'praha 3' -> 'praha'
    for k_fold, k in KRAJ_FOLDED.items():       # '... jihomoravsky kraj'
        if k_fold in loc:
            return k
    if loc in CITY_TO_KRAJ:
        return CITY_TO_KRAJ[loc]
    first = loc.split(",")[0].split("-")[0].strip()
    return CITY_TO_KRAJ.get(first, "Neznámý")
