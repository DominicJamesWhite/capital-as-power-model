"""Module 13: price leaders and followers within an industry.

THE RULE IN PLAIN WORDS

Without this module every firm in an industry has the same markup. This module sorts the
firms into 8 groups by size and lets the markups of the groups differ inside each industry.
It never changes the earnings of an industry as a whole. It only moves earnings between the
large and the small firms of the same industry.

  1. Eight size groups. The top group is dominant capital, the 100 largest firms by
     capitalization. Dominant capital is the book's name for the largest firms, whose owners
     hold most of the power. The 7 groups below are cut off at fixed fractions of the
     capitalization of the smallest firm in the top group. Each firm has a standing: 0 in the
     bottom group, 1 in the top group, and even steps between.
  2. Leading a rise. When the average price of an industry rose over the last year, the module
     treats the larger firms as having led the rise and the smaller firms as having followed
     late and in part. It sets how much higher a top-group firm's markup is than a bottom-group
     firm's, in proportion to the rate at which the industry's price rose. This is the book's
     differential markup: one markup divided by another. Each step of standing multiplies the
     markup by the same factor, so every firm keeps a part of its own markup however fast prices
     rise. The difference lasts only while the price goes on rising. When the rise slows, the
     difference shrinks and the large firms give back what they gained.
  3. Holding against a fall. When the average price of an industry fell over the last year,
     the module treats the larger firms as keeping their prices and the smaller firms as cutting
     theirs. It sets the difference between the price of a top-group firm and the price of a
     bottom-group firm equal to a part of the fall. A firm that keeps its price above the
     falling price of its industry loses employees that year, in proportion to how far it
     keeps its price up.

The module reads prices, markups, employees and capitalization from the list of firms. It
remembers the average price of each industry from the year before. It reads no number that
another module publishes.

WHAT IT IS BASED ON

  - Chapter 12, "From price taking to price making". Gardiner Means found "not one but two
    types of prices": market prices, "relatively flexible ... and prevalent in competitive
    industries", and administered prices, "relatively inflexible, changing only infrequently,
    responding slowly to market conditions and typical of concentrated industries". In the
    Depression "competitive industries saw massive declines in their market prices, but only
    moderate drops in their output and employment", while in concentrated industries "prices
    declined slightly, while production and payroll collapsed". Part 3 of the rule applies
    this finding to the large and the small firms of one industry.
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
    net profit share of sales in the Fortune 500 group and in the business sector". The rule sets
    such a ratio between the top and the bottom groups of an industry.
  - Chapter 16, "Capitalization risk": the gains "are always short-lived: they last only as
    long as the underlying bout of inflation continues".
  - Nitzan, "Inflation as Restructuring" (1992), chapter 9. "The large corporations are the
    modern inflation makers, while the smaller firms operate as inflation takers." The first
    rises come from the largest firms, and "these initial inflationary increases may be subsequently
    followed by smaller firms". The gains of smaller firms "are derived gains, crucially
    dependent on the inflation consensus among the large firms". The eight groups are those of
    the Quarterly Financial Reports, with "the following cuttoff levels: less than $5 million
    in assets, $5 to $10 million, $10 to $25 million, $25 to $50 million, $50 to $100 million,
    $100 to $250 million, $250 to $1 billion, and over $1 billion". For those groups "the
    relationship between inflation and the markup was much tighter for the largest firms than
    it was for the smaller ones". A footnote adds: "By treating the markup in each size
    category as a linear statistical function of a constant and PPI inflation, we found that
    both the estimated slope coefficient and as its associated significance level rose with
    corporate size." Part 2 of the rule is this linear relation.
  - The same chapter: "Direct firm-to-firm redistribution does not alter the labour share of
    income". The module moves earnings between firms and leaves the total of each industry
    unchanged.

RULES MADE FOR THIS MODEL

The literature gives the direction of each effect and no rates. It does not say how much of
the differential markup of large firms comes from inside industries and how much from the
industries they are in. Every number below is this model's own choice, except one: the
cut-offs of the 8 groups keep the proportions of the thesis (5, 10, 25, 50, 100 and 250
million dollars against 1 billion). The book gives no rule for these:

  - The large firms of an industry get no advantage when prices are still, because no passage
    supports a figure for one.
  - The top group is the 100 largest firms.
  - The groups are even steps of standing apart, and each step multiplies the markup by the
    same factor.
  - The rule uses the price of each industry. The thesis compared markups with the general rate
    of inflation in manufacturing.
  - The rule applies Means's finding to large and small firms inside one industry. Means
    compared concentrated industries with competitive ones.
  - The rule sets the difference in markups again each year, from the price movement of the
    year before.

HOW THE MODULE CHANGES THE LIST OF FIRMS

The module owns one part of the markup, the size premium, and changes nothing else in any
firm's earnings. Each year it sets every firm's size premium to the difference its rule calls
for. The premium is above 1 for a firm that stands above the average of its industry and below
1 for a firm that stands below it.

The size premium is one of the three parts of the markup that hold the same buyers. The other
two are the premiums of the protections and wants modules. The markup counts only the largest
of the three, so they do not add up (see "How modules share a quantity" in modules.md). The
module does not measure or remove the differences that other modules leave between the size
groups of an industry. For example, the lead that the stagflation module gives the 100 largest
firms stays in place beside this module's premium.
"""
import numpy as np
from core import Scale, SetComponent, Publish, top_positions, HOLD_ON_BUYERS

