"""Module 12: plant that stands idle.

THE RULE IN PLAIN WORDS

Each firm holds plant for a number of jobs: the people it can employ at the use of its plant that
business takes as standard. At the start of a run every firm holds plant for the people it employs.

  1. A firm that employs more people than its plant holds has built the difference. A firm that
     employs fewer has plant standing idle beyond the standard.
  2. Idle plant wears out and is not replaced (`wear`). Plant in use is kept up: firms pay for
     its replacement in their prices and buy it from other firms (the sales module, part 5a).
  3. When a firm buys another, it takes over the other's plant, idle or not. When a firm closes,
     its plant leaves with it, as the sabotage module counts the capacity of a closed firm as
     capacity that left its industry. A new firm builds all of its plant. Public employees whom
     the top 100 take over (privatisation module) arrive with their plant.
  4. The sales module, when this module is on, counts as building only the jobs that plant did
     not already hold. A firm that takes people back on into idle plant buys no equipment.
  5. Each year a firm orders plant for the jobs its plant does not hold. The module counts the
     plant as built, and keeps the order. The sales module says, firm by firm, how much of each
     order nobody paid for. The next year the module takes that much off the firm's plant, so those
     jobs are ordered again. Plant is counted only when it is paid for. With the sales module's
     account for all firms as one, every order loses the same part (`plant_unpaid`).
  6. A firm that cut its costs last year orders the plant that goes with the cut (cost cutting
     module). This module keeps that plant apart from the plant for jobs, in jobs of standard
     plant, and keeps the order. Owners buy it with the plant for jobs, and the part they had no
     money for stays on order, in the same way. Plant bought for cuts wears out at `wear` and is
     not replaced, because prices carry the replacement of standard plant only. It holds no jobs.

The module publishes the part of all plant that stands idle beyond the standard, the jobs
ordered in the year as a part of employees, and the part of all plant that firms bought for
cuts. It changes no term of any firm other than its own record of plant and of orders.

WHAT IT RESTS ON

  - Chapter 12, "The pace of industry": "business can tolerate neither full-capacity
    utilization nor maximum growth". "In sum": owners limit industry "by pricing products
    toward earning a target rate of return at some standard capacity utilization". An endnote
    of the chapter: conventional measures "usually estimate normal utilization to be in the
    70–90 per cent range". The plant of this module is counted at that standard, so idle plant
    here is plant idle beyond it.
  - Chapter 12, "Immaterial assets": "the widespread practice of post-merger 'downsizing' to
    shed excess capacity".
  - Chapter 14: in a merger "no new capacity is created", and, Proposition 3, "Mergers and
    acquisitions alleviate the problem whereas greenfield aggravates it."

FIGURES

  - `wear`, 0.08. The depreciation of private nonresidential fixed assets at current cost,
    divided by the net stock at the end of the year before (Bureau of Economic Analysis, fixed
    assets, 1951 to 2019): median 0.081, all years between 0.064 and 0.092, 0.072 before 1980 and
    0.086 after it. That idle plant wears at the rate of all plant is our own reading.
  - The cost of equipping a job that plant did not hold stays the sales module's `job_cost`, 1.6
    years of the wage: the plant behind a job in the record, against the income that the model's
    wage bill stands for.

WHAT IS ADDED

That plant is counted in jobs; that a run starts with no idle plant; that idle plant is not
replaced; that the plant of a closed firm is lost and not sold to the firms that take on its
buyers; that people hired by any module other than the privatisation module need plant like
any others; that an order that was not paid for is carried in full to the next year; that plant bought for cuts wears at the rate of all
plant and is not replaced.
"""
import numpy as np
from core import Publish, SetAttribute, top_positions
from modules.costcutting import CUT

