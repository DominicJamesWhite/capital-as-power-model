"""Module 28: household debt.

THE RULE IN PLAIN WORDS

Without this module the whole wage bill goes to wage earners. This module pledges a part of the
wage bill as interest on the debts of households. The interest becomes part of the earnings of
the firms in the list of firms, most of all of the firms in the industries that dominant capital
(the 100 largest firms) holds. Everything in the rule comes from inside the model. Prices, wages
and employment come from the other modules, and the debt grows out of them.

  1. Reach. The module keeps the part of wage earners to whom lenders give credit, a number
     between 0 and 1. It starts low. Each year the part not yet reached shrinks by a rate times
     the top 100's part of all employees. So lending spreads as dominant capital grows.
  2. The wage that households keep. With `include_transfers` on, the module takes the wage times
     the part of wages kept after last year's net taxes, transfers and household debt interest
     (`L.kept_wage_share()`, from `wage_earners_net`), and divides by the average price. With
     `include_transfers` off, it removes only the part pledged as household debt interest. It
     compares the result with the best level of the last 10 years. The shortfall is the part by
     which this year's level is below that best level. It is 0 when kept wages have kept pace
     with prices.
  3. Borrowing. Households borrow to make up a part of the shortfall. Desired new borrowing is a
     set part of the shortfall, times the reach of part 1, times the wage bill. With
     `underwrite_limit` on, lenders cap new loans before lending at the remaining room under the
     debt-service limit of part 6 (Bichler and Nitzan 2006), so write-offs happen only when a fall
     in the wage bill or a rise in interest rates leaves existing debt above the limit.
  4. Repayment. Each year households repay a set part of the principal they owe.
  5. The interest. Household loans carry a rate that is a multiple of the normal rate of return
     (the rate of return owners expect as standard). The interest of the year is that rate
     times the principal.
  6. The limit and default. Interest cannot take more than a set part of the wage bill. When
     existing debt would push interest past that limit, the module writes off the principal above it. A fall in employment shrinks
     the wage bill, so lay-offs bring write-offs once the limit is near. The module reports the
     write-off to the core as a loss on wage earners' debt (`WriteOff`), charged to each firm
     that holds the debt in proportion to what it holds (`finance_holds` on) or to owners outside
     the list of firms (`finance_holds` off). The failure module counts each finance firm's loss
     on household loans when it cuts that lender's corporate lending and widens its loan spread
     next year.
  7. Who lends and who receives the interest (`finance_holds`, on by default). Firms in finance
     industries lend to households: the 24 of the 400 industries whose commodity in the US
     input-output tables is finance or insurance (banks and other lenders, dealers in
     securities, insurance carriers, and funds and trusts). The module keeps a record of what
     households owe each firm. Each finance firm's part of the year's new loans is its part of
     the finance firms' capitalization. Then every holding is valued at one price, so that
     together they come to the principal. So repayments and write-offs fall on each holder by
     what it holds. A lender that closes takes its loans with it, as a firm that closes takes
     its own debt with it (the failure module), and households no longer owe them: the
     principal is what the lenders in the list hold. A bought firm's loans pass to its buyer,
     so a firm outside finance can hold some. The module declares the debt to the core, which
     checks each year that the holdings changed by what the module publishes as lent, less what
     it publishes as repaid and written off, and come to the principal. With the sales module's
     stocks of money on, new loans by finance firms create deposits in wage earners' money, and
     principal repaid to finance firms extinguishes deposits; the failure module brings lenders'
     deposit funding in line with the net change. Each firm
     receives the interest on what households owe it, whatever its other earnings. For example,
     two finance firms worth 300 and 100 that lend 40 in the year hold 30 and 10 of it.
     With `finance_holds` off, non-bank owners lend out of the money they hold (`owners_money`, up
     to what they have) and receive principal repayments back into that money; each industry
     receives interest in proportion to its earnings before interest, multiplied by a weight. The
     weight is 1 in an industry where dominant capital holds nothing. It rises in proportion to
     `lender_weight` in an industry that the 100 largest firms hold entirely. Every firm in an
     industry receives the same proportion of its other earnings, and a firm whose earnings are
     below zero receives nothing.
  8. The payment. The module proposes one transfer: wage earners pay the year's interest, and
     the firms receive it in the proportions of part 7. The core (the part of the code in
     core.py that keeps the list of firms and does the bookkeeping) settles it (see "The record
     of transfers" in modules.md). It enters what each firm receives in an income component
     that this module owns. Wage earners cannot pay more than the wage bill. The interest is paid
     before the year's other transfers (Transfer `first`), so a lender can pay its own taxes out of
     it, and the failure module counts it as part of what finance sells. The module
     replaces the amount each year, so interest is never added twice. The interest is not a
     markup, and the core keeps it apart from the markup. Lenders lose no money when they lend.
  9. Placation. Net new performing credit wears down popular resistance over stagnating wages
     (Hager 2016, chapter 5). With `underwrite_limit` on, the module publishes a set multiple of
     new borrowing less repayments and write-offs (floored at 0), as a part of the wage bill; with
     `underwrite_limit` off, it uses gross new borrowing. The resistance module lowers wage-loss
     grievance (or total resistance when `cushion_income` is off) by that number times resistance.
     The number is 0 when this module is off.
 10. Readouts. The module publishes:
       - the capitalized value of the debt
       - the principal
       - the pledged part of the wage bill
       - the reach, the shortfall, the new borrowing and the write-offs
       - the top 100's part of the interest
       - the capitalist share of income, with the interest counted once
       - for each industry, the part of earnings that comes from sources other than household
         interest (no module reads this number)

The module does not change the wage in the list of firms, because no entry in the list stands
for wage earners. Wage earners pay the transfer, so the core's own readout of the capitalist
share counts the interest once in total income.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 9, "The capitalization of every thing" and "Human beings".
    "Nowadays, every expected income stream is a fair candidate for capitalization." Of workers
    who "borrow money to buy a car, take a mortgage to purchase a home, or open a line of
    credit to acquire what they otherwise can't with their immediate income": "As borrowers,
    they commit themselves to repaying the principal and interest, a liability that the lending
    institution happily discounts as an asset. Now, to settle their debt the workers need to
    work (or beg) for an income. In other words, they need to devote part of their life to the
    bank. And it is this part of the worker's life that the bank capitalizes as an asset on its
    balance sheet." Parts 5, 7 and 8 are based on this: the lender holds the debt and receives
    its interest. The footnote to the passage: "For the
    moment, these options are available only to a minority of the world's workers, although
    'micro-credit' banks and similar innovations gradually extend the Bernoullian principle even
    to the most wretched." Part 1 is based on this.
  - Bichler and Nitzan, "New Imperialism or New Capitalism?" (2006). "The capitalization logic
    determines the present value of a worker (the value of her mortgaged home, car, and line of
    credit together being dependent on her expected lifetime earnings and the risk of her being
    laid off)." Part 6 and the risk in the capitalized value of part 10 are based on this.
  - Chapter 13: in the early history of credit each type of instrument had "its own 'benchmark'
    and 'normal rate of return'". Part 5 gives household loans their own rate.
  - Tim Di Muzio and Richard H. Robbins, Debt as Power (2016).
    "Since the vast
    majority of money is released into the economy as capitalized money bearing interest to the
    owners and managers of banks, this means that one way to expand earnings is by expanding the
    pool of debtors. One of the major inventions here was the creation and development of the
    consumer and various types of consumer credit 'products'". Part 1 is based on this. "As
    wages have stagnated or fallen for the majority in mature economies, there has been an
    increasing reliance on consumer credit to finance necessities like food, medicine, and
    electricity". Parts 2 and 3 are based on this. "Borrowers are not borrowing money that
    exists when they use bank products, but money created on computer screens." Part 8 is
    based on this: lending takes nothing from the lender's earnings. "The entire commercial
    banking system depends on this type of exclusive right to issue credit"; "through
    interlocking ownership, commercial banks have come to capitalize one another so they have
    what could be called an 'effective monopoly' on creating the money supply". Part 7 is based
    on this. "There is always more debt in the system than the ability to repay", and
    "domestic banks and other lending institutions can send in lawyers, judges, and police".
    The book reports that the ratio of household debt to disposable income in the rich
    countries rose "by an average of 30 percentage points, to 130%" between 2000 and 2007. That
    figure is something to compare a run with. It is not a setting.
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapters 1 and 5. "Access to
    cheap credit allows low- and middle-income Americans to maintain consumption habits in the
    face of decades-long wage stagnation." "Household debt serves as a compensatory mechanism in
    the face of wealth and income stagnation for low- and middle-income households." Widespread
    access to credit "helps to dampen resentment toward the top percentile" and "relieves some
    of the domestic tensions associated with growing wealth and income inequality". Parts 2, 3
    and 9 are based on this. Hager reports ratios of debt to income for the lower half of
    United States households of 0.61 in 1989 and 1.37 in 2007.
  - Capital as Power, chapter 13, "Government capitalized": of "financial 'intermediaries' such
    as Deutsche Bank", "The differential earnings of this group depend, among other things, on
    interest rate differentials and credit volumes". Part 7 gives finance firms the interest.
  - Who holds household debt in the United States: the Federal Reserve's Financial Accounts
    (Z.1, release of 11 September 2026), tables L.218 (one-to-four-family mortgages) and L.222
    (consumer credit), fourth quarters. Banks, credit unions, insurers, pension funds, finance
    companies, the mortgage enterprises and pools that the government sponsors, and issuers of
    securities backed by loans held 0.82 of the two together in 1955, 0.88 in 1970, 0.96 in
    2006 and 0.90 in 2025. The government held 0.03 in 1955 and 0.09 in 2025, mostly student
    loans. Firms outside finance held 0.09 in 1955 and 0.003 in 2025. Part 7 has finance firms
    hold it all; the figures are something to compare a run with, not settings.
  - Capital as Power, chapter 16: inflation in the United States "has been associated with a
    systematic redistribution of income from workers to firms". The other modules produce the
    lag of wages behind prices that part 2 measures.

RULES MADE FOR THIS MODEL

The literature says that:

  - a household loan is a capitalized right to a part of the borrower's working life
  - lenders increase their earnings by increasing the number of debtors
  - households borrow when wages stagnate
  - the borrowing dampens resentment
  - the worth of the loan depends on the risk of lay-off

It gives no rule and no rate. The form of every part and every number below is this model's
own choice. Three choices matter most:

  - Part 7 shares each year's new loans among finance firms by their capitalization. Who lends
    is from US data; the share by capitalization is this model's own choice. A lender does not
    yet choose for itself how much to lend, or to whom. With `finance_holds` off, part 7 places
    lending in the industries that dominant capital holds, by `lender_weight`, which has no
    source.
  - The module measures the lag of wages against the best level of the last 10 years. So
    households forget a lower level as a grievance after 10 years.
  - Di Muzio and Robbins are not Nitzan and Bichler. They use the theory of capital as power
    and add an account of money created as debt. With `finance_holds` on and the sales module's
    money stocks active, household loans create deposits when lent and extinguish deposits when
    repaid (see also McLeay, Radia and Thomas, "Money creation in the modern economy", Bank of
    England Quarterly Bulletin, 2014 Q1).

WHAT IS MISSING

  - With the sales module off (or `money_stocks` off), nothing in the goods market follows from
    what was lent or repaid.
  - The core checks household debt against the numbers this module publishes, and checks the
    resulting deposits in the sales module's money stocks. Within `finance_holds`, the module sets
    the principal to what lenders hold, works out the new principal from the year's lending,
    repayment and write-offs, and scales the holdings to it (SetAttribute).
  - Di Muzio and Robbins hold that the cost of interest forces growth and is passed into
    prices. The rule does neither.
  - Household debt is not traded. It has no price of its own apart from the published
    capitalized value.
  - The discipline that debt imposes on a worker in debt does not reach the module for
    organised labour.
  - The module does not tell mortgages, student loans and card debt apart.
  - The government holds none of the debt, though in US data it held 0.09 in 2025.
  - Interest from households is a transfer, and the core lets a firm pay this year only out of
    earnings without this year's transfers. So finance firms lend the government only out of
    their other earnings, and they hold a smaller part of the public debt than of all
    capitalization. Hager finds that finance firms held 0.98 of what US firms held of it in
    2000 to 2010.
"""
import numpy as np
from core import Transfer, Publish, SetAttribute, WriteOff, top_positions, concert_of, WAGE_EARNERS, OWNERS, HOLDERS
from industries import finance_industries

