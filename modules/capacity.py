"""Module 12: productive capacity and idle equipment.

HOW THE MODULE WORKS

Each firm's productive capacity is measured by the number of workers its paid-for equipment
supports at normal business utilization. At the start of a run, every firm holds paid-for
capacity matching its initial workforce (or `1 / (1 - start_idle)` of it when the starting
year in `starts.py` had utilization below the 1948–2025 Federal Reserve G.17 mean of 79.8%).

  1. Expanding and idle capacity. A firm employing more workers than its paid-for capacity
     orders new equipment for the extra jobs. A firm employing fewer workers has idle capacity
     (unused equipment beyond normal spare capacity).
  2. Maintenance and depreciation. Active job equipment and active cost-cutting equipment
     (`replace_cuts` in the sales module) are maintained continuously through routine
     replacement built into firm prices (`replaced = 0.08`). Idle capacity and idle cost-cutting
     equipment are not maintained and depreciate at annual rate `wear` (`0.067`, time-based
     obsolescence and structural aging after removing utilization wear-and-tear).
  3. Mergers, closures, spin-offs, startups, privatisation, and military hires. An acquiring
     firm inherits all of its target's equipment, active or idle, and a reorganised firm in the
     failure module keeps its equipment intact. A liquidated firm's equipment exits the industry
     with it (matching `sabotage.py`, Capital as Power chapter 15 "Tobin's Q" on firms
     preferring M&A or new factories over cheap liquidated assets, and low physical asset
     recoveries in Chapter 7 liquidations; Ramey and Shapiro 2001, Bris, Welch and Zhu 2006,
     Kermani and Ma 2023), while startups' use of leased and used assets is captured in
     `startup_job_cost = 0.66`. Forced spin-offs (`barriers`) move equipment and corporate debt
     proportionally. Public-sector workers transferred through privatisation arrive with their
     existing equipment, and military contractor hires (`force`, with `military_plant` on) draw
     first on existing idle defence capacity (chapter 12, endnote 172) and arrive with
     government-furnished defence capacity for any wartime surge beyond it.
  4. Re-hiring into idle capacity. With this module active, a firm that laid off workers in a
     downturn can re-hire into its remaining idle capacity without buying new capital goods; the
     sales module charges investment outlays only for jobs exceeding paid-for capacity.
  5. Order-and-payment reconciliation (one-year lag). Each year a firm places orders (`ORDERED`)
     for any jobs exceeding its paid-for capacity (`plant_held`), and `PLANT` provisionally
     records total capacity assuming those orders are funded. During settlement, the sales
     module records how much of each firm's order went unpaid (`UNPAID`, or aggregate
     `plant_unpaid` when firm-level accounts are off). At the start of the next step,
     `plant_held(L)` subtracts last year's unpaid portion, so unfunded capacity is automatically
     re-ordered while existing employees work the paid-for equipment above normal utilization
     (`plant_use > 1`) until the backlog is paid for (optional `max_use` caps further hiring on
     rationed firms). Because payment outcomes arrive one step later, `plant_use` and `idle_part`
     report the prior year's utilization and idle share.
  6. Cost-cutting equipment. Firms that cut unit costs (cost-cutting module) order dedicated
     equipment (`DEEP`, `DEEP_ORDERED`), measured in job-equivalents of standard equipment and
     funded alongside job-capacity orders. With `replace_cuts` on in the sales module, firm
     prices include replacement of active cost-cutting equipment (`1 + active_cuts / n`), while
     any idle portion depreciates at `wear`; cost-cutting equipment adds no job capacity.

Published figures (all based on paid-for equipment):

  - `plant_use`: ratio of last year's employees to paid-for job capacity (1.0 is normal
    utilization; above 1.0 indicates above-normal utilization while orders await funding)
  - `idle_part`: share of paid-for job capacity standing idle at the end of last year
  - `places_built`: new job capacity ordered this year as a share of current employment
  - `cuts_part`: share of total paid-for equipment acquired for cost-cutting

THEORETICAL AND EMPIRICAL BASIS

  - Capital as Power (2009), Chapter 12 ("The pace of industry", "In sum", and endnote 172):
    "business can tolerate neither full-capacity utilization nor maximum growth", pricing toward
    a target return at standard capacity utilization (typically 70–90% of engineering capacity;
    US military contractors sometimes operate as low as 10% of capacity). Because capacity here
    is normalized to that standard rate, "idle capacity" means capacity unused even relative to
    normal spare capacity.
  - Chapter 12 ("Immaterial assets"), Chapter 14 (Proposition 3), and Chapter 15 ("Tobin's Q"):
    mergers create no new capacity ("Mergers and acquisitions alleviate the problem whereas
    greenfield aggravates it"), and when Tobin's Q falls in slumps expanding firms still prefer
    new factories over liquidated secondhand assets.
  - `wear = 0.067`: BEA private nonresidential fixed-asset depreciation (`data/private_investment.csv`)
    regressed in first differences on Federal Reserve G.17 manufacturing utilization
    (`data/capacity_utilisation.csv`, 1948–2025: median total depreciation `0.0811` less
    `0.000178 * 79.8 = 0.0142` utilization wear-and-tear = `0.0669`; compare Fraumeni 1997,
    Nadiri and Prucha 1996 physical depreciation `0.059`, and Basu and Kimball 1997). Active
    equipment in use wears out and is replaced at `Sales.replaced = 0.08`.
  - Capacity utilization benchmark (scorecard test, not an input): Federal Reserve G.17
    manufacturing utilization (1948–2025) averaged 79.8%, ranging from 0.82 (2009) to 1.14 (1966)
    of that mean; `starts.py` sets `start_idle` from this series when starting in 1950 (`0.0`),
    the present (`0.034`), or a drawn historical year.
  - Capital cost per newly equipped job (`job_cost = 1.6` annual wages; `startup_job_cost = 0.66`
    for de novo startups) lives in the sales module.

MODELLING CHOICES AND LIMITATIONS

  - Counting capacity in job-equivalents and treating wartime military surges beyond a
    contractor's idle capacity as arriving with government-furnished equipment are modelling
    choices made for this simulation.
"""
import numpy as np
from core import Publish, SetAttribute
from modules.costcutting import CUT

