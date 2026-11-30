"""Module 13: price leaders and followers within an industry.

THE RULE IN PLAIN WORDS

This module can move earnings between the firms of one industry according to their standing when
the industry's average price rises or falls. By default both of its effects (`lead` and `hold`)
are 0, so the module changes nothing unless a run switches one of them on for a comparison.

Why both are 0 by default:
  - `lead` sets the straight-line slope between inflation and a group's markup reported in Nitzan
    (1992, chapter 9). That slope is an outcome in US data: the book's finding that dominant
    capital "tended to beat the average when inflation rose and trail it when inflation fell"
    (chapter 16, "Small and large firms"). Who raises prices ahead of costs in inflation, and how
    wages and smaller firms catch up, is run by the stagflation module instead.
  - `hold` applies Gardiner Means's finding from the 1930s Depression (chapter 12, "From price
    taking to price making") inside one industry whenever an industry's price falls for any
    reason. That is an outcome in US data too, and kept prices when goods go unsold are already
    run by the sales module. With `hold` above 0, firms in concert gain in every price fall and
    cannot trail the average.

When switched on:
  1. Standing. Each firm's standing is its concert, from 0 to 1: the part of its industry with
     which it sets its price (core.concert_of, from the bodies of the sabotage module). A member
     of a body that holds the whole industry stands at 1; a small firm alone stands near 0. No
     firm stands higher because of its rank or its size against other firms.
  2. Leading a rise (`lead`). When the average price of an industry rose over the last year, the
     module sets how much higher the markup of a firm of standing 1 is than that of a firm of
     standing 0, in proportion to the rate at which the industry's price rose. Each step of
     standing multiplies the markup by the same factor, so every firm keeps a part of its own
     markup however fast prices rise. The difference lasts only while the price goes on rising.
  3. Falls in price (`hold` or `trail_falls`). With `trail_falls` off, when the average price of
     an industry fell over the last year, `hold` sets the difference between the price of a firm
     of standing 1 and the price of a firm of standing 0 equal to a part of the fall, and a firm
     that keeps its price above its industry's falling price loses employees in proportion. With
     `trail_falls` on, the straight line of `lead` runs through falls as well: a firm of standing
     1 then has `1 / (1 + lead * fall)` times the markup of a firm of standing 0, so firms that
     stand higher fall behind when prices fall, and `hold` is not used.

The module never changes the earnings of an industry as a whole. It reads prices, markups,
employees and each firm's concert from the list of firms, remembers the average price of each
industry from the year before, and reads no number that another module publishes.

WHAT IT IS BASED ON

  - Chapter 12, "From price taking to price making". Gardiner Means found "not one but two
    types of prices": market prices, "relatively flexible ... and prevalent in competitive
    industries", and administered prices, "relatively inflexible, changing only infrequently,
    responding slowly to market conditions and typical of concentrated industries". In the
    Depression "competitive industries saw massive declines in their market prices, but only
    moderate drops in their output and employment", while in concentrated industries "prices
    declined slightly, while production and payroll collapsed". With `hold` above 0 and
    `trail_falls` off, part 3 reproduces this outcome inside one industry.
  - Chapter 12, "The markup and the target rate of return": "modern firms, particularly the
    leading ones, begin with a long-term target rate of profit, and then back-calculate the
    markup".
  - Chapter 16, "Small and large firms". The differential markup of the Fortune 500 "averaged
    1.6", and "dominant capital tended to beat the average when inflation rose and trail it
    when inflation fell". Nitzan's thesis "disaggregates US-based corporations into eight
    groups ranked by assets size, showing that the larger the firm, the greater and more
    systematic its differential gains from inflation". The largest firms "do not simply react
    passively; they take the initiative. They actively raise their prices, markup and profit
    per employee faster than the average".
  - Chapter 16, "Small and large firms": the differential markup "measures the ratio between the
    net profit share of sales in the Fortune 500 group and in the business sector".
  - Chapter 16, "Capitalization risk": the gains "are always short-lived: they last only as
    long as the underlying bout of inflation continues".
  - Nitzan, "Inflation as Restructuring" (1992), chapter 9. "The large corporations are the
    modern inflation makers, while the smaller firms operate as inflation takers." The gains of
    smaller firms "are derived gains, crucially dependent on the inflation consensus among the
    large firms". A footnote adds: "By treating the markup in each size category as a linear
    statistical function of a constant and PPI inflation, we found that both the estimated slope
    coefficient and as its associated significance level rose with corporate size." With `lead`
    above 0, part 2 feeds in this fitted linear relation, and `trail_falls` extends it to falls.
  - The same chapter: "Direct firm-to-firm redistribution does not alter the labour share of
    income". The module moves earnings between firms and leaves the total of each industry
    unchanged.

RULES MADE FOR THIS MODEL

  - `lead` and `hold` are 0 by default because both come from outcomes in US data; the numbers
    used in comparisons (such as 4.0 and 1.0) have no source in the book or the thesis, which give
    directions and no universal slope.
  - The standing is the firm's concert, and each unit of standing multiplies the markup by the
    same factor.
  - The rule uses the price of each industry, whereas the thesis compared markups with producer
    price inflation in manufacturing as a whole, and Means compared industries with one another.

HOW THE MODULE CHANGES THE LIST OF FIRMS

The module owns one part of the markup, the size premium, and changes nothing else in any firm's
earnings. With `lead` and `hold` at 0, every firm's size premium stays at 1. The size premium is
one of the three parts of the markup that hold the same buyers, beside the premiums of the
protections and wants modules (see "How modules share a quantity" in modules.md).
"""
import numpy as np
from core import Scale, SetComponent, Publish, concert_of, HOLD_ON_BUYERS

