"""Module 6: stagflation (Capital as Power, chapter 16).

Inflation is a struggle over distribution carried out through prices. When the regime module
raises the intensity, firms that act together push their prices up, and wages follow in part and
with a delay. A firm gains while its price rises faster than the wage, and gives back that gain
when inflation slows or stops and wages catch up. The module also cuts hiring, and that cut is the
crisis: the book says the conditions inflation needs "have to be actively created and instituted
by the key players". Inflation raises the risk of each firm in proportion to its concert, and it
feeds resistance.

WHO GETS THE PRICE RISE (setting by_concert, on by default)

Each firm passes on the year's rise in the wage. It gets the part of the remaining rise in concert
that matches its concert (core.concert_of: the part of its industry with which it sets its price,
from the bodies of the sabotage module). A firm that sets its price with the whole of its industry
gets the full rise in concert. A firm alone with a negligible share of its industry passes on the
wage rise and gains nothing. No firm gets the rise because of its rank.

  - Chapter 14, "Regimes of differential accumulation": "for a single seller, higher prices
    commonly are more than offset by lost volume, but things are different for a coalition of
    sellers. Dominant capital, to the extent that it acts in concert, can benefit from higher
    prices ... But small companies have little political leverage and usually are unable to
    collude".
  - Chapter 16, "Small and large firms": "if firms merely responded to and passed on cost
    increases, their differential markup position would have remained the same and there would be
    no redistribution".
  - Using the firm's concert in proportion is a rule made for this model.

WHY THE GAIN IS SHORT-LIVED (setting wage_catch_up, 0.65 by default)

Wages obtain a part of this year's rise in concert right away. They recover `wage_catch_up` of the
remaining gap in each later year, as pay reviews come round. Each firm carries in the attribute
AHEAD how far its own past price rises under this rule still stand ahead of wages. As wages
recover that gap, a firm that acted in concert absorbs its own part out of the margin it gained
earlier, while a firm that only passed on wages passes on the delayed wage rise too. So the gain
holds while inflation continues at the same pace, grows when inflation speeds up, and is given
back when inflation slows or ends, leaving firms in concert trailing firms alone during
disinflation.

  - Chapter 16, "Capitalization risk": "although differential earnings rise with inflation, the
    gains are always short-lived: they last only as long as the underlying bout of inflation
    continues. Indeed, it seems that the only way to keep such gains coming is to keep inflation
    going; and if the gains are to be raised, inflation needs to be accelerated."
  - Nitzan, "Inflation as Restructuring" (1992), chapter 9, sections 9.3 and 9.9: "These initial
    inflationary increases may be subsequently followed by smaller firms. Furthermore, workers may
    respond by demanding and receiving higher wages, so cost will rise as well", and "Although
    increases in the rate of inflation may be used to boost profit margins, the rise is usually
    temporary, depending on the extent and speed of subsequent cost changes. ... Unless the rate
    of 'Inflation' continues to rise, FK is likely to drop".
  - `wage_catch_up`, 0.65: John Grigsby, Erik Hurst and Ahu Yildirmaz, "Aggregate Nominal Wage
    Adjustments: New Evidence from Administrative Payroll Data" (American Economic Review, 2021),
    find in US administrative payroll records that about 65 per cent of workers who stay in a job
    over a year receive a base-pay adjustment within 12 months (about 35 per cent receive none).
    In terms of power: employers review most workers' pay once a year rather than continuously, so
    workers recover what prices took from wages only as pay reviews come round. In US aggregate
    series on disk (BLS average hourly earnings of production and nonsupervisory employees and the
    consumer price index, 1966 to 2019, with output per worker and unemployment held apart), wages
    take 0.47 of a price rise in the same year and 0.54 of the remaining gap in each following
    year.

With no source in the book: the size of the price rises, the same-year part obtained by wages, the
cut in hiring, and the rise in risk. With `by_concert` off, a firm alone obtains `small_part` of
the rise in concert, plus `catch_up` for each year the period has lasted, both unsourced.
"""
import numpy as np
from core import Scale, MoveMarkup, Set, Publish, SetAttribute, concert_of

# The part of what a firm's price rises gained it over wages that still stands. The book says the
# gains "last only as long as the underlying bout of inflation continues" (chapter 16,
# "Capitalization risk"). A later fall of the firm's markup, from any rule, is taken out of this
# component first (see Model._net in core.py). A markup component that multiplies with the base.
LEAD = "stagflation lead"
# How far each firm's earlier price rises under this rule still stand ahead of wages, as a log
# ratio of (1 + price) to (1 + wage). Kept by this module when wage_catch_up is above 0. In a
# merger the buyer keeps its own, a new firm starts at 0, and a firm split off under a barrier
# inherits its parent's value.
AHEAD = "ahead of wages"


