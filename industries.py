"""The table of industries and sectors for a run.

Each of the model's industries takes the code and name of one of the 66 private commodities of the
Bureau of Economic Analysis input-output use tables (`data/final_uses_by_industry.csv`), in
proportion to what consumers, buyers of equipment and general government bought of each commodity
over 1997 to 2019 — the same assignment the sales module's `buyer_mix` has always used.

Industries are grouped into real US sectors by their two-digit NAICS code (21 for mining, oil and
gas; 31-33 for manufacturing; 52 for finance and insurance; and so on), keeping only the sectors
that hold at least one industry in the run so no sector is empty. Modules ask the table for
industries by BEA code, NAICS prefix, name or index.

Oil firms and arms firms are separate groups:
  - Oil industries (`OIL_CODES`): BEA `211` (Oil and gas extraction), `213` (Support activities for
    mining: 96.3 per cent of its US receipts in `data/concentration_industries_2022.csv` are oil
    and gas drilling and field services, `213111` and `213112`) and `324` (Petroleum and coal
    products: 95.6 per cent of its US receipts are petroleum refineries and lubricating oils,
    `324110` and `324191`). Crude oil (`211`) is sold to refineries as an intermediate input and
    has almost no final-use purchases in the BEA table, so integrated oil and refining sit in `324`.
  - Arms firms (`ARMS_NAICS6`): the BEA summary table has no arms industry, and defence purchases
    are left out of `final_uses_by_industry.csv` because the `force` module orders them separately.
    In the 2022 Economic Census (`data/concentration_industries_2022.csv`), arms makers sit inside
    three BEA manufacturing commodities:
      * `332` (Fabricated metal products): `332992` (Small arms ammunition), `332993` (Ammunition,
        except small arms) and `332994` (Small arms, ordnance, and ordnance accessories) — 4.41 per
        cent of `332` receipts ($20.6 billion of $465.7 billion).
      * `334` (Computer and electronic products): `334511` (Search, detection, navigation,
        guidance, aeronautical, and nautical system and instrument manufacturing) — 15.17 per cent
        of `334` receipts ($53.5 billion of $352.3 billion).
      * `3364OT` (Other transportation equipment): `336411` to `336413` (Aircraft, engines and
        parts), `336414` to `336419` (Guided missiles, space vehicles, propulsion and parts),
        `336611` (Ship building and repairing) and `336992` (Military armored vehicles, tanks and
        components) — 84.98 per cent of `3364OT` receipts ($240.4 billion of $282.9 billion).
    These 12 six-digit industries cover the 16 US "Arma-Core" contractors of Nitzan and Bichler
    ("Bringing Capital Accumulation Back In", 1995, section 2) and the aerospace and defence index
    of *Capital as Power* (chapter 17, Figure 17.3), and make up 0.63 per cent of all US employer
    receipts ($314.5 billion of $50,331 billion). A firm founded or started in `332`, `334` or
    `3364OT` is marked as an arms firm (`ARMS`) with a chance equal to that Census receipt share in
    its BEA commodity, and keeps its mark when it buys another firm.
"""
import csv
from functools import lru_cache
from pathlib import Path
import re
import numpy as np

DATA = Path(__file__).resolve().parent / "data"
FINAL_USES = DATA / "final_uses_by_industry.csv"
CENSUS_INDUSTRIES = DATA / "concentration_industries_2022.csv"

ARMS = "arms firm"   # per-firm attribute in Ledger.extra: 1.0 for an arms firm, 0.0 otherwise

# Oil and gas extraction, oilfield drilling and support, and petroleum refining.
OIL_CODES = ("211", "213", "324")

# Extractive and petroleum resource industries (mining, quarrying, oil and gas, and refining).
RESOURCE_CODES = ("211", "212", "213", "324")

# Civilian information technology and telecommunications (Capital as Power, chapter 17, Figure 17.3,
# TECNOWD; The Global Political Economy of Israel, 2002, chapter 5, Figure 5.9, and chapter 6,
# note 20: hardware, software and services, communication equipment, and communication services):
# Computer and electronic products (334, excluding arms firms in 334511), Publishing and software
# (511), Broadcasting and telecommunications (513), Data processing and internet publishing (514),
# and Computer systems design and related services (5415).
TECH_CODES = ("334", "511", "513", "514", "5415")