SIZE = "size premium"    # this module's part of the markup. It is one of the three parts that hold the same buyers ("hold on buyers"), a rule made for this model


class Leaders:
    name = "leaders"
    reads = ()
    supplies = ("leader_premium",)
    figures = {                   # what the workbench calls each published number: label, unit, note
        'leader_premium': ('Markup gap by concert', 'share', "Gap between the markups of firms of standing 1 and 0 in an industry, as a part of the industry's markup."),
    }

    def __init__(self, lead=0.0, hold=0.0, volume_cost=0.5, levels_others=False, trail_falls=False):
        self.lead = lead                # how much higher the markup of a firm of standing 1 is than of a firm of standing 0, per unit of
                                        # yearly rise in the industry's price. Above 0 it feeds in the fitted line of Nitzan (1992, chapter 9),
                                        # an outcome in US data, so it is 0 by default.
        self.hold = hold                # with trail_falls off: part of a fall in the industry's price that a firm of standing 1 does not follow.
                                        # Above 0 it feeds in Means's Depression outcome inside one industry, so it is 0 by default.
        self.volume_cost = volume_cost  # employees lost per unit of price kept above the industry's falling price
                                        # for a small gap (the same figure as the cost of a price rise in the sabotage module)
        self.levels_others = levels_others   # a switch for comparisons, off unless a run asks for it.
                                        # Off: the module sets its own difference and leaves alone the differences that other
                                        # modules left between the firms of an industry. On: the premium also cancels
                                        # the difference by standing in the parts of the markup that multiply together.
        self.trail_falls = trail_falls  # True: where the industry's price fell, the straight line of `lead` runs through the fall so firms
                                        # of higher standing have the lower markup, and `hold` is not used. False: `hold` applies instead.
        self.last_price = None          # average price of each industry a year ago

    def start(self, L):
        L.add_component(SIZE, self.name, group=HOLD_ON_BUYERS, zero_sum=True)
        return {"leader_premium": 0.0}

    def standing(self, L):
        """Each firm's concert, from 0 to 1: the part of its industry with which it sets its price."""
        return concert_of(L)

    def propose(self, L, rng):
        k, ind, n = L.sector_of.size, L.ind, L.n
        n_j = np.bincount(ind, n, k)
        safe = np.maximum(n_j, 1e-12)
        price = np.where(n_j > 0, np.bincount(ind, L.p * n, k) / safe, 1.0)
        last, self.last_price = self.last_price, price
        if last is None:                 # the first year has no earlier price to compare with
            return [Publish("leader_premium", 0.0, self.name)]
        rise = np.where((n_j > 0) & (last > 0), price / np.maximum(last, 1e-12) - 1, 0.0)

        # The module works out the premium from the parts of the markup that multiply together, so it does
        # not depend on the other two parts that hold the same buyers.
        r = L.stacking_markup()                                  # each firm's markup without the parts that hold the same buyers
        M = np.maximum(np.bincount(ind, n * r, k) / safe, 1e-12)  # each industry's markup without the parts that hold the same buyers
        s = self.standing(L)
        s_mean = np.bincount(ind, n * s, k) / safe
        ds = s - s_mean[ind]                                     # standing against the industry's average
        spread = np.bincount(ind, n * ds * ds, k)
        mixed = spread > 1e-9 * safe                             # industries whose firms differ in standing

        # The rule sets the differential markup of the book: the markup of a firm of standing 1 divided by the
        # markup of a firm of standing 0, less 1.
        led = self.lead * np.maximum(rise, 0.0)
        if self.trail_falls:
            held = np.zeros_like(led)
            trail = self.lead * np.maximum(-rise, 0.0)
        else:
            held = self.hold * np.maximum(-rise, 0.0) * (1 + M) / M
            trail = np.zeros_like(led)
        want = np.where(mixed, led + held, 0.0)
        held = np.where(mixed, held, 0.0)
        trail = np.where(mixed, trail, 0.0)

        # The module sets its own part of the markup and nothing else. Each step of standing multiplies the
        # markup by the same factor, so with trail_falls off a firm of standing 1 has (1 + want) times the
        # markup of a firm of standing 0, and with trail_falls on in a fall 1 / (1 + trail) times it.
        # The module then scales the premiums so that the industry's earnings do not change.
        log_ratio = np.log1p(want) - np.log1p(trail)
        if self.levels_others:           # for comparisons: take off the difference by standing that other modules left
            now = np.where(mixed, np.bincount(ind, n * ds * np.log(r / M[ind]), k) / np.maximum(spread, 1e-12), 0.0)
            log_ratio = log_ratio - now
        raw = np.exp(log_ratio[ind] * ds)
        size_premium = raw * (np.bincount(ind, n * r, k) / np.maximum(np.bincount(ind, n * r * raw, k), 1e-300))[ind]
        # A firm that keeps its price above a falling one gives up employees (Means). `kept` is the part of its
        # gain in markup that comes from holding its price, as a part of the industry's price.
        part = np.where(want > 0, held / np.maximum(want, 1e-300), 0.0)
        kept = np.maximum(r * (size_premium - 1), 0.0) * part[ind] / (1 + M[ind])
        gap = np.expm1(np.log1p(want) - np.log1p(trail)) if self.trail_falls else want
        premium = float((gap * n_j).sum() / max(n_j.sum(), 1e-300))
        return [SetComponent(SIZE, size_premium, self.name),
                Scale("employees", (1 + kept) ** -self.volume_cost, self.name),
                Publish("leader_premium", premium, self.name)]
