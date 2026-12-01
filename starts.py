"""Three ways to start a run.

- stated: conditions set in the model's code, and firm sizes drawn from the Census table of US
  employer firms in 1978, the first year of the table. Years are counted from 0. With draws on,
  each seed takes the unemployment, the growth of the working population and the part of employees
  in a union of one year picked at random from the US data of 1950 to 2025.
- 1950: the conditions of the United States in 1950, from the files in data/. The Census table
  starts in 1978, so the firm sizes are those of 1978.
- present: the conditions of the United States in the last five years of data, from data/.

A start from 1950 or the present takes only the first year from US data. The modules make every
later year.

A start sets these conditions of the first year:
- how many people are out of work
- how fast the working population grows
- how many employees are in a union
- how firms differ in size
- how much more the federal government taxed corporate profits than wages (the law of the
  redistribution module).

A start does not set results, such as the capitalist share of income, differential capitalization
and the pace of mergers. `compare` gives the US figures that a run's first year can be checked against.
"""
import csv
from pathlib import Path
import numpy as np
from core import Ledger
import industries as ind_table
from modules.sabotage import Sabotage

DATA = Path(__file__).resolve().parent / "data"
COUNT = 300_000      # firms in a run unless the run says otherwise
NAMES = ("stated", "1950", "present")
PRESENT = range(2021, 2026)   # the last five years of data
SIZES_YEAR = 2023             # the last year of the Census table of firm sizes
SIZES_FIRST = 1978            # the first year of the Census table of firm sizes: the sizes of the stated start. Size is a
                              # result of power over a run, so the stated start takes the earliest year of data. The
                              # largest 1 per cent of US firms then employed 0.554 of employees, against 0.609 in 2023
TAXES_PRESENT = range(2013, 2018)   # the last five years of the federal tax on corporate income in data/federal_tax_rates.csv
LEAST_INDUSTRIES = 40         # fewest industries in a run, so that real NAICS sectors hold several industries each


def series(name, column):
    """One column of a file in data/, as {year: value}, leaving out blank cells."""
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return {int(row["year"]): float(row[column]) for row in csv.DictReader(f) if row[column] != ""}


def organised():
    """Union members as a part of wage and salary workers: Mayer (2004) to 1981, the BLS from 1983."""
    mayer = series("union_membership", "pct_wage_salary_mayer")
    bls = series("union_membership", "pct_wage_salary_bls")
    return {**{y: v for y, v in mayer.items() if y < 1983}, **bls}


def us_conditions():
    """Unemployment, growth of the labour force, union share and idle capacity above standard use, by year, as parts of 1."""
    u = series("unemployment", "unemployment_pct")
    g = series("labour_force", "growth_pct")
    o = organised()
    cap = series("capacity_utilisation", "manufacturing_utilisation_pct")
    mean_cap = float(np.mean(list(cap.values())))
    return {y: {"unemployment": u[y] / 100, "growth": g[y] / 100, "organised": o[y] / 100,
                "idle": max(1.0 - cap[y] / mean_cap, 0.0)}
            for y in sorted(set(u) & set(g) & set(o) & set(cap)) if y >= 1950}


