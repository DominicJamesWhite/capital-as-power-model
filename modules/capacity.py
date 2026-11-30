"""Module 12: productive capacity and idle equipment.

HOW THE MODULE WORKS

Each firm's productive capacity is measured by the number of workers its paid-for equipment
supports at normal business utilization. At the start of a run, every firm holds paid-for
capacity matching its initial workforce.

  1. Expanding and idle capacity. A firm employing more workers than its paid-for capacity
     orders new equipment for the extra jobs. A firm employing fewer workers has idle capacity
     (unused equipment beyond normal spare capacity).
  2. Maintenance and depreciation. Active equipment is maintained continuously through routine
     replacement built into firm prices (sales module). Idle capacity is not maintained and
     depreciates at annual rate `wear`.
  3. Mergers, closures, startups, and privatisation. An acquiring firm inherits all of its
     target's equipment, active or idle. A closing firm's equipment leaves the industry with it
     (matching the sabotage module's capacity accounting). Newly founded firms must order all of
     their equipment. Public-sector workers transferred through privatisation arrive with their
     existing equipment, distributed across acquiring firms by employees times concert.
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
     (`plant_use > 1`) until the backlog is paid for. Because payment outcomes arrive one step
     later, `plant_use` and `idle_part` report the prior year's utilization and idle share.
  6. Cost-cutting equipment. Firms that cut unit costs (cost-cutting module) order dedicated
     equipment (`DEEP`, `DEEP_ORDERED`), measured in job-equivalents of standard equipment and
     funded alongside job-capacity orders. Because standard prices cover replacement of job
     equipment only, cost-cutting equipment depreciates at `wear` without automatic replacement
     and adds no job capacity.

Published figures (all based on paid-for equipment):

  - `plant_use`: ratio of last year's employees to paid-for job capacity (1.0 is normal
    utilization; above 1.0 indicates above-normal utilization while orders await funding)
  - `idle_part`: share of paid-for job capacity standing idle at the end of last year
  - `places_built`: new job capacity ordered this year as a share of current employment
  - `cuts_part`: share of total paid-for equipment acquired for cost-cutting

THEORETICAL AND EMPIRICAL BASIS

  - Capital as Power (2009), Chapter 12 ("The pace of industry" and "In sum"): "business can
    tolerate neither full-capacity utilization nor maximum growth", pricing toward a target
    return at standard capacity utilization (typically 70–90% of engineering capacity). Because
    capacity here is normalized to that standard rate, "idle capacity" means capacity unused
    even relative to normal spare capacity.
  - Chapter 12 ("Immaterial assets") and Chapter 14 (Proposition 3): mergers create no new
    capacity ("Mergers and acquisitions alleviate the problem whereas greenfield aggravates it").
  - `wear = 0.08`: BEA private nonresidential fixed-asset depreciation divided by prior-year net
    stock (1951–2019 median 0.081, range 0.064–0.092).
  - Capacity utilization benchmark (scorecard test, not an input): Federal Reserve G.17
    manufacturing utilization (1948–2025) averaged 79.8%, ranging from 0.82 (2009) to 1.14 (1966)
    of that mean.
  - Capital cost per newly equipped job (`job_cost = 1.6` annual wages) lives in the sales module.

MODELLING CHOICES AND LIMITATIONS

  - Counting capacity in job-equivalents, starting with zero idle capacity, scrapping closed
    firms' equipment rather than reselling it, carrying unpaid equipment orders forward while
    allowing unbounded above-standard utilization in the interim, and depreciating cost-cutting
    equipment at `wear` without replacement are modelling choices made for this simulation.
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
    return order if unpaid is None else order + unpaid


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
    reads = ()                    # also inspects privatisation_jobs, plant_unpaid, and cost-cutting attributes when present
    supplies = ("plant_use", "idle_part", "places_built", "cuts_part")
    figures = {
        "plant_use": ("Capacity utilization", "number", "Ratio of last year's employees to the jobs supported by paid-for equipment at normal utilization (1.0 is normal; above 1.0 means above-normal utilization)."),
        "idle_part": ("Idle capacity", "share", "Share of paid-for job capacity standing idle beyond normal spare capacity at the end of last year."),
        "places_built": ("New capacity ordered", "rate", "Equipment ordered this year for jobs exceeding existing paid-for capacity, as a share of total employment."),
        "cuts_part": ("Cost-cutting equipment share", "share", "Share of total paid-for equipment acquired for cost-cutting rather than job capacity."),
    }

    def __init__(self, wear=0.08, top=100):
        self.wear = wear          # annual depreciation rate of idle capacity and cost-cutting equipment (BEA US fixed assets)
        self.top = top            # kept so that saved runs still load; no rule uses it

    def start(self, L):
        L.add_attribute(PLANT, L.n.copy(), 0.0, adds=True, owner=self.name)
        L.add_attribute(ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(STARTUP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(EMPLOYED, L.n.copy(), 0.0, adds=True, owner=self.name)
        return {"plant_use": 1.0, "idle_part": 0.0, "places_built": 0.0, "cuts_part": 0.0}

    def propose(self, L, rng):
        paid_plant = plant_held(L)
        employees = L.n
        new_orders = np.maximum(employees - paid_plant, 0.0)
        startup_orders = startup_jobs_ordered(L)
        idle_plant = np.maximum(paid_plant - employees, 0.0)
        next_plant = employees + idle_plant * (1.0 - self.wear)

        # Privatised public-sector jobs arrive with their existing equipment (no new capacity is built)
        arriving_public_jobs = float(L.accounts.get("privatisation_jobs", 0.0))
        counted_employees = employees.copy()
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

        # Depreciate paid-for cost-cutting equipment and provisionally add this year's cost-cutting orders
        paid_cuts = cuts_held(L)
        cut_orders = cuts_ordered(L)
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
