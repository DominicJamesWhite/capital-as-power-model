"""Module 10: firms that fail (Capital as Power, chapters 9, 11, 12 and 13).

Each firm carries a debt from year to year, and owes interest on it at the rate at which it was
lent. A firm that cannot pay its interest is lent the shortfall. When it has owed more than it is
worth for `patience` years in a row, its lenders refuse to lend more. A firm outside
the hundred largest is then closed: it leaves the list, and its employees are without work until
another firm hires them. A firm among the hundred largest is restructured by its lenders. Owners
shut down a firm, of any size, whose return to them has fallen short of the normal rate of return
and of the return of all firms together in each of the last `owners_span` years (see "The return
to owners" below).

THE RULE IN PLAIN WORDS

  1. The first year. Lenders lend against what a firm sells, and they take more from a small
     firm than from a large one. Of each 100 of its sales, a firm in the smaller half of firms
     pays 5.92 in interest, a firm among the largest tenth pays 1.90, and a firm in between
     pays 3.48. One number scales the three so that the interest of all firms is the part of
     capitalist income that the debt module gives in the first year. The size of a firm is its
     sales counted in wages, and the two sizes that divide the three groups are those of the
     first year.
  2. The rate. A small firm borrows at 7.8 for each 5.1 that a firm in between pays, and a large
     firm at 3.9. The firm in between pays the normal rate of return. A firm's debt in the first
     year is its interest divided by its rate. Its debt for each unit of its sales is the
     amount that lenders will lend it against its sales in every later year.
  3. Each year a part of every debt falls due: one year in `term`. The firm repays it and
     borrows again, at the rate of the year for a firm of its size, up to what lenders will
     lend against its sales. If its sales have grown it borrows more. If they have fallen, it
     repays what lenders will no longer lend. The rest of its debt keeps the rate at which it
     was lent. So a firm whose sales fall still owes what it borrowed, and only over the years
     does what it owes come to follow its sales.
  4. A firm whose earnings fall short of its interest and of what it has to repay is lent the
     shortfall, at the rate of the year, and its debt grows. So is a firm whose buyers did not
     pay back even its wages: the sales module reports what its lenders lent it for that loss.
     So is a firm that could not pay for its equipment from what it kept: the sales module reports
     what lenders lent it for equipment, and that loan too is added at the rate of the year. So is
     a firm that could not pay a price, such as for public services taken over, out of its own
     money: the sales module reports what lenders lent it for the rest of the price.
  5. Lenders refuse to lend more when a firm has owed more than it is worth for three years
     in a row (`patience`). What it is worth is its capitalization, the price owners put on
     all its expected earnings. Owners then have had nothing left in the firm for years, and
     lending more puts lenders' own money behind a claim already worth less than it promises.
     Lenders wait because closing a firm loses them its whole debt. A firm outside the hundred
     largest that lenders refuse is closed.
  6. A firm among the hundred largest that lenders refuse is not closed. Its lenders write its
     debt down to the debt of the average firm for what it is worth, with the interest in the
     same proportion, and its risk rises.
  7. Its buyers. The module publishes, for each industry, the part of its employees that
     worked for firms that closed. The next year the green-field module has the firms that
     are left in the industry take on the closed firms' buyers and hire for them, and the
     sabotage module counts the closure as capacity that left and the hiring as capacity that
     came back.
  8. Its lenders. A firm that closes takes its debt with it, and lenders lose it. A
     restructuring loses them the part written off. Neither is a payment: a claim on a firm's
     future earnings ends, and nobody receives anything. The lenders are the owners of firms,
     who hold debt as they hold shares. The module writes the debt off in the core's record
     against them. What their claim was worth is already in the firm's capitalization, which
     prices all its earnings, the interest with the rest. So a closure loses them what the
     firm was worth, and the debt beyond that was never counted as anybody's worth. The module
     publishes what lenders lost, as a part of all debt owed, the interest that the firms left
     owe, as a part of their earnings, and the debt that they owe, and the debt module reports
     the last two.

The module moves no money. Interest is a division of a firm's earnings between its lenders and
its owners, and the module only keeps count of it.

WHAT IT IS BASED ON

  - Chapter 12, "Is free competition free of power?": "The actual production of a single firm
    and the number of firms in operation therefore are bounded not by the state of industrial
    arts, but by what can be sold at a 'reasonable' profit."
  - Chapter 12, "The maturity of capitalism": "economic fluctuations affect profit more than
    interest, so when unemployment rises so should the ratio of interest to profit. However,
    this triviality holds only in the short term. In the longer haul, interest payments are
    much more flexible". Debt is "a promise of return". Parts 3 and 4 are based on this: what a firm
    owes is fixed when it borrows, and comes to follow its sales only as its debt falls due.
  - Chapter 9, "Capitalization: a brief anthropology", quoting Bernoulli: the man "pressed by
    creditors" who would demand a thousand ducats to give up his prospects is worth a thousand,
    "though in common parlance the former owns nothing and the latter less than nothing". Part
    5 measures a firm's worth by the price put on its expected earnings and sets it against
    what it owes.
  - Joseph Baines and Sandy Brian Hager, "The Great Debt Divergence and its Implications for
    the Covid-19 Crisis: Mapping Corporate Leverage as Power" (2021), a study that builds on
    Nitzan and Bichler. Its Figure 1 gives interest of 5.92, 3.48 and 1.90 per cent of revenues
    in 2019 for the smaller half of United States listed firms, the fifth to ninth tenths and
    the largest tenth, and "Large firms see their cost of borrowing fall to 3.9 per cent,
    medium-size firms to 5.1 per cent, and small firms to 7.8 per cent". The smaller half show
    "consistently negative profit margins" for decades. Parts 1, 2 and 4 use these figures.
  - Ryan Banerjee and Boris Hofmann, "The rise of zombie firms: causes and consequences" (BIS
    Quarterly Review, September 2018), a study from outside the tradition that Baines and Hager
    cite. Listed firms outside finance, at least 10 years old, whose interest cover "has been
    less than one for at least three consecutive years" were about 12 per cent of such firms in
    14 advanced economies in 2016, against about 2 per cent in the late 1980s, and the chance
    that such a firm was still one the next year rose from 60 to 85 per cent. The authors
    measure lower interest rates as one cause, and take from earlier studies that weak "banks
    have incentives to roll over loans to non-viable firms rather than writing them off". In
    terms of power: whether a firm that cannot pay goes on is the lenders' choice. Part 4 is based
    on this.
  - Chapter 12, "Equity versus debt": "As an absentee owner, the contemporary investor views both
    equity and debt as undifferentiated, self-expanding claims on the asset side of the balance
    sheet". "Fractions of capital": a financial fraction of owners apart from the rest, as Marx
    had it, "could still not be identified". Part 8 names the owners of firms as the holders of
    their debt.
    Hager (Public Debt, Inequality, and Power, 2016, chapter 2, Table 3) finds United States
    corporate bonds held as narrowly as shares: the richest 1 per cent of households held 58 per
    cent of the corporate bonds that households held in 2013, and 46 per cent of the shares.
  - Chapter 13, "The mega-machine resurrected: capital": "large-scale capitalist organizations
    are usually able to resurrect themselves through merger, restructuring and the
    securitization of debt". Part 6 is based on this.

WHAT HAS NO SOURCE

The literature says that a firm's debt is a promise fixed when it is made, that small firms pay
more for each unit of sales and at a higher rate, that firms which cannot pay are often carried
by their lenders for years, and that large firms come back. It gives no rule for when lenders
stop. These are this model's own, with no source: that lenders lend against sales at the first year's terms for each
size; that the firm in between borrows at the normal rate of return; that a firm is refused
when it has owed more than it is worth for `patience` years, 3, which is the span over which
Banerjee and Hofmann count a firm as kept alive by its lenders, which is their definition and
not a measure of how long lenders wait; what a restructuring writes off; the proportions of
one country in one year for every year; and the sizes that divide the groups, fixed in the
first year; and `owners_span`, 5 years (see "The return to owners"). `term`, 7.5 years, is this model's own choice, within a range from a source. When one part
in `term` of every debt falls due each year, half of what a firm owes falls due within about
0.69 x `term` years. S&P Global Ratings give the median time left to run on a debt instrument
of firms outside finance across the world as 5.9 years for investment grade (1 January 2024)
and 3.9 years for speculative grade (1 July 2023). These match a `term` of about 9 and about 6,
and 7.5 lies halfway. The figures cover rated debt only, not bank loans, and were read from the
publisher's summaries, because the reports could not be downloaded.

THE COUNT OF FIRMS KEPT ALIVE BY LENDERS

The module also counts firms the way Banerjee and Hofmann do, to compare the model with their
data: firms at least `zombie_age` years in the list (10) that have earned less than their
interest for at least `zombie_years` years in a row (3), as a part of all firms at least 10
years in the list (`zombie_share`), and the part of last year's such firms that are still so
(`zombie_stay`). The count changes nothing. The firms of the first year start at 0 years, so
nothing is counted before the tenth year.

It also counts new firms, to compare with the Census Bureau's count of how many new firms are
still there after five years: the firms in their first year in the list (`new_firms`), and the
firms that entered five years before and are still in the list at the end of the year
(`five_year_survivors`). A firm that was bought counts as gone. These counts change nothing.
The firms of the first year are not counted as new.

THE RETURN TO OWNERS, AND THE FIRMS OWNERS GIVE UP

The book makes production conditional on the normal rate of return: "have your company produce
only if you expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12,
"Is free competition free of power?"). Owners use it "by making industrial activity conditional
on earning a normal rate of return" (chapter 12, "In sum").

Each firm's return to its owners over the year is the earnings that arrived in the year, plus the
change in its worth, divided by its worth a year before. That is the price at which owners held
it. In a merger the buyer's worth a year before takes in its targets' worth, so the return is on
what the merged firm was worth. A firm that was not in the list a year before, or was worth
nothing then, is not measured.
Earnings divided by this year's worth would not do: in this model that gives the normal rate times
risk divided by hype, by the way worth is worked out.

A year counts against a firm when its return falls short of two things:
  - the normal rate of return, "a normal rate of return that all capitalists believe they deserve";
  - the return of all firms together, because owners seek "a differential rate of return ... over
    and above the normal" and "the primal drive of modern business enterprise is not to meet but to
    beat the average" (chapter 12, "Taking stock and looking ahead" and "The differential
    underpinnings of universal sabotage").
A firm short of the normal rate in a year when all firms earn less than it is not counted against,
and nor is a firm short of the average in a year when it earns more than the normal rate.

Owners shut a firm down after `owners_span` such years in a row, 5. This figure has no source. It
is this model's own choice. The book says only "in the long-run". The appendix to chapter 11 gives
a related figure, not this one. It finds that the errors of strategists' forecasts of the earnings
of the S&P 500, 1987 to 2006, follow a cycle whose "peak-to-peak duration ... is four to five
years". That figure measures how long hype in forecasts of the index takes to come round. It does
not measure how long owners keep a firm that earns less than the normal rate.

A firm that owners give up closes as a firm that lenders refuse does: it leaves the list, its
employees are without work until another firm hires them, its buyers turn to the firms left in its
industry, and its lenders lose its debt. The rule takes no account of a firm's size. A firm that
closes in a year neither buys nor is bought in it (core.py). So a firm that it planned to buy stays
in the list with its own debt, and a firm that closes as it was to be bought counts among the closed
firms, with its own debt written off.

The module publishes the return of all firms together (`owners_return`), the part of all employees
who work in firms whose return fell short of the normal rate (`short_of_normal`), the firms owners
gave up (`given_up`) and their employees as a part of all employees (`given_up_employees`). A firm
given up is counted in `failures` too. Nothing is measured in the first year. With `owners_give_up`
off, owners keep every firm and only lenders close firms.

In the default run from 30,000 firms (seed 0) the return of all firms together lies between minus
15 and plus 41 per cent a year, because the worth of nearly every firm rises and falls together.
That is why a firm is judged against the average as well as against the normal rate.

A firm whose markup has fallen to almost nothing can still return more than the normal rate, when
other income, such as interest on the public debt it holds, keeps its earnings and its worth up.
Owners keep such a firm. Its markup does not fall below what the computer can hold while the
sabotage module undercuts each firm in proportion to its own markup (setting undercut_by_margin).

WHAT IS MISSING

The count of firms kept alive by lenders is almost nil in the full run, never above 1 firm in
10,000 in a year from 30,000 firms, against about 12 per cent of listed firms in Banerjee and Hofmann's count. The
main reason is that almost no firm earns less than its interest at all. No markup falls below
zero, so no firm earns less than nothing, and the lowest 1 per cent of firms earn about 5 per
cent of their sales. Lenders closing firms is a small part of it: with lenders that never refuse,
the count is still never above 2 firms in 1,000. Most firms that Banerjee and Hofmann count make losses
(Banerjee and Hofmann 2018: "the median ICRs are below minus 7"), owners value them above other
firms, and they raise new shares worth about 18 per cent of their assets in a year (Banerjee and
Hofmann 2020, Table A1). So owners carry most of them, not lenders. The model has no firm that
makes a loss and no owner who pays in to cover one.


Nobody receives a failed firm's equipment: with the capacity module on, the equipment is lost
with the firm. Borrowing against sales buys nothing: that debt follows the firm's sales, and its sales
do not follow its debt. Only a loan for equipment (sales module) pays for something.
"""
import numpy as np
from core import Dissolve, Scale, Publish, SetAttribute, WriteOff, OWNERS, dominant_positions
from modules.sales import UNCOVERED, PLANT_LENT, PRICE_LENT

