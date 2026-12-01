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

DEFLATION (setting deflation, on by default)

In the book, ordinary unemployment with intact coordination produces stagflation, not deflation.
Prices fall in nominal terms only when concerted price rises fail to ignite or are overwhelmed by a
glut of unsold goods or by a contraction in employment when capitalized power nears its ceiling and
the rulers' confidence in obedience wavers:

  - Chapter 16, "The imperative of crisis": "unless it manages to cap overall growth, coordination
    is bound to disintegrate into a price war, leading to disinflation or even outright deflation".
    Bichler and Nitzan, "Dominant Capital and the New Wars" (2004, section 9) and "New Imperialism
    or New Capitalism?" (2006, pages 50-51 and 69-70): prolonged breadth expansion creates a glut,
    and when mergers stall with pricing power weak, falling prices threaten differential
    decumulation and debt deflation.
  - Chapter 17, January 2009 postscript: "In modern capitalism, this certainty is manifested in the
    ability of capitalists to control and systematize the upward movement of prices. And it is this
    ability - along with its associated confidence in obedience - that is totally lost during
    deflation. When prices start falling and the architecture of power begins to disintegrate, the
    rulers' confidence fizzles", "If disinflation turned into outright deflation, dominant capital
    would be bound to suffer differential decumulation", and "Deflation threatened to bring down
    the entire chain of debt obligations". A Middle East conflict spark from the coalitions module
    can raise `push` above the downward pull and avert deflation, as in the postscript's account of
    2002-2003.
  - Bichler and Nitzan, "Still About Oil?" (2015, section 8), and "A CasP Model of the Stock
    Market" (2016): when the power index nears its historical ceiling (`power_fear` from the fear
    module, as in 1929, 2000 and 2008), forward-looking confidence weakens and overcapitalized
    claims face the threat of debt deflation.
  - Triggers in the rule: unsold output beyond frictional slack (`unsold - glut_floor`, `glut_floor`
    0.015, scaled by `glut_fall`, 0.5, and muted by `in_concert` unless `power_fear` or an eruption
    has loosened pricing grip, matching chapter 12 on concentrated sectors holding prices better
    than unconcerted ones), plus employment contraction when `power_fear` is positive (`slump_fall`,
    0.5). When that downward pull exceeds `push`, nominal prices in concert fall by `drop` (capped
    at `max_fall`, 0.10: in BEA NIPA series `A191RD` and BLS `CPIAUCNS`, peak single-year US
    deflation was 10.3 to 11.7 per cent in 1921 and 1931-1932, against 0.4 to 2.9 per cent in 1938,
    1939, 1949 and 2009).
  - Consequences in the rule: (1) nominal wages fall more slowly than prices (`deflation_wage_part`,
    0.35, reduced by worker resistance and raised by unemployment slack: Grigsby, Hurst and
    Yildirmaz 2021 find nominal base-pay cuts for only 2 to 6 per cent of job-stayers, so average
    nominal wages absorb roughly a third of price drops via bonuses, turnover and new hires); (2)
    firms acting in concert lose markup against unconcerted firms (`MoveMarkup` on `LEAD`,
    suffering differential decumulation as in chapter 16, Figure 16.3, and the postscript); (3)
    lower nominal wages and prices shrink nominal sales and earnings against fixed nominal corporate,
    household and public debts on the books of the failure, household debt and debt modules,
    raising interest burdens, payment shortfalls, bank lending cuts and closures; and (4) firm risk
    rises by `deflation_risk * drop * concert` (`deflation_risk`, 1.0) as rulers' confidence
    fizzles.