PLANT = "plant in place"                  # job capacity at normal utilization assuming last year's orders were paid in full
ORDERED = "plant ordered"                 # job capacity ordered last year (before deducting unpaid orders)
STARTUP_ORDERED = "startup plant ordered" # initial startup job capacity ordered last year
DEEP = "plant for cuts"                   # cost-cutting equipment (in job-equivalents) assuming last year's orders were paid in full
DEEP_ORDERED = "plant for cuts ordered"   # cost-cutting equipment ordered last year
EMPLOYED = "employees when equipment was counted"   # prior-year employees (plus privatised arrivals) for lagged utilization readouts
SPLIT = (PLANT, ORDERED, STARTUP_ORDERED, DEEP, DEEP_ORDERED, EMPLOYED)   # firm attributes split proportionally on partial divestitures
UNPAID = "plant ordered not paid for"                    # firm-level unpaid job-equipment orders set by the sales module
UNPAID_STARTUP = "startup plant ordered not paid for"    # firm-level unpaid initial startup job orders set by the sales module
UNPAID_CUTS = "plant for cuts ordered not paid for"      # firm-level unpaid cost-cutting orders set by the sales module


def _unpaid(L, attr_name, ordered_attr):
    """Unpaid portion of last year's equipment order for each firm, in job-equivalents."""
    if attr_name in L.extra:
        return L.extra[attr_name]
    unpaid_share = float(L.accounts.get("plant_unpaid", 0.0))
    return unpaid_share * L.extra[ordered_attr] if unpaid_share > 0 else None


def plant_held(L):
    """Paid-for job capacity of each firm (deducting last year's unpaid orders), or None if capacity is inactive."""
    held = L.extra.get(PLANT)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID, ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_held(L):
    """Paid-for cost-cutting equipment of each firm in job-equivalents, or None if capacity is inactive."""
    held = L.extra.get(DEEP)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID_CUTS, DEEP_ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_ordered(L):
    """Cost-cutting equipment ordered this year (new cost cuts plus re-queued unpaid orders), or None if inactive."""
    if DEEP not in L.extra:
        return None
    cut = L.extra.get(CUT)
    order = np.zeros(len(L)) if cut is None else cut.copy()
    unpaid = _unpaid(L, UNPAID_CUTS, DEEP_ORDERED)
    if unpaid is None:
        return order
    unpaid = np.where(L.n > 0, unpaid, 0.0)
    return order + unpaid


