"""Comparisons between a run and published US data.

Each row compares one figure from a run with the same figure in published data. The run's
figure covers its last `WINDOW` years (20). The data give a typical value, which is the mean of
the years they cover. They also give a range, which is the middle half of those years: from the
year at the lowest quarter to the year at the highest quarter. Where a source gives only 2
figures, the range runs from one to the other.

No module reads `scorecard.py`, yet several rows are not independent tests of the model because
a module setting was measured from the same US series and builds part or most of the level in
(`built_in=True`, with `echo` stating how the reported figure moves when that setting moves).
Other rows (`built_in=False`) are emergent outcomes whose values are not entered as settings.

To add a comparison, add one entry to TESTS. The workbench reads this list each time its page
loads, so a new entry appears there without any change to the workbench.

Each entry has:

    key       a short name
    label     what the figure is called on screen
    unit      share, rate or number
    model     what the run's figure measures, in one sentence
    data      what the published figure measures, in one sentence
    source    where the published figure comes from
    built_in  True if a setting measured from the same US data builds part of the figure in
    echo      how the figure moves when its setting moves (empty when built_in is False)
    us        the typical value in the data, or None
    low, high the range in the data
    range     what the range is, if it is not the middle half of the years
    span      the years the data cover
    yearly    a function of one year of a run that returns (part, whole). The run's figure is the
              sum of the parts over the last WINDOW years divided by the sum of the wholes. This
              stops a year with a small whole from outweighing the others

`python scorecard.py` prints the comparisons and the data.
"""
import csv
import math
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent / "data"
WINDOW = 20                    # how many of a run's last years a test looks at


def column(name, col, first=None, last=None):
    """One column of a file in data/, as {year: value}, leaving out blank cells."""
    key = "birth_year" if name == "firm_survival" else "year"
    out = {}
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            y = int(row[key])
            if row[col] != "" and (first is None or y >= first) and (last is None or y <= last):
                out[y] = float(row[col])
    return out


def spread(values, scale=1.0):
    """The mean and the middle half of a list of yearly values."""
    v = np.array(list(values)) * scale
    return float(v.mean()), float(np.quantile(v, 0.25)), float(np.quantile(v, 0.75))


def published(year, key):
    """A number a module published in this year of a run, or 0 if no module did."""
    return float(year["published"].get(key, 0.0) or 0.0)


def account(year, key):
    """A figure of the sales account in this year of a run, or None if the sales module is not in the run."""
    acc = year["published"].get("sales_account") or {}
    return acc.get(key)


def kept(year):
    inc = account(year, "owners_income")
    return None if inc is None else (account(year, "kept"), inc)


def borrowed(year):
    inc = account(year, "owners_income")
    return None if inc is None else (account(year, "borrowed_by_government"), inc)


def gross_building(year):
    w = account(year, "wages")
    return None if w is None else (account(year, "building") + account(year, "replacement"), w)


def net_building(year):
    w = account(year, "wages")
    return None if w is None else (account(year, "net_building"), w)


def waiting(year):
    bought, ordered = account(year, "building"), account(year, "building_ordered")
    if bought is None or ordered is None:
        return None
    return ordered - bought, bought + account(year, "replacement")


def against_other_income(name, first, last):
    """A column of private_investment.csv as a part of national income less corporate profit and net interest:
    the income that matches the model's wage bill, because the model's capitalist share is profit and interest
    as a part of national income."""
    part = column("private_investment", name, first, last)
    income = column("capitalist_share", "national_income_bn", first, last)
    profit = column("capitalist_share", "corporate_profit_bn", first, last)
    interest = column("capitalist_share", "net_interest_bn", first, last)
    return [part[y] / (income[y] - profit[y] - interest[y]) for y in sorted(part) if y in income]


