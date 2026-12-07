"""Module 44: redistribution, a law that taxes owners and pays wage earners.

THE RULE IN PLAIN WORDS

Popular resistance, backed by organised labour, wins a law that taxes firms' earnings and pays what
it collects to wage earners. Owners press to weaken the law through their industry bodies, cross-border
capital mobility and stagflationary political mobilisation. The law stays in force after resistance
fades, until owners have worn it down.

  1. The law. The module keeps one law (modules/laws.py). Each year `law_forces(L)` works out popular
     legislative pressure (resistance backed by union organisation) and owners' rollback pressure
     (industry-body lobbying and concert, cross-border capital exit, and stagflation mobilisation), and
     moves the law's strength between 0 and 1.
  2. The rate. The law taxes every firm's earnings at `full_rate` times its strength. With `full_rate`
     at 0.30 and the law at 0.5, the rate is 0.15 of earnings. Wages pay nothing to this tax. A firm
     with no earnings pays nothing.
  3. Who pays and who receives. Firms pay the tax to the government, and the government pays all
     of it to wage earners in the same year. The tax and the payment are equal, so the law leaves
     the government's one account as it was. What a firm that closes in the year does not pay, the
     core (core.py, which keeps the list of firms and does the bookkeeping) has owners lend, as for
     every tax.
  4. Readouts. The module publishes the strength of the law, the rate, the payment as a part of all
     income, owners' rollback pressure and popular legislative pressure.

Wage earners spend what they receive (the sales module), and owners spend only a part of their
earnings. So the law moves spending from owners to wage earners, as well as income.

Nothing in the rule comes from outside the model. Resistance, union organisation, industry bodies,
cross-border mobility and stagflation intensity all come from other modules.

WHAT IT IS BASED ON

  - Capital as Power, chapter 4, "The culturalists: from criticism to postism": "Since the 1970s,
    the public autonomy of the welfare state, limited as it was to begin with, has been
    significantly diminished." Chapter 13, "Government capitalized": "it is hard to think of a
    single aspect of modern government that does not bear on the distribution of income in
    general and of capitalist income in particular".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 4, "Fiscal Conflict":
    austerity and tax cuts on capital relieve pressures for progressive taxation on dominant owners,
    producing "the increasingly regressive nature of transfer payments since 1979".
  - The legislative contest, its paces and the literature on corporate lobbying, capital mobility and
    union decline are in modules/laws.py.

THE SIZE OF REDISTRIBUTION

`full_rate`, 0.30, is sized from two independent US primary sources rather than from the statutory top
rate of individual income tax alone:

  1. Taxes less transfers by income group (`data/redistribution.csv`, 1913 to 2019, from Thomas
     Piketty, Emmanuel Saez and Gabriel Zucman, "Distributional National Accounts: Methods and
     Estimates for the United States", Quarterly Journal of Economics, 2018, 2022 update, tables TB1,
     TC1, TC1b, TG2 and TG2b). Taxes paid less cash transfers received by the top 1 per cent took
     0.295 of top-1 per cent pre-tax income on average across the 1950s (0.317 in 1950; 0.336 at the
     1943 wartime peak), falling to 0.120 by 1988 and 0.148 in 2015 to 2019. Over the same 1950s
     decade, the top 1 per cent paid 27.2 points more of pre-tax income in non-payroll taxes than the
     bottom 90 per cent (28.4 points in 1950; 11.5 points in 1988).
  2. Federal corporate profits tax less non-payroll tax on employee compensation
     (`data/federal_tax_rates.csv`, 1929 to 2017, Bureau of Economic Analysis NIPA series A678RC,
     A053RC, A074RC, FRSI and A033RC). Taking out federal social-insurance payroll taxes (`FRSI`),
     which fund benefits paid back to wage earners and retirees (and are modelled separately in the
     `ages` module), federal corporate income taxes took 38.73 per cent of corporate profits in 1950
     against 11.01 per cent of employee compensation in federal personal current taxes — an excess of
     27.72 points (27.61 points across the 1950s, or 0.305 when divided by the 1950s top statutory
     share of 0.905). That non-payroll excess fell to 17.19 points in 1970, 10.24 in 1974, 2.55 in
     1981 and -1.32 points in 2013 to 2017.

Both sources place full peacetime redistribution on owners' income at 0.30 (0.295 in Piketty, Saez
and Zucman; 0.305 in non-payroll BEA accounts). In the 1950 historical start (`starts.py`), the
non-payroll excess of 0.2772 gives an opening law strength of `0.2772 ÷ 0.30 = 0.924`; in 2013 to 2017
the excess is negative, so the present start opens at 0.

RULES MADE FOR THIS MODEL

Paying the entire revenue of the excess capital tax directly to working households in the same year
is this model's own choice.

WHAT IS MISSING

The tax falls on firms' earnings rather than on owners' personal capital gains and interest outside
firms. Specific social-insurance programmes (unemployment pay in `sales`, retirement pensions in `ages`,
and health care) are distinct from general cash redistribution.
"""
import numpy as np
from core import Transfer, Publish, GOVERNMENT, WAGE_EARNERS
from modules.laws import Law, LAW_READS, law_forces