With no source in the book: the size of the price rises and falls, `glut_floor`, `glut_fall`,
`slump_fall`, `deflation_risk`, the same-year part obtained by wages, the cut in hiring, and the
rise in risk. With `by_concert` off, a firm alone obtains `small_part` of the rise in concert, plus
`catch_up` for each year the period has lasted, both unsourced.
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
    supplies = ("crisis", "inflation_push", "deflation")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "crisis": ("Cut in hiring from stagflation", "rate", "The cut in every hiring rate in the year."),
        'inflation_push': ('Price rise in concert', 'rate', "Yearly price rise of a firm that sets its price with its whole industry."),
        "deflation": ("Price fall in deflation", "rate", "Yearly price fall of a firm that sets its price with its whole industry when concerted rises fail to hold back a glut or a fearful contraction."),
    }

    def __init__(self, max_rise=0.10, small_part=0.6, wage_part=0.5, crisis=0.06, risk_rise=0.5,
                 catch_up=0.03, slack=2.0, usual_unemployment=0.05, by_concert=True, wage_catch_up=0.65,
                 deflation=True, max_fall=0.10, glut_fall=0.5, glut_floor=0.015, slump_fall=0.5,
                 deflation_wage_part=0.35, deflation_risk=1.0):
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
        self.deflation = deflation          # True: nominal prices and wages fall when a glut or fearful contraction overwhelms concerted pricing (chapter 17, postscript)
        self.max_fall = max_fall            # cap on yearly nominal price fall in deflation (NIPA A191RD and BLS CPIAUCNS peak single-year drops, 1921 and 1931-1932: 0.10 to 0.12)
        self.glut_fall = glut_fall          # downward price pull per unit of unsold share above glut_floor
        self.glut_floor = glut_floor        # frictional unsold share absorbed before nominal deflation begins
        self.slump_fall = slump_fall        # downward price pull per unit of employment contraction when power_fear is positive
        self.deflation_wage_part = deflation_wage_part  # baseline share of a deflationary price fall passed into nominal wages in the same year (downward nominal wage stickiness, Grigsby, Hurst and Yildirmaz 2021)
        self.deflation_risk = deflation_risk            # rise in firm risk per unit of deflationary price fall, scaled by concert (postscript: "the rulers' confidence fizzles")
        self.years = 0                      # how long the present period of stagflation has lasted
        self.wage_lag = 0.0                 # remaining log gap between past concerted price rises and wages
        self.employment = None              # total employment at the start of last year, for measuring contraction

    def start(self, L):
        L.add_component(LEAD, self.name, market_wide=False)
        if self.wage_catch_up > 0:
            L.add_attribute(AHEAD, 0.0, 0.0, owner=self.name)
        return {"crisis": 0.0, "inflation_push": 0.0, "deflation": 0.0}

    def propose(self, L, rng):
        x = max(L.accounts["stagflation_intensity"], L.accounts.get("conflict_spark", 0.0))   # a coalition's spark (another module)
        x = x * (1 - L.accounts.get("eruption_stops_price_rises", 0.0))   # an eruption suspends concerted price rises (another module); 0 without it
        push = self.max_rise * x
        if self.deflation:
            now = float(L.n.sum())
            emp_growth = 0.0 if self.employment is None or self.employment <= 0 else now / self.employment - 1.0
            self.employment = now
            in_c = float(L.accounts.get("in_concert", 0.0))
            unsold = max(0.0, float(L.accounts.get("unsold", 0.0)))
            pf = float(np.clip(L.accounts.get("power_fear", 0.0), 0.0, 1.0))
            fear = float(np.clip(max(pf, L.accounts.get("eruption_frees_markups", 0.0) if unsold > self.glut_floor else 0.0), 0.0, 1.0))
            excess_glut = max(0.0, unsold - self.glut_floor)
            emp_drop = max(0.0, -emp_growth)
            pull = self.glut_fall * excess_glut * (1.0 - in_c * (1.0 - fear)) + self.slump_fall * emp_drop * pf
            net = push - pull
            eff_push = max(0.0, net)
            drop = float(min(self.max_fall, max(0.0, -net)))
        else:
            eff_push = push
            drop = 0.0
        changes = [Publish("crisis", self.crisis * x, self.name),
                   Publish("inflation_push", eff_push, self.name),
                   Publish("deflation", drop, self.name)]
        self.years = self.years + 1 if eff_push > 0 else 0

        if not self.by_concert and self.wage_catch_up <= 0:
            if eff_push <= 0 and drop <= 0:
                return changes
            concert = concert_of(L)
            resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
            weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
            if eff_push > 0:
                wp = np.clip(self.wage_part + (1 - self.wage_part) * resistance - weak, 0.0, 1.0)
                sp = min(1.0, self.small_part + self.catch_up * self.years)
                wage_rise = eff_push * wp
                price_rise = eff_push * (sp + (1 - sp) * concert)
                risk_scale = 1 + self.risk_rise * eff_push * concert
            else:
                wp_down = float(np.clip(self.deflation_wage_part * (1.0 - resistance) + 0.5 * weak, 0.0, 1.0))
                wage_rise = -drop * wp_down
                price_rise = wage_rise - (drop + wage_rise) * concert
                risk_scale = 1 + self.deflation_risk * drop * concert
            wage = L.shared["wage"]
            markup = L.priced_markup()
            move = (1 + markup) * ((1 + price_rise) / (1 + wage_rise) - 1)
            changes += [MoveMarkup(LEAD, move, self.name),
                        Scale("risk", risk_scale, self.name),
                        Set("wage", wage * (1 + wage_rise), self.name)]
            return changes

        has_ahead = self.wage_catch_up > 0 and AHEAD in L.extra
        ahead = L.extra[AHEAD].copy() if has_ahead else np.zeros(len(L))
        if has_ahead:
            for child, parent, _, _ in L.accounts.get("split_from", []):
                ok = parent >= 0
                ahead[child[ok]] = ahead[parent[ok]]

        if eff_push <= 0 and drop <= 0 and self.wage_lag <= 1e-15 and not np.any(ahead > 1e-15):
            if has_ahead and (self.wage_lag != 0.0 or np.any(ahead != 0.0)):
                self.wage_lag = 0.0
                changes.append(SetAttribute(AHEAD, np.zeros(len(L)), self.name))
            return changes

        concert = concert_of(L)       # the part of its industry with which each firm sets its price
        if eff_push > 0:
            # The strength of organised labour (another module) takes the place of popular resistance here.
            resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
            # The parts are not fixed: the outcome depends on "the relative power of the leading firms,
            # capital in general and labour groups" (chapter 16). Wages do better where resistance is
            # high and worse where unemployment is high.
            weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
            wp = float(np.clip(self.wage_part + (1 - self.wage_part) * resistance - weak, 0.0, 1.0))
            same_rise = eff_push * wp
            gap_added = float(np.log((1 + eff_push) / (1 + same_rise)))
            defl_gap = 0.0
        elif drop > 0:
            resistance = min(1.0, L.accounts.get("labour_strength", L.accounts.get("resistance", 0.0)))
            weak = self.slack * max(0.0, L.accounts["unemployment"] - self.usual_unemployment)
            wp_down = float(np.clip(self.deflation_wage_part * (1.0 - resistance) + 0.5 * weak, 0.0, 1.0))
            same_rise = -drop * wp_down
            gap_added = 0.0
            defl_gap = float(np.log(max(1.0 - drop, 1e-6) / max(1.0 + same_rise, 1e-6)))
        else:
            same_rise = 0.0
            gap_added = 0.0
            defl_gap = 0.0

        caught = self.wage_catch_up * self.wage_lag
        wage_rise = (1 + same_rise) * float(np.exp(caught)) - 1.0
        self.wage_lag = (1 - self.wage_catch_up) * self.wage_lag + gap_added

        if self.by_concert:
            ahead_gain = concert * gap_added
            firm_gain = ahead_gain + concert * defl_gap
        else:
            sp = min(1.0, self.small_part + self.catch_up * self.years) if eff_push > 0 else 1.0
            price_push = eff_push * (sp + (1 - sp) * concert) if eff_push > 0 else 0.0
            ahead_gain = np.log((1 + price_push) / (1 + same_rise)) if eff_push > 0 else np.zeros(len(L))
            firm_gain = ahead_gain + (concert * defl_gap if drop > 0 else 0.0)

        caught_i = self.wage_catch_up * ahead
        delta = firm_gain - caught_i
        new_ahead = (1 - self.wage_catch_up) * ahead + ahead_gain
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
        if eff_push > 0:
            changes.append(Scale("risk", 1 + self.risk_rise * eff_push * concert, self.name))
        elif drop > 0 and self.deflation_risk > 0:
            changes.append(Scale("risk", 1 + self.deflation_risk * drop * concert, self.name))
        return changes