def idle_wear_rate(L, default=0.08):
    """Annual depreciation rate applied to unreplaced idle equipment (`Capacity.wear`), or `default` if inactive."""
    return float(getattr(L, "_idle_wear", default)) if PLANT in L.extra else float(default)


def max_hiring_room(L):
    """Maximum additional employees each firm can take on when its prior equipment order went unpaid (`UNPAID > 0`),
    or None if no utilization ceiling is active."""
    max_use = getattr(L, "_max_use", None)
    if max_use is None or PLANT not in L.extra:
        return None
    unpaid = _unpaid(L, UNPAID, ORDERED)
    if unpaid is None:
        return None
    paid = L.extra[PLANT] - unpaid
    rationed = unpaid > 1e-12 * np.maximum(L.n, 1.0)
    return np.where(rationed, np.maximum(max_use * paid - L.n, 0.0), np.inf)


def startup_jobs_ordered(L):
    """Initial startup jobs ordered this year (de novo entrants plus re-queued unpaid startup jobs), or None if inactive."""
    if PLANT not in L.extra:
        return None
    held = plant_held(L)
    jobs = np.maximum(L.n - held, 0.0)
    split_kids = np.zeros(len(L), dtype=bool)
    for child, _, _, _ in L.accounts.get("split_from", ()):
        split_kids[child] = True
    fresh = (L.extra[PLANT] == 0.0) & (L.extra[EMPLOYED] == 0.0) & (L.n > 0) & ~split_kids
    unpaid = _unpaid(L, UNPAID_STARTUP, STARTUP_ORDERED)
    carry = np.zeros(len(L)) if unpaid is None else np.minimum(unpaid, jobs)
    return np.where(fresh, jobs, carry)