COMPONENT = "taxed for transfers to wage earners"   # the income component that records what each firm paid
TAXED = "tax on earnings for transfers to wage earners"
PAID = "transfers to wage earners"


class Redistribution:
    name = "redistribution"
    reads = LAW_READS
    optional_reads = reads
    supplies = ("redistribution_law", "redistribution_rate", "redistribution_paid",
                "redistribution_owners_press", "redistribution_popular_push")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "redistribution_law": ("Strength of the law of redistribution", "index", "The part of what popular resistance presses for that is law, from 0 to 1."),
        "redistribution_rate": ("Rate of the tax for wage earners", "share", "The part of firms' earnings that the law takes and pays to wage earners."),
        "redistribution_paid": ("Transfers to wage earners", "share", "What the law pays wage earners, as a part of all income."),
        "redistribution_owners_press": ("Owners' pressure against redistribution", "index", "Combined corporate lobbying, cross-border capital exit and stagflation mobilisation pressing to erode the law, from 0 to 1."),
        "redistribution_popular_push": ("Popular legislative pressure for redistribution", "index", "Popular resistance backed by union organisation pressing to win and defend the law, from 0 to 1."),
    }

    def __init__(self, full_rate=0.30, win=0.05, erode=0.11, strength=0.0, by_concert=True):
        self.full_rate = full_rate    # rate on firms' earnings at full strength (0.30, from 1950s PSZ DINA top-1% net cash redistribution, 0.295, and BEA non-payroll corporate-over-wage tax gap, 0.305); 0 switches the module off
        self.by_concert = by_concert  # True: owners weaken the law by concerted lobbying, capital exit and stagflation mobilisation (`law_forces`); False: legacy `cohesion` and raw `resistance`
        self.law = Law(win=win, erode=erode, strength=strength)

    @property
    def win(self):
        return self.law.win

    @win.setter
    def win(self, value):
        self.law.win = value

    @property
    def erode(self):
        return self.law.erode

    @erode.setter
    def erode(self, value):
        self.law.erode = value

    @property
    def strength(self):
        return self.law.strength

    @strength.setter
    def strength(self, value):
        self.law.strength = value

    def start(self, L):
        L.add_component(COMPONENT, self.name, kind="income", transfers=True)
        return {"redistribution_law": self.law.strength, "redistribution_rate": self.full_rate * self.law.strength,
                "redistribution_paid": 0.0, "redistribution_owners_press": 0.0, "redistribution_popular_push": 0.0}

    def propose(self, L, rng):
        A = L.accounts
        if self.by_concert:
            pop_win, owners_power, pop_def = law_forces(L)
        else:
            pop_win = pop_def = float(np.clip(A.get("resistance", 0.0), 0.0, 1.0))
            owners_power = float(np.clip(A.get("cohesion", 0.0), 0.0, 1.0))
        s = self.law.step(pop_win, owners_power, defence=pop_def)                  # part 1
        rate = self.full_rate * s                                                  # part 2
        base = np.maximum(L.earnings() - L.n * L.components[COMPONENT], 0.0)
        tax = rate * base
        asked = float(tax.sum())
        income = float(L.earnings().sum()) + L.wage_bill()
        changes = [Publish("redistribution_law", s, self.name), Publish("redistribution_rate", rate, self.name),
                   Publish("redistribution_paid", asked / income if income > 0 else 0.0, self.name),
                   Publish("redistribution_owners_press", owners_power, self.name),
                   Publish("redistribution_popular_push", pop_win, self.name)]
        if rate > 0:                                                               # part 3
            changes += [Transfer(TAXED, payer=tax, receiver=GOVERNMENT, source=self.name, tax_rate=rate),
                        Transfer(PAID, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=asked,
                                 match_tax=TAXED)]
        return changes
