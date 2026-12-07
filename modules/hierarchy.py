"""Module 29: hierarchy inside the firm, and each firm's own pay.

THE RULE IN PLAIN WORDS

The core (the part of the code in core.py that keeps the list of firms and does the
bookkeeping) holds how many employees each firm has. It holds nothing about who inside a firm
commands whom. This module applies Blair Fix's hierarchy model to the list of firms. From the number of
employees of each firm it works out the ranks of a chain of command, the number of people in
each rank, and the average pay of each rank. Pay rises from rank to rank, and a larger firm has
more ranks, so a larger firm pays more on average. With `own_pay` on, each firm pays its
employees that average (part 4), and the module sets it in the list of firms as a cost marked as pay.
The module then reports how pay is distributed, in particular the pay of the top rank and the
gap between large and small firms. With `own_pay` off, every firm pays the one wage, the module
changes nothing, and every other figure of a run is the same with the module on or off.

  1. Ranks. Rank 1 is the bottom of a firm. Each higher rank holds fewer people than the rank
     below it. The number of people in one rank divided by the number in the rank above is
     the span of control. The span of control between rank h-1 and rank h is a * exp(b * h)
     (Fix's equation 13), so it widens toward the top. The number of people in rank h is the
     number in rank 1 divided by all the spans up to h, rounded down to a whole number (Fix's
     equation 16). The top rank is the last rank that still holds at least one person (Fix's
     equation 19). The same a and b apply to every firm, as in Fix's model.
  2. From total employees to the bottom rank. The list of firms gives the total employees of a firm
     and not the size of its bottom rank. The module does what Fix does (his section E.3): it
     works out the total for a long list of bottom ranks and reads the bottom rank back from
     the total. The bottom rank then takes whatever is left after the higher ranks are
     counted, so the ranks add up to the firm's employees exactly. A firm with fewer than
     one employee has one rank.
  3. Pay by rank. The average pay of rank h is the average pay of rank h-1 times r to the
     power h (Fix's equations 21 and 22), so the step in pay also widens toward the top. The
     number r is Fix's pay-scaling parameter.
  4. The level of pay. Each firm's average pay is the pay of its bottom rank times the
     average of its ranks' multiples (Fix's equation 24). The bottom rank is paid the same in
     every firm. That pay is set each year so that the average pay of all employees of all
     firms is the wage. A firm's own pay is then its average multiple divided by the average
     multiple of all employees, as a multiple of the wage. A firm of one employee pays 0.67 of
     the wage in a typical run, and a firm of 10,000 about 1.05. The list of firms holds the
     difference from the wage as a cost marked as pay (core.py). It is in the firm's price,
     and the markup is added to it. Wage earners receive it with the wage. The module sets it
     at the start of each year from the firm's employees at that time. A new firm pays the
     wage until the next year. With `own_pay` off, the module reads the one wage as the average pay of
     every firm and sets the bottom rank so that the pay of all ranks adds up to the firm's
     employees times the wage.
 4a. Organised employees. When the labour module runs, it publishes the part of each industry's
     employees who are organised. In every rank of a firm that part is paid exp(union_premium)
     times what the rest of the rank is paid. So a firm whose industry has half its employees
     organised pays 1.08 times a firm of the same size whose industry has none. The premium is
     part of the firm's own pay, and the level of part 4 is set with it, so all employees of
     firms still average the wage. Organised employees gain against other employees and not
     against owners. The labour module acts against owners through the markup.
     Without the labour module, or with `union_premium` 0, this part does nothing.
 4b. Earnings per employee. A firm that earns more per employee pays its bottom rank more, and
     every higher rank rises in step with it. Each firm's bottom-rank pay is multiplied by
     (1 + max(e, 0) / wage) ** earnings_link, where wage + max(e, 0) is the firm's value added
     per employee above the zero-surplus floor. Loss-making firms sit at 1 and do not push wages
     toward zero. All employees of all firms still average the wage. With `earnings_link` 0,
     this part does nothing.
 4c. Industry pay agreements. When a module publishes `industry_pay_factor` by industry for employer
     agreements on pay or hiring, each firm's bottom-rank pay multiplies by its industry's factor
     before setting the overall wage level. When nothing publishes it, the factor is 1.
 4d. Statutory minimum-wage floor. When module 48 (`labour_law`) publishes `labour_wage_floor` above 0
     (as a fraction of the average wage across all employees), no firm pays its bottom rank less than
     that floor, while the unconstrained firms' pay is scaled so that all employees of all firms still
     average the wage. When `labour_wage_floor` is 0 or absent, this part does nothing.
  5. The pay of the top rank. The pay of the top rank divided by the average pay of the firm
     is the ratio Fix calls the CEO pay ratio (his equation 25). The module reports it as a
     multiple of the wage.
  6. Hierarchical power. Fix defines a person's hierarchical power as the number of
     subordinates plus one, taken as an average for the rank (his equations 28 to 30). For
     the top rank this is the employees of the firm divided by the people in the top rank.
  7. Readouts, published every year and measured at the start of the year:
       hierarchy_ranks_average       ranks in the firm of the average employee
       hierarchy_ranks_dominant      average number of ranks in the hundred largest firms
       hierarchy_ranks_most          ranks in the firm with the most ranks
       hierarchy_top_pay_median      top-rank pay of the median firm, as a multiple of the wage
       hierarchy_top_pay_99          top-rank pay of the firm at the 99th percentile of firms
       hierarchy_top_pay_dominant    average top-rank pay in the hundred largest firms
       hierarchy_top_pay_highest     the highest top-rank pay of any firm
       hierarchy_power_dominant      average hierarchical power of the top rank in the hundred largest firms
       hierarchy_top_percent_share   part of all pay that goes to the best paid one per cent of employees
       hierarchy_top_percent_held    part of the best paid one per cent who work in the hundred largest firms
       hierarchy_gini                Gini index of pay among all employees (0 is equal pay)
       hierarchy_tail_exponent       exponent of a power law fitted to the pay of the best paid one
                                     per cent, with Fix's estimator (his equation 5); a smaller
                                     exponent means a fatter tail
       hierarchy_pay_large_small     average pay in firms of at least 500 employees divided by
                                     average pay in firms of fewer than 20, from the list of firms
       hierarchy_pay_dominant        average pay in the hundred largest firms divided by the
                                     average pay of all employees, from the list of firms
       hierarchy_base_pay_gini       Gini index of bottom-rank pay between firms, each firm
                                     counted once
       hierarchy_ownership_share     part of employees' income that comes from ownership, by part 8
       hierarchy_ownership_top_percent  the same part for the best paid one per cent of employees
       hierarchy_top_percent_ownership  part of all employees' ownership income (by part 8) that goes
                                     to the best paid one per cent of employees
  8. Income from ownership. Fix proposes that the part of a person's income that comes from
     owning firms rises with their hierarchical power: 0.05 times its logarithm (his equation
     3). The module applies this to every rank. It treats a rank's pay as the
     income that does not come from ownership, so a person whose part from ownership is k has
     an income of pay / (1 - k). This part pays nothing directly to ranks, and its overall share
     can be compared with the capitalist share of income that the model's owners receive. When
     `from_hierarchy` is on in `public_debt` or `owners`, those modules read
     `hierarchy_top_percent_share` and `hierarchy_top_percent_ownership` to split household
     pension and property holdings between the richest 1 per cent and other households from the
     hierarchy of firms rather than from a fixed historical year.

A firm's own pay changes its price and the wage bill. It changes no firm's earnings or
capitalization directly.

WHAT IT IS BASED ON

  - Blair Fix, "A Hierarchy Model of Income Distribution" (Working Papers on Capital as Power,
    2018), record 540 of the authors' archive. The companion paper "Hierarchy and the
    Power-Law Income Distribution Tail" (record 546) prints the same equations.
    Appendix D states the three assumptions the rule uses: "Firms are hierarchically
    structured, with a span of control that increases exponentially with hierarchical
    level." "The ratio of mean pay between adjacent hierarchical levels increases
    exponentially with hierarchical level." The third, lognormal dispersion of pay inside a
    rank, is left out here. Parts 1 to 6 are his equations 13, 16, 19, 21 to 25 and 28 to 30.
  - The same paper, on what the model is: "The hierarchy model is not built on micro
    principles. It is not dynamic, and it is not agent based." "It is essentially an
    extrapolation." That is why the module applies the model to the list of firms afresh each year.
  - The same paper, on what it finds: "the tail of the distribution is almost completely
    determined by hierarchy". "The model suggests that without large, hierarchically
    organized firms, there would be no power law distribution of top incomes." "Top earning
    US executives, as well as the wealthiest Americans, work for (or own) firms that are much
    larger than those of the general population."
  - The same paper, on the tie to capital as power: "Building on Nitzan and Bichler's capital
    as power hypothesis, I propose that capitalist income is derived from power -
    hierarchical power. By owning firms, capitalists earn the legal right to helm firm
    hierarchies. From this position of power, capitalists can partition firm income streams
    as they see fit." And: "I propose that one's power within a social hierarchy is
    proportional to the number of subordinates under one's control."
  - Capital as Power (2009), chapter 14, on why the list of firms counts employees: "Ever since they
    first emerged in the power civilizations of the ancient river deltas, hierarchical
    organizations have been measured by 'head', or capita. They have been counted in slaves,
    soldiers, serfs, religious followers, factory workers and now, more generically, in
    employees. The number of 'heads' under one's immediate command - relative to the number
    of heads commanded by others - is indicative of one's immediate power." Fix's measure of
    hierarchical power counts the same heads rank by rank.

  - The book, chapter 12, "The markup and the target rate of return", on how firms set
    prices: "they started by calculating what they considered to be 'normal' unit cost ...;
    they tacked onto this cost a 'conventional' markup". A firm's own pay is part of its unit
    cost, so the markup is added to it and does not absorb it.
  - For comparison only, and not an input: in the Census Bureau's Statistics of US Businesses, annual
    payroll per employee in firms of at least 500 employees was 1.43 times that in firms of
    fewer than 20 in 2017, and 1.49 times in 2021 (scorecard test `pay_gap`).
  - Part 4a. Henry Farber, Daniel Herbst, Ilyana Kuziemko and Suresh Naidu, "Unions and
    Inequality over the Twentieth Century" (Quarterly Journal of Economics, 2021), from
    household surveys of 1936 to 2016: "the premium remains somewhere between ten and twenty
    log points over a nine-decade period that saw density ... both increase and then
    decrease." The premium is the gap in income between union households and similar
    households without a union member. The setting is the middle of that range, 0.15. The
    same paper reports earlier estimates of about 15 and 16 per cent. Jordan Brennan, "Rising
    Corporate Concentration, Declining Trade Union Power, and the Growing Income Gap" (2016),
    a study that uses the book's account of inflation: "labor unions are progressively
    redistributive - they redistribute income from capital to labor and from the upper to the
    lower income brackets". Part 4a gives the second of these. The book, chapter 14,
    "Government capitalized", says a firm's differential earnings "depend on the relative
    strength of DaimlerChrysler's labour unions".
  - Part 4b. David Card, Ana Rute Cardoso, Joerg Heining and Patrick Kline, "Firms and Labor
    Market Inequality: Evidence and Some Theory" (Journal of Labor Economics, 2018, S13-S70),
    survey matched worker-firm studies of rent sharing. Across third-generation studies that
    control for who the employees are, the elasticity of wages with respect to value added per
    worker lies between 0.05 and 0.10 (Table 1 and section II; 0.075 is the middle of that
    range), with a flat floor at the zero-surplus threshold where firms have no positive surplus
    to share (Card, Cardoso and Kline 2016; Card and others 2018, section II.B). No study splits
    this elasticity by whether employees are organised, so the same elasticity applies across firms.
  - Part 8. Fix (2018), sections 3.4 and 3.5: "I define the CEO capitalist income fraction as the
    portion of total income received from stock options". From about 40,000 US chief
    executives in 1992 to 2015 he fits "Kfrac = 0.05 ln(P)". He reports that his model with
    this gradient "accurately predicts how capitalist income share increases with income size
    in the United States" and reproduces "the capitalist share of national income".

RULES MADE FOR THIS MODEL

The form of parts 1, 3, 5 and 6 is Fix's. The numbers are not. Both papers print the equations
and draw the fitted values in charts, and neither prints them as figures.

  - The two numbers for the span of control are read from the axes of Fix's Figure 29, which
    draws a between 0.8 and 1.6 and b between 0.075 and 0.175. The settings are the middle of
    each range.
  - Fix gives every firm its own pay-scaling parameter, drawn from a distribution fitted to the
    pay of chief executives in a commercial database. His charts draw it between 1.0 and 1.3.
    The module uses one value for every firm, 1.1, which is this model's own choice.
  - Fix also draws the pay of every firm's bottom rank from a gamma distribution fitted to the
    same database, whose Gini index between firms is "roughly 0.35". The module draws neither
    number. Both are fitted to what firms paid, which is an outcome, and a random draw would
    give no cause for it. Firms differ in pay by size, by the organisation of their industry
    and by their value added per employee.
  - Applying `earnings_link` uniformly across all ranks of a firm (through its bottom-rank pay)
    and measuring value added per worker holding worker composition fixed at `wage + max(e, 0)`
    is this model's own choice.
  - The module applies the union premium to the organised part of every rank, top ranks
    included. The sources measure it for households and not by rank.
  - The module sets the level of pay so that all employees of firms average the wage. This keeps
    the wage as the model's average pay, which other modules read.
  - The wage bill includes the pay of the top ranks. This follows the national accounts that the
    model's capitalist share is compared with, where the pay of executives is compensation of
    employees.
  - In part 2 the bottom rank takes the remainder, so that the ranks add up to employees that
    are not whole numbers. Fix's firms have whole numbers of employees.
  - The readouts on dominant capital use the hundred largest firms, as the rest of the model
    does. Fix uses the 350 largest firms.

WHAT IS MISSING

Pay does not differ inside a rank, so the tail of the distribution is a set of steps and the
fitted exponent is rougher than Fix's. Pay differs between firms by size, by the organised part
of the industry and by value added per employee, without worker sorting by skill or occupation
across industries and firms. Bottom-rank pay therefore still differs between firms far less than
in Fix's listed firms: its Gini index is about 0.022 to 0.030 in a default run, against his 0.35
(which covers listed firms only and understates all firms). Agreements
between the firms of an industry on pay and hiring have a slot (`industry_pay_factor`) that no
module yet fills. The pay-scaling
parameter is fixed, so the module cannot show what Fix calls
hierarchical redistribution, in which that parameter rose in the United States after 1980
together with the capitalist share of income. Tying the parameter to the markup or to the
capitalist share would be a rule that Fix does not give. Income from ownership by
hierarchical power (part 8) does not hand a firm's earnings to its top
ranks, and owners stay one party, though `public_debt` and `owners` can read the top 1 per cent's
shares of pay and ownership income to split household holdings. Government agencies and unincorporated
businesses are not in the list of firms, so their hierarchies are not counted. Resistance does not
respond to the pay of the top rank.
"""
import numpy as np
from core import Publish, SetComponent, top_positions

