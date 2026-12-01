"""Module 44: redistribution, a law that taxes owners and pays wage earners.

THE RULE IN PLAIN WORDS

Popular resistance wins a law that taxes firms' earnings and pays what it collects to wage earners.
Owners press to weaken the law. The law stays in force after resistance fades, until owners have
weakened it.

  1. The law. The module keeps one law (modules/laws.py). Each year last year's popular resistance
     wins a part of what is not yet law, and firms acting in concert (`in_concert`, through their
     industry bodies and concentrated industry shares) take away a part of what is law, slowed by
     the resistance that is left.
  2. The rate. The law taxes every firm's earnings at `full_rate` times its strength. With the
     law at 0.5 the rate is 0.26 × 0.5, 0.13 of earnings. Wages pay nothing to this tax. A firm
     with no earnings pays nothing.
  3. Who pays and who receives. Firms pay the tax to the government, and the government pays all
     of it to wage earners in the same year. The tax and the payment are equal, so the law leaves
     the government's one account as it was. What a firm that closes in the year does not pay, the
     core (core.py, which keeps the list of firms and does the bookkeeping) has owners lend, as for
     every tax.
  4. Readouts. The module publishes the strength of the law, the rate, and the payment as a part of
     all income.

Wage earners spend what they receive (the sales module), and owners spend only a part of their
earnings. So the law moves spending from owners to wage earners, as well as income.

Nothing in the rule comes from outside the model. Resistance comes from the resistance module and
firms' concerted share (`in_concert`) comes from the sabotage module's industry bodies and firm
shares (unlike `cohesion` in modules 7 and 15, which measures inflationary price-setting collusion
in slumps and already multiplies by one minus resistance).

WHAT IT IS BASED ON

  - Capital as Power, chapter 4, "The culturalists: from criticism to postism": "Since the 1970s,
    the public autonomy of the welfare state, limited as it was to begin with, has been
    significantly diminished." Chapter 13, "Government capitalized": "it is hard to think of a
    single aspect of modern government that does not bear on the distribution of income in
    general and of capitalist income in particular".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 4, "Fiscal Conflict".
    Austerity is "an ideal fiscal strategy for powerful interests": spending cuts "relieve some of
    the pressures for tax hikes, which would fall more heavily on the incomes of the dominant
    owners of the public debt". He notes "the increasingly regressive nature of transfer payments
    since 1979".
  - The rule of the law and the sources of its paces are in modules/laws.py.

THE SIZE OF THE TAX

`full_rate`, 0.26, is the rate at full strength. It comes from the United States federal accounts
of the 1950s (Bureau of Economic Analysis, national accounts, through the Federal Reserve Bank of
St Louis). Federal taxes on corporate income took 40.9 per cent of corporate profits before tax.
Federal personal taxes and contributions for social insurance took 17.4 per cent of the
compensation of employees. So owners' earnings paid 0.236 more than wages. In the same years the
top rate of the federal income tax averaged 0.905, close to its highest. Reading 0.236 as the law at
a strength of 0.905 gives 0.236 ÷ 0.905, 0.26, at full strength. By decade the excess was 0.24 in the
1940s, 0.15 in the 1960s, 0.02 in the 1970s, and below 0 from the 1980s, when the rate on wages was the
higher one. In the model the debt module has owners cut the rates on earnings in other taxes faster
than on wages, so this law does not need to fall below 0.

The figure is rough. Personal taxes fall on owners' dividends and interest as well as on wages, so
the excess is too small. The corporate tax is not the only tax that owners pay.

RULES MADE FOR THIS MODEL

US data give what owners paid beyond what wage earners paid. They do not say who received it.
Paying all of it to wage earners is this model's own choice. So is reading the top rate of the
income tax as the strength of this law.

WHAT IS MISSING

The tax is on firms' earnings, not on owners' other income. The law pays all wage earners alike and
does not say for whom. Programmes such as pay to people out of work, pensions and health care are
not here.
"""
import numpy as np
from core import Transfer, Publish, GOVERNMENT, WAGE_EARNERS
from modules.laws import Law

COMPONENT = "taxed for transfers to wage earners"   # the income component that records what each firm paid
TAXED = "tax on earnings for transfers to wage earners"
PAID = "transfers to wage earners"


class Redistribution:
    name = "redistribution"
    reads = ("resistance",)
    supplies = ("redistribution_law", "redistribution_rate", "redistribution_paid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "redistribution_law": ("Strength of the law of redistribution", "index", "The part of what popular resistance presses for that is law, from 0 to 1."),
        "redistribution_rate": ("Rate of the tax for wage earners", "share", "The part of firms' earnings that the law takes and pays to wage earners."),
        "redistribution_paid": ("Transfers to wage earners", "share", "What the law pays wage earners, as a part of all income."),
    }

    def __init__(self, full_rate=0.26, win=0.05, erode=0.11, strength=0.0, by_concert=True):
        self.full_rate = full_rate    # rate on firms' earnings at full strength (US federal taxes on corporate profits less those on compensation, 1950s, over the top rate of the income tax); 0 switches the module off
        self.by_concert = by_concert  # True: owners weaken the law by `in_concert` (industry bodies and share); False: use `cohesion` (stagflationary price collusion)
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
                "redistribution_paid": 0.0}

    def propose(self, L, rng):
        A = L.accounts
        owners_power = A.get("in_concert", 0.0) if self.by_concert else A.get("cohesion", 0.0)
        s = self.law.step(A.get("resistance", 0.0), owners_power)                  # part 1
        rate = self.full_rate * s                                                  # part 2
        base = np.maximum(L.earnings() - L.n * L.components[COMPONENT], 0.0)
        tax = rate * base
        asked = float(tax.sum())
        income = float(L.earnings().sum()) + L.wage_bill()
        changes = [Publish("redistribution_law", s, self.name), Publish("redistribution_rate", rate, self.name),
                   Publish("redistribution_paid", asked / income if income > 0 else 0.0, self.name)]
        if rate > 0:                                                               # part 3
            changes += [Transfer(TAXED, payer=tax, receiver=GOVERNMENT, source=self.name, tax_rate=rate),
                        Transfer(PAID, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=asked,
                                 match_tax=TAXED)]
        return changes
