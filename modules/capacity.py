"""Module 12: equipment that stands idle.

THE RULE IN PLAIN WORDS

Each firm holds equipment for a number of jobs. That number is the people it can employ when it
uses its equipment at the rate business takes as standard. At the start of a run every firm holds
equipment for exactly the people it employs.

  1. A firm that employs more people than its equipment holds has built the difference. A firm that
     employs fewer has equipment standing idle beyond the standard.
  2. Idle equipment wears out and is not replaced (`wear`). Firms keep up the equipment in use: they
     pay for its replacement in their prices and buy it from other firms (the sales module, part 5a).
  3. A firm that buys another takes over the other's equipment, idle or not. A firm that closes
     takes its equipment with it, because the sabotage module counts the capacity of a closed firm
     as capacity that left its industry. A new firm builds all of its equipment. Public employees
     whom the top 100 take over (privatisation module) arrive with their equipment.
  4. With this module on, the sales module counts as built only the jobs that equipment did not
     already hold. A firm that takes people back on into idle equipment buys no equipment.
  5. Each year a firm orders equipment for the jobs its equipment does not hold. The module counts
     the equipment as built and keeps a record of the order. The sales module says, firm by firm,
     how much of each order nobody paid for. The next year this module takes that much off the
     firm's equipment, so the firm orders those jobs again. Equipment counts only once it is paid
     for. When the sales module treats all firms as one account, every order loses the same part
     (`plant_unpaid`). Each year's order is the jobs that paid-for equipment does not hold, so an
     order that lapsed would be placed again the next year.
  5a. A firm keeps the people whose equipment is still on order. It works the equipment it has
     above the standard use until the rest is bought. So the use of equipment can be above 1.
  5b. Owners pay for each year's order in that year, and the module learns what part they did not
     pay for only the next year. So it publishes the use of equipment and the idle part a year
     late: last year's employees against the equipment paid for by the end of last year.
  6. A firm that cut its costs last year orders the equipment that goes with the cut (cost cutting
     module). This module keeps that equipment apart from the equipment for jobs. It counts it in
     jobs of standard equipment and keeps a record of the order. Owners pay for it together with
     the equipment for jobs. The part they had no money for stays on order. Equipment bought for
     cuts wears out at `wear` and is not replaced, because prices carry the replacement of
     standard equipment only. It holds no jobs.

The module publishes four numbers. All equipment here means equipment that is paid for.

  - last year's employees against all equipment for jobs paid for by the end of last year: the use
    of equipment, where 1 is the standard use
  - the part of that equipment that stood idle beyond the standard
  - the jobs ordered in the year, as a part of employees
  - the part of all equipment that firms bought for cuts

It changes nothing about any firm except its own record of equipment and of orders.

WHAT IT IS BASED ON

  - Chapter 12, "The pace of industry": "business can tolerate neither full-capacity
    utilization nor maximum growth". "In sum": owners limit industry "by pricing products
    toward earning a target rate of return at some standard capacity utilization". An endnote
    of the chapter: conventional measures "usually estimate normal utilization to be in the
    70–90 per cent range". This module counts equipment at that standard, so idle equipment
    here is equipment idle beyond it.
  - Chapter 12, "Immaterial assets": "the widespread practice of post-merger 'downsizing' to
    shed excess capacity".
  - Chapter 14: in a merger "no new capacity is created", and, Proposition 3, "Mergers and
    acquisitions alleviate the problem whereas greenfield aggravates it."

FIGURES

  - `wear`, 0.08. The depreciation of private nonresidential fixed assets at current cost,
    divided by the net stock at the end of the year before (Bureau of Economic Analysis, fixed
    assets, 1951 to 2019): median 0.081, all years between 0.064 and 0.092, 0.072 before 1980 and
    0.086 after it. That idle equipment wears out at the rate of all equipment is this model's
    own choice.
  - The use of equipment is a test, not a setting. Federal Reserve capacity use in manufacturing
    (release G.17, 1948 to 2025) averaged 79.8 per cent. Divided by that mean, it was 1.14 at its
    highest (1966) and 0.82 at its lowest (2009).
  - The cost of equipping a job that equipment did not hold is the sales module's `job_cost`,
    1.6 years of the wage. That is the equipment behind a job in US data, divided by the income
    that the model's wage bill represents.

RULES MADE FOR THIS MODEL

The book gives no rule for these:

  - Equipment is counted in jobs.
  - A run starts with no idle equipment.
  - Idle equipment is not replaced.
  - The equipment of a closed firm is lost. It is not sold to the firms that take on its buyers.
  - People hired by any module other than the privatisation module need equipment like any others.
  - An order that nobody paid for is carried in full to the next year.
  - A firm keeps the people whose equipment owners did not pay for, and nothing limits how far
    above the standard it works the equipment it has.
  - Equipment bought for cuts wears out at the rate of all equipment and is not replaced.
"""
import numpy as np
from core import Publish, SetAttribute
from modules.costcutting import CUT