# Six-digit NAICS industries in data/concentration_industries_2022.csv whose firms make arms,
# ammunition, guided missiles, military vehicles, naval ships, defence electronics and aircraft.
ARMS_NAICS6 = (
    "332992",  # Small arms ammunition manufacturing
    "332993",  # Ammunition (except small arms) manufacturing
    "332994",  # Small arms, ordnance, and ordnance accessories manufacturing
    "334511",  # Search, detection, navigation, guidance, aeronautical, and nautical systems
    "336411",  # Aircraft manufacturing
    "336412",  # Aircraft engine and engine parts manufacturing
    "336413",  # Other aircraft parts and auxiliary equipment manufacturing
    "336414",  # Guided missile and space vehicle manufacturing
    "336415",  # Guided missile and space vehicle propulsion unit and parts manufacturing
    "336419",  # Other guided missile and space vehicle parts and auxiliary equipment
    "336611",  # Ship building and repairing
    "336992",  # Military armored vehicle, tank, and tank component manufacturing
)

# Official two-digit NAICS sectors, in order.
NAICS_SECTORS = (
    ("11", "Agriculture, forestry, fishing, and hunting"),
    ("21", "Mining, quarrying, and oil and gas extraction"),
    ("22", "Utilities"),
    ("23", "Construction"),
    ("31-33", "Manufacturing"),
    ("42", "Wholesale trade"),
    ("44-45", "Retail trade"),
    ("48-49", "Transportation and warehousing"),
    ("51", "Information"),
    ("52", "Finance and insurance"),
    ("53", "Real estate and rental and leasing"),
    ("54", "Professional, scientific, and technical services"),
    ("55", "Management of companies and enterprises"),
    ("56", "Administrative and support and waste management and remediation services"),
    ("61", "Educational services"),
    ("62", "Health care and social assistance"),
    ("71", "Arts, entertainment, and recreation"),
    ("72", "Accommodation and food services"),
    ("81", "Other services (except public administration)"),
)


def sector_code_of(bea_code):
    """The two-digit NAICS sector code of a BEA summary commodity code."""
    if bea_code in ("HS", "ORE") or bea_code.startswith("53"):
        return "53"
    if bea_code.startswith(("31", "32", "33")):
        return "31-33"
    if bea_code.startswith(("44", "45", "4A")):
        return "44-45"
    if bea_code.startswith(("48", "49")):
        return "48-49"
    for code, _ in NAICS_SECTORS:
        if bea_code.startswith(code):
            return code
    raise ValueError(f"Unknown BEA commodity code '{bea_code}'.")


def bea_code_of_naics6(naics6):
    """The BEA summary commodity code for a six-digit manufacturing or mining NAICS code."""
    if naics6.startswith(("111", "112")):
        return "111CA"
    if naics6.startswith(("113", "114", "115")):
        return "113FF"
    if naics6.startswith(("311", "312")):
        return "311FT"
    if naics6.startswith(("313", "314")):
        return "313TT"
    if naics6.startswith(("315", "316")):
        return "315AL"
    if naics6.startswith(("3361", "3362", "3363")):
        return "3361MV"
    if naics6.startswith("336"):
        return "3364OT"
    return naics6[:3]