class Capacity:
    name = "capacity"
    reads = ("split_from", "privatisation_jobs")
    optional_reads = ("privatisation_jobs",)
    supplies = ("plant_use", "idle_part", "places_built", "cuts_part")
    figures = {
        "plant_use": ("Capacity utilization", "number", "Ratio of last year's employees to the jobs supported by paid-for equipment at normal utilization (1.0 is normal; above 1.0 means above-normal utilization)."),
        "idle_part": ("Idle capacity", "share", "Share of paid-for job capacity standing idle beyond normal spare capacity at the end of last year."),
        "places_built": ("New capacity ordered", "rate", "Equipment ordered this year for jobs exceeding existing paid-for capacity, as a share of total employment."),
        "cuts_part": ("Cost-cutting equipment share", "share", "Share of total paid-for equipment acquired for cost-cutting rather than job capacity."),
    }

    def __init__(self, wear=0.067, top=100, start_idle=0.0, max_use=None, military_plant=True, spread_idle=False):
        self.spread_idle = bool(spread_idle)  # True: place opening idle capacity on a subset of firms so growing firms still order equipment; False: uniform across firms
        self.wear = wear                    # annual depreciation of unreplaced idle capacity (BEA fixed assets & Fed G.17, 1948-2025: 0.0811 - 0.000178 * 79.8 = 0.067; Nadiri and Prucha 1996: 0.059)
        self.start_idle = start_idle        # starting idle share above standard 79.8% utilization (0.0 for stated/1950; 0.034 for present from Fed G.17)
        self.max_use = max_use              # optional physical utilization ceiling (e.g. 1.25 = 1 / 0.80) capping further hiring on firms with unpaid equipment orders
        self.military_plant = military_plant  # True: military contractor hires use existing idle defence capacity and government-furnished equipment rather than ordering private equipment
        self.top = top                      # kept so that saved runs still load; no rule uses it

    def start(self, L):
        idle0 = float(np.clip(self.start_idle, 0.0, 0.95))
        if self.spread_idle and idle0 > 0.0 and len(L) >= 4:
            # Place the aggregate idle stock `idle0 / (1 - idle0) * L.n.sum()` on a quarter of firms, leaving the
            # remaining three quarters at standard capacity (`plant0 = L.n`) so expanding firms order new equipment.
            rng0 = np.random.default_rng([len(L), 5501])
            slack_mask = rng0.random(len(L)) < 0.25
            if not slack_mask.any() or L.n[slack_mask].sum() <= 0:
                plant0 = L.n / max(1.0 - idle0, 1e-12)
            else:
                want_idle_jobs = (idle0 / max(1.0 - idle0, 1e-12)) * float(L.n.sum())
                plant0 = L.n.copy()
                plant0[slack_mask] += want_idle_jobs * (L.n[slack_mask] / float(L.n[slack_mask].sum()))
        else:
            plant0 = L.n / max(1.0 - idle0, 1e-12)
        L._idle_wear = float(self.wear)
        L._max_use = self.max_use
        L.add_attribute(PLANT, plant0, 0.0, adds=True, owner=self.name)
        L.add_attribute(ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(STARTUP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(EMPLOYED, L.n.copy(), 0.0, adds=True, owner=self.name)
        return {"plant_use": 1.0 - idle0, "idle_part": idle0, "places_built": 0.0, "cuts_part": 0.0}

    def propose(self, L, rng):
        paid_plant = plant_held(L)
        employees = L.n
        new_orders = np.maximum(employees - paid_plant, 0.0)
        startup_orders = startup_jobs_ordered(L)
        idle_plant = np.maximum(paid_plant - employees, 0.0)

        mil_fn = getattr(L, "_military_hires_fn", None) if self.military_plant else None
        mil_add = mil_fn(L) if mil_fn is not None else None
        if mil_add is not None:
            used_idle = np.minimum(mil_add, idle_plant)
            next_plant = (employees + mil_add) + (idle_plant - used_idle) * (1.0 - self.wear)
            counted_employees = employees + mil_add
        else:
            next_plant = employees + idle_plant * (1.0 - self.wear)
            counted_employees = employees.copy()

        # Privatised public-sector jobs arrive with their existing equipment (no new capacity is built)
        arriving_public_jobs = float(L.accounts.get("privatisation_jobs", 0.0))
        if arriving_public_jobs > 0:
            from modules.privatisation import takers
            weight = takers(L)
            share = arriving_public_jobs * weight / max(float(weight.sum()), 1e-300)
            next_plant += share
            counted_employees += share

        # Report prior-year utilization and idle share once last year's unpaid orders are known
        prev_employees = L.extra[EMPLOYED]
        total_job_plant = float(paid_plant.sum())
        total_idle = float(np.maximum(paid_plant - prev_employees, 0.0).sum())

        # Active cost-cutting equipment is maintained in firm prices when `Sales` replaces it; idle share wears at `self.wear`
        paid_cuts = cuts_held(L)
        cut_orders = cuts_ordered(L)
        if getattr(L, "_cuts_replaced", False):
            act_sh = np.where(paid_plant > 0, np.minimum(1.0, employees / np.where(paid_plant > 0, paid_plant, 1.0)), 1.0)
            active_cuts = paid_cuts * act_sh
            idle_cuts = np.maximum(paid_cuts - active_cuts, 0.0)
            next_cuts = active_cuts + idle_cuts * (1.0 - self.wear) + cut_orders
        else:
            next_cuts = paid_cuts * (1.0 - self.wear) + cut_orders
        total_all_plant = total_job_plant + float(paid_cuts.sum())

        return [
            SetAttribute(PLANT, next_plant, self.name),
            SetAttribute(ORDERED, new_orders, self.name),
            SetAttribute(STARTUP_ORDERED, startup_orders, self.name),
            SetAttribute(DEEP, next_cuts, self.name),
            SetAttribute(DEEP_ORDERED, cut_orders, self.name),
            SetAttribute(EMPLOYED, counted_employees, self.name),
            Publish("plant_use", float(prev_employees.sum() / total_job_plant) if total_job_plant > 0 else 1.0, self.name),
            Publish("idle_part", total_idle / total_job_plant if total_job_plant > 0 else 0.0, self.name),
            Publish("places_built", float(new_orders.sum() / max(employees.sum(), 1e-300)), self.name),
            Publish("cuts_part", float(paid_cuts.sum() / total_all_plant) if total_all_plant > 0 else 0.0, self.name),
        ]