class Stagflation:
    name = "stagflation"
    reads = ("stagflation_intensity", "unemployment")
    supplies = ("crisis", "inflation_push")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "crisis": ("Cut in hiring from stagflation", "rate", "The cut in every hiring rate in the year."),
        'inflation_push': ('Price rise in concert', 'rate', "Yearly price rise of a firm that sets its price with its whole industry."),
    }

    def __init__(self, max_rise=0.10, small_part=0.6, wage_part=0.5, crisis=0.06, risk_rise=0.5,
                 catch_up=0.03, slack=2.0, usual_unemployment=0.05, by_concert=True, wage_catch_up=0.65):
        self.max_rise = max_rise            # yearly price rise, at full intensity, of a firm that sets its price with its whole industry
        self.small_part = small_part        # with by_concert off: part of that rise that a firm alone obtains at the start of a period
        self.wage_part = wage_part          # part of this year's rise in concert that wages obtain in the same year; near 1 where labour is strong
        self.crisis = crisis                # cut in every hiring rate at full intensity
        self.risk_rise = risk_rise          # rise in the risk of a firm that sets its price with its whole industry, per unit of its price rise; a firm with less concert, in proportion
        self.catch_up = catch_up            # with by_concert off: yearly rise in the part small firms obtain while a period of stagflation lasts
        self.slack = slack                  # fall in the same-year wage part per unit of unemployment above usual
        self.usual_unemployment = usual_unemployment
        self.by_concert = by_concert        # True: each firm passes on the wage rise and gets concert of the rest; False: small_part rule
        self.wage_catch_up = wage_catch_up  # part of the remaining gap between past concerted rises and wages that wages recover each year (Grigsby, Hurst and Yildirmaz 2021)
        self.years = 0                      # how long the present period of stagflation has lasted
        self.wage_lag = 0.0                 # remaining log gap between past concerted price rises and wages

    def start(self, L):
        L.add_component(LEAD, self.name, market_wide=False)
        if self.wage_catch_up > 0:
            L.add_attribute(AHEAD, 0.0, 0.0, owner=self.name)
        return {"crisis": 0.0, "inflation_push": 0.0}

    def propose(self, L, rng):
        x = max(L.accounts["stagflation_intensity"], L.accounts.get("conflict_spark", 0.0))   # a coalition's spark (another module)
        x = x * (1 - L.accounts.get("eruption_stops_price_rises", 0.0))   # an eruption suspends concerted price rises (another module); 0 without it
        push = self.max_rise * x
        changes = [Publish("crisis", self.crisis * x, self.name),
                   Publish("inflation_push", push, self.name)]
        self.years = self.years + 1 if x > 0 else 0

        if not self.by_concert and self.wage_catch_up <= 0:
            if x <= 0:
                return changes
            concert = concert_of(L)
            resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
            weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
            wp = np.clip(self.wage_part + (1 - self.wage_part) * resistance - weak, 0.0, 1.0)
            sp = min(1.0, self.small_part + self.catch_up * self.years)
            wage_rise = push * wp
            price_rise = push * (sp + (1 - sp) * concert)
            wage = L.shared["wage"]
            markup = L.priced_markup()
            move = (1 + markup) * ((1 + price_rise) / (1 + wage_rise) - 1)
            changes += [MoveMarkup(LEAD, move, self.name),
                        Scale("risk", 1 + self.risk_rise * push * concert, self.name),
                        Set("wage", wage * (1 + wage_rise), self.name)]
            return changes

        has_ahead = self.wage_catch_up > 0 and AHEAD in L.extra
        ahead = L.extra[AHEAD].copy() if has_ahead else np.zeros(len(L))
        if has_ahead:
            for child, parent, _, _ in L.accounts.get("split_from", []):
                ok = parent >= 0
                ahead[child[ok]] = ahead[parent[ok]]

        if x <= 0 and self.wage_lag <= 1e-15 and not np.any(ahead > 1e-15):
            if has_ahead and (self.wage_lag != 0.0 or np.any(ahead != 0.0)):
                self.wage_lag = 0.0
                changes.append(SetAttribute(AHEAD, np.zeros(len(L)), self.name))
            return changes

        concert = concert_of(L)       # the part of its industry with which each firm sets its price
        if x > 0:
            # The strength of organised labour (another module) takes the place of popular resistance here.
            resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
            # The parts are not fixed: the outcome depends on "the relative power of the leading firms,
            # capital in general and labour groups" (chapter 16). Wages do better where resistance is
            # high and worse where unemployment is high.
            weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
            wp = float(np.clip(self.wage_part + (1 - self.wage_part) * resistance - weak, 0.0, 1.0))
            same_rise = push * wp
            gap_added = float(np.log((1 + push) / (1 + same_rise)))
        else:
            same_rise = 0.0
            gap_added = 0.0

        caught = self.wage_catch_up * self.wage_lag
        wage_rise = (1 + same_rise) * float(np.exp(caught)) - 1.0
        self.wage_lag = (1 - self.wage_catch_up) * self.wage_lag + gap_added

        if self.by_concert:
            firm_gain = concert * gap_added
        else:
            sp = min(1.0, self.small_part + self.catch_up * self.years) if x > 0 else 1.0
            price_push = push * (sp + (1 - sp) * concert) if x > 0 else 0.0
            firm_gain = np.log((1 + price_push) / (1 + same_rise)) if x > 0 else np.zeros(len(L))

        caught_i = self.wage_catch_up * ahead
        delta = firm_gain - caught_i
        new_ahead = (1 - self.wage_catch_up) * ahead + firm_gain
        # The rule moves prices, so it works on the markup that each firm's price asks. Where goods were unsold
        # (another module), a firm received less than that this year, and the part it did not receive is no
        # part of its price.
        markup = L.priced_markup()
        move = (1 + markup) * np.expm1(delta)
        wage = L.shared["wage"]
        if has_ahead:
            changes.append(SetAttribute(AHEAD, new_ahead, self.name))
        changes += [MoveMarkup(LEAD, move, self.name),
                    Set("wage", wage * (1 + wage_rise), self.name)]
        if x > 0:
            changes.append(Scale("risk", 1 + self.risk_rise * push * concert, self.name))
        return changes