PLANT = "plant in place"     # each firm's plant, in the jobs it holds at the standard use, if every order last year was paid for
ORDERED = "plant ordered"    # each firm's order of plant last year, in jobs; the sales module says what part was not paid for
DEEP = "plant for cuts"      # each firm's plant bought for cost cuts, in jobs of standard plant, if every order last year was paid for
DEEP_ORDERED = "plant for cuts ordered"   # each firm's order of plant for cuts last year, in jobs of standard plant
SPLIT = (PLANT, ORDERED, DEEP, DEEP_ORDERED)   # the attributes that a part of a firm takes with it when it is sold
# With the sales module's account firm by firm, the jobs of each firm's order last year, and the plant for cuts, that
# nobody paid for. The sales module sets them; without them every firm's order loses the same part (`plant_unpaid`).
UNPAID = "plant ordered not paid for"
UNPAID_CUTS = "plant for cuts ordered not paid for"


def _unpaid(L, name, ordered):
    """The part of last year's order that nobody paid for, firm by firm, in jobs."""
    if name in L.extra:
        return L.extra[name]
    unpaid = float(L.accounts.get("plant_unpaid", 0.0))
    return unpaid * L.extra[ordered] if unpaid > 0 else None


def plant_held(L):
    """Each firm's plant, in jobs, less the part of last year's order that owners had no money for.
    None without the capacity module."""
    held = L.extra.get(PLANT)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID, ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_held(L):
    """Each firm's plant bought for cost cuts, in jobs of standard plant, less the part of last year's order that
    owners had no money for. None without the capacity module."""
    held = L.extra.get(DEEP)
    if held is None:
        return None
    unpaid = _unpaid(L, UNPAID_CUTS, DEEP_ORDERED)
    return held if unpaid is None else held - unpaid


def cuts_ordered(L):
    """Each firm's order of plant for cost cuts this year, in jobs of standard plant: the plant for last year's cut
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
                                  # and the cost cutting module's record of the plant for each firm's cut
    supplies = ("idle_part", "places_built", "cuts_part")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "idle_part": ("Idle plant", "share", "Part of all plant that stands idle beyond the standard use."),
        "places_built": ("Jobs ordered", "rate", "Jobs that plant did not hold, for which firms order plant this year, as a part of employees."),
        "cuts_part": ("Plant for cost cuts", "share", "Part of all plant that firms bought to cut their costs."),
    }

    def __init__(self, wear=0.08, top=100):
        self.wear = wear          # part of idle plant, and of plant for cuts, that wears out in a year (fixed assets of the United States)
        self.top = top            # the firms that take over public services, as in the privatisation module

    def start(self, L):
        L.add_attribute(PLANT, L.n.copy(), 0.0, adds=True, owner=self.name)
        L.add_attribute(ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(DEEP_ORDERED, 0.0, 0.0, adds=True, owner=self.name)
        return {"idle_part": 0.0, "places_built": 0.0, "cuts_part": 0.0}

    def propose(self, L, rng):
        held, n = plant_held(L), L.n
        built = np.maximum(n - held, 0.0)            # jobs that plant does not hold: the order of this year
        idle = np.maximum(held - n, 0.0)
        plant = n + idle * (1.0 - self.wear)
        # Public employees whom the top 100 take over this year (privatisation module) arrive with their plant:
        # a takeover creates no new capacity. The module adds them to the top 100 in proportion to employees.
        arriving = float(L.accounts.get("privatisation_jobs", 0.0))
        if arriving > 0:
            top = top_positions(L.cap(), np.arange(len(L)), self.top)
            plant[top] += arriving * n[top] / max(float(n[top].sum()), 1e-300)
        whole = float(np.maximum(held, n).sum())
        # Plant for cost cuts: what was paid for wears out, and this year's order is counted as built.
        cuts, ordered = cuts_held(L), cuts_ordered(L)
        deep = cuts * (1.0 - self.wear) + ordered
        everything = whole + float(cuts.sum())
        return [SetAttribute(PLANT, plant, self.name), SetAttribute(ORDERED, built, self.name),
                SetAttribute(DEEP, deep, self.name), SetAttribute(DEEP_ORDERED, ordered, self.name),
                Publish("idle_part", float(idle.sum() / whole) if whole > 0 else 0.0, self.name),
                Publish("places_built", float(built.sum() / max(n.sum(), 1e-300)), self.name),
                Publish("cuts_part", float(cuts.sum() / everything) if everything > 0 else 0.0, self.name)]
