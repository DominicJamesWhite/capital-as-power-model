"""Module 21: who holds the public debt and who pays for it.

THE RULE IN PLAIN WORDS

Module 2 keeps the record of who holds the government's debt: what each holder lent and was
not repaid. This module gives the first year's holders their parts, pays each holder its
interest and says who pays the tax for it. For each firm in the list of firms, the interest it
receives, less the tax it pays toward all interest, becomes part of its earnings. Every input
to the rule comes from inside the model. Module 2 and the core keep the holdings, and other
rules produce the crisis, the concentration and the resistance.

  1. The interest. With `term = 5.0` (matching the roughly 5-year average maturity of US marketable
     Treasury debt in Bohn 2011, Table 2, and Hager 2016, Appendix p. 109; `term = 1.0` reprices the
     whole stock every year), `1 / term` of historical public debt rolls over to the current normal
     rate of return each year while newly added debt enters at the current yield, giving an effective
     coupon rate (`public_debt_coupon`). Each holder is paid that coupon rate on what it holds at the
     start of the year. All holdings together are the government debt that module 2 publishes.
  2. Three groups of holders. In the first year:
       - the firms in the list hold `firms_part` of the debt (50 per cent by default)
       - households hold `household_part` directly (40 per cent by default), split between the
         richest 1 per cent and other households from the hierarchy module's ownership-income
         gradient (`from_hierarchy` on, or `rich_households` when off)
       - government agencies and holders abroad hold the rest, and the module does not follow
         what they receive
     The module gives households and the others their parts of the first year's debt before
     the first year. From then on only firms lend, and every holder is repaid in proportion
     to what it holds, so each group's part is a result of the run. Without module 2's record
     the groups receive these parts of the interest on the debt module 2 publishes.
  3. Holdings among firms. Each firm holds the public debt that the debt module records for
     it: its part of the first year's debt, which goes by capitalization, plus what it lent
     since, less what it was repaid (`by_holdings`). So which firms hold the debt is a result
     of the run. The module reports the part that the largest 0.05 per cent of firms hold, to
     set beside Hager's figures, and the part the 100 largest hold, as readouts.
  4. The flight to safety. Only with `by_holdings` off: each firm then holds public debt in
     proportion to its capitalization, and when unemployment is above its usual level, the
     holdings of firms count for more in proportion to their concert (the part of its industry
     with which a firm sets its price, from the bodies of the sabotage module).
     Unemployment 5 points above the usual level counts as a complete crisis.
  5. The tax. A tax in the same year pays the whole interest of the year. The tax is one
     rate on all income: on the wage bill of firms and the pay of public employees, and on each
     firm's earnings before any income from the public debt. The rate on wages is `wage_tax`
     times the rate on earnings. Its default of 1 is from US data: federal taxes on labour income
     against those on capital income, 1951 to 2017, with personal income tax shared between the
     two by the incomes it is charged on (national accounts tables 1.12, 2.1 and 3.2; median 1.00,
     range 0.45 to 1.47). A tax on income takes a part of income. So a firm whose earnings
     are below 0 (because it paid other modules more than it now earns) pays none. A firm
     whose capitalization is below 0 holds no debt.
  6. The tax advantage. A firm pays a lower rate as far as it acts with others to press the
     state. Its rate, as a part of the rate in law, is 1 minus `tax_advantage` times its concert
     (core.concert_of: the part of its industry with which it sets its price, from the bodies
     firms join and pay for, whose lobbying is one thing they do). The advantage shrinks when
     popular resistance is high. Wage earners and the other firms make up what such firms do not
     pay. Hager and Baines (2020) find US listed firms in the largest tenth by revenue paying
     0.70 of the federal rate of the rest in 2010 to 2018, and leave the cause open; a study
     they cite finds that "firms spending more on lobbying face a lower worldwide ETR in the
     following year". The figure 0.70 is a result to compare, not an input. No firm pays less
     because of its rank.
  7. The payments. The module proposes 6 transfers. The core, the part of the code in
     core.py that keeps the list of firms and does the bookkeeping, settles them (see "The
     record of transfers" in modules.md). Two are the tax:
       - each firm pays its tax to the government
       - wage earners pay theirs
     Four are the interest, which the government pays out of what it has received:
       - to the firms, in proportion to their holdings
       - to wage earners, for the households outside the richest 1 per cent
       - to the richest 1 per cent of households
       - to the holders that the module does not follow
     No payer pays more than it has. A firm cannot pay more tax than its earnings of the
     year. Wage earners cannot pay more than the wage bill. The government cannot pay more
     interest than the tax it collected. For each firm, the core enters the interest
     received less the tax paid in a part of income that this module owns. The core
     replaces the amount each year and never adds it twice. The income is not a markup, and
     the core keeps it apart from the markup.
  8. Readouts. After the core settles the year's transfers (`report_paid` on), the module
     publishes who holds, who received and who paid from the settled payment record (listed in
     `supplies` below). A readout that is a part of something that is 0 is 0. An example is the
     gain of the firms outside the top 100 when there are none.

The wage in the list of firms does not change. Wage earners are a party to the transfers:
the core records what they pay and what they receive, and no entry in the list represents
them.

The module also publishes the part of the year's interest that the government was able to
pay (`public_debt_service`). It is 1 unless the taxpayers and lenders could not cover the
interest in full. The risk shaping module reads it in the following year.

WHAT IT IS BASED ON

  - Capital as Power, chapter 13, "The government bond". "This financial instrument marks the
    first systematic capitalization of power, namely, the power of government to tax. And
    since this power is backed by institutionalized force, the government bond represents a
    share in the organized violence of society." Parts 1 and 5 put this into the model: the
    bond is a right to future taxes.
  - Chapter 13, "Government capitalized". "As capital grew into a state, the interaction
    between its organizational bodies of corporations and governments multiplied and
    intensified." "The government bond market has become the heart of modern finance."
    Government activities "all bear on the differential level and temporal pattern of
    capitalist income", and they include "tax arrangements with various governments". "A
    significant proportion of all private property is, in fact, capitalized government
    power." Part 7 is based on this: public-debt income is part of the earnings that a
    firm's capitalization discounts.
  - Chapter 5 notes that interest on the public debt is "paid usually to capitalist owners of
    the public debt".
  - Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013). "If the group that
    receives the interest payments on the public debt (that is, the public creditors) is not
    the same as the group that pays the taxes that finances those interest payments (that is,
    the taxpayers), then the public debt will serve as a mode of redistribution from the
    latter to the former." The richest 1 per cent of households held 45 per cent of the
    public debt in 1922, 17 per cent in 1969 and 42 per cent in 2010 (Figure 2 and Table 2).
    "The federal income tax system has done little to offset the growing inequity in the
    distribution of federal interest payments." "There is technically no way to determine
    precisely who pays the taxes that finance interest payments", because no tax is earmarked
    for interest. Part 5 (one rate on all income) is based on the last two sentences.
  - Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015), Table 1 and note 1.
    The 2,500 largest corporations held 66 per cent of the corporate share of the public debt
    in 1957-61, 65 per cent in 1977-81 and 82 per cent in 2006-10. They held 62, 70 and 81
    per cent of all corporate assets in the same periods: "What stands out is the remarkable
    synchronicity of public debt and general asset concentration." Part 3 is based on this.
    "In 2006 before the onset of the crisis, large corporations owned 77 percent of the
    corporate share of the public debt and this share grew to 86 percent in 2010"; "it is
    overwhelmingly large corporations at the top of the business hierarchy that have enjoyed
    the current 'flight to safety'". Part 4 is based on this. In the 1950s "US households
    owned on average 31 percent of the US public debt, US businesses 52 percent and the rest
    of the world only three percent" (figures for comparison, not fixed inputs). "Corporate income taxes make
    up only 10 percent of total US federal revenues", and the largest 2,500 corporations paid
    68 per cent of them. Their effective tax rate was 45 per cent in 1956-61 and 22 to 23 per
    cent afterwards. Hager takes from Wolfgang Streeck that tax stagnation is due to "the
    successful tax resistance waged on the part of increasingly powerful elites".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016).
    "When the
    share of wealth owned by wealthy households and large corporations increases or
    decreases, so too does their share of the public debt." The richest 1 per cent of
    households held 56 per cent of the household share by 2013. "The federal government has
    come to rely on borrowing from wealthy households and large corporations instead of
    taxing them."
  - Sandy Brian Hager and Joseph Baines, "The Tax Advantage of Big Business" (2020).
    "We should
    expect an increase in the degree of monopoly (power) of large corporations to be bound up
    with a decrease in their ETR relative to smaller corporations." In recent years the top
    tenth of corporations paid a worldwide effective tax rate of 28 per cent and the other
    nine tenths 41 per cent. Part 6 is based on this paper.

RULES MADE FOR THIS MODEL

The literature measures who holds the public debt and what large owners pay in tax at certain
dates. It gives no rule that moves either. These are this model's own choices, with no source
for the five numeric settings below:
  - the opening shares of the debt held by firms (`firms_part = 0.50`) and directly by
    households (`household_part = 0.40`), leaving 0.10 to government agencies and holders
    abroad; from the first year on, only firms lend and every holder is repaid in proportion
    to what it holds
  - splitting household holdings between the richest 1 per cent and other households from the
    hierarchy module's ownership-income gradient (`from_hierarchy` on), with a neutral
    unsourced fallback (`rich_households = 0.25`) when `from_hierarchy` is off or the hierarchy
    module is off
  - the neutral unsourced crisis weight `flight_weight = 2.0` when `by_holdings` is off, and
    measuring crisis by unemployment
  - the form and neutral unsourced slope `tax_advantage = 0.5` of part 6: the literature says
    that the tax rate of large corporations falls as their power rises, and gives no formula
  - letting popular resistance shrink the advantage
  - paying all interest from the taxes of the same year
  - taxing earnings before public-debt income is added
  - using the 100 largest firms where Hager uses the 2,500 largest corporations
  - counting the households outside the richest 1 per cent as wage earners
  - applying the enacted rate to each firm's pre-tax earnings of the year after the year's
    changes in employees, markups and wages.

WHAT IS MISSING

  - Only firms lend. Households and holders abroad never lend more, so they hold less and
    less as they are repaid. Hager finds that the part held by the richest 1 per cent of
    households rose from 17 per cent in 1969 to 42 per cent in 2010 (2013), and that holders
    abroad held 48 per cent in 2009 to 2014 (2015, note 1).
  - Financial corporations are treated like other firms, although Hager finds that they
    hold nearly all of the corporate share.
  - The module does not follow holders abroad or government trust funds.
  - The module does not trace who owns the firms, so it cannot add what the richest
    households receive through the corporations and funds that they own.
  - Hager finds that policy papers came to speak the language of bondholders. This rule has
    no place for that.
"""
import numpy as np
from core import Transfer, Publish, top_positions, concert_of, lend_to_government, WAGE_EARNERS, GOVERNMENT, HELD