DEBT = "debt"            # each firm's debt, in money
INTEREST = "interest"    # the interest a firm owes on it in a year, in money, at the rates at which it was lent
UNDER = "years owing more than worth"   # the years in a row that a firm has owed more than it is worth
AGE = "years in the list"                # the years a firm has been in the list; the firms of the first year start at 0
BELOW = "years earning less than interest"   # the years in a row that a firm has earned less than its interest
WORTH_BEFORE = "worth a year before"     # each firm's capitalization a year before, for the return to its owners; a buyer adds its targets'
WRITTEN_OFF = "debt of firms that closed or were restructured"   # this module's write-off in the core's record
SHORT_YEARS = "years short of the normal rate and the average"   # years in a row a firm's return to owners fell short of both
ROUNDING = 1e-9          # a return short of a bar by less than this is rounding; the core's check of the books allows the same


class Failure:
    name = "failure"
    reads = ("interest_share",)
    supplies = ("failures", "failed_employees", "failed_by_industry", "closed_employees", "restructurings", "interest_owed",
                "debt_owed", "debt_lost", "short_of_cover", "interest_cover", "zombie_share", "zombie_stay", "new_firms",
                "five_year_survivors", "owners_return", "short_of_normal", "given_up", "given_up_employees")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "failures": ("Firms that failed", "number", "Firms that closed in the year: firms outside the top 100 that lenders refused, and firms that owners gave up."),
        "failed_employees": ("Employees of failed firms", "share", "Employees of the firms that closed in the year, as a part of all employees."),
        "restructurings": ("Top 100 firms restructured", "number", "Top 100 firms that failed in the year and were kept going by their lenders."),
        "interest_owed": ("Interest owed", "share", "Interest that the firms left owe, as a part of their earnings."),
        "debt_owed": ("Debt owed by firms", "number", "The debt that the firms left owe, in money."),
        "debt_lost": ("Debt lost by lenders", "share", "Debt of firms that closed, and debt written off in restructurings, as a part of all debt owed before them."),
        "short_of_cover": ("Firms carried by lenders", "share", "Employees of firms outside the top 100 whose earnings fell short of their interest, as a part of all their employees."),
        "interest_cover": ("Interest cover", "times", "Earnings divided by interest owed, over the firms outside the top 100."),
        "zombie_share": ("Firms kept alive by lenders", "share", "Firms at least 10 years in the list that earned less than their interest for at least 3 years in a row, as a part of all firms at least 10 years in the list. Counted the way Banerjee and Hofmann count listed firms."),
        "zombie_stay": ("Firms kept alive that stay so", "share", "Of last year's firms kept alive by lenders, the part that are still so this year. A firm that closed or was bought counts as one that left."),
        "new_firms": ("New firms", "number", "Firms in their first year in the list. None are counted in the first year of a run."),
        "five_year_survivors": ("New firms still there after five years", "number", "Firms that entered the list five years before and are still in it at the end of this year. The firms of the first year are not counted."),
        "owners_return": ("Return to owners", "rate", "Earnings of the year plus the change in worth, divided by worth a year before, for all firms that were in the list a year before."),
        "short_of_normal": ("Employees of firms short of the normal rate", "share", "Employees of firms whose return to owners over the year was below the normal rate of return, as a part of all employees."),
        "given_up": ("Firms given up by owners", "number", "Firms that owners shut down in the year, because in each of the last 5 years their return to owners fell short of the normal rate of return and of the return of all firms together."),
        "given_up_employees": ("Employees of firms given up by owners", "share", "Employees of the firms that owners shut down in the year, as a part of all employees."),
    }

    def __init__(self, on=True, small_burden=5.92, medium_burden=3.48, large_burden=1.90,
                 small_rate=7.8, medium_rate=5.1, large_rate=3.9, small_part=0.5, large_part=0.1,
                 term=7.5, patience=3, restructuring_risk=0.5, top=100, zombie_years=3, zombie_age=10,
                 owners_give_up=True, owners_span=5):
        self.on = on                                  # False switches the module off: no firm fails and nothing else changes
        self.small_burden = small_burden              # interest paid by a small firm for each 100 of its sales in the first year; only the proportions among the three count
        self.medium_burden = medium_burden            # the same for a firm that is neither small nor large
        self.large_burden = large_burden              # the same for a large firm
        self.small_rate = small_rate                  # the rate a small firm borrows at, for each medium_rate that a firm in between pays
        self.medium_rate = medium_rate                # a firm in between borrows at the normal rate of return
        self.large_rate = large_rate                  # the same for a large firm
        self.small_part = small_part                  # the part of all firms, counted from the smallest by sales, that are small
        self.large_part = large_part                  # the part of all firms, counted from the largest by sales, that are large
        self.term = term                              # years over which a debt falls due: one part in `term` each year
        self.patience = patience                      # years in a row that lenders carry a firm that owes more than it is worth
        self.restructuring_risk = restructuring_risk  # rise in the risk of a firm of dominant capital when its lenders restructure it
        self.top = top                                # the number of firms counted as dominant capital, as in the book
        self.zombie_years = zombie_years              # for the measure only: years in a row of earning less than interest
        self.zombie_age = zombie_age                  # for the measure only: the years a firm must have been in the list
        self.owners_give_up = owners_give_up          # False: owners keep every firm, and only lenders close firms
        self.owners_span = owners_span                # years in a row of falling short before owners shut a firm down; this model's own choice, no source
        self.zombies = 0.0                            # last year's count of firms kept alive by lenders
        self.seen = 0                                 # years this module has run, for the counts of new firms
        self.terms = None                             # the two sizes that divide the groups, set in the first year

    def register(self, L):
        L.add_attribute(DEBT, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(INTEREST, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(UNDER, 0.0, 0.0, owner=self.name)
        L.add_attribute(AGE, 0.0, 0.0, owner=self.name)
        L.add_attribute(BELOW, 0.0, 0.0, owner=self.name)
        L.add_attribute(WORTH_BEFORE, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(SHORT_YEARS, 0.0, 0.0, owner=self.name)

    def start(self, L):
        return {"failures": 0.0, "failed_employees": 0.0, "failed_by_industry": np.zeros(L.sector_of.size),
                "closed_employees": np.zeros(L.sector_of.size), "restructurings": 0.0, "debt_lost": 0.0, "short_of_cover": 0.0,
                "interest_cover": 0.0, "zombie_share": 0.0, "zombie_stay": 0.0, "new_firms": 0.0, "five_year_survivors": 0.0, "owners_return": 0.0,
                "short_of_normal": 0.0, "given_up": 0.0, "given_up_employees": 0.0}

    def groups(self, L):
        """Each firm's group by size: 0 small, 1 in between, 2 large."""
        size = L.n * L.p / L.shared["wage"]           # sales counted in wages, so that a rise of all wages moves nobody
        if self.terms is None:
            self.terms = tuple(np.quantile(size, [self.small_part, 1.0 - self.large_part])) if len(L) else (0.0, 0.0)
        small_below, large_from = self.terms
        return np.where(size >= large_from, 2, np.where(size < small_below, 0, 1))

    def rates(self):
        """The rate of each group, as a multiple of the normal rate of return."""
        return np.array([self.small_rate, self.medium_rate, self.large_rate]) / self.medium_rate

    def first_year(self, L):
        """Each firm's debt and interest in the first year, and the debt that lenders lend for each unit of sales."""
        g = self.groups(L)
        weight = np.array([self.small_burden, self.medium_burden, self.large_burden])
        sales = L.n * L.p
        share = max(float(L.accounts.get("interest_share", 0.0)), 0.0)
        scale = share * (L.n * np.maximum(L.e, 0.0)).sum() / max((weight[g] * sales).sum(), 1e-300)
        self.lend = scale * weight / (self.rates() * L.shared["nrr"])
        debt = self.lend[g] * sales
        return debt, debt * self.rates()[g] * L.shared["nrr"]

    def year(self, L):
        """This year's interest, each firm's debt and interest at the end of the year if lenders go on lending, and
        which firms earn less than their interest."""
        if self.terms is None:
            debt, interest = self.first_year(L)
        else:
            debt, interest = L.extra[DEBT].copy(), L.extra[INTEREST].copy()
        g = self.groups(L)
        lends = self.lend[g] * L.n * L.p              # what lenders lend against the firm's sales
        rate = self.rates()[g] * L.shared["nrr"]      # this year's rate for a firm of its size
        kept = debt * (1.0 - 1.0 / self.term)         # what does not fall due this year keeps its rate
        planned = np.maximum(lends, kept)
        borrowed = planned - kept
        repaid = np.maximum(debt - planned, 0.0)
        earnings = L.n * np.maximum(L.e, 0.0)
        short = np.maximum(interest + repaid - earnings, 0.0)   # what lenders lend to cover what the firm cannot pay
        # and what they lent it last year for a loss beyond its earnings, when buyers did not pay back its wages
        short = short + L.extra.get(UNCOVERED, 0.0)
        # and what they lent it last year for equipment it could not pay for from what it kept (sales module, firm by firm)
        if PLANT_LENT in L.extra:
            short = short + L.extra[PLANT_LENT]
        # and what they lent it last year for the part of a price it could not pay out of its own money (sales module)
        if PRICE_LENT in L.extra:
            short = short + L.extra[PRICE_LENT]
        new_interest = interest * (1.0 - 1.0 / self.term) + rate * (borrowed + short)
        return interest, planned + short, new_interest, interest > earnings

    def owners_return(self, L, K):
        """Each firm's return to its owners over the year just ended, on its worth a year before, the return of
        all firms together, and which firms were measured: those that were in the list a year before."""
        before = L.extra[WORTH_BEFORE]
        seen = before > 0
        gained = L.earnings() + K
        R = np.where(seen, gained / np.where(seen, before, 1.0) - 1.0, 0.0)
        whole = float(gained[seen].sum() / before[seen].sum() - 1.0) if seen.any() else 0.0
        return R, whole, seen

    def given_up(self, L, R, seen, whole):
        """The firms whose owners give them up this year, and the years in a row each firm has fallen short.

        A year counts against a firm when its return to its owners (owners_return) is below the normal rate of
        return and below the return of all firms together. Owners give the firm up after `owners_span` such years
        in a row. A year in which the firm was not measured breaks the run."""
        # A firm whose earnings, hype and risk do not change returns exactly the normal rate when its risk is 1.
        # A return counts as short only by more than rounding, so that rounding alone never closes a firm.
        bar = min(float(L.shared["nrr"]), whole)
        short = seen & (R < bar - ROUNDING * (1.0 + abs(bar)))
        years = np.where(short, L.extra[SHORT_YEARS] + 1.0, 0.0)
        gives_up = self.owners_give_up and self.owners_span > 0
        return (years >= self.owners_span) & (L.n > 0) & gives_up, years

    def propose(self, L, rng):
        if not self.on:                               # nobody fails, and firms owe the terms that lenders set
            return [Publish("interest_owed", float(L.accounts["interest_share"]), self.name)]
        k, n = L.sector_of.size, L.n
        interest, debt, owed, short = self.year(L)
        K = L.cap()
        dominant = np.zeros(len(L), dtype=bool)
        dominant[dominant_positions(L, self.top)] = True
        under = np.where(debt > K, L.extra[UNDER] + 1.0, 0.0)   # the firm owes more than it is worth, this year too
        refused = (under >= self.patience) & (n > 0)
        # The return to owners on what each firm was worth a year before, and the firms owners give up.
        R, whole, seen = self.owners_return(L, K)
        given_up, short_years = self.given_up(L, R, seen, whole)
        closes, restructured = (refused & ~dominant) | given_up, refused & dominant & ~given_up
        # A restructured firm keeps the debt of the average firm for what it is worth after its risk has risen.
        good = ~refused & (K > 0)
        average = debt[good].sum() / K[good].sum() if K[good].sum() > 0 else 0.0
        written = np.where(restructured, average * np.maximum(K, 0.0) / (1.0 + self.restructuring_risk), debt)
        with np.errstate(divide="ignore", invalid="ignore"):
            owed = np.where(restructured, np.where(debt > 0, owed * written / debt, 0.0), owed)
        gone = np.where(closes, debt, np.where(restructured, debt - written, 0.0))   # lenders' claims that end this year
        lost = float(gone[closes].sum() + gone[restructured].sum())
        before = float(debt.sum())
        debt = written
        employed = n.sum()
        small = ~dominant
        small_n = max(n[small].sum(), 1e-300)
        by_industry = np.bincount(L.ind[closes], n[closes], k) / np.maximum(np.bincount(L.ind, n, k), 1e-300)
        earnings = n * np.maximum(L.e, 0.0)
        left = ~closes
        under = np.where(restructured, 0.0, under)
        # The measure of Banerjee and Hofmann, counted over firms, before any firm closes. It changes nothing.
        was = (L.extra[BELOW] >= self.zombie_years) & (L.extra[AGE] >= self.zombie_age)
        below = np.where(short, L.extra[BELOW] + 1.0, 0.0)
        age = L.extra[AGE] + 1.0
        old = age >= self.zombie_age
        zombie = old & (below >= self.zombie_years)
        stay = float((was & zombie).sum() / self.zombies) if self.zombies > 0 else 0.0
        short_of_normal = seen & (R < L.shared["nrr"])
        self.seen += 1
        self.zombies = float(zombie.sum())
        changes = [SetAttribute(DEBT, debt, self.name), SetAttribute(INTEREST, owed, self.name),
                   SetAttribute(UNDER, under, self.name),
                   SetAttribute(AGE, age, self.name), SetAttribute(BELOW, below, self.name),
                   SetAttribute(WORTH_BEFORE, K, self.name),
                   SetAttribute(SHORT_YEARS, short_years, self.name),
                   Publish("owners_return", whole, self.name),
                   Publish("given_up", float(given_up.sum()), self.name),
                   Publish("given_up_employees", float(n[given_up].sum() / max(employed, 1e-300)), self.name),
                   Publish("short_of_normal", float(n[short_of_normal].sum() / max(employed, 1e-300)), self.name),
                   Publish("zombie_share", float(zombie.sum() / old.sum()) if old.any() else 0.0, self.name),
                   Publish("zombie_stay", stay, self.name),
                   # Counts of new firms, to compare with Census Bureau data. They change nothing.
                   Publish("new_firms", float((age == 1).sum()) if self.seen > 1 else 0.0, self.name),
                   Publish("five_year_survivors", float(((age == 6) & left).sum()) if self.seen > 6 else 0.0, self.name),
                   Publish("failures", float(closes.sum()), self.name),
                   Publish("failed_employees", float(n[closes].sum() / max(employed, 1e-300)), self.name),
                   # the sabotage module counts this next year as capacity that has left the industry
                   Publish("failed_by_industry", by_industry, self.name),
                   # the green-field module has the firms left in each industry hire this many next year
                   Publish("closed_employees", np.bincount(L.ind[closes], n[closes], k), self.name),
                   Publish("restructurings", float(restructured.sum()), self.name),
                   # the debt module reports these next year
                   Publish("interest_owed", float(interest[left].sum() / earnings[left].sum()) if earnings[left].sum() > 0 else 0.0,
                           self.name),
                   Publish("debt_owed", float(debt[left].sum()), self.name),
                   Publish("debt_lost", lost / before if before > 0 else 0.0, self.name),
                   Publish("short_of_cover", float((n[small] * short[small]).sum() / small_n), self.name),
                   Publish("interest_cover", float(earnings[small].sum() / interest[small].sum())
                           if interest[small].sum() > 0 else 0.0, self.name)]
        if closes.any() or restructured.any():
            # The owners of firms held the debt, as they hold the shares; the core records what they lost.
            changes.append(WriteOff(WRITTEN_OFF, np.maximum(gone, 0.0), self.name, OWNERS))
        if restructured.any():
            changes.append(Scale("risk", np.where(restructured, 1.0 + self.restructuring_risk, 1.0), self.name))
        if closes.any():
            changes.append(Dissolve(np.flatnonzero(closes), self.name))
        return changes