SIZE = "size premium"    # this module's part of the markup. It is one of the three parts that hold the same buyers ("hold on buyers"), a rule made for this model


class Leaders:
    name = "leaders"
    reads = ()
    supplies = ("leader_premium",)
    figures = {                   # what the workbench calls each published number: label, unit, note
        'leader_premium': ('Markup gap by firm size', 'share', "Gap between the markups of the largest and smallest firms of an industry, as a part of the industry's markup."),
    }

    # The cut-offs of the eight size groups in Nitzan (1992, chapter 9), each as a fraction of
    # the cut-off of the top group: 5, 10, 25, 50, 100 and 250 million dollars against 1 billion.
    # Their use here is a rule made for this model. The thesis reports them as the asset classes, in dollars,
    # of one statistical report on manufacturing firms from 1973 to 1988. It does not give them as proportions
    # of the size of the 100th largest firm, and the rule measures size by capitalization.
    CUTOFFS = np.array([0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 1.0])

    def __init__(self, lead=4.0, hold=1.0, volume_cost=0.5, top=100, levels_others=False):
        self.lead = lead                # how much higher a top-group firm's markup is than a bottom-group firm's, per unit of
                                        # yearly rise in the industry's price (4 means 40 per cent higher when its price
                                        # rises 10 per cent a year)
        self.hold = hold                # part of a fall in the industry's price that a top-group firm does not follow
        self.volume_cost = volume_cost  # employees lost per unit of price kept above the industry's falling price
                                        # for a small gap (the same figure as the cost of a price rise in the sabotage module)
        self.top = top                  # the top group is this many of the largest firms
        self.levels_others = levels_others   # a switch for comparisons, off unless a run asks for it.
                                        # Off: the module sets its own difference and leaves alone the differences that other
                                        # modules left between the size groups of an industry. On: the premium also cancels
                                        # the difference by size in the parts of the markup that multiply together.
        self.last_price = None          # average price of each industry a year ago

    def start(self, L):
        L.add_component(SIZE, self.name, group=HOLD_ON_BUYERS)
        return {"leader_premium": 0.0}

    def standing(self, L):
        """0 for the bottom size group, 1 for the top group, in seven even steps."""
        K = L.cap()
        threshold = K[top_positions(K, np.arange(len(L)), self.top)].min()
        return np.searchsorted(self.CUTOFFS * threshold, K, side="right") / float(self.CUTOFFS.size)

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
        mixed = spread > 1e-9 * safe                             # industries that hold more than one size group

        # The rule sets the differential markup of the book: the markup of a top-group firm divided by the
        # markup of a bottom-group firm, less 1. Leading a rise and holding against a fall each add to it.
        led = self.lead * np.maximum(rise, 0.0)
        held = self.hold * np.maximum(-rise, 0.0) * (1 + M) / M
        want = np.where(mixed, led + held, 0.0)
        held = np.where(mixed, held, 0.0)

        # The module sets its own part of the markup and nothing else. Each step of standing multiplies the
        # markup by the same factor, so a top-group firm's markup is (1 + want) times a bottom-group firm's.
        # The module then scales the premiums so that the industry's earnings do not change. The firms above
        # the industry's average gain what the firms below it lose. Every firm keeps a part of its own markup.
        log_ratio = np.log1p(want)
        if self.levels_others:           # for comparisons: take off the difference by size that other modules left
            now = np.where(mixed, np.bincount(ind, n * ds * np.log(r / M[ind]), k) / np.maximum(spread, 1e-12), 0.0)
            log_ratio = log_ratio - now
        raw = np.exp(log_ratio[ind] * ds)
        size_premium = raw * (np.bincount(ind, n * r, k) / np.maximum(np.bincount(ind, n * r * raw, k), 1e-300))[ind]
        # A firm that keeps its price above a falling one gives up employees (Means). `kept` is the part of its
        # gain in markup that comes from holding its price, as a part of the industry's price. Its employees are
        # divided by (1 + kept) to the power `volume_cost`: about half of kept for a small gap, and never all.
        part = np.where(want > 0, held / np.maximum(want, 1e-300), 0.0)
        kept = np.maximum(r * (size_premium - 1), 0.0) * part[ind] / (1 + M[ind])
        premium = float((want * n_j).sum() / n_j.sum())
        # The price of each firm follows its markup. The core (the code in core.py that keeps the list of firms
        # and does the bookkeeping) works out the price from the wage and the markup. Like the markup, the price
        # counts only the largest of the three premiums that hold the same buyers.
        return [SetComponent(SIZE, size_premium, self.name),
                Scale("employees", (1 + kept) ** -self.volume_cost, self.name),
                Publish("leader_premium", premium, self.name)]