INCOME = "household interest"   # interest from households, for each employee of the firm; the core (core.py, which keeps the list of firms and does the bookkeeping) sets it from the transfer below
INTEREST = "interest on household debt"
HOLDS = "household debt held"   # an added attribute: the money that households owe each firm (with `finance_holds`)
LOST = "household debt lost"    # an added attribute: the household debt written off on each firm's book this year (with `finance_holds`)
WRITTEN_OFF = "household debt above the wage limit"


class HouseholdDebt:
    name = "household_debt"
    reads = ("unemployment", "in_concert", "wage_earners_net")
    supplies = ("household_debt", "household_debt_principal", "household_debt_pledged",
                "household_debt_reach", "household_debt_shortfall", "household_debt_borrowing",
                "household_debt_written_off", "household_debt_dominant",
                "household_debt_placation", "household_debt_lent",
                "household_debt_repaid", "household_debt_defaulted", "household_bank_lent",
                "household_bank_repaid", "opening_household_deposits")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "household_debt": ("Household debt", "number", "Capitalized value of household interest, in money."),
        "household_debt_principal": ("Household debt owed", "number", "The money owed."),
        "household_debt_lent": ("Money lent to households", "number", "New loans to households in the year. Banks create deposits for them with finance_holds on; otherwise owners lend from their money."),
        "household_debt_repaid": ("Money repaid by households", "number", "Principal that households repaid in the year. Repayment to banks extinguishes deposits; repayment to other holders returns to owners' money."),
        "household_debt_defaulted": ("Money written off", "number", "Household debt that lenders wrote off in the year."),
        "household_debt_pledged": ("Interest pledged from wages", "share", "Household interest as a part of the wage bill."),
        "household_debt_reach": ("Reach of household lending", "share", ""),
        "household_debt_shortfall": ("Shortfall of kept income", "share", ""),
        "household_debt_borrowing": ("New household borrowing", "share", "New borrowing as a part of the wage bill."),
        "household_debt_written_off": ("Household debt written off", "share", "Defaulted principal as a part of the wage bill."),
        'household_debt_dominant': ('Household interest to the top 100', 'share', "The top 100's part of household interest."),
        "household_debt_placation": ("Placation", "rate", "Fall in popular resistance from new borrowing, as a part of its level."),
    }

    def __init__(self, start_reach=0.10, extend=0.20, memory=10, cover=0.5, repay=0.10,
                 rate_multiple=2.0, ceiling=0.15, lender_weight=5.0, placate=2.0,
                 layoff_risk=1.0, start_principal=0.0, top=100, finance_holds=True, include_transfers=True,
                 underwrite_limit=True, rollover_share=0.0):
        self.rollover_share = float(rollover_share)  # share of maturing household debt rolled over in normal employment (such as home mortgages, Federal Reserve Z.1)
        self.finance_holds = finance_holds    # firms in finance industries lend to households and hold the debt; interest goes to each by what it holds (Federal Reserve, Financial Accounts, tables L.218 and L.222)
        self.include_transfers = include_transfers   # True: kept wages in part 2 remove net taxes and transfers (`wage_earners_net`) alongside household interest (Di Muzio and Robbins 2016; Nitzan and Bichler 2002); False: household interest only
        self.underwrite_limit = underwrite_limit     # True: lenders cap new borrowing ex ante at the wage-service limit and measure placation on net performing credit; False: legacy post-borrowing default and gross placation
        self.start_reach = start_reach        # part of wage earners to whom credit is extended at the start; the book says "a minority" (no source for the number)
        self.extend = extend                  # yearly shrinking of the part not yet reached, per unit of the employees' average concert (no source)
        self.memory = memory                  # years over which the best level of the wage that households keep is remembered (no source)
        self.cover = cover                    # part of the shortfall that households with access to credit make up by borrowing (no source)
        self.repay = repay                    # part of the outstanding principal that is repaid each year (no source)
        self.rate_multiple = rate_multiple    # the rate on household loans as a multiple of the normal rate of return (no source)
        self.ceiling = ceiling                # the largest part of the wage bill that interest can take; principal above it is written off (no source)
        self.lender_weight = lender_weight    # with `finance_holds` off: interest received per unit of other earnings in an industry wholly held by dominant capital, as a multiple of an industry it does not hold (no source)
        self.placate = placate                # fall in popular resistance, as a part of its level, per unit of new borrowing measured as a part of the wage bill (no source); 0 switches it off
        self.layoff_risk = layoff_risk        # rise in the risk of household debt as a whole per unit of unemployment (no source); used in a readout only
        self.start_principal = start_principal   # principal at the start, as a part of the yearly wage bill (no source)
        self.top = top
        self.reach = float(start_reach)
        self.principal = None                 # outstanding principal, in money
        self._opening_deposits = 0.0          # opening deposits from household loans held by banks at the start
        self.pledged = 0.0                    # part of the wage bill paid as interest in the previous year
        self.kept = []                        # the wage that households keep, measured against prices, in recent years
        self._seed_kept = None

    def start(self, L):
        k = L.sector_of.size
        L.add_component(INCOME, self.name, kind="income", transfers=True)   # the interest is a transfer that wage earners pay
        self.principal = (self.start_principal * L.shared["wage"] * L.n.sum() if not L.pays_own()
                          else self.start_principal * L.wage_bill())
        self._opening_deposits = float(self.principal) if self.finance_holds else 0.0
        self.pledged = float(L.shared["nrr"] * self.rate_multiple * self.start_principal) if self.start_principal > 0 else 0.0
        if self._seed_kept:
            emp0 = float(L.n.sum())
            p0 = float((L.p * L.n).sum() / emp0) if emp0 > 0 else 1.0
            base_k = float(L.shared["wage"]) * max(1.0 - self.pledged, 0.0) / max(p0, 1e-300)
            self.kept = [float(r) * base_k for r in self._seed_kept[-(self.memory - 1):]]
        else:
            self.kept = []
        out = {key: 0.0 for key in self.supplies}
        out["household_debt_reach"] = self.reach
        out["household_debt_principal"] = self.principal
        out["household_debt_pledged"] = self.pledged
        out["opening_household_deposits"] = self._opening_deposits
        nrr0 = float(L.shared.get("nrr", 0.0))
        wf0 = float(L.shared.get("workforce", 0.0))
        u0 = float(L.accounts.get("unemployment", (1.0 - float(L.n.sum()) / wf0) if wf0 > 0 else 0.0))
        risk0 = 1.0 + self.layoff_risk * max(u0, 0.0)
        interest0 = self.principal * nrr0 * self.rate_multiple
        if self.principal > 0 and nrr0 > 0:
            out["household_debt"] = interest0 / (risk0 * nrr0)
        if self.finance_holds:
            # The firms in finance industries lend to households. A bought firm's loans pass to its buyer.
            self.finance = finance_industries(L)
            # The debt at the start is held by the lenders, each by its part of their capitalization.
            weight = self.lenders(L)
            held = self.principal * weight / weight.sum() if weight.sum() > 0 else np.zeros(len(L))
            L.add_attribute(HOLDS, held, 0.0, adds=True, owner=self.name)
            L.add_attribute(LOST, np.zeros(len(L)), 0.0, adds=True, owner=self.name)
            L.add_debt("household debt", HOLDS, self.name, owed="household_debt_principal", lent="household_debt_lent",
                       repaid="household_debt_repaid", written_off="household_debt_defaulted")
            if held.sum() > 0 and len(L) > 0:
                dominant = top_positions(L.cap(), np.arange(len(L)), self.top)
                out["household_debt_dominant"] = float(held[dominant].sum() / held.sum())
        elif interest0 > 0 and len(L) > 0:
            dominant = top_positions(L.cap(), np.arange(len(L)), self.top)
            base_firm = np.maximum(L.earnings(), 0.0)
            base = np.bincount(L.ind, base_firm, k)
            n_ind = np.bincount(L.ind, L.n, k)
            held_ind = np.where(n_ind > 0, np.bincount(L.ind[dominant], L.n[dominant], k) / np.maximum(n_ind, 1e-30), 0.0)
            w_ind = 1.0 + (self.lender_weight - 1.0) * held_ind
            denom = float((base * w_ind).sum())
            if denom > 0:
                out["household_debt_dominant"] = float((base_firm[dominant] * w_ind[L.ind[dominant]]).sum() / denom)
        return out

    def lenders(self, L):
        """What each firm counts for in the year's new loans to households: its capitalization if it is in a
        finance industry, and nothing otherwise. With no finance firm worth anything, every firm by its
        capitalization."""
        K = np.maximum(L.cap(), 0.0)
        weight = np.where(self.finance[L.ind], K, 0.0)
        return weight if weight.sum() > 0 else K

    def _pool(self, L, borrowing):
        """Each firm's holdings before repayments and write-offs are scaled out."""
        held = np.maximum(L.extra[HOLDS], 0.0)
        weight = self.lenders(L)
        if weight.sum() > 0:
            held = held + borrowing * weight / weight.sum()
        return held

    def holdings(self, L, borrowing):
        """Each firm's holdings of household debt this year. Each lender's part of the new loans is its part of
        the lenders' capitalization. Then every holding is valued at one price, so that together they come to
        the principal: repayments and write-offs fall on every holder by what it holds."""
        held = self._pool(L, borrowing)
        if held.sum() > 0:
            held = held * self.principal / held.sum()
        return held

    def propose(self, L, rng):
        A = L.accounts
        k = L.sector_of.size
        wage, employed = L.shared["wage"], L.n.sum()
        wages = L.wage_bill()
        price = (L.p * L.n).sum() / employed
        rate = L.shared["nrr"] * self.rate_multiple                                   # part 5

        # part 1: lenders extend credit as firms come to act together (the employees' average concert, sabotage module)
        self.reach = float(np.clip(self.reach + self.extend * A["in_concert"] * (1 - self.reach), 0.0, 1.0))

        # part 2: the wage that households keep, against prices (household interest is already inside wage_earners_net)
        has_net = bool(A.get("party_flows")) or A.get("wage_earners_net", 0.0) != 0.0
        kept_part = L.kept_wage_share() if (self.include_transfers and has_net) else (1.0 - self.pledged)
        self.kept = (self.kept + [wage * kept_part / price])[-self.memory:]
        shortfall = float(max(0.0, 1 - self.kept[-1] / max(self.kept)))

        # A lender that closed took with it the loans it held, as a firm that closes takes its own debt with it
        # (the failure module): households owe what the lenders in the list hold. The holdings are then scaled to
        # the new principal below, so they match the numbers the core checks them against by this arithmetic.
        if self.finance_holds:
            self.principal = float(np.maximum(L.extra[HOLDS], 0.0).sum())

        # parts 3, 4, 5 and 6: borrowing, repayment, interest limit and default. With `underwrite_limit` on, lenders
        # cap new loans ex ante at the remaining room under the debt-service limit (Bichler and Nitzan 2006), so
        # write-offs occur only when existing debt becomes unserviceable.
        limit = self.ceiling * wages / rate if rate > 0 else np.inf
        repaid = self.principal * self.repay
        roll_factor = float(np.clip(1.0 - max(float(A.get("unemployment", 0.0)) - 0.05, 0.0) / 0.10, 0.0, 1.0))
        rolled = self.rollover_share * roll_factor * repaid if self.rollover_share > 0.0 else 0.0
        desired = rolled + self.cover * self.reach * shortfall * wages
        money_on = bool(A.get("money_stocks_on", 0.0))
        if self.underwrite_limit:
            repaid_pre = min(repaid, max(0.5 * wages + float(A.get("wage_earners_money", 0.0)), 0.0)) if money_on else repaid
            borrowing = min(desired, max(0.0, limit - max(self.principal - repaid_pre, 0.0)))
        else:
            borrowing = desired
        if not self.finance_holds and money_on:
            w_cap = min(repaid, max(0.5 * wages + float(A.get("wage_earners_money", 0.0)), 0.0))
            borrowing = min(borrowing, 0.5 * max(float(A["owners_money"]), 0.0) + w_cap)
        if money_on:
            repaid = min(repaid, max(0.5 * wages + float(A["wage_earners_money"]) + borrowing, 0.0))
        if self.underwrite_limit:
            borrowing = min(borrowing, max(0.0, limit - max(self.principal - repaid, 0.0)))
        self.principal = max(self.principal - repaid, 0.0) + borrowing
        written_off = max(0.0, self.principal - limit)
        self.principal -= written_off
        interest = rate * self.principal
        self.pledged = interest / wages

        # part 7: who receives the interest
        dominant = top_positions(L.cap(), np.arange(len(L)), self.top)     # readouts only
        n = np.bincount(L.ind, L.n, k)
        # the part of each industry held by firms acting in concert, each firm by its employees times its concert
        held = np.bincount(L.ind, L.n * concert_of(L), k) / np.maximum(n, 1e-12)
        base_firm = L.earnings() - L.n * L.components[INCOME]                        # each firm's earnings before household interest
        base = np.bincount(L.ind, base_firm, k)                                      # the same for each industry
        if self.finance_holds:
            # Each firm receives the interest on what households owe it, and bears its share of any write-off.
            pool = self._pool(L, borrowing)
            pool_sum = float(pool.sum())
            holding = pool * (self.principal / pool_sum) if pool_sum > 0 else pool
            lost = pool * (written_off / pool_sum) if written_off > 0 and pool_sum > 0 else np.zeros(len(L))
            changes = [SetAttribute(HOLDS, holding, self.name), SetAttribute(LOST, lost, self.name)]
            if written_off > 0:
                changes.append(WriteOff(WRITTEN_OFF, written_off, self.name,
                                        HOLDERS if pool_sum > 0 else OWNERS,
                                        charged=lost if pool_sum > 0 else None, debtor=WAGE_EARNERS))
            parts = holding
            got = interest * holding / holding.sum() if holding.sum() > 0 else np.zeros(len(L))
            to_top = float(got[dominant].sum())
        else:
            # Each industry by its earnings, weighted towards the industries that dominant capital holds.
            weight = 1 + (self.lender_weight - 1) * held
            new = 1 + interest / (base * weight).sum() * weight
            # A firm whose earnings are below zero, which its lenders may still carry, receives no part.
            parts = (new[L.ind] - 1) * np.maximum(base_firm, 0.0)
            to_top = (base_firm[dominant] * (new[L.ind[dominant]] - 1)).sum()
            changes = ([WriteOff(WRITTEN_OFF, written_off, self.name, OWNERS, debtor=WAGE_EARNERS)]
                       if written_off > 0 else [])

        # part 10: readouts
        risk = 1 + self.layoff_risk * A["unemployment"]
        out = {
            "household_debt": interest / (risk * L.shared["nrr"]),                    # the price put on the future interest of all household debt
            "household_debt_principal": self.principal,                               # the money owed
            "household_debt_pledged": self.pledged,                                   # interest as a part of the wage bill
            "household_debt_reach": self.reach,
            "household_debt_shortfall": shortfall,
            "household_debt_borrowing": borrowing / wages,                            # new borrowing as a part of the wage bill
            "household_debt_written_off": written_off / wages,                        # defaulted principal as a part of the wage bill
            "household_debt_dominant": float(to_top / interest) if interest > 0 else 0.0,   # the top 100's part of the interest
            "household_debt_placation": self.placate * (max(0.0, borrowing - repaid - written_off) / wages if self.underwrite_limit else borrowing / wages),
            "household_debt_lent": borrowing,                                         # the new loans of the year
            "household_debt_repaid": repaid,                                          # the principal repaid this year
            "household_debt_defaulted": written_off,                                  # the money written off this year
            "household_bank_lent": borrowing if self.finance_holds else 0.0,
            "household_bank_repaid": repaid if self.finance_holds else 0.0,
            "opening_household_deposits": self._opening_deposits,
        }
        changes += [Publish(key, value, self.name) for key, value in out.items()]

        # part 8: wage earners pay this year's interest, and the firms receive it
        if interest > 0 and parts.sum() > 0:
            # paid first, so that a lender can pay its own transfers out of it (core.py, Transfer `first`)
            changes.append(Transfer(INTEREST, payer=WAGE_EARNERS, receiver=parts,
                                    source=self.name, amount=interest, first=True))
        return changes