# A cost component marked as pay: what each firm pays its employees above the wage, or below it if
# negative, counted in wages (part 4). Wage earners receive it with the wage.
PAY = "own pay"


class Hierarchy:
    name = "hierarchy"
    reads = ("labour_organisation_by_industry", "labour_wage_floor")
    optional_reads = reads
    supplies = ("hierarchy_ownership_share", "hierarchy_ownership_top_percent", "hierarchy_top_percent_ownership",
                "hierarchy_base_pay_gini",
                "hierarchy_ranks_average", "hierarchy_ranks_dominant", "hierarchy_ranks_most",
                "hierarchy_top_pay_median", "hierarchy_top_pay_99", "hierarchy_top_pay_dominant",
                "hierarchy_top_pay_highest", "hierarchy_power_dominant", "hierarchy_top_percent_share",
                "hierarchy_top_percent_held", "hierarchy_gini", "hierarchy_tail_exponent",
                "hierarchy_pay_large_small", "hierarchy_pay_dominant")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "hierarchy_ranks_average": ("Ranks for the average employee", "number", "Ranks in the firm of the average employee."),
        "hierarchy_ranks_dominant": ("Ranks in the top 100", "number", "Average number of ranks in the top 100 firms."),
        "hierarchy_ranks_most": ("Most ranks in one firm", "number", ""),
        "hierarchy_top_pay_median": ("Top pay in the median firm", "times", "Top-rank pay of the median firm, as a multiple of the wage."),
        "hierarchy_top_pay_99": ("Top pay at the 99th percentile", "times", "Top-rank pay of the firm at the 99th percentile, as a multiple of the wage."),
        "hierarchy_top_pay_dominant": ("Top pay in the top 100", "times", "Average top-rank pay in the top 100, as a multiple of the wage."),
        "hierarchy_top_pay_highest": ("Highest top pay", "times", "Highest top-rank pay of any firm, as a multiple of the wage."),
        "hierarchy_power_dominant": ("Hierarchical power in the top 100", "number", "Average hierarchical power of the top rank in the top 100."),
        "hierarchy_top_percent_share": ("Pay to the best paid 1%", "share", "Part of all pay that goes to the best paid 1% of employees."),
        "hierarchy_top_percent_held": ("Best paid 1% in the top 100", "share", "Part of the best paid 1% who work in the top 100."),
        "hierarchy_gini": ("Gini index of pay", "index", "0 is equal pay."),
        "hierarchy_tail_exponent": ("Tail exponent of pay", "number", "Power-law exponent for the best paid 1%. A smaller exponent means a fatter tail."),
        "hierarchy_pay_large_small": ("Pay in large firms against small", "times", "Average pay in firms of 500 or more employees divided by that in firms of fewer than 20. 0 if either group is empty."),
        "hierarchy_pay_dominant": ("Pay in the top 100", "times", "Average pay in the top 100 firms divided by the average pay of all employees of firms."),
        "hierarchy_ownership_share": ("Income from ownership, by Fix's gradient", "share", "Part of employees' income that would come from ownership if it rose with hierarchical power as Fix finds. Not paid: a readout."),
        "hierarchy_ownership_top_percent": ("Income from ownership of the best paid 1%, by Fix's gradient", "share", "The same part for the best paid 1% of employees."),
        "hierarchy_top_percent_ownership": ("Ownership income to the best paid 1%, by Fix's gradient", "share", "Part of all ownership income (by Fix's gradient) that goes to the best paid 1% of employees."),
        "hierarchy_base_pay_gini": ("Gini index of bottom-rank pay between firms", "index", "Each firm counted once. 0 is the same pay in every firm. Fix (2018) fits about 0.35 on US listed firms."),
    }

    def __init__(self, span_a=1.2, span_b=0.125, pay_scaling=1.1, tail=0.01, largest_firm=1e10,
                 grid=4000, top=100, own_pay=True, large=500, small=20, union_premium=0.15, gradient_slope=0.05,
                 earnings_link=0.075, top_pay_share=None):
        self.own_pay = own_pay          # each firm pays its employees the average pay of its ranks (part 4); False: every firm pays the wage
        self.union_premium = union_premium  # organised employees are paid this many log points more than others of the same rank (part 4a); "the premium remains somewhere between ten and twenty log points" over 1936 to 2016 (Farber, Herbst, Kuziemko and Naidu 2021); 0 switches it off
        self.earnings_link = earnings_link  # elasticity of a firm's bottom-rank pay with respect to its value added per employee, wage + max(e, 0) (part 4b); 0.05 to 0.10 in matched worker-firm studies that allow for who the employees are (Card, Cardoso, Heining and Kline 2018); 0.075 is the middle of that range; 0 switches it off
        self.gradient_slope = gradient_slope  # part of a person's income from ownership per unit of the logarithm of hierarchical power, a readout only (part 8); "Kfrac = 0.05 ln(P)", Fix's fit to the stock options of about 40,000 US chief executives, 1992 to 2015 (Fix 2018, equation 3)
        self.large = large              # the smallest firm counted as large in the readout of the pay gap (Statistics of US Businesses: 500 or more employees)
        self.small = small              # firms below this many employees count as small in that readout (the same tables: fewer than 20)
        self.span_a = span_a            # the span of control between rank h-1 and rank h is span_a * exp(span_b * h) (Fix, equation 13); the value is this model's own choice: Fix prints no value, and 1.2 is the middle of the range on the axis of his Figure 29, which is a reading of a chart
        self.span_b = span_b            # how fast the span of control widens toward the top; the value is this model's own choice: Fix prints no value, and 0.125 is the middle of the range on the axis of his Figure 29, which is a reading of a chart
        self.pay_scaling = pay_scaling  # average pay of rank h is that of rank h-1 times this number to the power h (Fix, equation 21); the value is this model's own choice: Fix prints no value and gives every firm its own, and 1.1 is picked from the range that his charts draw, between 1.0 and 1.3
        self.tail = tail                # the part of employees counted as the top of the distribution; Fix uses the best paid one per cent
        self.largest_firm = largest_firm  # the largest number of employees the table of part 2 covers (a limit of the arithmetic, not of the rule)
        self.grid = grid                # number of entries in that table (a limit of the arithmetic, not of the rule)
        self.top = top                  # the number of largest firms counted as dominant capital
        self.top_pay_share = top_pay_share  # None, or the part of all pay that the best paid 1 per cent receive at the start: pay_scaling is then chosen to give it, and kept for the run (a historical start sets it from data/top_shares.csv)
        if span_a * np.exp(2 * span_b) <= 1.0 or span_b < 0:
            raise ValueError("each rank must hold fewer people than the rank below it")
        if earnings_link < 0:
            raise ValueError("earnings_link cannot be negative")
        # the part of the bottom rank that each rank holds, before rounding down (Fix, equation 16)
        part = [1.0]
        while part[-1] * largest_firm >= 1.0:
            part.append(part[-1] / (span_a * np.exp(span_b * (len(part) + 1))))
        self.part = np.array(part[:-1])
        self.set_scaling(pay_scaling)
        # part 2: total employees for a long list of bottom ranks (Fix, section E.3)
        self.base_list = np.geomspace(1.0, largest_firm, grid)
        self.total_list = self.base_list + np.floor(self.base_list[:, None] * self.part[None, 1:]).sum(axis=1)

    def set_scaling(self, pay_scaling):
        """Pay of rank h as a multiple of the pay of rank 1 (Fix, equation 23)."""
        self.pay_scaling = float(pay_scaling)
        h = np.arange(1, self.part.size + 1)
        self.pay = self.pay_scaling ** (h * (h + 1) / 2.0 - 1.0)

    def fit_scaling(self, L, low=1.0, high=1.6, steps=30):
        """With `top_pay_share` set, the pay_scaling between `low` and `high` at which the best paid 1 per cent receive
        that part of all pay in the opening list of firms, with each firm's own pay at that scaling. The part rises
        with pay_scaling, so halving the interval finds it."""
        target = float(self.top_pay_share)
        for _ in range(steps):
            mid = 0.5 * (low + high)
            self.set_scaling(mid)
            level = 1.0 + self.extra_pay(L) if self.own_pay else None    # each firm's own pay at this scaling
            if self.measure(L, level)["hierarchy_top_percent_share"] < target:
                low = mid
            else:
                high = mid
        self.set_scaling(0.5 * (low + high))

    # ------------------------------------------------------------------ pieces of the rule

    def structure(self, employees):
        """Ranks of every firm. Returns the number of ranks of each firm, and one entry for
        every rank of every firm: the firm, the people in the rank, and the pay of the rank
        as a multiple of the pay of the firm's bottom rank."""
        T = np.asarray(employees, dtype=float)
        base = np.where(T >= 1.0, np.interp(T, self.total_list, self.base_list), T)     # part 2
        ranks = np.ones(T.size, dtype=int)
        above = np.zeros(T.size)
        firms, people, pay = [], [], []
        for h in range(1, self.part.size):                  # h is the position in self.part, so the rank is h + 1
            idx = np.flatnonzero(base * self.part[h] >= 1.0)
            if idx.size == 0:
                break
            count = np.floor(base[idx] * self.part[h])      # part 1
            ranks[idx] = h + 1
            above[idx] += count
            firms.append(idx); people.append(count); pay.append(np.full(idx.size, self.pay[h]))
        bottom = np.maximum(T - above, 1e-12)               # the bottom rank takes the remainder
        firms.append(np.arange(T.size)); people.append(bottom); pay.append(np.ones(T.size))
        return ranks, np.concatenate(firms), np.concatenate(people), np.concatenate(pay)

    def multiples(self, employees):
        """Each firm's average pay as a multiple of the pay of its bottom rank (Fix, equation 24)."""
        count = np.asarray(employees).size
        ranks, firm, people, pay = self.structure(employees)
        return np.bincount(firm, people * pay, count) / np.bincount(firm, people, count)

    def organised(self, L):
        """Part 4a: each firm's pay for the same rank, against a firm whose employees are not organised.
        The organised part of the firm's industry is paid exp(union_premium) times the rest."""
        org = L.accounts.get("labour_organisation_by_industry")
        if org is None or self.union_premium == 0:
            return np.ones(L.n.size)
        return 1.0 + (np.exp(self.union_premium) - 1.0) * np.asarray(org, dtype=float)[L.ind]

    def from_earnings(self, L):
        """Part 4b: each firm's bottom-rank pay rises with its value added per employee, wage + max(e, 0),
        as a power earnings_link (Card, Cardoso, Heining and Kline 2018). Loss-making firms sit at 1."""
        if self.earnings_link == 0:
            return np.ones(L.n.size)
        wage = L.shared["wage"]
        if wage <= 0:
            return np.ones(L.n.size)
        return (1.0 + np.maximum(L.e, 0.0) / wage) ** self.earnings_link

    def agreed_pay(self, L):
        """Part 4c: room for industry agreements on pay and hiring, read from `industry_pay_factor` by
        industry when a module publishes it, before setting the overall wage level."""
        factor = L.accounts.get("industry_pay_factor")
        if factor is None:
            return np.ones(L.n.size)
        return np.asarray(factor, dtype=float)[L.ind]

    def extra_pay(self, L):
        """Part 4: what each firm pays above the wage, counted in wages. Each firm's bottom rank varies by
        organised labour (part 4a), value added per employee (part 4b), any industry agreement (part 4c)
        and any statutory minimum-wage floor (`labour_wage_floor`, part 4d), at the level at which all
        employees of firms average the wage."""
        n = L.n
        if n.size == 0 or n.sum() <= 0:
            return np.zeros(n.size)
        mult = self.multiples(n)
        raw_base = self.organised(L) * self.from_earnings(L) * self.agreed_pay(L)
        M = mult * raw_base
        scale = float(n.sum() / (n * M).sum())
        floor = float(L.accounts.get("labour_wage_floor", 0.0))
        if floor > 0.0:
            tot_emp = float(n.sum())
            base = np.maximum(raw_base * scale, floor)
            for _ in range(6):
                tot = float((n * mult * base).sum())
                if tot <= 0.0 or abs(tot - tot_emp) <= 1e-13 * tot_emp:
                    break
                free = raw_base * scale > floor
                if not free.any():
                    base = base * (tot_emp / tot)
                    break
                locked = float((n[~free] * mult[~free] * floor).sum())
                rem = tot_emp - locked
                if rem <= 0.0:
                    base = base * (tot_emp / tot)
                    break
                scale = rem / float((n[free] * mult[free] * raw_base[free]).sum())
                base = np.maximum(raw_base * scale, floor)
            return mult * base - 1.0
        return M * scale - 1.0

    def gradient(self, firm, people, pay, count, n):
        """Part 8: the part of each rank's income that Fix's capitalist gradient counts as income from
        ownership, 0.05 times the logarithm of the rank's hierarchical power (his equation 3). The power
        of a rank is one plus the people in the ranks below it, per person in the rank (his equations
        28 to 30). The entries of one firm run from rank 2 upward and end with the bottom rank."""
        level = np.arange(firm.size)
        level[firm.size - count:] = -1                     # the last `count` entries are the bottom ranks
        order = np.lexsort((-level, firm))                 # each firm's entries together, its top rank first
        held = np.cumsum(people[order])
        first = np.searchsorted(firm[order], np.arange(count))
        at_or_above = np.empty(firm.size)
        at_or_above[order] = held - (held - people[order])[first][firm[order]]
        below = np.maximum(n[firm] - at_or_above, 0.0)
        return self.gradient_slope * np.log(1.0 + below / np.maximum(people, 1e-12))

    def measure(self, L, level=None):
        """The readouts, from the list of firms as it is at the time. Pay is in multiples of the wage. `level` is each
        firm's average pay, if not the one in the list of firms."""
        n = L.n
        count = len(L)
        ranks, firm, people, pay = self.structure(n)
        # part 4: each firm's average pay is its own pay in the list of firms (the wage when no firm has its own)
        mean_multiple = np.bincount(firm, people * pay, count) / np.bincount(firm, people, count)
        level = L.own_pay() if level is None else level
        base_pay = level / mean_multiple                   # pay of each firm's bottom rank, as a multiple of the wage
        owned = self.gradient(firm, people, pay, count, n)  # part 8
        pay = pay / mean_multiple[firm] * level[firm]      # pay of each rank as a multiple of the wage
        top_pay = self.pay[ranks - 1] / mean_multiple * level   # part 5 (Fix, equation 25)
        top_people = np.where(ranks > 1, np.floor(np.interp(n, self.total_list, self.base_list) * self.part[ranks - 1]), n)
        power = n / np.maximum(top_people, 1e-12)           # part 6, for the top rank
        dominant = top_positions(L.cap(), np.arange(count), self.top)

        # the distribution of pay among all employees, best paid first
        order = np.argsort(-pay, kind="stable")
        x, w, c, k_ = pay[order], people[order], firm[order], owned[order]
        everyone, all_pay = w.sum(), (w * x).sum()
        cutoff = self.tail * everyone
        before = np.cumsum(w) - w
        inside = np.clip(cutoff - before, 0.0, w)           # people of each entry who are among the best paid
        last = min(int(np.searchsorted(np.cumsum(w), cutoff)), x.size - 1)
        logs = (inside * np.log(x / x[last])).sum()
        is_dominant = np.zeros(count, dtype=bool)
        is_dominant[dominant] = True
        # Gini index from the entries in rising order of pay
        xa, wa = x[::-1], w[::-1]
        s = np.cumsum(wa * xa)
        gini = 1.0 - (wa * (2 * s - wa * xa)).sum() / (everyone * all_pay)

        # the gap in average pay between large and small firms, and the pay of the top 100
        paid = n * level
        large, small = n >= self.large, n < self.small
        gap = (float((paid[large].sum() / n[large].sum()) / (paid[small].sum() / n[small].sum()))
               if n[large].sum() > 0 and n[small].sum() > 0 else 0.0)
        top100 = float((paid[dominant].sum() / n[dominant].sum()) / (paid.sum() / n.sum()))

        # part 8: pay is the income that does not come from ownership, so a person whose part from
        # ownership is k has an income of pay / (1 - k), of which pay * k / (1 - k) comes from ownership
        def from_ownership(weight):
            if (k_[weight > 0] >= 1.0).any():
                return float("nan")
            kk = np.where(weight > 0, k_, 0.0)
            whole = weight * x / (1.0 - kk)
            return float((whole * kk).sum() / whole.sum())

        kk_all = np.minimum(k_, 0.999)
        own_all = float((w * x * kk_all / (1.0 - kk_all)).sum())
        own_top = float((inside * x * kk_all / (1.0 - kk_all)).sum())
        top_own_share = own_top / own_all if own_all > 0 else 0.0

        # the Gini index of bottom-rank pay between firms, each firm counted once
        b = np.sort(base_pay)
        base_gini = float(1.0 - 2.0 * (np.cumsum(b) - 0.5 * b).sum() / (b.size * b.sum())) if b.sum() > 0 else 0.0

        return {"hierarchy_pay_large_small": gap, "hierarchy_pay_dominant": top100,
                "hierarchy_ownership_share": from_ownership(w),
                "hierarchy_ownership_top_percent": from_ownership(inside),
                "hierarchy_top_percent_ownership": top_own_share,
                "hierarchy_base_pay_gini": base_gini,
                "hierarchy_ranks_average": float((ranks * n).sum() / n.sum()),
                "hierarchy_ranks_dominant": float(ranks[dominant].mean()),
                "hierarchy_ranks_most": float(ranks.max()),
                "hierarchy_top_pay_median": float(np.median(top_pay)),
                "hierarchy_top_pay_99": float(np.quantile(top_pay, 0.99)),
                "hierarchy_top_pay_dominant": float(top_pay[dominant].mean()),
                "hierarchy_top_pay_highest": float(top_pay.max()),
                "hierarchy_power_dominant": float(power[dominant].mean()),
                "hierarchy_top_percent_share": float((inside * x).sum() / all_pay),
                "hierarchy_top_percent_held": float(inside[is_dominant[c]].sum() / inside.sum()),
                "hierarchy_gini": float(gini),
                "hierarchy_tail_exponent": float(1.0 + inside.sum() / logs) if logs > 0 else float("nan")}   # Fix, equation 5

    def top_shares(self, L):
        """Start-of-step top 1 per cent shares of employee pay and of Fix-gradient ownership income,
        for modules (`public_debt`, `owners`) that split household holdings without module-order dependence."""
        if len(L) == 0 or L.n.sum() <= 0:
            return None
        m = self.measure(L)
        return m["hierarchy_top_percent_share"], m["hierarchy_top_percent_ownership"]

    # ------------------------------------------------------------------ start and yearly step

    def register(self, L):
        # Registered before any module starts, so that every module's first reading of prices, of the
        # wage bill, and of the top 1 per cent's shares is identical regardless of module order.
        # A new firm pays the wage until the next year.
        L._top_shares_fn = lambda L=L: self.top_shares(L)
        if self.top_pay_share is not None and len(L) > 0:
            self.fit_scaling(L)
        if self.own_pay:
            L.add_component(PAY, self.name, kind="cost", values=self.extra_pay(L), wages=True)
            L._own_pay_fn = lambda L=L: 1.0 + self.extra_pay(L)

    def start(self, L):
        return self.measure(L)

    def propose(self, L, rng):
        changes = [Publish(key, value, self.name) for key, value in self.measure(L).items()]
        if self.own_pay:
            changes.append(SetComponent(PAY, self.extra_pay(L), self.name))
        return changes