PLANT = "plant in place"     # each firm's equipment, in the jobs it holds at the standard use, if every order last year was paid for
ORDERED = "plant ordered"    # each firm's order of equipment last year, in jobs. The sales module says what part was not paid for
DEEP = "plant for cuts"      # each firm's equipment bought for cost cuts, in jobs of standard equipment, if every order last year was paid for
DEEP_ORDERED = "plant for cuts ordered"   # each firm's order of equipment for cuts last year, in jobs of standard equipment
# Each firm's employees in the year that the module last counted its equipment, with the public employees who arrived
# with their equipment. The module reads it the next year, when it knows what part of that year's order was paid for.
EMPLOYED = "employees when equipment was counted"
SPLIT = (PLANT, ORDERED, DEEP, DEEP_ORDERED, EMPLOYED)   # the attributes that a part of a firm takes with it when it is sold
# The jobs of each firm's order last year, and of its equipment for cuts, that nobody paid for. The sales module sets
# them when it keeps an account for each firm. Without them every firm's order loses the same part (`plant_unpaid`).
UNPAID = "plant ordered not paid for"
UNPAID_CUTS = "plant for cuts ordered not paid for"


def _unpaid(L, name, ordered):
    """The part of last year's order that nobody paid for, firm by firm, in jobs."""
    if name in L.extra:
        return L.extra[name]
    unpaid = float(L.accounts.get("plant_unpaid", 0.0))
    return unpaid * L.extra[ordered] if unpaid > 0 else None


def plant_held(L):
    """Each firm's equipment, in jobs, less the part of last year's order that owners had no money for.
    None without the capacity module."""
    held = L.extra.get(PLANT)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID, ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_held(L):
    """Each firm's equipment bought for cost cuts, in jobs of standard equipment, less the part of last year's order that
    owners had no money for. None without the capacity module."""
    held = L.extra.get(DEEP)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID_CUTS, DEEP_ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_ordered(L):
    """Each firm's order of equipment for cost cuts this year, in jobs of standard equipment: the equipment for last year's cut
    (cost cutting module), and the part of last year's order that owners had no money for. None without the
    capacity module."""
    if DEEP not in L.extra:
        return None
    cut = L.extra.get(CUT)
    order = np.zeros(len(L)) if cut is None else cut.copy()
    unpaid = _unpaid(L, UNPAID_CUTS, DEEP_ORDERED)
    return order if unpaid is None else order + unpaid


class Capacity:
    name = "capacity"
    reads = ()                    # it also reads privatisation_jobs and plant_unpaid when the privatisation and sales modules are on,
                                  # and the cost cutting module's record of the equipment for each firm's cut
    supplies = ("plant_use", "idle_part", "places_built", "cuts_part")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "plant_use": ("Use of equipment", "number", "Last year's employees of firms against the jobs that the equipment they had paid for by the end of that year holds at the standard use. Above 1, firms worked their equipment above the standard."),
        "idle_part": ("Idle equipment", "share", "Part of the equipment for jobs paid for by the end of last year that stood idle beyond the standard use last year."),
        "places_built": ("Jobs ordered", "rate", "Jobs that firms order equipment for this year, because their equipment did not hold them, as a part of employees."),
        "cuts_part": ("Equipment for cost cuts", "share", "Part of all paid-for equipment that firms bought to cut their costs."),
    }

    def __init__(self, wear=0.08, top=100):
        self.wear = wear          # part of idle equipment, and of equipment for cuts, that wears out in a year (US fixed assets)
        self.top = top            # the firms that take over public services, as in the privatisation module

    def start(self, L):
        L.add_attribute(PLANT, L.n.copy(), 0.0, adds=True, owner=self.name)
        L.add_attribute(ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(EMPLOYED, L.n.copy(), 0.0, adds=True, owner=self.name)
        return {"plant_use": 1.0, "idle_part": 0.0, "places_built": 0.0, "cuts_part": 0.0}

    def propose(self, L, rng):
        held, n = plant_held(L), L.n
        built = np.maximum(n - held, 0.0)            # jobs that equipment does not hold: this year's order
        idle = np.maximum(held - n, 0.0)
        plant = n + idle * (1.0 - self.wear)
        # Public employees whom firms take over this year (privatisation module) arrive with their equipment, because a
        # takeover creates no new capacity. The module shares them as that module does, by employees times concert.
        arriving = float(L.accounts.get("privatisation_jobs", 0.0))
        employed = n.copy()
        if arriving > 0:
            from modules.privatisation import takers
            weight = takers(L)
            share = arriving * weight / max(float(weight.sum()), 1e-300)
            plant += share
            employed += share
        # The use of equipment and the idle part are last year's. Owners pay for each year's order in the same year
        # (sales module), and only this year does the module learn what part of last year's order they had no money
        # for. So `held` is the equipment paid for by the end of last year, and the module sets it against the people
        # that firms employed in that year. A firm that closed last year is in neither number; a firm founded last
        # year held no equipment and employed nobody when the module counted.
        last = L.extra[EMPLOYED]
        whole = float(held.sum())
        spare = float(np.maximum(held - last, 0.0).sum())
        # Equipment for cost cuts: what was paid for wears out, and the module counts this year's order as built.
        cuts, ordered = cuts_held(L), cuts_ordered(L)
        deep = cuts * (1.0 - self.wear) + ordered
        everything = whole + float(cuts.sum())
        return [SetAttribute(PLANT, plant, self.name), SetAttribute(ORDERED, built, self.name),
                SetAttribute(DEEP, deep, self.name), SetAttribute(DEEP_ORDERED, ordered, self.name),
                SetAttribute(EMPLOYED, employed, self.name),
                Publish("plant_use", float(last.sum() / whole) if whole > 0 else 1.0, self.name),
                Publish("idle_part", spare / whole if whole > 0 else 0.0, self.name),
                Publish("places_built", float(built.sum() / max(n.sum(), 1e-300)), self.name),
                Publish("cuts_part", float(cuts.sum() / everything) if everything > 0 else 0.0, self.name)]
