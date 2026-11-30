"""Module 6: stagflation (Capital as Power, chapter 16).

Inflation is a struggle over distribution carried out through prices. When module 7 raises
the intensity, firms raise their prices as far as they act in concert. A firm that sets its
price with the whole of its industry raises it by the full amount; a firm alone raises it by
part of that amount, and a firm in between by a part in between, in proportion to its concert
(core.concert_of: the part of its industry with which it sets its price, from the bodies of
the sabotage module). The book: "Dominant capital, to the extent that it acts in concert, can
benefit from higher prices ... But small companies have little political leverage and usually
are unable to collude" (chapter 14, "Regimes of differential accumulation"). Wages rise by
another part. A firm gains when its price rises faster
than wages. The module also cuts hiring, and that cut is the crisis: the book says the
conditions inflation needs "have to be actively created and instituted by the key players".
Inflation raises the risk of each firm in proportion to its concert, and it feeds
resistance.

With no source in the book: the size of the price rises, the parts obtained by small firms and
by wages, the cut in hiring, and the rise in risk.
"""
import numpy as np
from core import Scale, MoveMarkup, Set, Publish, concert_of

# The part of what a firm's price rises gained it over wages that still stands. The book says the
# gains "last only as long as the underlying bout of inflation continues" (chapter 16,
# "Capitalization risk"). A later fall of the firm's markup, from any rule, is taken out of this
# component first (see Model._net in core.py). A markup component that multiplies with the base.
LEAD = "stagflation lead"


class Stagflation:
    name = "stagflation"
    reads = ("stagflation_intensity", "unemployment")
    supplies = ("crisis", "inflation_push")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "crisis": ("Cut in hiring from stagflation", "rate", "The cut in every hiring rate in the year."),
        'inflation_push': ('Price rise in concert', 'rate', "Yearly price rise of a firm that sets its price with its whole industry."),
    }

    def __init__(self, max_rise=0.10, small_part=0.6, wage_part=0.5, crisis=0.06, risk_rise=0.5,
                 catch_up=0.03, slack=2.0, usual_unemployment=0.05):
        self.max_rise = max_rise      # yearly price rise, at full intensity, of a firm that sets its price with its whole industry
        self.small_part = small_part  # part of that rise that a firm alone obtains
        self.wage_part = wage_part    # part that wages obtain; near 1 where labour is strong
        self.crisis = crisis          # cut in every hiring rate at full intensity
        self.risk_rise = risk_rise    # rise in the risk of a firm that sets its price with its whole industry, per unit of its price rise; a firm with less concert, in proportion
        self.catch_up = catch_up      # yearly rise in the part small firms obtain while a period of stagflation lasts
        self.slack = slack            # fall in the part wages obtain per unit of unemployment above usual
        self.usual_unemployment = usual_unemployment
        self.years = 0                # how long the present period of stagflation has lasted

    def start(self, L):
        L.add_component(LEAD, self.name)
        return {"crisis": 0.0, "inflation_push": 0.0}

    def propose(self, L, rng):
        x = max(L.accounts["stagflation_intensity"], L.accounts.get("conflict_spark", 0.0))   # a coalition's spark (another module)
        x = x * (1 - L.accounts.get("eruption_stops_price_rises", 0.0))   # an eruption suspends concerted price rises (another module); 0 without it
        changes = [Publish("crisis", self.crisis * x, self.name),
                   Publish("inflation_push", self.max_rise * x, self.name)]
        self.years = self.years + 1 if x > 0 else 0
        if x <= 0:
            return changes
        concert = concert_of(L)       # the part of its industry with which each firm sets its price
        push = self.max_rise * x
        # The strength of organised labour (another module) takes the place of popular resistance here.
        resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
        # The parts are not fixed: the outcome depends on "the relative power of the leading firms,
        # capital in general and labour groups" (chapter 16). Wages do better where resistance is
        # high and worse where unemployment is high; other firms catch up as the period goes on.
        weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
        wage_part = np.clip(self.wage_part + (1 - self.wage_part) * resistance - weak, 0.0, 1.0)
        small_part = min(1.0, self.small_part + self.catch_up * self.years)
        wage_rise = push * wage_part
        price_rise = push * (small_part + (1 - small_part) * concert)
        wage = L.shared["wage"]
        # The rule moves prices, so it works on the markup that each firm's price asks. Where goods were unsold
        # (another module), a firm received less than that this year, and the part it did not receive is no
        # part of its price.
        markup = L.priced_markup()
        # The move is the amount by which the markup must change for the firm's wage and markup together to
        # rise by its price rise. Where wages rise faster than the price, the firm's margin bears the difference.
        # The core adds this amount to the amounts other modules propose for the same firm in the year, and
        # takes a fall out of the margin as a part of what is left (squeeze in core.py).
        move = (1 + markup) * ((1 + price_rise) / (1 + wage_rise) - 1)
        # The markup changes through this module's own component. The core works out earnings per
        # employee and the price from the new wage and the new markup, so the price rises by the firm's
        # price rise, or a little more where its margin was squeezed. (A firm that carries a named cost of another
        # module sees that cost rise with the wage and not with the price.) At the end of the year
        # the core keeps in the component only the part of the gain that no fall of the markup has
        # taken away.
        changes += [MoveMarkup(LEAD, move, self.name),
                    Scale("risk", 1 + self.risk_rise * push * concert, self.name),
                    Set("wage", wage * (1 + wage_rise), self.name)]
        return changes