@lru_cache(maxsize=1)
def _catalogue():
    """The 66 BEA rows, their final-use sizes, and the Census 2022 arms share of each BEA code."""
    with open(FINAL_USES, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    mix = np.array([[float(r["consumption"]), float(r["plant"]), float(r["government"])] for r in rows])
    size = mix.sum(axis=1)

    arms_set = set(ARMS_NAICS6)
    totals, arms_totals = {}, {}
    with open(CENSUS_INDUSTRIES, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            bcode = bea_code_of_naics6(r["naics"])
            rcpt = float(r["receipts_kusd"])
            totals[bcode] = totals.get(bcode, 0.0) + rcpt
            if r["naics"] in arms_set:
                arms_totals[bcode] = arms_totals.get(bcode, 0.0) + rcpt
    arms_by_bea = {b: arms_totals[b] / totals[b] for b in arms_totals if totals.get(b, 0.0) > 0}
    return rows, mix, size, arms_by_bea


def _clean_name(name):
    """Lower-case commodity name with 'except ...' exclusions removed so 'oil' never matches 'except oil'."""
    return re.sub(r",?\s*except\s+[^()]+", "", name.lower())


def _code_or_name_match(ql, code, name, sec_code):
    cl, sc = code.lower(), sec_code.lower()
    if cl == ql or sc == ql or cl.startswith(ql):
        return True
    if "-" in sc:
        lo, hi = sc.split("-")
        if lo <= ql <= hi and len(ql) == len(lo):
            return True
    return ql in _clean_name(name)


class Industries:
    """The `k` industries of a run, their BEA codes and names, and their real NAICS sectors."""

    def __init__(self, k):
        rows, mix, size, arms_by_bea = _catalogue()
        k = int(k)
        if k < 1:
            raise ValueError(f"A run must have at least 1 industry, not {k}.")
        ends = np.cumsum(size) / size.sum()
        which = np.minimum(np.searchsorted(ends, (np.arange(k) + 0.5) / k), len(rows) - 1)

        self.k = k
        self.codes = tuple(rows[w]["code"] for w in which)
        self.names = tuple(rows[w]["commodity"] for w in which)
        self.buyer_mix = mix[which] / size[which, None]
        self.buyer_mix.setflags(write=False)

        sec_name_map = dict(NAICS_SECTORS)
        raw_sec = [sector_code_of(c) for c in self.codes]
        present = [code for code, _ in NAICS_SECTORS if code in set(raw_sec)]
        sec_index = {code: idx for idx, code in enumerate(present)}
        self.sector_codes = tuple(present)
        self.sector_names = tuple(sec_name_map[c] for c in present)
        self.sector_of = np.array([sec_index[c] for c in raw_sec], dtype=int)
        self.sector_of.setflags(write=False)

        self.arms_share = np.array([arms_by_bea.get(c, 0.0) for c in self.codes], dtype=float)
        self.arms_share.setflags(write=False)
        self.finance = self.matching("52")
        self.finance.setflags(write=False)
        self.oil = self.matching(*OIL_CODES)
        self.oil.setflags(write=False)

    def __len__(self):
        return self.k

    def matching(self, *queries):
        """Boolean mask of length `k` for industries matching any of `queries` (code, prefix, name, or int index)."""
        out = np.zeros(self.k, dtype=bool)
        if not queries:
            return out
        rows, _, _, _ = _catalogue()
        sec_name_map = dict(NAICS_SECTORS)
        ind_sec_codes = [self.sector_codes[s] for s in self.sector_of]
        ind_sec_names = [self.sector_names[s] for s in self.sector_of]

        for q in queries:
            if isinstance(q, (int, np.integer)) and not isinstance(q, bool):
                idx = int(q)
                if 0 <= idx < self.k:
                    out[idx] = True
                continue
            if not isinstance(q, str) or not q.strip():
                raise ValueError(f"Industry query must be a non-empty string or integer index, not {q!r}.")
            ql = q.strip().lower()
            by_ind = any(_code_or_name_match(ql, r["code"], r["commodity"], sector_code_of(r["code"])) for r in rows)
            by_sec = not by_ind and any(ql in _clean_name(sec_name_map[sector_code_of(r["code"])]) for r in rows)
            if not (by_ind or by_sec):
                raise ValueError(f"No BEA industry or NAICS sector matches '{q}'.")
            for i in range(self.k):
                if by_ind and _code_or_name_match(ql, self.codes[i], self.names[i], ind_sec_codes[i]):
                    out[i] = True
                elif by_sec and ql in _clean_name(ind_sec_names[i]):
                    out[i] = True
        return out

    def indices(self, *queries):
        """Integer array of industry positions matching any of `queries`."""
        return np.flatnonzero(self.matching(*queries))


@lru_cache(maxsize=32)
def table(k):
    """The `Industries` table for a run with `k` industries."""
    return Industries(int(k))


def of(L):
    """The `Industries` table of a `Ledger` (or a freshly built table of its size if none was attached)."""
    ind_tab = getattr(L, "industries", None)
    return ind_tab if ind_tab is not None else table(L.sector_of.size)


def buyer_mix(industries_or_ledger):
    """Each industry's share of `(consumption, plant, government)` final uses, from the industry table."""
    tab = of(industries_or_ledger) if hasattr(industries_or_ledger, "sector_of") else table(int(industries_or_ledger))
    return tab.buyer_mix.copy()


def finance_industries(industries_or_ledger):
    """Boolean mask of finance and insurance industries (NAICS sector 52), from the industry table."""
    tab = of(industries_or_ledger) if hasattr(industries_or_ledger, "sector_of") else table(int(industries_or_ledger))
    return tab.finance.copy()


def draw_arms(tab, ind, rng):
    """Draw 1.0 / 0.0 marks for arms firms in `ind` using each BEA industry's Census 2022 arms share."""
    probs = tab.arms_share[np.asarray(ind, dtype=int)]
    return (rng.random(probs.size) < probs).astype(float)


def oil_firms(L, codes=OIL_CODES):
    """True for each firm in an oil industry (`codes`, default `OIL_CODES`)."""
    if getattr(L, "industries", None) is None and codes == OIL_CODES:
        return np.zeros(len(L), dtype=bool)
    return of(L).matching(*codes)[L.ind]


def arms_firms(L):
    """True for each firm marked as an arms maker (`ARMS`)."""
    if ARMS not in L.extra:
        return np.zeros(len(L), dtype=bool)
    return L.extra[ARMS] > 0.5