def largest_part(year_of_data, part=0.01):
    """Employees of the largest `part` of US employer firms, as a part of all employees, in one year of
    data/firm_sizes.csv. The Census gives only classes of size. Inside a closed class, sizes are taken as even
    on a log scale. Inside the open top class, they follow a Pareto curve with the class's mean. These are the
    shapes that starts.census_sizes draws from."""
    classes = []
    with open(DATA / "firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if int(row["year"]) == year_of_data:
                band = row["employees_per_firm"]
                lo, hi = (int(band[:-1]), None) if band.endswith("+") else map(int, band.split(" to "))
                classes.append((lo, hi, int(row["firms"]), int(row["employees"])))
    want = part * sum(c[2] for c in classes)
    got = 0.0
    for lo, hi, n, e in sorted(classes, key=lambda c: -c[0]):
        if n <= want:
            got, want = got + e, want - n
            continue
        f = want / n                          # the largest firms of this class, as a part of its firms
        if hi is None:
            shape = (e / n) / (e / n - lo)
            got += e * f ** (1 - 1 / shape)
        else:
            low, high = math.log(lo), math.log(hi + 1)
            cut = math.exp(high - f * (high - low))
            got += e * (hi + 1 - cut) / (hi + 1 - lo)
        break
    return got / sum(c[3] for c in classes)


def largest_employ(year):
    return year["employees_top_percent"], 1.0


def plant_in_use(year):
    if "plant_use" not in year["published"]:
        return None
    return published(year, "plant_use"), 1.0


def closing(year):
    if "failures" not in year["published"]:
        return None
    closed = published(year, "failures")
    return closed, year["firms"] + closed


def surviving(year):
    founded = year.get("founded_five_years_before")
    if not founded:
        return None
    return published(year, "five_year_survivors"), founded


def zombies(year):
    if "zombie_share" not in year["published"]:
        return None
    return published(year, "zombie_share"), 1.0


def debt_lost(year):
    if "debt_lost" not in year["published"]:
        return None
    return published(year, "debt_lost"), 1.0


def pay_gap(year):
    gap = published(year, "hierarchy_pay_large_small")
    return None if gap <= 0 else (gap, 1.0)


def make_tests():
    share = spread(column("capitalist_share", "capitalist_share_pct", 1950).values(), 0.01)
    unemp = spread(column("unemployment", "unemployment_pct", 1950).values(), 0.01)
    k = spread(column("kept_and_borrowed", "kept_part", 1960, 2019).values())
    g = spread(column("kept_and_borrowed", "government_borrowed_part", 1960, 2019).values())
    d = column("firm_deaths", "death_rate")
    s = column("firm_survival", "survival_5_years")
    gross = spread(against_other_income("gross_investment_bn", 1951, 2019))
    net = spread(against_other_income("net_investment_bn", 1951, 2019))
    wait = spread(column("capital_goods_orders", "unfilled_in_years_of_shipments", 1992, 2019).values())
    use = column("capacity_utilisation", "manufacturing_utilisation_pct")
    use = spread(use.values(), 1.0 / float(np.mean(list(use.values()))))
    top = spread(largest_part(y) for y in range(1978, 2024))
    dlost = spread(column("corporate_debt_losses", "corporate_debt_loss_pct", 1985, 2011).values(), 0.01)
    return [
        dict(key="capitalist_share", label="Capitalist share of income", unit="share",
             model="Owners' earnings as a part of all income, each income counted once.",
             data="Corporate profit with inventory and capital consumption adjustments, plus net interest, as a part of "
                  "national income. This is the measure of the book's Figure 12.2.",
             source="Bureau of Economic Analysis, series A051RC, W255RC and A032RC, in data/capitalist_share.csv.",
             built_in=True,
             echo="Slopes against unemployment (sabotage.labour_gain 2.6, share_gain 0.75 and excessive_loss 0.63) are "
                  "fitted to this same BEA series; moving share_gain from 0.0 to 1.1 moves the 4-to-11% production-share "
                  "slope against unemployment 3 years earlier from 1.19 to 1.39.",
             us=share[0], low=share[1], high=share[2], span="1950 to 2025",
             yearly=lambda y: (y["capital_share"], 1.0)),
        dict(key="unemployment", label="Unemployment", unit="share",
             model="People without paid work as a part of the working population, as the model reports it.",
             data="The civilian unemployment rate.",
             source="Bureau of Labor Statistics, series UNRATE, in data/unemployment.csv.",
             built_in=True,
             echo="Anchored in part by sabotage.labour_holds_at and five usual_unemployment settings at 5% (plus the "
                  "stated start's first-year unemployment): moving all six from 3% to 5% to 7% moves the 60-year mean "
                  "from 8.5% to 9.3% to 10.4% (last 20 years: 8.7%, 9.5%, 9.8%), lifted above the setting by industry "
                  "bodies and spending limits.",
             us=unemp[0], low=unemp[1], high=unemp[2], span="1950 to 2025",
             yearly=lambda y: (y["unemployment"], 1.0)),
        dict(key="kept", label="What firms keep of owners' income", unit="share",
             model="Owners' income less what firms paid out to owners, from the sales account, as a part of owners' income.",
             data="The net saving of domestic business, as a part of corporate profit before tax plus net interest.",
             source="Bureau of Economic Analysis, series A127RC, A053RC and W255RC, in data/kept_and_borrowed.csv.",
             built_in=True,
             echo="Mostly sales.paid_out (0.75, measured from this same BEA series so 1 - paid_out = 25%) coming back "
                  "out: setting paid_out to 0.60, 0.75 and 0.90 (1 - paid_out = 40%, 25%, 10%) gives 38.9%, 29.3% and "
                  "14.1% kept.",
             us=k[0], low=k[1], high=k[2], span="1960 to 2019", yearly=kept),
        dict(key="borrowed", label="What the government borrows", unit="share",
             model="What owners lent the government less what it repaid them, from the sales account, as a part of owners' income.",
             data="The net borrowing of government at all levels, as a part of corporate profit before tax plus net interest.",
             source="Bureau of Economic Analysis, series A922RC, A053RC and W255RC, in data/kept_and_borrowed.csv.",
             built_in=False, echo="",
             us=g[0], low=g[1], high=g[2], span="1960 to 2019", yearly=borrowed),
        dict(key="gross_building", label="What firms spend on equipment", unit="share",
             model="The equipment that firms bought for new jobs plus the equipment they replaced, from the sales account, as a part of the wage bill.",
             data="Private nonresidential fixed investment, as a part of national income less corporate profit and net "
                  "interest: the income that matches the model's wage bill.",
             source="Bureau of Economic Analysis, fixed assets accounts (series i3ntotl1es00) and series A051RC, W255RC "
                    "and A032RC, in data/private_investment.csv and data/capitalist_share.csv.",
             built_in=True,
             echo="About four fifths comes straight from sales.replaced * sales.job_cost (0.08 * 1.6 = 12.8% of the wage "
                  "bill, measured from these same BEA fixed-assets accounts): setting replaced to 0.05, 0.08 and 0.11 "
                  "gives 11.6%, 17.2% and 22.3% (setting job_cost to 1.1, 1.6 and 2.1 gives 12.7%, 17.2% and 22.1%). "
                  "Net addition to equipment below tests what hiring adds.",
             us=gross[0], low=gross[1], high=gross[2], span="1951 to 2019", yearly=gross_building),
        dict(key="net_building", label="Net addition to equipment", unit="share",
             model="The equipment that firms bought for new jobs less the wear of idle equipment, which firms do not replace, as a part of the wage bill.",
             data="Private nonresidential fixed investment less the depreciation of the same assets at current cost, as a "
                  "part of national income less corporate profit and net interest.",
             source="Bureau of Economic Analysis, fixed assets accounts (series i3ntotl1es00 and m1ntotl1es00) and series "
                    "A051RC, W255RC and A032RC, in data/private_investment.csv and data/capitalist_share.csv.",
             built_in=False, echo="",
             us=net[0], low=net[1], high=net[2], span="1951 to 2019", yearly=net_building),
        dict(key="plant_waiting", label="Equipment ordered and not yet paid for, in years of spending on equipment", unit="number",
             model="Equipment that firms ordered and could not yet pay for, in years of what firms spend on equipment, "
                   "from the sales account.",
             data="Unfilled orders of nondefense capital goods other than aircraft, in years of shipments of the same goods.",
             source="Census Bureau, Manufacturers' Shipments, Inventories, and Orders, series ANXAUO and ANXAVS, in "
                    "data/capital_goods_orders.csv.",
             built_in=False, echo="",
             us=wait[0], low=wait[1], high=wait[2], span="1992 to 2019", yearly=waiting),
        dict(key="plant_in_use", label="Equipment in use", unit="share",
             model="Employees of firms against the jobs that the equipment paid for by the end of the year holds at the "
                   "rate of use that business takes as standard (capacity module). Above 1, firms work their equipment "
                   "above the standard while the rest is on order. The module publishes each year's figure the next year.",
             data="Capacity utilisation in manufacturing, divided by its mean over 1948 to 2025 (79.8 per cent), which is "
                  "taken as the standard.",
             source="Federal Reserve Board, release G.17, series CUMFNS, in data/capacity_utilisation.csv.",
             built_in=False, echo="",
             us=use[0], low=use[1], high=use[2], span="1948 to 2025", yearly=plant_in_use),
        dict(key="closing", label="Firms that close in a year", unit="rate",
             model="Firms that closed in a year, as a part of the firms left at the end of the year and those that closed. "
                   "Firms bought by other firms are not counted.",
             data="Employer firms that closed all their establishments in a year, as a part of the firms of the year before. "
                  "Firms bought by other firms are not counted.",
             source="Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age, in data/firm_deaths.csv.",
             built_in=False, echo="",
             us=float(np.mean(list(d.values()))), low=float(np.quantile(list(d.values()), 0.25)),
             high=float(np.quantile(list(d.values()), 0.75)), span="1979 to 2023", yearly=closing),
        dict(key="survival", label="New firms still there after five years", unit="share",
             model="Firms that entered the list five years before and are still in it, as a part of the firms that entered "
                   "then. A firm that was bought counts as gone.",
             data="Employer firms aged 5 as a part of the firms aged 0 five years before.",
             source="Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age, in data/firm_survival.csv.",
             built_in=False, echo="",
             us=float(np.mean(list(s.values()))), low=float(np.quantile(list(s.values()), 0.25)),
             high=float(np.quantile(list(s.values()), 0.75)), span="firms founded 1978 to 2018", yearly=surviving),
        dict(key="zombies", label="Firms kept alive by lenders", unit="share",
             model="Firms at least 10 years in the list of firms that earned less than their interest for at least 3 years "
                   "in a row, as a part of all firms at least 10 years in the list.",
             data="Listed firms outside finance, over 10 years old, whose earnings were below their interest for three "
                  "years in a row, as a part of such firms in 14 rich countries. The study gives 'around 2% in the late "
                  "1980s' and 'some 12% in 2016'.",
             source="Ryan Banerjee and Boris Hofmann, 'The rise of zombie firms: causes and consequences', "
                    "BIS Quarterly Review, September 2018.",
             built_in=False, echo="",
             us=None, low=0.02, high=0.12, span="14 rich countries", range="the figures of the study for the late 1980s and for 2016", yearly=zombies),
        dict(key="pay_gap", label="Pay in large firms against small", unit="number",
             model="Average pay in firms of 500 or more employees divided by average pay in firms of fewer than 20 "
                   "(hierarchy module).",
             data="Annual payroll per employee in employer firms of 500 or more employees divided by the same in firms of "
                  "fewer than 20.",
             source="Census Bureau, Statistics of US Businesses, tables of firms, employment and payroll by enterprise size, "
                    "2017 and 2021.",
             built_in=False, echo="",
             us=None, low=1.43, high=1.49, span="United States", range="the figures for 2017 and 2021", yearly=pay_gap),
        dict(key="largest_employ", label="Employees in the largest 1 per cent of firms", unit="share",
             model="Employees of the 1 per cent of firms with the most employees, as a part of all employees of firms "
                   "(the first year draws sizes from 1978 in this table; the figure over the last 20 years shows whether "
                   "mergers, hiring, births and closures keep that concentration).",
             data="Employees of the 1 per cent of US employer firms with the most employees, as a part of all their "
                  "employees. The Census gives firms and employees by class of size. Inside a class, "
                  "sizes are taken as even on a log scale, and inside the top class of 10,000 or more as a Pareto curve "
                  "with that class's mean.",
             source="Census Bureau, Business Dynamics Statistics, 2023 release, table by firm size, in data/firm_sizes.csv.",
             built_in=False, echo="",
             us=top[0], low=top[1], high=top[2], span="1978 to 2023", yearly=largest_employ),
        dict(key="debt_lost", label="Debt lost by lenders on firms' debt", unit="rate",
             model="Debt of firms that closed, and debt written off in restructurings, less what lenders recovered from "
                   "the loans that closed lenders held, as a part of all debt owed by firms before them.",
             data="Blended yearly credit loss across nonfinancial corporate bonds (defaults less recoveries on straight "
                  "corporate bonds outside finance) and bank commercial and industrial loans and commercial mortgages "
                  "(net charge-offs), weighted by instrument balances at the end of the year before.",
             source="Altman and Kuehne, NYU Salomon Center Special Report (2012), Figures 9 and 15; Federal Reserve, "
                    "Financial Accounts (Z.1, table S.5.a) and Call Report Charge-Off Rates, in data/corporate_debt_losses.csv.",
             built_in=False, echo="",
             us=dlost[0], low=dlost[1], high=dlost[2], span="1985 to 2011", yearly=debt_lost),
    ]


TESTS = make_tests()


class Card:
    """Collects what the tests need from each year of one run."""

    def __init__(self, tests=None):
        self.tests = tests or TESTS
        self.years = []
        self.founded = []

    def add(self, r):
        """Add one year: `r` is what Model.step returned."""
        year = {"published": r.get("published", {}), "capital_share": r["capital_share"],
                "unemployment": r["unemployment"], "firms": r["firms"],
                "employees_top_percent": r["employees_top_percent"]}
        p = year["published"]
        self.founded.append(float(p.get("new_firms", 0.0) or 0.0))
        if len(self.founded) > 5:
            year["founded_five_years_before"] = self.founded[-6]
        self.years.append({k: year[k] for k in year if k != "published"} | {"parts": self._parts(year)})

    def _parts(self, year):
        out = {}
        for t in self.tests:
            try:
                got = t["yearly"](year)
            except (KeyError, TypeError):
                got = None
            out[t["key"]] = None if got is None or got[0] is None or got[1] is None else (float(got[0]), float(got[1]))
        return out

    def results(self):
        """Each test with the run's figure over the last WINDOW years, or None where the run has no such figure."""
        last = self.years[-WINDOW:]
        out = []
        for t in self.tests:
            got = [y["parts"][t["key"]] for y in last if y["parts"][t["key"]] is not None]
            whole = sum(g[1] for g in got)
            value = sum(g[0] for g in got) / whole if got and whole else None
            out.append({"key": t["key"], "value": value, "years": len(got)})
        return out


def describe():
    """The tests without their functions, for the workbench."""
    return [{"range": "the middle half of the years"} | {k: v for k, v in t.items() if k != "yearly"} | {"window": WINDOW}
            for t in TESTS]


if __name__ == "__main__":
    for t in TESTS:
        us = "" if t["us"] is None else f"typical {t['us']:.3f}, "
        tag = " [partly from settings]" if t.get("built_in") else ""
        print(f"{t['label']}{tag}: {us}{t['low']:.3f} to {t['high']:.3f} ({t.get('range', 'the middle half of the years')}, {t['span']})")