def size_classes(year=SIZES_YEAR):
    """The Census table of employer firms by size for one year: (lowest, highest or None, firms, employees)."""
    out = []
    with open(DATA / "firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if int(row["year"]) != year:
                continue
            band = row["employees_per_firm"]
            lo, hi = (int(band[:-1]), None) if band.endswith("+") else map(int, band.split(" to "))
            out.append((lo, hi, int(row["firms"]), int(row["employees"])))
    return out


def census_sizes(rng, count, year=SIZES_YEAR):
    """Employees of `count` firms drawn with the spread of sizes of US employer firms in one year.

    The US firms of that year are ranked by size and cut into `count` slices with equal numbers of
    firms. Each firm of the run is drawn from one slice, at a random point inside it, so that every
    part of the ranking has its share of the run's firms at any number of firms. A slice falls in a
    Census size class. Inside a class of fixed bounds, sizes are even on a log scale between them.
    Inside the open top class, they follow a Pareto curve whose mean is that class's employees for
    each firm. The firms are then put in a random order.

    A draw of each firm's class at random, with no slices, gives a small run too much or too little of
    the few largest firms. For 1978 and 12 seeds: from 30,000 firms the largest 1 per cent employ 0.50
    to 0.74 of employees and the Gini index of employees is 0.81 to 0.90; with slices, 0.55 to 0.59
    and 0.83 to 0.85. The Census table gives 0.554 and 0.842. A share of the largest part of the firms
    of a run is the same at any number of firms. A share of a count of firms, such as the 100 largest,
    is not: they employ 0.46 of employees from 30,000 firms and 0.27 from 300,000."""
    classes = size_classes(year)
    firms = np.array([c[2] for c in classes], float)
    edges = np.concatenate([[0.0], np.cumsum(firms) / firms.sum()])
    rank = (np.arange(count) + rng.random(count)) / count     # one point in each slice of the ranking
    which = np.clip(np.searchsorted(edges, rank, side="right") - 1, 0, len(classes) - 1)
    inside = (rank - edges[which]) / (edges[which + 1] - edges[which])
    sizes = np.empty(count)
    for i, (lo, hi, n, e) in enumerate(classes):
        here = which == i
        if hi is not None:
            sizes[here] = np.exp(np.log(lo) + inside[here] * (np.log(hi + 1) - np.log(lo)))
        else:
            mean = e / n
            shape = mean / (mean - lo)       # a Pareto curve from `lo` with this mean
            sizes[here] = lo * (1 - inside[here]) ** (-1 / shape)
    rng.shuffle(sizes)
    return sizes


def firms_per_industry():
    """The median number of firms in a six-digit US industry: 1,189 of the 899 industries of the 2022 Economic
    Census (data/concentration_industries_2022.csv). Half of the industries have fewer firms and half more; the
    10th and 90th percentiles are 108 and 16,927."""
    with open(DATA / "concentration_industries_2022.csv", newline="", encoding="utf-8") as f:
        return float(np.median([float(r["firms"]) for r in csv.DictReader(f)]))


def industries_for(count, least=LEAST_INDUSTRIES):
    """How many industries a run of `count` firms has: as many as give each industry the firms of the median US
    industry (firms_per_industry), and at least `least` (40).

    A firm's share of its industry gives it power (core.concert_of), so the number of firms in an industry must not
    depend on how many firms a run has. With a fixed number of industries a larger run has more firms in each, each
    firm holds less of its industry, and the run's results change. In US data concentration falls as an industry has
    more firms: the 4 largest firms hold 0.70 of sales in industries of under 100 firms and 0.15 in industries of
    10,000 or more (2022 Economic Census). At least 40 industries are kept so that the main NAICS sectors hold more
    than one industry each (the book's envelopes run from the industry to the sector to the nation): 750 firms in
    each from 30,000 firms, 84 industries from 100,000, and 252 from 300,000."""
    return max(least, int(round(count / firms_per_industry())))


def taxed_excess(years):
    """How much more of corporate profits the federal government took in tax than of the compensation of
    employees, as a part of 1: the mean of the given years."""
    with open(DATA / "federal_tax_rates.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if int(r["year"]) in years]
    if len(rows) != len(years):
        raise ValueError(f"data/federal_tax_rates.csv has no figure for some of the years {years[0]} to {years[-1]}.")
    return float(np.mean([float(r["excess_points"]) for r in rows])) / 100


def conditions(name="stated", seed=0, draws=False):
    """The conditions of a start, as a dict. `year` is the label of the starting year (0 for stated)."""
    if name not in NAMES:
        raise ValueError(f"No start is called '{name}'. The starts are {', '.join(NAMES)}.")
    sab = Sabotage()
    if name == "stated":
        c = {"name": name, "year": 0, "unemployment": sab.labour_holds_at, "growth": 0.017,
             "organised": None, "idle": None, "taxed_excess": None, "sizes": SIZES_FIRST, "drawn_from": None}
        if draws:
            us = us_conditions()
            year = sorted(us)[np.random.default_rng([seed, 57]).integers(len(us))]
            c.update(us[year], drawn_from=year)
        return c
    us = us_conditions()
    if name == "1950":
        return {"name": name, "year": 1950, **us[1950], "taxed_excess": taxed_excess(range(1950, 1951)),
                "sizes": SIZES_FIRST, "drawn_from": None}
    mean = {k: float(np.mean([us[y][k] for y in PRESENT])) for k in ("unemployment", "growth", "organised")}
    cap = series("capacity_utilisation", "manufacturing_utilisation_pct")
    mean_cap = float(np.mean(list(cap.values())))
    pres_cap = float(np.mean([cap[y] for y in PRESENT]))
    mean["idle"] = max(1.0 - pres_cap / mean_cap, 0.0)
    return {"name": name, "year": PRESENT[-1], **mean, "taxed_excess": taxed_excess(TAXES_PRESENT),
            "sizes": SIZES_YEAR, "drawn_from": None}


def starting_ledger(seed=0, count=None, industries=None, sectors=None, start=None):
    """The list of firms and the figures they share in the first year. `start` is a dict from `conditions`.
    `industries` is industries_for(count) unless given; each industry takes its BEA code, name and real NAICS sector
    from `industries.table` (unless `sectors` is passed explicitly as an integer for a card-dealt comparison)."""
    count = count or COUNT
    industries = industries or industries_for(count)
    start = start or conditions()
    rng = np.random.default_rng(seed)
    employees = census_sizes(rng, count, start["sizes"])
    ind = rng.integers(0, industries, count)
    tab = ind_table.table(industries)
    arms = ind_table.draw_arms(tab, ind, np.random.default_rng([seed, 117]))
    sab = Sabotage()
    shared = {"workforce": employees.sum() / (1 - start["unemployment"]),
              "workforce_growth": start["growth"], "hiring_growth": start["growth"],
              "perm_sector": 0.0, "perm_nation": 0.0,
              "us_employee": 1.0}         # the sizes are counts of Census employees (greenfield.us_employee)
    sector_of = np.arange(industries) % int(sectors) if sectors is not None else tab.sector_of
    return Ledger(employees=employees, epe=sab.normal_markup, risk=2.0,
                  industry=ind, sector_of_industry=sector_of, industries=tab, arms=arms, shared=shared)


def law_strength(excess, full_rate):
    """The strength of the law of redistribution that taxes firms' earnings at `excess` more than wages.

    The law taxes earnings at full_rate times its strength, so the strength is excess ÷ full_rate. Where
    wages paid the higher rate, the excess is below 0 and there is no such law: the strength is 0."""
    if full_rate <= 0:
        return 0.0
    s = max(excess, 0.0) / full_rate
    if s > 1:
        raise ValueError(f"The start taxes earnings {excess:.3f} more than wages, above the redistribution "
                         f"module's full_rate of {full_rate}. A law cannot be stronger than 1.")
    return s


def apply(start, modules):
    """Set the module settings that a start fixes. The labour module starts from the part of employees in
    a union. The redistribution module starts with the law that matches the start's federal taxes."""
    for m in modules:
        name = getattr(m, "name", None)
        if name == "labour" and start.get("organised") is not None:
            m.start_level = start["organised"]
        if name == "capacity" and start.get("idle") is not None:
            m.start_idle = start["idle"]
        if name == "redistribution" and start.get("taxed_excess") is not None:
            m.strength = law_strength(start["taxed_excess"], m.full_rate)


def compare(start):
    """US figures for the starting year, to check a run's first year against. The run produces these."""
    if start["name"] == "stated":
        return {}
    share = series("capitalist_share", "capitalist_share_pct")
    profit = series("dominant_capital", "diff_net_profit_top100_vs_all")
    years = [1950] if start["name"] == "1950" else list(PRESENT)
    got = lambda s: [s[y] for y in years if y in s]
    corporations = series("corporations", "corporations")
    part = series("dominant_capital", "profit_share_top100_pct_5y")
    out = {"capitalist share of income": float(np.mean(got(share))) / 100}
    if start["name"] == "1950":
        out["corporations"] = corporations[1950]
        out["net profit of the 100 largest against the average corporation"] = profit[1950]
        out["part of all profit earned by the 100 largest (1954, the first year)"] = part[min(part)] / 100
    else:
        five = series("dominant_capital", "diff_net_profit_top100_vs_all_5y")
        out["corporations"] = corporations[max(corporations)]
        out["net profit of the 100 largest against the average corporation"] = five[max(five)]
        out["part of all profit earned by the 100 largest"] = part[max(part)] / 100
    return out
