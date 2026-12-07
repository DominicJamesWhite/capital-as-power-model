"""Three ways to start a run.

- stated: conditions set in the model's code, and firm sizes drawn from the Census table of US
  employer firms in 1978, the first year of the table. Years are counted from 0. With draws on,
  each seed takes the unemployment, the growth of the working population, the part of employees
  in a union and the idle equipment of one year picked at random from the US data of 1950 to 2025.
- 1950: the conditions, stocks, institutional boundaries and pre-1950 rolling histories of the
  United States in 1950, from the files in data/. Firm sizes come from the Social Security
  Administration's count of employer firms in the first quarter of 1949 (the nearest year with
  data), and firm ages from 1988 (the first Census year in which ages 0 to 10 are uncensored).
- present: the conditions, stocks, institutional boundaries and pre-2026 rolling histories of the
  United States in the last five years of data (2021 to 2025, starting step 1 in 2026), from data/.

A start from 1950 or the present takes only the opening state and pre-start rolling histories from
US data. The modules make every later year.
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
AGES_FIRST = 1988             # the first Census BDS year in which firm ages 0 to 10 are uncensored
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


def census_ages(employees, year=SIZES_YEAR, seed=0):
    """Draw opening firm ages (in years) conditioned on employee size class from data/firm_ages.csv."""
    bands = {}
    with open(DATA / "firm_ages.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if int(row["year"]) != year or row["firms"] == "":
                continue
            sband = row["employees_per_firm"]
            lo_s, hi_s = (int(sband[:-1]), None) if sband.endswith("+") else map(int, sband.split(" to "))
            fage = row["firm_age"]
            if fage == "Left Censored":
                lo_a, hi_a = (11, 35) if year <= 1990 else (46, 65)
            elif fage.endswith("+"):
                lo_a, hi_a = int(fage[:-1]), int(fage[:-1]) + 19
            elif " to " in fage:
                lo_a, hi_a = map(int, fage.split(" to "))
            else:
                lo_a = hi_a = int(fage)
            bands.setdefault((lo_s, hi_s), []).append((lo_a, hi_a, float(row["firms"])))
    rng = np.random.default_rng([seed, 6103, year])
    n = np.asarray(employees, dtype=float)
    ages = np.zeros(n.size, dtype=float)
    for (lo_s, hi_s), age_list in bands.items():
        mask = (n >= lo_s) if hi_s is None else ((n >= lo_s) & (n < hi_s + 1))
        if not mask.any():
            continue
        counts = np.array([a[2] for a in age_list], dtype=float)
        probs = counts / max(counts.sum(), 1e-12)
        picks = rng.choice(len(age_list), size=int(mask.sum()), p=probs)
        out_m = np.empty(int(mask.sum()), dtype=float)
        for idx, (lo_a, hi_a, _) in enumerate(age_list):
            sel = picks == idx
            if sel.any():
                out_m[sel] = float(lo_a) if lo_a == hi_a else rng.integers(lo_a, hi_a + 1, size=int(sel.sum())).astype(float)
        ages[mask] = out_m
    return ages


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
    """How much more of corporate profits the federal government took in tax than it took of employee
    compensation in non-payroll personal taxes, as a part of 1: the mean of the given years. Federal
    social-insurance payroll taxes (`FRSI`), which fund retirement and social-insurance benefits paid back
    to wage earners, are left out."""
    with open(DATA / "federal_tax_rates.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if int(r["year"]) in years]
    if len(rows) != len(years):
        raise ValueError(f"data/federal_tax_rates.csv has no figure for some of the years {years[0]} to {years[-1]}.")
    return float(np.mean([float(r["excess_ex_payroll_points"]) for r in rows])) / 100


def _mean_series(table, col, years, scale=1.0):
    s = series(table, col)
    vals = [s[y] for y in years if y in s]
    return float(np.mean(vals)) * scale


def _buy_to_build_series():
    """Merged historical buy-to-build series (as parts of 1) from data/mergers.csv, extended to 2025 with the latest 5y mean."""
    nb = series("mergers", "buy_to_build_pct_nitzan_bichler")
    fr = series("mergers", "buy_to_build_pct_francis_2018")
    out = {}
    for y in range(1915, 2026):
        if y in fr:
            out[y] = fr[y] / 100.0
        elif y in nb:
            out[y] = nb[y] / 100.0
    last_mean = float(np.mean([out[y] for y in sorted(out)[-5:]]))
    for y in range(max(out) + 1, 2026):
        out[y] = last_mean
    return out


def _resistance_years(end_year, u, infl, kw, btb, span=35):
    """The years before a start for the resistance module to run its rule over (Resistance.replay), as parts of 1:
    inflation, the fall in the real wage kept, unemployment, the part of resistance repressed and merger volume.
    Repression is the force module's `repress` times its level, defence spending over `military_part`, in years with
    defence data (from 1948); earlier years have none. 35 years is long enough for the module's fade of 0.08 to leave
    less than a twentieth of the first year."""
    from inspect import signature
    from modules.force import Force
    params = signature(Force).parameters
    repress, military = params["repress"].default, params["military_part"].default
    defence = series("starting_balances", "defense_spending_pct_ni")
    years = [y for y in range(end_year - span + 1, end_year + 1) if y in u and y in infl and y in kw and (y - 1) in kw]
    return {
        "inflation": [infl[y] / 100.0 for y in years],
        "kept_drop": [max(0.0, 1.0 - kw[y] / kw[y - 1]) for y in years],
        "unemployment": [u[y] / 100.0 for y in years],
        "repression": [repress * min(defence[y] / 100.0 / military, 1.0) if y in defence else 0.0 for y in years],
        "mergers": [btb.get(y, 0.0) * 0.02 for y in years],
    }


def _violence_years(end_year, infl, span=35):
    """The years before a start for the stagflation, regime and nature modules, as parts of 1: consumer price
    inflation, and military force as the force module measures it (defence spending over `military_part`, from 1948;
    None before)."""
    from inspect import signature
    from modules.force import Force
    military = signature(Force).parameters["military_part"].default
    defence = series("starting_balances", "defense_spending_pct_ni")
    years = [y for y in range(end_year - span + 1, end_year + 1) if y in infl]
    return {"years": years, "inflation": [infl[y] / 100.0 for y in years],
            "force": [min(defence[y] / 100.0 / military, 1.0) if y in defence else None for y in years]}


def _rolling_windows(end_year):
    """Pre-start historical trajectories ending at `end_year` for all module rolling windows."""
    u = series("macro_history", "unemployment_pct")
    cpi = series("macro_history", "cpi")
    infl = series("macro_history", "inflation_pct")
    rate = series("macro_history", "long_rate_pct")
    eg = series("macro_history", "employment_growth_pct")
    gy = series("macro_history", "real_gdp_growth_pct")
    tfp = series("macro_history", "tfp_growth_pct")
    sp_p = series("macro_history", "sp500_price")
    sp_e = series("macro_history", "sp500_eps")
    pidx = series("macro_history", "power_index")
    kw = series("macro_history", "kept_real_wage_index")
    mcap = series("macro_history", "market_cap_to_fixed_stock")
    btb = _buy_to_build_series()

    ys_35 = [y for y in range(end_year - 34, end_year + 1) if y in u]
    ys_20 = [y for y in range(end_year - 19, end_year + 1) if y in u]
    ys_15 = [y for y in range(end_year - 14, end_year + 1) if y in eg]
    ys_11 = [y for y in range(end_year - 10, end_year + 1) if y in sp_p]
    ys_10 = [y for y in range(end_year - 9, end_year + 1) if y in kw]
    ys_6 = [y for y in range(end_year - 5, end_year + 1) if y in cpi]

    kw_end = kw[ys_10[-1]]
    rel_wages = [kw[y] / kw_end for y in ys_10]

    # Plant ratios, cap growth, equipment growth, and buy-to-build over trailing 39 years (or 1929..1950 for 1950)
    net_k = series("private_investment", "net_stock_bn")
    ys_plant = [y for y in range(max(1930, end_year - 39), end_year + 1) if y in mcap and y in net_k and (y - 1) in net_k]
    plant_ratios = [mcap[ys_plant[0] - 1]] + [mcap[y] for y in ys_plant]
    g_cap = [float(np.log((mcap[y] * net_k[y]) / (mcap[y - 1] * net_k[y - 1]))) for y in ys_plant]
    g_rec = [float(np.log(net_k[y] / net_k[y - 1])) for y in ys_plant]
    p_btb = [btb[y] for y in ys_plant]

    return {
        "resistance": _resistance_years(end_year, u, infl, kw, btb),
        "violence": _violence_years(end_year, infl),
        "jobless": [u[y] / 100.0 for y in range(end_year - 2, end_year + 1) if y in u],
        "rel_wages": rel_wages,
        "policy": {
            "growth": [eg[y] / 100.0 for y in ys_15],
            "rel_prices": [cpi[y] for y in ys_6],
            "inflations": [infl[y] / 100.0 for y in ys_6[1:]],
            "targets": [rate[y] / 100.0 for y in ys_10],
        },
        "fear": {
            "power_index": [pidx[y] for y in ys_35],
            "sp500_price": [sp_p[y] for y in ys_11],
            "sp500_eps": [sp_e[y] for y in ys_11],
        },
        "sync": {
            "amalgamation": [btb[y] for y in ys_35],
            "unemployment": [u[y] / 100.0 for y in ys_35],
            "inflation": [float(np.log(cpi[y] / cpi[y - 1])) for y in ys_35 if (y - 1) in cpi],
        },
        "plant": {
            "ratios": plant_ratios,
            "growth_cap": g_cap,
            "growth_record": g_rec,
            "buy_build": p_btb,
        },
        "orthodox": {
            "u": [u[y] / 100.0 for y in ys_20],
            "pi": [float(np.log1p(infl[y] / 100.0)) for y in ys_20],
            "du": [(u[y] - u[y - 1]) / 100.0 for y in ys_20],
            "gy": [float(np.log1p(gy[y] / 100.0)) for y in ys_20],
            "dtfp": [tfp[y] / 100.0 for y in ys_20],
        },
        "mergers_history": [btb[y] * 0.02 for y in range(end_year - 20, end_year + 1) if y in btb],
    }


def wage_tax_ratio(years):
    """Federal taxes on employee compensation against federal taxes on corporate profits, as rates: the mean of the
    yearly ratios of the given years in data/federal_tax_rates.csv."""
    with open(DATA / "federal_tax_rates.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if int(r["year"]) in years]
    return float(np.mean([float(r["federal_personal_and_social_insurance_pct_of_compensation"])
                          / float(r["federal_corporate_tax_pct_of_profits"]) for r in rows]))


def tax_cover(years, share, public_debt, coupon, public_employees, defense):
    """The part of the government's first-year spending that its first tax rates cover.

    The government of the model pays interest on the public debt, public pay and military orders. Its spending, as
    a part of national income, is about debt x coupon + defence + public employees x public pay x wage share. The US
    government borrowed `government_borrowed_part` of owners' income (data/kept_and_borrowed.csv), and owners'
    income is about the capitalist share of national income. Where the government ran a surplus, the cover is 1."""
    from inspect import signature
    from modules.privatisation import Privatisation
    public_pay = signature(Privatisation).parameters["public_pay"].default
    borrowed = _mean_series("kept_and_borrowed", "government_borrowed_part", years)
    spending = public_debt * coupon + defense + public_employees * public_pay * (1.0 - share)
    if borrowed <= 0 or spending <= 0:
        return 1.0
    return float(np.clip(1.0 - borrowed * share / spending, 0.0, 1.0))


def top_share(years, column):
    """A part of 1 from data/top_shares.csv: the mean of the given years where the file has them, or else the figure of
    the nearest year it has."""
    s = series("top_shares", column)
    got = [s[y] for y in years if y in s]
    if not got:
        mid = float(np.mean(list(years)))
        got = [s[min(s, key=lambda y: abs(y - mid))]]
    return float(np.mean(got)) / 100


def sizes_year(year):
    """The year of data/firm_sizes.csv a start draws from: `year` if the file has it, or else the nearest year it has
    (1949 for the 1950 start, from the Social Security Administration's count of employers in the first quarter of 1949)."""
    with open(DATA / "firm_sizes.csv", newline="", encoding="utf-8") as f:
        have = {int(r["year"]) for r in csv.DictReader(f)}
    return year if year in have else min(have, key=lambda y: (abs(y - year), y))


def valuation(years, nrr):
    """The risk and hype of every firm at a historical start, from the S&P 500 (data/macro_history.csv).

    Capitalization is earnings x hype / (risk x normal rate), so price over earnings is hype / (risk x normal rate).
    The split: risk prices the earnings of the last ten years, so risk = 1 / (CAPE x normal rate), where CAPE is the
    real price over the mean real earnings of the ten years to that year (Shiller's cyclically adjusted ratio). Risk
    cannot go below 1 (core.py), so where that gives less than 1 it is 1. Hype is the rest: price over earnings x
    risk x normal rate, which is price over earnings divided by CAPE when risk is above 1. Hype below 1 means owners
    expect this year's earnings to fall back (chapter 11, "Decomposition")."""
    p, e = series("macro_history", "sp500_price"), series("macro_history", "sp500_eps")
    cpi = series("macro_history", "cpi")
    pe = float(np.mean([p[y] / e[y] for y in years]))
    cape = float(np.mean([(p[y] / cpi[y]) / np.mean([e[x] / cpi[x] for x in range(y - 9, y + 1)]) for y in years]))
    risk = max(1.0, 1.0 / (cape * nrr))
    return {"price_earnings": pe, "cape": cape, "risk": risk, "hype": pe * risk * nrr}


def _historical_extras(years, end_year, is_1950):
    """Historical balance-sheet stocks, institutional boundaries, demographics and rolling windows from data/."""
    nrr = _mean_series("macro_history", "long_rate_pct", years, 0.01)
    hh_eff_rate = _mean_series("starting_balances", "household_effective_rate_pct", years, 0.01)
    share = _mean_series("capitalist_share", "capitalist_share_pct", years, 0.01)
    debt_ni = _mean_series("starting_balances", "public_debt_pct_ni", years, 0.01)
    coupon = _mean_series("starting_balances", "public_debt_coupon_pct", years, 0.01)
    employees = _mean_series("starting_balances", "government_employees_part_of_lf", years)
    defense = _mean_series("starting_balances", "defense_spending_pct_ni", years, 0.01)
    return {
        **valuation(years, nrr),
        "tax_cover": tax_cover(years, share, debt_ni, coupon, employees, defense),
        "top_pay_share": top_share(years, "top1_pay_share_pct"),
        "rich_cap_share": top_share(years, "top1_equity_share_pct"),
        # 1950 taxed profits above wages; the redistribution module carries that excess, so the rate on wages
        # matches the rate on earnings. From 2013 to 2017 wages paid the higher rate, which only this ratio carries.
        "wage_tax": 1.0 if is_1950 else wage_tax_ratio(TAXES_PRESENT),
        "spread_idle": True,
        "household_mortgage_share": _mean_series("starting_balances", "household_mortgage_share", years),
        "capitalist_share": share,
        "nrr": nrr,
        "perm_sector": 1.0,
        "perm_nation": 0.0 if is_1950 else 1.0,
        "border_open": 0.0 if is_1950 else 0.85,
        "second_conglomerate": 0.0 if is_1950 else 1.0,
        "finance_barrier": 1.0 if is_1950 else 0.0,
        "antitrust_strength": 0.90 if is_1950 else 0.85,
        "antitrust_captured": False if is_1950 else True,
        "labour_law_strength": 0.80 if is_1950 else 0.35,
        "labour_law_captured": False if is_1950 else True,
        "corporate_interest_share": _mean_series("starting_balances", "nfc_interest_share_pct", years, 0.01),
        "opening_public_debt": debt_ni,
        "public_debt_coupon": coupon,
        "treasury_firms": _mean_series("starting_balances", "treasury_firms_share", years),
        "treasury_households": _mean_series("starting_balances", "treasury_households_share", years),
        "treasury_db": _mean_series("starting_balances", "treasury_db_share", years),
        "treasury_dc": _mean_series("starting_balances", "treasury_dc_share", years),
        "equity_db": _mean_series("starting_balances", "equity_db_share", years),
        "equity_dc": _mean_series("starting_balances", "equity_dc_share", years),
        "equity_of": _mean_series("starting_balances", "equity_mutual_share", years),
        "equity_foreign": _mean_series("starting_balances", "equity_foreign_share", years),
        "db_in": 0.0071,
        "db_out": 0.0020 if is_1950 else 0.0168,
        "dc_in": 0.0 if is_1950 else 0.0368,
        "dc_out": 0.0 if is_1950 else 0.0390,
        "household_debt": _mean_series("starting_balances", "household_debt_part_of_other_income", years),
        "household_reach": _mean_series("starting_balances", "household_credit_reach", years),
        "household_rate_multiple": hh_eff_rate / max(nrr, 1e-6),
        "household_repay": 0.06,
        "public_employees": employees,
        "defense_ni": defense,
        "social_security_comp": _mean_series("starting_balances", "social_security_pct_comp", years, 0.01),
        "cohort": "people_1950" if is_1950 else "people_2023",
        "come_of_age": 0.0342 if is_1950 else 0.0259,
        "migration": 0.0020 if is_1950 else 0.0039,
        "outside_workforce": _mean_series("starting_balances", "outside_workforce_ratio", years),
        "policy_established": True,
        "policy_force": 0.25 if is_1950 else 1.0,
        "plant_ratio": _mean_series("starting_balances", "market_cap_to_fixed_stock", years),
        "firm_ages_year": AGES_FIRST if is_1950 else SIZES_YEAR,
        "start_spread": True,
        "start_steady_protections": True,
        "windows": _rolling_windows(end_year),
    }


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
                "sizes": sizes_year(1950), "drawn_from": None, **_historical_extras(range(1950, 1951), 1950, True)}
    mean = {k: float(np.mean([us[y][k] for y in PRESENT])) for k in ("unemployment", "growth", "organised")}
    cap = series("capacity_utilisation", "manufacturing_utilisation_pct")
    mean_cap = float(np.mean(list(cap.values())))
    pres_cap = float(np.mean([cap[y] for y in PRESENT]))
    mean["idle"] = max(1.0 - pres_cap / mean_cap, 0.0)
    return {"name": name, "year": PRESENT[-1], **mean, "taxed_excess": taxed_excess(TAXES_PRESENT),
            "sizes": SIZES_YEAR, "drawn_from": None, **_historical_extras(PRESENT, PRESENT[-1], False)}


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
              "perm_sector": float(start.get("perm_sector", 0.0) or 0.0),
              "perm_nation": float(start.get("perm_nation", 0.0) or 0.0),
              "us_employee": 1.0}         # the sizes are counts of Census employees (greenfield.us_employee)
    if start.get("nrr") is not None:
        shared["nrr"] = float(start["nrr"])
    sector_of = np.arange(industries) % int(sectors) if sectors is not None else tab.sector_of
    epe = sab.normal_markup
    if start.get("capitalist_share") is not None and count > 0:
        # Unconcerted firms start at normal_markup; concerted industry-body firms hold the excess markup implied by
        # the historical capitalist share of income, with no privilege by firm rank.
        probe = Ledger(employees=employees, epe=sab.normal_markup, risk=2.0,
                       industry=ind, sector_of_industry=sector_of, industries=tab, arms=arms, shared=shared)
        if start.get("antitrust_strength") is not None:
            from modules.antitrust import Antitrust
            at_ref = Antitrust()
            c_st = at_ref.captured_cartel_stance if start.get("antitrust_captured") else 1.0
            probe.accounts["antitrust_cartel_enforcement"] = float(start["antitrust_strength"]) * c_st
        member = sab.bodies_formed(probe, 1.0)
        n_ind, held, _ = sab.industry_state(probe, member)
        acts_with = sab.acting_with(probe, n_ind, held, member)
        s = float(start["capitalist_share"])
        want_avg = s / max(1.0 - s, 1e-6)
        lift = np.ones(count)
        if start.get("start_steady_protections"):
            # Protections held at the start raise a covered firm's markup by the protections module's `premium`. The
            # markups are set so that the share with those protections is the share of the data.
            from modules.protections import Protections
            pr = Protections()
            n_j = np.bincount(ind, employees, industries)
            tie = employees / np.maximum(n_j, 1e-300)[ind]
            p_g = np.clip(pr.grant_any + pr.grant_tied * tie, 0.0, 1.0)
            p_l = (1.0 - np.clip(pr.renew * tie, 0.0, 1.0)) / max(pr.term, 1)
            lift = 1.0 + np.where(p_g + p_l > 0, p_g / (p_g + p_l), 0.0) * pr.premium
        weight = float(employees.sum())
        base = float((employees * lift).sum()) * sab.normal_markup / max(weight, 1e-12)
        weighted_c = float((employees * acts_with * lift).sum() / max(weight, 1e-12))
        if weighted_c > 1e-6 and want_avg > base:
            delta = (want_avg - base) / weighted_c
            epe = sab.normal_markup + acts_with * delta
        else:
            epe = want_avg * weight / max(float((employees * lift).sum()), 1e-12)
    return Ledger(employees=employees, epe=epe, risk=float(start.get("risk", 2.0)), hype=float(start.get("hype", 1.0)),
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
    """Set the module settings and pre-start rolling histories that a start fixes."""
    win = start.get("windows") or {}
    for m in modules:
        name = getattr(m, "name", None)
        if name == "sabotage" and win.get("jobless"):
            holds_at = m.labour_holds_at
            u_trail = win["jobless"][-3:]
            gaps = [u - holds_at for u in u_trail]
            levels = [m.share_gain * g if g > 0 else m.labour_gain * g for g in gaps]
            m._seed_standing = float(np.mean(levels))
        if name == "labour":
            if start.get("organised") is not None:
                m.start_level = start["organised"]
            if win.get("rel_wages"):
                m._seed_wages = win["rel_wages"]
            if start.get("labour_law_strength") is not None and any(getattr(x, "name", None) == "labour_law" for x in modules):
                from modules.labour_law import LabourLaw
                ll_ref = LabourLaw(strength=float(start["labour_law_strength"]),
                                   captured=bool(start.get("labour_law_captured", False)))
                m._seed_strike_law = ll_ref._effects(ll_ref.strength)[3]
        if name == "capacity" and start.get("idle") is not None:
            m.start_idle = start["idle"]
            if start.get("spread_idle") is not None:
                m.spread_idle = bool(start["spread_idle"])
        if name in ("public_debt", "privatisation", "force") and start.get("tax_cover") is not None:
            m._opening_tax_cover = float(start["tax_cover"])
            m.wage_tax = float(start["wage_tax"])
        if name == "redistribution" and start.get("taxed_excess") is not None:
            m.strength = law_strength(start["taxed_excess"], m.full_rate)
            if hasattr(m, "law"):
                m.law.strength = m.strength
        if name == "antitrust":
            if start.get("antitrust_strength") is not None:
                m.strength = float(start["antitrust_strength"])
                if hasattr(m, "law"):
                    m.law.strength = m.strength
            if start.get("antitrust_captured") is not None:
                m.captured = bool(start["antitrust_captured"])
        if name == "labour_law":
            if start.get("labour_law_strength") is not None:
                m.strength = float(start["labour_law_strength"])
                if hasattr(m, "law"):
                    m.law.strength = m.strength
            if start.get("labour_law_captured") is not None:
                m.captured = bool(start["labour_law_captured"])
        if name == "debt":
            if start.get("corporate_interest_share") is not None:
                m.share = float(start["corporate_interest_share"])
            if start.get("opening_public_debt") is not None:
                m.opening_public_debt = float(start["opening_public_debt"])
            if win.get("jobless"):
                m._seed_jobless = win["jobless"]
        if name == "public_debt":
            if start.get("treasury_firms") is not None:
                m.firms_part = float(start["treasury_firms"])
            if start.get("treasury_households") is not None:
                m.household_part = float(start["treasury_households"])
            if start.get("public_debt_coupon") is not None:
                m.start_coupon = float(start["public_debt_coupon"])
        if name == "owners" and start.get("equity_of") is not None:
            from modules.owners import DB, DC, OF
            m.start_parts = {DB: float(start["equity_db"]), DC: float(start["equity_dc"]), OF: float(start["equity_of"])}
            m.start_bonds = {DB: float(start["treasury_db"]), DC: float(start["treasury_dc"])}
            m.db_in = float(start["db_in"])
            m.db_out = float(start["db_out"])
            m.dc_in = float(start["dc_in"])
            m.dc_out = float(start["dc_out"])
        if name == "household_debt" and start.get("household_debt") is not None:
            m.start_principal = float(start["household_debt"])
            m.start_reach = float(start["household_reach"])
            m.reach = m.start_reach
            m.rate_multiple = float(start["household_rate_multiple"])
            m.repay = float(start["household_repay"])
            if start.get("household_mortgage_share") is not None:
                m.rollover_share = float(start["household_mortgage_share"])
            if win.get("rel_wages"):
                m._seed_kept = win["rel_wages"]
        if name == "privatisation" and start.get("public_employees") is not None:
            m.start_part = float(start["public_employees"])
        if name == "force" and start.get("defense_ni") is not None:
            mp = max(float(getattr(m, "military_part", 0.10)), 1e-6)
            m.start_level = float(np.clip(start["defense_ni"] / mp, 0.0, 1.0))
        if name == "ages" and start.get("cohort") is not None:
            m.set_cohort(start["cohort"])
            m.come_of_age = float(start["come_of_age"])
            m.migration = float(start["migration"])
            ret_ratio = float(m.people[65 - 20:].sum())
            if ret_ratio > 0 and start.get("social_security_comp") is not None:
                m.benefit = float(start["social_security_comp"]) / ret_ratio
        if name == "proletarianization" and start.get("outside_workforce") is not None:
            m.start_outside = float(start["outside_workforce"])
        if name == "policy_rate" and start.get("policy_established") is not None:
            m.start_established = bool(start["policy_established"])
            m.start_force = float(start["policy_force"])
            if win.get("policy"):
                m._seed_history = win["policy"]
        if name == "second_country":
            if start.get("border_open") is not None:
                m.permeability = float(start["border_open"])
            if start.get("second_conglomerate") is not None:
                m.start_conglomerate = float(start["second_conglomerate"])
                m.conglomerate = m.start_conglomerate
        if name == "cross_border" and start.get("equity_foreign") is not None:
            m.start_foreign_home = float(start["equity_foreign"])
            m.start_foreign_second = float(start["equity_foreign"])
        if name == "barriers" and start.get("finance_barrier") is not None:
            m.start_finance_barrier = float(start["finance_barrier"])
        if name == "failure" and start.get("firm_ages_year") is not None:
            fy = int(start["firm_ages_year"])
            m._seed_ages = lambda L, y=fy: census_ages(L.n, year=y, seed=len(L))
        if name == "hierarchy" and start.get("top_pay_share") is not None:
            m.top_pay_share = float(start["top_pay_share"])
        if name == "owners" and start.get("rich_cap_share") is not None:
            m.rich_cap_share = float(start["rich_cap_share"])
        if name == "cost cutting" and start.get("start_spread") is not None:
            m.start_spread = bool(start["start_spread"])
        if name == "protections" and start.get("start_steady_protections") is not None:
            m.start_steady = bool(start["start_steady_protections"])
        if name == "fear" and win.get("fear"):
            m._seed_history = win["fear"]
        if name == "synchronisation" and win.get("sync"):
            m._seed_history = win["sync"]
        if name == "plant":
            if start.get("plant_ratio") is not None:
                m.start_ratio = float(start["plant_ratio"])
            if win.get("plant"):
                m._seed_history = win["plant"]
        if name == "orthodox" and win.get("orthodox"):
            m._seed_history = win["orthodox"]
        if name == "regime" and win.get("mergers_history"):
            m._seed_lndk = win["mergers_history"]
        if name == "resistance" and win.get("resistance"):
            m._seed_history = win["resistance"]
            past = [x for x in modules if getattr(x, "name", None) == "eruptions"]
            for e in past:                              # eruptions replays its own rule over the replayed resistance
                e._seed_strain = lambda r=m: list(r.past)
        if win.get("violence"):
            # Inflation stands in for the concerted price rise: as an intensity, a part of the stagflation module's max_rise.
            rise = next((float(x.max_rise) for x in modules if getattr(x, "name", None) == "stagflation"), 0.10)
            infl = win["violence"]["inflation"]
            if name == "stagflation":
                m._seed_history = infl
            if name in ("regime", "regime by targets", "regime by lead", "regime by consensus"):
                m._seed_intensity = infl[-1] / rise
            if name == "nature":
                m._seed_history = {"intensity": [x / rise for x in infl], "force": win["violence"]["force"]}


def module_settings(m):
    """The current constructor-setting values on a module `m`, handling the attributes whose names on `m`
    differ from their constructor parameter names."""
    from inspect import signature
    from modules.owners import DB, DC, OF
    name = getattr(m, "name", None)
    aliases = {
        ("labour", "start"): lambda x: x.start_level,
        ("debt", "start"): lambda x: x.share,
        ("second_country", "start_permeability"): lambda x: x.permeability,
        ("owners", "start_db"): lambda x: x.start_parts[DB],
        ("owners", "start_dc"): lambda x: x.start_parts[DC],
        ("owners", "start_of"): lambda x: x.start_parts[OF],
        ("owners", "db_bonds"): lambda x: x.start_bonds[DB],
        ("owners", "dc_bonds"): lambda x: x.start_bonds[DC],
    }
    out = {}
    for p in signature(type(m)).parameters:
        fn = aliases.get((name, p))
        if fn is not None:
            out[p] = fn(m)
        elif hasattr(m, p):
            out[p] = getattr(m, p)
    return out


def _top4_share(sales, groups, count):
    """Median across non-empty groups of the part of `sales` held by the 4 largest firms in each group."""
    shares = []
    for g in range(count):
        s = sales[groups == g]
        tot = float(s.sum())
        if tot > 0:
            top4 = float(np.sort(s)[-4:].sum())
            shares.append(top4 / tot)
    return float(np.median(shares)) if shares else 0.0


def opening_snapshot(L, top=100):
    """Summary of the opening ledger `L` before step 1 runs, used by `first_year_report`."""
    from core import readouts, top_positions
    from modules.failure import AGE
    from modules.sales import REPLACED
    r0 = readouts(L, top)
    A0 = dict(L.accounts)
    E0, K0 = L.earnings(), L.cap()
    top_pos = top_positions(K0, np.arange(len(L)), top)
    wages0 = float(L.wage_bill())
    income0 = wages0 / max(1.0 - r0["capital_share"], 1e-12)
    repl0 = float((L.n * L.shared["wage"] * L.components.get(REPLACED, 0.0)).sum())
    gdp0 = income0 + repl0
    sales0 = L.p * L.n
    ind_count = int(L.ind.max()) + 1 if len(L) else 0
    # Exclude the last 2 sectors when second_country runs so sector concentration is measured on US sectors.
    sec_of_firm = L.sector_of[L.ind]
    sec_total = int(L.sector_of.max()) + 1 if L.sector_of.size else 0
    us_secs = sec_total - 2 if "second_firms" in A0 and sec_total > 2 else sec_total
    us_mask = sec_of_firm < us_secs
    pub_pool = A0.get("public_pool")
    out_pop = A0.get("outside_population")
    return {
        "firms": len(L),
        "mean_employees": float(L.n.mean()) if len(L) else 0.0,
        "employees_top_percent": float(r0["employees_top_percent"]),
        "age_10_or_less": float((L.extra[AGE] <= 10).mean()) if AGE in L.extra else None,
        "ind_top4": _top4_share(sales0, L.ind, ind_count),
        "sec_top4": _top4_share(sales0[us_mask], sec_of_firm[us_mask], us_secs),
        "unemployment": float(r0["unemployment"]),
        "workforce_growth": float(L.shared["workforce_growth"]),
        "organised": float(A0["labour_organisation"]) if "labour_organisation" in A0 else None,
        "retired_ratio": float(A0["retired_ratio"]) if "retired_ratio" in A0 else None,
        "plant_use": float(A0.get("plant_use", 1.0)),
        "capital_share": float(r0["capital_share"]),
        "dk": float(r0["dk"]),
        "diff_profit": float(E0[top_pos].mean() / E0.mean()) if E0.mean() > 0 else 0.0,
        "profit_share_top100": float(E0[top_pos].sum() / E0.sum()) if E0.sum() > 0 else 0.0,
        "tax_excess": float(A0["redistribution_rate"]) if A0.get("redistribution_rate", 0.0) > 0 else None,
        "redistribution_rate": float(A0.get("redistribution_rate", 0.0)),
        "public_debt_gdp": float(A0["government_debt"]) / gdp0 if "government_debt" in A0 and gdp0 > 0 else None,
        "corporate_debt_gdp": float(A0["corporate_debt"]) / gdp0 if "corporate_debt" in A0 and gdp0 > 0 else None,
        "interest_share": float(A0["interest_share"]) if "interest_share" in A0 else None,
        "public_debt_ni": float(A0["government_debt"]) / income0 if "government_debt" in A0 and income0 > 0 else None,
        "public_debt_coupon": float(A0["public_debt_coupon"]) if "public_debt_coupon" in A0 else None,
        "household_debt": float(A0["household_debt_principal"]) / wages0 if "household_debt_principal" in A0 and wages0 > 0 else None,
        "public_employees": float(pub_pool / max(1.0 - pub_pool, 1e-12)) if pub_pool is not None else None,
        "defense_ni": float(A0["force"] * 0.10) if "force" in A0 else None,
        "funds_equity": float(A0["owners_indirect"]) if "owners_indirect" in A0 else None,
        "foreign_equity": float(A0["cb_foreign_share"]) if "cb_foreign_share" in A0 else None,
        "outside_workforce": float(out_pop / max(1.0 - out_pop, 1e-12)) if out_pop is not None else None,
        "nrr": float(L.shared["nrr"]),
        "pe": float(K0.sum() / E0.sum()) if E0.sum() > 0 else 0.0,
        "price_level": float(r0["price_level"]),
        "power_index_100": float(A0["power_index_100"]) if "power_index_100" in A0 else None,
        "top_pay_share": float(A0["hierarchy_top_percent_share"]) if "hierarchy_top_percent_share" in A0 else None,
        "rich_cap_share": float(A0["owners_top_percent_cap"]) if "owners_top_percent_cap" in A0 else None,
    }


def _age_10_share(year):
    young = total = 0.0
    with open(DATA / "firm_ages.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["year"]) != year or r["firms"] == "":
                continue
            n = float(r["firms"])
            total += n
            fa = r["firm_age"]
            if fa != "Left Censored" and not fa.endswith("+"):
                hi = int(fa.split(" to ")[-1])
                if hi <= 10:
                    young += n
    return young / max(total, 1.0)


def _median_top4(table):
    with open(DATA / f"{table}.csv", newline="", encoding="utf-8") as f:
        return float(np.median([float(r["top4_pct"]) for r in csv.DictReader(f)])) / 100.0


def _retired_share(cohort_col):
    with open(DATA / "ages.csv", newline="", encoding="utf-8") as f:
        return sum(float(r[cohort_col]) for r in csv.DictReader(f) if int(r["age"]) >= 65)


def _new_firm_mean(year):
    firms = emp = 0
    with open(DATA / "new_firm_sizes.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if int(r["year"]) == year and r["firms"] and r["employees"]:
                firms += int(r["firms"])
                emp += int(r["employees"])
    return emp / max(firms, 1)


def _final_use_consumer_share():
    c = p = g = 0.0
    with open(DATA / "final_uses_by_industry.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            c += float(r["consumption"])
            p += float(r["plant"])
            g += float(r["government"])
    return c / max(c + p + g, 1.0)


def first_year_report(start, opening, history=()):
    """Rows comparing the model's opening state and first-year flows with every CSV series in data/.

    `opening` is a dict from `opening_snapshot(L0)` (or a `Ledger` `L0` itself). `history` is `m.history`.
    Each row is a dict with keys: `kind` ('opening' or 'flow'), `file`, `label`, `unit` ('share', 'count' or
    'decimal'), `set_by_start` (bool), `model` (float or None), `data` (float), and `when` (str note when the
    data year differs from the start's year)."""
    import scorecard
    from core import Ledger
    from modules.greenfield import census_new_firms
    if start["name"] == "stated":
        return []
    if isinstance(opening, Ledger):
        opening = opening_snapshot(opening)
    is_1950 = start["name"] == "1950"
    years = [1950] if is_1950 else list(PRESENT)

    corporations = series("corporations", "corporations")
    corp_y = 1950 if is_1950 else max(corporations)
    s_year = start["sizes"]
    s_classes = size_classes(s_year)
    s_firms = sum(c[2] for c in s_classes)
    s_emp = sum(c[3] for c in s_classes)
    age_y = start["firm_ages_year"]

    cap_series = series("dominant_capital", "diff_capitalization_top100_vs_listed")
    cap_years = [1950] if is_1950 else sorted(cap_series)[-5:]
    prof_1y = series("dominant_capital", "diff_net_profit_top100_vs_all")
    prof_5y = series("dominant_capital", "diff_net_profit_top100_vs_all_5y")
    pshare_5y = series("dominant_capital", "profit_share_top100_pct_5y")

    pub_gdp = _mean_series("public_debt", "federal_debt_held_by_public_pct_gdp", years, 0.01)
    corp_gdp = _mean_series("corporate_debt", "debt_pct_gdp", years, 0.01)
    eq_funds_data = start["equity_db"] + start["equity_dc"] + start["equity_of"]
    pidx = series("macro_history", "power_index")
    tax_model = opening["tax_excess"] if opening["tax_excess"] is not None else float(start["taxed_excess"])

    # Step 1 settles prices and mergers; step 2's sales_account and startup/closure counts reckon step 1's flows.
    r1 = history[0] if len(history) >= 1 else None
    r2 = history[1] if len(history) >= 2 else r1
    p1 = r1["published"] if r1 else {}
    p2 = r2["published"] if r2 else {}
    sa = (r2["published"].get("sales_account") if len(history) >= 2 else None) or {}
    w_sa = sa.get("wages")
    inc_sa = sa.get("owners_income")
    gross_eq = (sa["building"] + sa["replacement"]) if w_sa else None

    # Model buy-to-build in year 1: employees bought for each employee hired (matching full.py and plant.py).
    btb_model = (float(p1.get("merger_volume", 0.0) * r1["employment"] / p1["new_hires"])
                 if r1 is not None and p1.get("new_hires", 0.0) > 0 else None)
    nb_m = series("mergers", "buy_to_build_pct_nitzan_bichler")
    fr_m = series("mergers", "buy_to_build_pct_francis_2018")
    btb_data = nb_m[1950] / 100.0 if is_1950 else float(np.mean([fr_m[y] for y in sorted(fr_m)[-5:]])) / 100.0

    inv_gross_all = dict(zip(
        sorted(set(series("private_investment", "gross_investment_bn")) & set(series("capitalist_share", "national_income_bn"))),
        scorecard.against_other_income("gross_investment_bn", 1929, 2025),
    ))
    inv_net_all = dict(zip(
        sorted(set(series("private_investment", "net_investment_bn")) & set(series("capitalist_share", "national_income_bn"))),
        scorecard.against_other_income("net_investment_bn", 1929, 2025),
    ))

    orders_s = series("capitalist_share", "national_income_bn")  # unused placeholder guard
    orders_col = series("capital_goods_orders", "unfilled_in_years_of_shipments")
    ord_years = [min(orders_col)] if is_1950 else [y for y in years if y in orders_col]

    # Consumer share of private domestic final uses (excluding inter-firm wants outlays).
    cons_share_model = None
    if w_sa:
        cons_m = max(sa["bought_by_wage_earners"] + sa["bought_by_owners"] - sa["building"], 0.0)
        plant_m = sa["building"] + sa["replacement"]
        gov_m = max(sa["bought_by_government"], 0.0)
        denom_m = cons_m + plant_m + gov_m
        cons_share_model = float(cons_m / denom_m) if denom_m > 0 else None

    part_nf, size_nf, _ = census_new_firms()
    new_size_model = float(part_nf @ size_nf) if len(history) >= 1 else None
    new_y = 1978 if is_1950 else SIZES_YEAR

    deaths_s = series("firm_deaths", "death_rate")
    death_years = [min(deaths_s)] if is_1950 else sorted(deaths_s)[-5:]
    death_model = (float(p2["failures"] / (r2["firms"] + p2["failures"]))
                   if r2 is not None and "failures" in p2 and (r2["firms"] + p2["failures"]) > 0 else None)

    with open(DATA / "firm_survival.csv", newline="", encoding="utf-8") as f:
        surv_s = {int(r["birth_year"]): float(r["survival_5_years"]) for r in csv.DictReader(f) if r["survival_5_years"]}
    surv_years = [min(surv_s)] if is_1950 else sorted(surv_s)[-5:]
    surv_model = None
    if len(history) >= 7 and history[1]["published"].get("new_firms", 0.0) > 0:
        surv_model = float(history[6]["published"].get("five_year_survivors", 0.0) / history[1]["published"]["new_firms"])

    loss_s = series("corporate_debt_losses", "corporate_debt_loss_pct")
    loss_years = [min(loss_s)] if is_1950 else sorted(loss_s)[-5:]
    loss_model = float(p2["debt_lost"]) if r2 is not None and "debt_lost" in p2 else None

    plant_model = float(p1["plant_ratio"]) if r1 is not None and p1.get("plant_ratio") is not None else float(start["plant_ratio"])
    infl_model = float(r1["price_level"] / opening["price_level"] - 1.0) if r1 is not None and opening["price_level"] > 0 else None

    red_s = series("redistribution", "top1_net_cash_redistribution_pct")
    red_years = [1950] if is_1950 else sorted(red_s)[-5:]
    red_data = float(np.mean([red_s[y] for y in red_years])) / 100.0
    red_model = float(opening.get("redistribution_rate", 0.0))

    hsr_s = series("antitrust", "merger_challenge_pct_of_hsr")
    hsr_years = [min(hsr_s)] if is_1950 else [y for y in years if y in hsr_s]
    hsr_data = float(np.mean([hsr_s[y] for y in hsr_years])) / 100.0
    if len(history) >= 1:
        b_tot = sum(float(h["published"].get("mergers_blocked", 0.0)) for h in history)
        m_tot = sum(int(np.asarray(h["published"].get("firms_bought", np.zeros((2, 0)))).reshape(2, -1).shape[1]) for h in history)
        hsr_model = float(b_tot / max(m_tot + b_tot, 1.0))
    else:
        hsr_model = None

    strk_s = series("strikes", "workers_involved_pct_employed")
    strk_years = [1950] if is_1950 else [y for y in years if y in strk_s]
    strk_data = float(np.mean([strk_s[y] for y in strk_years])) / 100.0
    strk_model = float(p1["strike_activity"]) if r1 is not None and "strike_activity" in p1 else None

    row = lambda kind, file, label, unit, set_by, model, data, when="": {
        "kind": kind, "file": file, "label": label, "unit": unit,
        "set_by_start": bool(set_by), "model": model, "data": float(data), "when": when,
    }
    return [
        row("opening", "corporations.csv", "active corporations", "count", False,
            opening["firms"], corporations[corp_y], "" if is_1950 else f"{corp_y}"),
        row("opening", "firm_sizes.csv", "employer firms", "count", False,
            opening["firms"], s_firms, f"{s_year}"),
        row("opening", "firm_sizes.csv", "employees for each employer firm", "decimal", True,
            opening["mean_employees"], s_emp / s_firms, f"{s_year}"),
        row("opening", "firm_sizes.csv", "employees in the largest 1 per cent of firms", "share", True,
            opening["employees_top_percent"], scorecard.largest_part(s_year), f"{s_year}"),
        row("opening", "firm_ages.csv", "firms aged 10 years or less", "share", True,
            opening["age_10_or_less"], _age_10_share(age_y), f"{age_y}, first uncensored year" if is_1950 else f"{age_y}"),
        row("opening", "concentration_industries_2022.csv", "sales of the 4 largest firms in the median industry", "share", False,
            opening["ind_top4"], _median_top4("concentration_industries_2022"), "2022"),
        row("opening", "concentration_sectors_2022.csv", "sales of the 4 largest firms in the median sector", "share", False,
            opening["sec_top4"], _median_top4("concentration_sectors_2022"), "2022"),
        row("opening", "unemployment.csv", "unemployment", "share", True,
            opening["unemployment"], start["unemployment"]),
        row("opening", "labour_force.csv", "growth of the working population", "share", True,
            opening["workforce_growth"], start["growth"]),
        row("opening", "union_membership.csv", "employees in a union", "share", True,
            opening["organised"], start["organised"]),
        row("opening", "ages.csv", "retired people against the working population", "share", True,
            opening["retired_ratio"], _retired_share(start["cohort"]), "1950" if is_1950 else "2023"),
        row("opening", "capacity_utilisation.csv", "equipment in use", "share", True,
            opening["plant_use"], 1.0 - start["idle"]),
        row("opening", "capitalist_share.csv", "capitalist share of income", "share", True,
            opening["capital_share"], start["capitalist_share"]),
        row("opening", "dominant_capital.csv", "market value of the 100 largest against the average firm", "decimal", False,
            opening["dk"], float(np.mean([cap_series[y] for y in cap_years])),
            "listed firms" if is_1950 else f"{cap_years[0]} to {cap_years[-1]}, listed firms"),
        row("opening", "dominant_capital.csv", "net profit of the 100 largest against the average corporation", "count", False,
            opening["diff_profit"], prof_1y[1950] if is_1950 else prof_5y[max(prof_5y)],
            "" if is_1950 else f"{max(prof_5y)} 5-year mean"),
        row("opening", "dominant_capital.csv", "part of all profit earned by the 100 largest", "share", False,
            opening["profit_share_top100"], (pshare_5y[min(pshare_5y)] if is_1950 else pshare_5y[max(pshare_5y)]) / 100.0,
            f"{min(pshare_5y)}, first year" if is_1950 else f"{max(pshare_5y)} 5-year mean"),
        row("opening", "federal_tax_rates.csv", "federal tax on corporate profits less tax on employee pay", "share", True,
            tax_model, start["taxed_excess"], "" if is_1950 else "2013 to 2017"),
        row("opening", "redistribution.csv", "taxes less cash transfers paid by the richest 1 per cent", "share", False,
            red_model, red_data, "" if is_1950 else f"{red_years[0]} to {red_years[-1]}"),
        row("opening", "public_debt.csv", "public debt against GDP", "share", True,
            opening["public_debt_gdp"], pub_gdp),
        row("opening", "corporate_debt.csv", "firms' debt against GDP", "share", False,
            opening["corporate_debt_gdp"], corp_gdp),
        row("opening", "starting_balances.csv", "firms' interest against surplus before interest", "share", True,
            opening["interest_share"], start["corporate_interest_share"]),
        row("opening", "starting_balances.csv", "public debt against national income", "share", True,
            opening["public_debt_ni"], start["opening_public_debt"]),
        row("opening", "starting_balances.csv", "interest rate on the public debt", "share", True,
            opening["public_debt_coupon"], start["public_debt_coupon"]),
        row("opening", "starting_balances.csv", "household debt against other income", "share", True,
            opening["household_debt"], start["household_debt"]),
        row("opening", "starting_balances.csv", "public employees against the working population", "share", True,
            opening["public_employees"], start["public_employees"]),
        row("opening", "starting_balances.csv", "military spending against national income", "share", True,
            opening["defense_ni"], start["defense_ni"]),
        row("opening", "starting_balances.csv", "shares held through funds", "share", True,
            opening["funds_equity"], eq_funds_data),
        row("opening", "starting_balances.csv", "shares owned abroad", "share", True,
            opening["foreign_equity"], start["equity_foreign"]),
        row("opening", "starting_balances.csv", "adults outside wage work per worker", "decimal", True,
            opening["outside_workforce"], start["outside_workforce"]),
        row("opening", "starting_balances.csv", "capitalization against buildings and equipment", "decimal", True,
            plant_model, start["plant_ratio"]),
        row("opening", "macro_history.csv", "normal rate of return (10-year bond yield)", "share", True,
            opening["nrr"], start["nrr"]),
        row("opening", "macro_history.csv", "capitalization over earnings (S&P 500)", "decimal", True,
            opening["pe"], start["price_earnings"]),
        row("opening", "macro_history.csv", "power index (mean = 100)", "decimal", False,
            opening["power_index_100"], float(np.mean([pidx[y] for y in years]))),
        row("opening", "top_shares.csv", "part of pay received by the best paid 1 per cent", "share", True,
            opening["top_pay_share"], start["top_pay_share"], "" if is_1950 else "2023"),
        row("opening", "top_shares.csv", "part of capitalization owned by the richest 1 per cent", "share", True,
            opening["rich_cap_share"], start["rich_cap_share"], "1953" if is_1950 else ""),
        row("flow", "macro_history.csv", "price inflation in the first year", "share", False,
            infl_model, _mean_series("macro_history", "inflation_pct", years, 0.01)),
        row("flow", "mergers.csv", "mergers against spending on equipment (buy-to-build)", "share", False,
            btb_model, btb_data, "" if is_1950 else "2013 to 2017"),
        row("flow", "antitrust.csv", "mergers blocked or abandoned against merger filings", "share", False,
            hsr_model, hsr_data, f"{hsr_years[0]}, first HSR year" if is_1950 else f"{hsr_years[0]} to {hsr_years[-1]}"),
        row("flow", "strikes.csv", "employees involved in major work stoppages", "share", False,
            strk_model, strk_data, "" if is_1950 else f"{strk_years[0]} to {strk_years[-1]}"),
        row("flow", "kept_and_borrowed.csv", "what firms keep of owners' income", "share", False,
            float(sa["kept"] / inc_sa) if inc_sa else None,
            _mean_series("kept_and_borrowed", "kept_part", years)),
        row("flow", "kept_and_borrowed.csv", "what the government borrows of owners' income", "share", True,
            float(sa["borrowed_by_government"] / inc_sa) if inc_sa else None,
            _mean_series("kept_and_borrowed", "government_borrowed_part", years)),
        row("flow", "private_investment.csv", "spending on equipment against other income", "share", False,
            float(gross_eq / w_sa) if w_sa else None,
            float(np.mean([inv_gross_all[y] for y in years]))),
        row("flow", "private_investment.csv", "net addition to equipment against other income", "share", False,
            float(sa["net_building"] / w_sa) if w_sa else None,
            float(np.mean([inv_net_all[y] for y in years]))),
        row("flow", "capital_goods_orders.csv", "unpaid equipment orders, in years of spending on equipment", "decimal", False,
            float((sa["building_ordered"] - sa["building"]) / gross_eq) if gross_eq and gross_eq > 0 else None,
            float(np.mean([orders_col[y] for y in ord_years])),
            f"{ord_years[0]}, first year" if is_1950 else ""),
        row("flow", "final_uses_by_industry.csv", "consumers' part of private domestic purchases", "share", False,
            cons_share_model, _final_use_consumer_share(), "1997 to 2019"),
        row("flow", "new_firm_sizes.csv", "employees for each new firm", "decimal", True,
            new_size_model, _new_firm_mean(new_y), f"{new_y}, first year" if is_1950 else f"{new_y}"),
        row("flow", "firm_deaths.csv", "firms closing in a year", "share", False,
            death_model, float(np.mean([deaths_s[y] for y in death_years])),
            f"{death_years[0]}, first year" if is_1950 else f"{death_years[0]} to {death_years[-1]}"),
        row("flow", "firm_survival.csv", "new firms still operating after five years", "share", False,
            surv_model, float(np.mean([surv_s[y] for y in surv_years])),
            f"{surv_years[0]}, first cohort" if is_1950 else f"{surv_years[0]} to {surv_years[-1]} cohorts"),
        row("flow", "corporate_debt_losses.csv", "debt lost by lenders on firms' debt", "share", False,
            loss_model, float(np.mean([loss_s[y] for y in loss_years])) / 100.0,
            f"{loss_years[0]}, first year" if is_1950 else f"{loss_years[0]} to {loss_years[-1]}"),
    ]


def format_report_value(val, unit):
    """Format one number of `first_year_report` in its unit."""
    if val is None or ( isinstance(val, float) and not np.isfinite(val)):
        return "not yet measured"
    if unit == "share":
        return f"{val:.1%}"
    if unit == "count":
        return f"{val:,.0f}"
    return f"{val:.2f}" if abs(val) < 10 else f"{val:.1f}"


def compare(start):
    """US figures for the starting year, to check a run's first year against."""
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