INCOME = "public debt income"   # this module's part of income: interest received less tax paid, for each employee; the core sets it from the transfers below
RICH = "richest households"                             # a party that only receives: the richest 1 per cent of households
REST = "holders of the public debt outside the list of firms"  # a party that only receives: government agencies and holders abroad

TAX_EARNINGS = "tax on earnings for interest on the public debt"
TAX_WAGES = "tax on wages for interest on the public debt"
TO_FIRMS = "interest on the public debt, to firms"
TO_WAGES = "interest on the public debt, to households outside the richest one per cent"
TO_RICH = "interest on the public debt, to the richest one per cent of households"
TO_REST = "interest on the public debt, to holders outside the list of firms"
TO_OTHERS = "interest on the public debt, to other holders"     # parties that another module gave a part of the debt, such as funds
INTEREST = (TO_FIRMS, TO_WAGES, TO_RICH, TO_REST, TO_OTHERS)
LENT = "lent to the government for interest on the public debt"   # below 0 in a year, repaid by it


class PublicDebt:
    name = "public_debt"
    reads = ("government_debt", "unemployment")
    supplies = ("public_debt_dominant", "public_debt_dominant_of_firms",
                "public_debt_tax_dominant", "public_debt_tax_wages", "public_debt_relative_tax",
                "public_debt_net_dominant", "public_debt_net_others", "public_debt_net_firms",
                "public_debt_net_wages", "public_debt_rich_households", "public_debt_flight",
                "public_debt_service", "public_debt_top_holders", "public_debt_coupon")
    figures = {                   # what the workbench calls each published number: label, unit, note
        'public_debt_dominant': ('Public debt held by the top 100', 'share', "The top 100's part of the whole public debt."),
        'public_debt_dominant_of_firms': ("Top 100's part of firms' public debt", 'share', "The top 100's part of the public debt that firms hold."),
        "public_debt_tax_dominant": ("Tax for interest paid by the top 100", "share", "Part of the tax for interest that the top 100 pay."),
        "public_debt_tax_wages": ("Tax for interest paid from wages", "share", "Part of the tax for interest that is paid from wages."),
        'public_debt_relative_tax': ('Relative tax rate of the top 100', 'times', "The top 100's tax rate divided by the rate of others."),
        "public_debt_net_dominant": ("Net gain of the top 100 from public debt", "share", "As a part of their other earnings."),
        "public_debt_net_others": ("Net gain of other firms from public debt", "share", "As a part of their other earnings."),
        "public_debt_net_firms": ("Net gain of all firms from public debt", "share", "As a part of all income."),
        "public_debt_net_wages": ("Net gain of households from public debt", "number", "Interest to households outside the richest 1%, less the tax on wages, as a part of the wage bill."),
        "public_debt_rich_households": ("Interest paid to the richest 1%", "share", "Part of all interest paid directly to the richest 1% of households."),
        "public_debt_flight": ("Flight to safety", "index", "The level of crisis that drives the flight to safety."),
        'public_debt_service': ('Interest paid by the government', 'share', "Part of the year's interest that the government was able to pay."),
        "public_debt_top_holders": ("Largest firms' part of firms' public debt", "share", "The part of the public debt held by firms that the largest 0.05 per cent of firms by capitalization hold. Hager counts 82 per cent for the largest corporations by assets in 2006 to 2010."),
        "public_debt_coupon": ("Effective interest rate on public debt", "rate", "Average coupon rate paid on the government's debt after rolling over maturing debt at the normal rate of return."),
    }

    def __init__(self, firms_part=0.50, household_part=0.40, rich_households=0.25,
                 flight_weight=2.0, usual_unemployment=0.05, crisis_span=0.05,
                 tax_advantage=0.5, wage_tax=1.0, top=100, by_holdings=True, top_holders=0.0005,
                 from_hierarchy=True, term=5.0, report_paid=True, start_coupon=None):
        self.start_coupon = start_coupon        # opening effective coupon rate on the public debt; None uses the starting normal rate of return
        self.by_holdings = by_holdings          # pay firms interest by the public debt each holds (the debt module's record); False: by capitalization, with the flight to safety
        self.top_holders = top_holders          # for a readout only: the part of all firms counted as the largest holders (Hager 2015, Table 1: 2,675 corporations, 0.05 per cent of all, in 2006 to 2010)
        self.firms_part = firms_part            # opening part of the public debt held by the firms in the list (no source; 0.50 is a neutral opening split)
        self.household_part = household_part    # opening part held directly by households (no source; 0.40 is a neutral opening split, leaving 0.10 to government agencies and holders abroad)
        self.rich_households = rich_households  # fallback part of household holdings owned by the richest 1 per cent when from_hierarchy is False or hierarchy is off (no source; 0.25 is a neutral fallback)
        self.from_hierarchy = from_hierarchy    # True: read the richest 1 per cent's share of household public-debt holdings from the hierarchy module's ownership-income gradient
        self.term = float(term)                 # average years to maturity over which historical public debt rolls over to the current normal rate of return (5.0, matching Bohn 2011 Table 2 and Hager 2016 Appendix p. 109; 1.0 reprices 100 per cent each year)
        self.report_paid = bool(report_paid)    # True: publish actual settled tax and interest paid from core settlement; False: legacy start-of-year requested amounts
        self.flight_weight = flight_weight      # in a complete crisis (with by_holdings False) a unit of capitalization of a firm acting with its whole industry holds this many times the debt of a firm alone (no source; 2.0 is a neutral doubling)
        self.usual_unemployment = usual_unemployment   # unemployment at which there is no flight to safety
        self.crisis_span = crisis_span          # points of unemployment above the usual level that count as a complete crisis
        self.tax_advantage = tax_advantage      # fall in a firm's tax rate, as a part of the rate in law, per unit of its concert (no source; 0.5 is a neutral slope)
        self.wage_tax = wage_tax                # the rate on wages as a part of the rate on earnings; 1 means one rate on all income. 1: US federal taxes
                                                # on labour income against those on capital income, 1951 to 2017, median of the yearly ratios (NIPA tables 1.12,
                                                # 2.1 and 3.2, with personal income tax shared by income; average 0.94, range 0.45 to 1.47)
        self.top = top                          # for the readouts of the 100 largest firms only
        self.rate = None                        # the rate of tax on earnings for interest, set in law in the first year and then changed only when module 2 (debt) asks
        self.wage_rate = None                   # the rate on wages: wage_tax times the rate on earnings when set, then changed when module 2 (debt) asks
        self.coupon = None                      # effective coupon rate on the outstanding stock of public debt
        self.last_debt = None                   # outstanding public debt at the start of the previous year
        self._paid_tax_vec = None
        self._step_ctx = None
        self._opening_tax_cover = 1.0

    def rich_part(self, L):
        """Part of household public-debt holdings owned by the richest 1 per cent: from the hierarchy
        module's ownership-income gradient when `from_hierarchy` is on and `hierarchy` runs, else `rich_households`."""
        if self.from_hierarchy:
            fn = getattr(L, "_top_shares_fn", None)
            if fn is not None:
                pair = fn()
                if pair is not None:
                    return pair[1]
            if "hierarchy_top_percent_ownership" in L.accounts:
                return float(L.accounts["hierarchy_top_percent_ownership"])
        return self.rich_households

    def start(self, L):
        # No firm, old or new, starts with public-debt income. The core sets this part of income each year
        # from this module's transfers, and every one of them has a payer.
        L.add_component(INCOME, self.name, kind="income", transfers=True)
        L.add_party(RICH)
        L.add_party(REST)
        if HELD in L.extra:
            # The debt module's record of holdings: households and the holders the module does not follow hold their
            # opening parts of the first year's debt, and firms keep the rest. From then on the core changes each
            # holder's holdings by what it lends and is repaid, and this module pays interest by them.
            rh = self.rich_part(L)
            L.hand_public_debt({WAGE_EARNERS: self.household_part * (1.0 - rh),
                                RICH: self.household_part * rh,
                                REST: max(1.0 - self.firms_part - self.household_part, 0.0)})
        self.coupon = float(L.shared["nrr"]) if self.start_coupon is None else float(self.start_coupon)
        if HELD in L.extra:
            self.last_debt = float(L.extra[HELD].sum()) + sum(L.public_debt_of_parties.values())
        else:
            self.last_debt = float(L.accounts.get("government_debt", 0.0))
        out = {key: 0.0 for key in self.supplies}
        out["public_debt_relative_tax"] = 1.0
        out["public_debt_service"] = 1.0
        out["public_debt_coupon"] = self.coupon
        out.update(self.opening_readouts(L))
        return out

    def opening_readouts(self, L):
        """Opening holder shares of the public debt before the first year's transfers run."""
        if len(L) == 0 or self.last_debt <= 0:
            return {}
        K = np.maximum(L.cap(), 0.0)
        top = top_positions(K, np.arange(len(L)), self.top)
        rh = self.rich_part(L)
        if HELD in L.extra:
            rec = np.maximum(L.extra[HELD], 0.0)
            firms_sum = float(rec.sum())
            whole = firms_sum + sum(max(float(v), 0.0) for v in L.public_debt_of_parties.values())
            rich_hold = max(float(L.public_debt_of_parties.get(RICH, 0.0)), 0.0)
            few = max(1, int(round(self.top_holders * len(L))))
            biggest = top_positions(K, np.arange(len(L)), few)
            return {
                "public_debt_dominant": float(rec[top].sum() / whole) if whole > 0 else 0.0,
                "public_debt_dominant_of_firms": float(rec[top].sum() / firms_sum) if firms_sum > 0 else 0.0,
                "public_debt_top_holders": float(rec[biggest].sum() / firms_sum) if firms_sum > 0 else 0.0,
                "public_debt_rich_households": float(rich_hold / whole) if whole > 0 else 0.0,
            }
        k_sum = float(K.sum())
        top_part = float(K[top].sum() / k_sum) if k_sum > 0 else 0.0
        few = max(1, int(round(self.top_holders * len(L))))
        biggest = top_positions(K, np.arange(len(L)), few)
        return {
            "public_debt_dominant": self.firms_part * top_part,
            "public_debt_dominant_of_firms": top_part,
            "public_debt_top_holders": float(K[biggest].sum() / k_sum) if k_sum > 0 else 0.0,
            "public_debt_rich_households": self.household_part * rh,
        }

    def propose(self, L, rng):
        A = L.accounts
        K, E = L.cap(), L.earnings()
        count, k = len(L), L.sector_of.size
        # Earnings before public-debt income. A firm whose earnings, after what it paid other modules
        # last year, are below nothing has no income to tax and pays no tax on it.
        base = np.maximum(E - L.n * L.components[INCOME], 0.0)
        K = np.maximum(K, 0.0)                               # a firm worth less than 0 holds no public debt
        wages = L.wages_taxed()                              # the pay of firms' employees and of public employees
        top = top_positions(K, np.arange(count), self.top)    # readouts only
        dominant = np.zeros(count, dtype=bool)
        dominant[top] = True
        concert = concert_of(L)

        # parts 1 and 2: the interest of the year, to each group of holders. With `term > 1`, `1 / term` of
        # historical public debt rolls over to the current normal rate of return each year and newly added debt
        # enters at the current yield (Bohn 2011, Table 2; Hager 2016, Appendix p. 109).
        nrr = float(L.shared["nrr"])
        record = L.extra.get(HELD)
        if record is not None:
            others = L.public_debt_of_parties
            total_debt = max(float(record.sum()), 0.0) + sum(max(float(v), 0.0) for v in others.values())
        else:
            total_debt = max(float(A["government_debt"]), 0.0)
        if self.term <= 1.0 or self.coupon is None or total_debt <= 0.0:
            self.coupon = nrr
        else:
            prev_d = total_debt if self.last_debt is None or self.last_debt <= 0.0 else self.last_debt
            kept_old = min(total_debt, prev_d) * max(0.0, 1.0 - 1.0 / self.term)
            self.coupon = (kept_old * self.coupon + (total_debt - kept_old) * nrr) / total_debt
        self.last_debt = total_debt
        eff_rate = self.coupon
        if record is not None:
            of_firms = eff_rate * max(float(record.sum()), 0.0)
            to_wages, to_rich, to_rest = (eff_rate * max(others.get(p, 0.0), 0.0) for p in (WAGE_EARNERS, RICH, REST))
            # any other party that holds part of the debt, such as a pension fund (owners module), is paid on it too
            to_other = {p: eff_rate * max(v, 0.0) for p, v in sorted(others.items()) if p not in (WAGE_EARNERS, RICH, REST) and v > 0}
        else:
            rh = self.rich_part(L)
            whole = float(A["government_debt"]) * eff_rate
            of_firms = self.firms_part * whole
            to_wages = self.household_part * (1.0 - rh) * whole
            to_rich = self.household_part * rh * whole
            to_rest = (1.0 - self.firms_part - self.household_part) * whole
            to_other = {}
        interest = of_firms + to_wages + to_rich + to_rest + sum(to_other.values())

        # parts 3 and 4: holdings among firms, with the flight to safety
        crisis = float(np.clip((A["unemployment"] - self.usual_unemployment) / self.crisis_span, 0.0, 1.0))
        held = record if self.by_holdings else None
        if held is not None and held.sum() > 0:             # what each firm lent and was not repaid
            weight = held
        else:
            weight = K * (1.0 + (self.flight_weight - 1.0) * crisis * concert)
        holding = weight / weight.sum()                      # each firm's part of the firms' holdings
        # The largest firms by capitalization, `top_holders` of all firms (at least one), and their part of the
        # firms' holdings. A result, to set beside Hager's count of the largest corporations. It changes nothing.
        few = np.argsort(K)[-max(1, int(round(self.top_holders * count))):] if count else np.array([], dtype=int)
        top_holders = float(holding[few].sum()) if count else 0.0
        received = of_firms * holding

        # parts 5 and 6: one rate on all income, less for firms as far as they act with others
        resistance = min(1.0, A.get("resistance", 0.0))
        relative_firm = 1.0 - np.clip(self.tax_advantage * concert * (1.0 - resistance), 0.0, 1.0)
        liable = base * relative_firm
        relative = float((base * relative_firm)[top].sum() / base[top].sum()) if base[top].sum() > 0 else 1.0   # a readout
        taxable = self.wage_tax * wages + liable.sum()
        if self.rate is not None:               # once in law, the rates change when module 2 (debt) asks after a surplus or a deficit
            self.rate *= A.get("tax_kept_earnings", 1.0)
            self.wage_rate *= A.get("tax_kept_wages", 1.0)
        if self.rate is None and interest > 0:  # the rate in law covers the first year's interest (or its covered part)
            self.rate = float(self._opening_tax_cover * interest / taxable)
            self.wage_rate = self.rate * self.wage_tax
        rate = self.rate or 0.0
        wage_rate = self.wage_rate or 0.0
        paid = rate * liable
        wage_tax = wage_rate * wages
        same = wage_rate == rate * self.wage_tax       # not moved yet: the one rate of the law

        # part 7: the transfers. The tax goes to the government, and the government pays the interest
        # out of it. The core limits each payment to what its payer has.
        if self.report_paid:
            self._paid_tax_vec = np.zeros(count)
            self._step_ctx = (top, dominant, holding, relative_firm, rate)
        transfers = [Transfer(TAX_EARNINGS, payer=paid, receiver=GOVERNMENT, source=self.name,
                              tax_rate=rate * relative_firm,
                              on_paid=self._record_paid_tax if self.report_paid else None),
                     Transfer(TAX_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=wage_tax),
                     Transfer(TO_FIRMS, payer=GOVERNMENT, receiver=holding, source=self.name, amount=of_firms),
                     Transfer(TO_WAGES, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=to_wages),
                     Transfer(TO_RICH, payer=GOVERNMENT, receiver=RICH, source=self.name, amount=to_rich),
                     Transfer(TO_REST, payer=GOVERNMENT, receiver=REST, source=self.name, amount=to_rest)]
        transfers += [Transfer(TO_OTHERS, payer=GOVERNMENT, receiver=p, source=self.name, amount=v) for p, v in to_other.items()]
        # Owners lend what the tax at the rate in law does not cover, or are repaid what it collects beyond the interest.
        taxed = (rate * liable.sum(), wage_tax)
        tax = rate * taxable if same else sum(taxed)
        transfers += lend_to_government(LENT, float(interest - tax), L, GOVERNMENT, self.name, taxed, (base.sum(), wages))
        # Provisional values before settlement; with report_paid on, after_settle replaces them from the settled record.
        last = A.get("transfers", {})
        asked = sum(last[label]["asked"] for label in INTEREST if label in last)
        service = sum(last[label]["paid"] for label in INTEREST if label in last) / asked if asked > 0 else 1.0

        # part 8: readouts (replaced from settled amounts in after_settle when report_paid is on)
        to_others = to_wages

        def part(a, b):         # a as a part of b; 0 when b is 0, as when no firm is left outside the top 100
            return float(a / b) if b > 0 else 0.0

        out = {
            "public_debt_dominant": part(of_firms * holding[top].sum(), interest),         # top 100's part of the whole public debt
            "public_debt_dominant_of_firms": float(holding[top].sum()),                   # top 100's part of what firms hold
            "public_debt_tax_dominant": part(paid[top].sum(), paid.sum() + wage_tax),     # part of the tax that the top 100 pay
            "public_debt_tax_wages": part(wage_tax, paid.sum() + wage_tax),               # part of the tax that is paid from wages
            "public_debt_relative_tax": relative,                                          # dominant capital's rate as a part of the rate of others
            "public_debt_net_dominant": part((received[top] - paid[top]).sum(), base[top].sum()),            # net gain of the top 100, as a part of their other earnings
            "public_debt_net_others": part((received[~dominant] - paid[~dominant]).sum(), base[~dominant].sum()),   # the same for all other firms
            "public_debt_net_firms": part((received - paid).sum(), base.sum() + wages),   # net gain of all firms, as a part of all income
            "public_debt_net_wages": part(to_others - wage_tax, wages),                   # interest to households outside the richest 1 per cent less the tax on wages, as a part of the wage bill
            "public_debt_rich_households": part(to_rich, interest),                        # part of all interest paid directly to the richest 1 per cent of households
            "public_debt_flight": crisis,                                                  # the level of crisis that drives the flight to safety
            "public_debt_top_holders": top_holders,                                        # the largest firms' part of what firms hold; a result
            "public_debt_service": float(service),                                         # the part of the year's interest that was paid; read by the risk shaping module
            "public_debt_coupon": float(eff_rate),                                         # average coupon rate paid on the government's debt
        }
        return [Publish(key, value, self.name) for key, value in out.items()] + transfers

    def _record_paid_tax(self, paid_vec):
        self._paid_tax_vec = np.asarray(paid_vec, dtype=float).copy()

    def after_settle(self, L, settlement, closing):
        """Publish the year's tax and interest readouts from the settled payment record in `core.py`."""
        if not self.report_paid or self._step_ctx is None:
            return []
        top, dominant, holding, relative_firm, rate = self._step_ctx
        paid_firms_vec = self._paid_tax_vec if self._paid_tax_vec is not None else np.zeros(len(L))
        self._step_ctx = None
        self._paid_tax_vec = None
        by_label = {}
        for t in settlement["transfers"]:
            if t["source"] == self.name:
                p, a = by_label.get(t["label"], (0.0, 0.0))
                by_label[t["label"]] = (p + float(t["paid"]), a + float(t["asked"]))
        paid_firms_tot = float(paid_firms_vec.sum())
        paid_wage_tax = by_label.get(TAX_WAGES, (0.0, 0.0))[0]
        paid_to_firms = by_label.get(TO_FIRMS, (0.0, 0.0))[0]
        paid_to_wages = by_label.get(TO_WAGES, (0.0, 0.0))[0]
        paid_to_rich = by_label.get(TO_RICH, (0.0, 0.0))[0]
        int_paid = sum(by_label.get(lbl, (0.0, 0.0))[0] for lbl in INTEREST)
        int_asked = sum(by_label.get(lbl, (0.0, 0.0))[1] for lbl in INTEREST)

        takes_part = ~closing & (L.n > 0)
        h_open = np.where(takes_part, holding, 0.0)
        h_sum = float(h_open.sum())
        got_firms = paid_to_firms * (h_open / h_sum) if h_sum > 0 else np.zeros(len(L))
        base_end = np.where(closing, 0.0, np.maximum(L.n * (L.e - L.components[INCOME]), 0.0))
        wages_end = float(L.wages_taxed(~closing))

        def part(a, b):
            return float(a / b) if b > 0 else 0.0

        base_top = float(base_end[top].sum())
        if rate > 0 and base_top > 0:
            relative = float((paid_firms_vec[top].sum() / base_top) / rate)
        elif base_top > 0:
            relative = float((base_end[top] * relative_firm[top]).sum() / base_top)
        else:
            relative = 1.0

        updated = {
            "public_debt_tax_dominant": part(paid_firms_vec[top].sum(), paid_firms_tot + paid_wage_tax),
            "public_debt_tax_wages": part(paid_wage_tax, paid_firms_tot + paid_wage_tax),
            "public_debt_relative_tax": relative,
            "public_debt_net_dominant": part((got_firms[top] - paid_firms_vec[top]).sum(), base_top),
            "public_debt_net_others": part((got_firms[~dominant] - paid_firms_vec[~dominant]).sum(), float(base_end[~dominant].sum())),
            "public_debt_net_firms": part((got_firms - paid_firms_vec).sum(), float(base_end.sum()) + wages_end),
            "public_debt_net_wages": part(paid_to_wages - paid_wage_tax, wages_end),
            "public_debt_rich_households": part(paid_to_rich, int_paid),
            "public_debt_service": float(int_paid / int_asked) if int_asked > 0 else 1.0,
        }
        return [Publish(key, val, self.name) for key, val in updated.items()]
