"""Module 17: war and the armed forces.

THE RULE IN PLAIN WORDS

Without this module the model cannot tell a war from an ordinary period of stagflation.
Stagflation is the book's name for inflation that comes with slow growth and high unemployment.
This module holds one number, the level of military force, between 0 and 1. Nothing sets that
number from outside the model. It follows the depth regime that dominant capital itself produces.
Dominant capital is the 100 largest firms. In a depth regime they grow by raising prices rather
than by buying firms or hiring.

  1. The demand for force. In a year it is the largest of three numbers: the intensity of
     stagflation, the coalitions module's level of conflict (when that module is on), and concerted
     firms' slump demand for military orders (`slump_force` times the employment gap above
     `usual_unemployment` times `in_concert`). In Kalecki's "military Keynesianism" (Nitzan and
     Bichler, The Global Political Economy of Israel, 2002, chapter 5, pages 206-209), big business
     opposes civilian full-employment spending that competes with private firms and empowers workers,
     and presses instead for defence orders that flow to concerted arms contractors without cutting
     markups while repression offsets tighter labour markets.
  2. The level of force. While the demand is above the level, the level closes one third of the
     gap each year, because arms contracts take about 3 years to become deliveries. While the
     demand is below the level, the level closes a smaller part of the gap each year (`fade`),
     because armed forces outlast the conflict that built them.
  3. The arms contractors. Every firm that makes arms (`industries.arms_firms`, chosen from the
     12 six-digit Census ordnance, guided missile, defence electronics, aircraft, naval ship and
     military vehicle industries inside BEA `332`, `334` and `3364OT`; see `industries.py`) is a
     contractor as far as it acts in concert: its weight is its concert (core.concert_of), the part
     of its industry with which it acts, through a body of its industry or alone. Not by rank, and
     oil firms receive no military orders.
     Other firms that make arms receive the rest of the orders (part 9), but they hire nobody for
     them.
  4. Military orders. At full force, the government spends a fixed part of all income on the
     military (`military_part`), and a fixed part of that goes to the contractors (`top_part`).
     All income is the wage bill and every firm's earnings. The module turns the contractors' part
     into a number of jobs on their books: the jobs that this money pays for at the contractors'
     prices. So when the contractors' prices are twice the average, the same orders call for half
     the jobs. Each year the module plans the hiring or the dismissals that would bring those jobs
     to the number the level of force calls for, and publishes the plan. The contractors carry out
     the plan the next year.
       - Planned hiring is limited to a part of the people out of work (`take`).
       - The contractors keep their markup while they grow, because firms do not win military
         orders by cutting prices.
       - The military jobs are jobs of the contractors, so there are never more of them than the
         contractors employ. When other modules cut the contractors, or a contractor leaves the
         top 100, the jobs beyond what the contractors employ are gone.
  5. Room for the hiring. The green-field module sets the planned military hiring aside before it
     lets other firms hire, so that employment cannot pass the working population. Green-field
     growth is growth by building new capacity and hiring.
  6. Repression. Military force wears down popular resistance. The module publishes a yearly rate,
     in proportion to the level of force. The resistance module removes that part of popular
     resistance each year.
  7. Readouts. The module publishes:
       - the level of force
       - the military jobs, as a part of the working population
       - the year's military orders, as a part of all income
       - the contractors' part of the top 100's capitalization
  8. Who pays. The year's orders are what the military jobs make, at the contractors' prices,
     and the orders to other firms (part 9). The government pays them to the armed forces, which
     spend all of it on the orders. A tax pays for them. Its rates are set in law in the first year
     with orders, to cover that year's orders:
       - a rate on every firm's earnings, contractors included
       - a rate on wages, `wage_tax` times the rate on earnings, charged on the wage bill of firms
         and on the pay of public employees
     A firm cannot pay more than it earns. After that year the debt module moves the rates after a
     surplus or a deficit, and in a war. Owners lend the government what the tax does not cover, as
     they buy its bonds, and the government repays them when the tax brings in more. The module
     publishes the rate on earnings. It records each firm's orders in money, and the sales module
     has the armed forces spend that money with those firms.
  9. The other firms that make arms. The contractors receive the part `top_part` of all military
     orders, each by its employees times its concert. The armed forces order the rest from the
     firms that make arms (`industries.arms_firms`) as far as they act alone, by their employees
     times one less their concert. Each such firm's part is in proportion to what it makes, in money.
     With `top_part` at 0.67, the other firms receive 0.33 ÷ 0.67 of what the contractors
     receive, about half. The same tax pays for it. These firms fill the orders from what they
     make and hire nobody for them. With `smaller_orders` off, the armed forces order only the
     contractors' part.

So military force does 3 things that an ordinary period of stagflation does not:

  - It makes the arms contractors larger at the expense of every other firm, in the differential
    sense.
  - It puts people to work while prices rise.
  - It holds down the resistance that inflation provokes.

Force has 2 costs, and both come from other modules. Lower unemployment lets wages gain on prices
in the sabotage module. Lower unemployment also weakens the cohesion of dominant capital in
module 7, which limits the intensity of stagflation.

WHAT IT IS BASED ON

  - Capital as Power, chapter 12, "The differential underpinnings of universal sabotage". The
    means of differential profit include "the use of force, including military, for
    differential business ends". A footnote to the same chapter: "US military contractors,
    engaged in the most destructive form of business enterprise, sometime operate at as
    little as 10 per cent of their capacity - while earning superior rates of return".
  - Chapter 13. "war and organized violence - nominally the archenemies of the 'free market'
    - had been absorbed into capital", and "the government bond represents a share in the
    organized violence of society". So in this theory force is not an event from outside.
  - Chapter 16, "The stagflation norm". Buyers pay higher prices because "they are forced.
    And the way to force them is by creating, imposing and maintaining various forms of
    social crisis, apparent or real. Military hostilities during the First World War" head the
    list of examples. Such crises "undermine the ability of most people to resist price
    increases". "Unemployment and stagnating production, along with other forms of
    instability, conflict and force, constitute the necessary backdrop for differential
    accumulation through differential inflation." Parts 1 and 6 are based on this.
  - Chapter 17, "Amalgamation versus stagflation". In depth, "sustaining such
    accumulation-through-crisis requires entrenchment, fortified power arrangements and a
    greater use of force and violence". "The new depth regime" of the 1930s "was marked by
    the massive use of military force", and the depth regime of the 1970s "was accompanied by
    heightened conflict and violence". Part 1 is based on these sentences.
  - Chapter 17, "The role of the Middle East", with Figure 17.2. The chart "shows a positive
    long-term correlation between inflation in the industrialized countries on the one hand
    and the global arms trade expressed as a share of world GDP on the other", which "points
    to the conflictural underpinnings" of the regimes. Arms exports are "a handy proxy for
    'bellicosity'". A footnote says that "military contracts ... lead deliveries roughly by
    three years". The lag in part 2 is this figure.
  - Nitzan and Bichler, "Bringing Capital Accumulation Back In" (1995), section 2. From 1966
    to 1991 "the largest 100 contractors accounted for between 62 and 72 per cent" of all
    prime contract awards. The share of 16 large contractors in the net profit of the
    Fortune 500 rose from 3.8 per cent in 1974 to 10.7 per cent in 1985 as "defence budgets"
    rose, and "this persistent military bias served to enhance the relative power of the
    Arma-Core". The paper reports Kalecki's prediction that a rise in military budgets "would
    bring a redistribution of income from the old to the new groups". It adds that "military
    expenditures must be legitimized by external threats", so that "domestic weapon
    procurement is inherently unstable". The arms sellers "succeeded in avoiding price
    competition". Parts 3 and 4 are based on this.
  - Nitzan and Bichler, The Global Political Economy of Israel (2002), chapter 5, "The
    weapondollar-petrodollar coalition", gives the same range of 62 to 72 per cent. It adds
    that some firms "relied more heavily on defence sales, but were probably not big enough to
    exercise political leverage", such as "Singer, Teledyne, E-Systems, Loral, FMC, Harsco and
    Gencorp". Part 9 is based on this: the rest of the orders goes to firms that make arms and
    are not among the largest.
  - Nitzan and Bichler, The Global Political Economy of Israel (2002), chapter 5, reporting
    Kalecki ("Political Aspects of Full Employment", 1943, and "Vietnam and U.S. Big Business",
    1967), Baran and Sweezy (1966) and Gold (1977). Civilian slump spending was politically
    unwelcome to business leaders because full employment undermined factory discipline, whereas
    military spending did not compete directly with private interests, channeled guaranteed orders
    to the "Arma-Core" and compensated for lower unemployment through direct force and repression.
    In US national accounts (`A824RC`, 1949 to 2017 peacetime excluding the Korean and Vietnam war
    mobilizations, 56 years), nominal federal defence outlays rose by `0.108` of `income` per year
    (SE `0.050`, t = `2.17`; defence share of `income` rose by `0.125`, SE `0.054`, t = `2.31`) per
    unit of employment gap above 5 per cent unemployment. Because `level` closes `1 / lag` (`1 / 3`)
    of a gap each year toward `military_part` (`0.15`), `0.108 ÷ (0.15 / 3) = 2.16` gives
    `slump_force = 2.2` at full concert (`0` switches slump military demand off). Parts 1, 4 and 6
    are based on this.
  - Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). Figure 16 gives US military
    spending as a part of gross domestic product: 15 per cent in the First World War, 43 per
    cent in the Second, 15 per cent in the Korean war, 10 per cent in the Vietnam war, 7.5 per
    cent under Reagan and 3.8 per cent in 2000. The paper says the oil and arms coalition
    "needs an atmosphere of permanent threat". The contractors' "differential profits are
    likely to rise - partly from rising sales to the region, but mostly from increased
    spending at home". The paper says that war needed "dominant capital on board", and that
    this condition was met when "the collective mindset of dominant capital has finally
    started to shift from breadth to depth". Part 1 follows this order of events.

RULES MADE FOR THIS MODEL

The literature gives directions and 3 figures, and no rule. The 3 figures are:

  - the lag of 3 years
  - the part of contracts that the 100 largest contractors receive
  - the part of income spent on the military in past wars. The module spends this part of all
    income on orders, as the source measures military spending as a part of national product

Every other number is this model's own choice. The book gives no rule for these:

  - Counting military spending as jobs on the contractors' books. The module does this because
    the list of firms counts employees.
  - The form of setting the demand for force equal to the intensity of stagflation.
  - Part 8. Chapter 13 says that the government bond capitalizes "the power of government to
    tax" and that this power "is backed by institutionalized force". No source says how the tax
    for arms is divided. `wage_tax` is 1 from US data: federal taxes on labour income against those
    on capital income, 1951 to 2017, with personal income tax shared between the two by the incomes
    it is charged on (NIPA tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and
    an average of 0.94, and range from 0.45 in the early 1950s to 1.47 in 2009. Setting the rate in
    law by the first year's orders has no source.
  - The speed at which force fades, the limit on yearly hiring and the rate of repression.
  - Which firms make arms (`industries.py`): the 12 six-digit Census ordnance, guided missile,
    defence electronics, aircraft, naval ship and military vehicle industries inside BEA `332`,
    `334` and `3364OT`, drawn by their Census receipt share in each BEA commodity.
  - In part 9, sharing the rest of the orders among the other firms that make arms by what each
    makes, and their filling the orders without hiring. In the source, the remaining 28 to 38
    per cent went to every contractor outside the 100 largest, which may include firms outside
    dedicated arms industries.

WHAT IS MISSING

  - Dominant capital pays the same rate as everybody else. A lower rate for the largest firms
    because of their rank would make size a cause of power. In US data the largest corporations
    paid a lower effective rate (Hager and Baines 2020).
  - The module does not count soldiers, so the armed forces take nobody out of the working
    population. In US data military spending also pays soldiers, and here all of it buys from firms.
  - Arms exports, the buyers of arms abroad and the destruction of war are not in the model.
  - The module raises no price. The stagflation and coalitions modules make the price rise of a
    conflict.
  - Nitzan and Bichler, "New Imperialism or New Capitalism?" (2006), say that war is
    "detrimental to capital mobility, the lifeline of global breadth". This module does not
    close any boundary.
  - The module has no resistance to war itself.
"""
import numpy as np
from core import Scale, Publish, SetAttribute, Transfer, top_positions, concert_of, lend_to_government, WAGE_EARNERS, GOVERNMENT
import industries as ind_table
from industries import ARMS, arms_firms

CONFLICT_LABEL, UNSET_LABEL = 1, -1     # the codes the coalitions module uses for its labels

TAX = "tax for military orders"         # this module's part of each firm's income: what each firm pays, for each employee. The core (core.py, which keeps the list of firms and does the bookkeeping) sets it
ARMED_FORCES = "armed forces"           # a party that spends all it receives on what firms sell: the government agency that places the orders
TAX_EARNINGS = "tax on earnings for military orders"
TAX_WAGES = "tax on wages for military orders"
ORDERS = "military orders paid by the government"
LENT = "lent to the government for military orders"     # below 0 in a year when the government repays
# An attribute: what the armed forces ordered from each firm in the year, in money. The sales module has them buy
# from these firms.
ORDERED = "military orders"


class Force:
    name = "force"
    reads = ("stagflation_intensity",)
    supplies = ("force", "repression", "force_hires", "force_jobs", "force_contractors_top", "force_tax", "force_orders")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "force": ("Level of military force", "index", "From 0 to 1."),
        "repression": ("Repression", "rate", "Part of popular resistance removed in the year."),
        "force_hires": ("Military hiring planned", "number", "Military hires planned for the year, in employees."),
        "force_jobs": ("Military jobs", "share", "Military jobs as a part of the working population."),
        'force_contractors_top': ("Arms contractors' share of the top 100", 'share', "The contractors' part of the top 100's capitalization."),
        "force_tax": ("Tax for military orders", "share", "The rate charged on earnings to pay for military orders. The rate on wages starts at `wage_tax` times it."),
        "force_orders": ("Military orders", "share", "What the armed forces ordered in the year, from all firms, as a part of all income."),
    }

    def __init__(self, arms_industries=None, arms_sectors=None, lag=3.0, fade=0.15, military_part=0.10, top_part=0.67,
                 take=0.5, repress=0.15, hold=0.1, floor=0.0, top=100, smaller_orders=True, by_income=True, wage_tax=1.0,
                 slump_force=2.2, usual_unemployment=0.05, start_level=0.0):
        self.start_level = start_level              # opening level of military force, from 0 to 1
        self.slump_force = slump_force              # slump demand for military force per unit of employment gap at full concert (US peacetime defence outlays 1949-2017: +0.108 of income/yr ÷ 0.05 = 2.2; 0 switches slump military orders off)
        self.usual_unemployment = usual_unemployment  # baseline unemployment rate above which an employment gap opens
        self.by_income = by_income          # the military jobs called for are what the contractors' part of the orders pays for at their prices, with the
                                            # orders `military_part` of all income at full force (True); False: they are that part of the working population
        self.wage_tax = wage_tax            # the rate on wages, as a part of the rate on earnings, when the rate is set in law. 1: US federal taxes on labour
                                            # income against those on capital income, 1951 to 2017, median of the yearly ratios (NIPA tables 1.12, 2.1 and 3.2,
                                            # with personal income tax shared by income; average 0.94, range 0.45 to 1.47)
        self.smaller_orders = smaller_orders  # the armed forces also order the rest beyond `top_part` from the firms that make arms
                                              # outside the top 100 (part 9). False: they order only the contractors' part
        self.arms_industries = None if arms_industries is None else tuple(arms_industries)  # optional BEA codes or names; None uses industries.arms_firms
        self.arms_sectors = arms_sectors    # optional sector numbers for comparisons with numbered sectors; None uses industries.arms_firms
        self.lag = lag                      # years from contract to delivery: the level of force closes 1 part in this many of a gap each year (chapter 17, footnote)
        self.fade = fade                    # part of the gap closed each year while the demand for force is below the level
        self.military_part = military_part  # military spending as a part of all income at full force (no source; 0.10 is a neutral round default; US wars ranged from 9.5 per cent in Vietnam and 15 per cent in Korea and the First World War to 43 per cent in the Second World War)
        self.top_part = top_part            # part of military orders that goes to the contractors of the top 100. The value is this model's own choice. 62 to 72 per cent is the part of prime contract awards that the 100 largest military contractors received from 1966 to 1991. That is a different group from the arms firms among the 100 largest firms. 0.67 is the middle of that range
        self.take = take                    # the most that one year's military hiring may take of the people out of work
        self.repress = repress              # part of popular resistance removed in a year at full force
        self.hold = hold                    # smallest part of its employees a contractor keeps in a year of dismissals
        self.floor = floor                  # unemployment cannot fall below this (the same figure as in the green-field module)
        self.top = top
        self.level = 0.0                    # the level of military force, from 0 to 1
        self.jobs = 0.0                     # military jobs now on the contractors' books
        self.planned = 0.0                  # hiring (+) or dismissals (-) planned last year for this year
        self.rate = 0.0                     # the tax for military orders, as a part of earnings. Set in law once, then moved only as the debt module orders
        self.in_law = False                 # whether the rate has been set
        self.wage_rate = 0.0                # the rate on wages: `wage_tax` times the rate on earnings when set, then moved as the debt module orders
        self.orders_part = 0.0              # the year's military orders, from all firms, as a part of all income
        self._opening_tax_cover = 1.0

    def in_arms(self, L, positions):
        """Which of these firms make arms: `industries.arms_firms` by default, or `arms_industries` / `arms_sectors`."""
        if self.arms_sectors is not None:
            in_arms = np.isin(L.sector[positions], list(self.arms_sectors))
            label = L.extra.get("coalition")
            if label is not None:
                lab = label[positions]
                in_arms = (lab == CONFLICT_LABEL) | ((lab == UNSET_LABEL) & in_arms)
            return in_arms
        if self.arms_industries is not None:
            return ind_table.of(L).matching(*self.arms_industries)[L.ind[positions]]
        if ARMS in L.extra or getattr(L, "industries", None) is not None:
            return arms_firms(L)[positions]
        # Hand-made test ledgers with no industry table and no ARMS attribute: sectors 0 and 1.
        return np.isin(L.sector[positions], [0, 1])

    def contractors(self, L):
        """Positions of the firms that make arms, each firm's weight as a contractor, and the 100 largest firms for the
        readouts. A firm that makes arms is a contractor as far as it acts in concert: its weight is its concert
        (core.concert_of), the part of its industry with which it acts, through a body or alone. The "Weapondollar" core
        of the 1995 paper is firms "large and sufficiently dependent on defence contracts", whose group "included the ten
        top DoD contractors every year", and a body is how firms press the state for orders. No firm becomes a
        contractor because of its rank."""
        everyone = np.arange(len(L))
        arms = everyone[self.in_arms(L, everyone)]
        top = top_positions(L.cap(), everyone, self.top)
        return arms, concert_of(L)[arms], top

    def readouts(self, L):
        mine, w, top = self.contractors(L)
        K = L.cap()
        return [Publish("force", self.level, self.name),
                Publish("repression", self.repress * self.level, self.name),
                Publish("force_hires", max(self.planned, 0.0), self.name),
                Publish("force_jobs", self.jobs / L.shared["workforce"], self.name),
                Publish("force_contractors_top", float((K[mine] * w * np.isin(mine, top)).sum() / K[top].sum()), self.name),
                Publish("force_tax", self.rate, self.name),
                Publish("force_orders", self.orders_part, self.name)]

    def arriving_jobs(self, L):
        """Positive military hires carried out in this step for each firm, read by `capacity` so wartime surge hires
        draw on existing idle defence capacity and government-furnished equipment rather than private equipment orders."""
        planned_pos = float(L.accounts.get("force_hires", 0.0))
        if planned_pos <= 0.0 or len(L) == 0:
            return None
        arms_idx, w, _ = self.contractors(L)
        held = float((L.n[arms_idx] * w).sum()) if arms_idx.size else 0.0
        if not arms_idx.size or held <= 0.0:
            return None
        workforce = L.shared["workforce"] * (1.0 + L.shared["workforce_growth"])
        done = min(planned_pos, max(workforce * (1.0 - self.floor) - float(L.n.sum()), 0.0))
        if done <= 0.0:
            return None
        out = np.zeros(len(L))
        out[arms_idx] = L.n[arms_idx] * (done * w / held)
        return out

    def start(self, L):
        # The core records in this part of income what each firm pays in tax for military orders.
        L.add_component(TAX, self.name, kind="income", transfers=True)
        # The armed forces spend the whole tax on the orders, in the same year, with the firms that hold the orders.
        self.level = float(np.clip(self.start_level, 0.0, 1.0))
        ordered0 = np.zeros(len(L))
        if self.level > 0.0 and len(L):
            mine, w, _ = self.contractors(L)
            employed = float(L.n.sum())
            held = float((L.n[mine] * w).sum()) if mine.size else 0.0
            price = float((L.n[mine] * w * L.p[mine]).sum() / held) if held > 0 else float((L.n * L.p).sum() / max(employed, 1e-300))
            income = float(L.earnings().sum()) + L.wage_bill()
            called = (self.military_part * self.top_part * self.level * max(income, 0.0) / price
                      if (self.by_income and price > 0) else self.military_part * self.top_part * self.level * L.shared["workforce"])
            self.jobs = min(float(called), held)
            orders = self.jobs * price
            if held > 0 and orders > 0:
                ordered0[mine] = orders * L.n[mine] * w * L.p[mine] / (L.n[mine] * w * L.p[mine]).sum()
                alone = L.n[mine] * (1.0 - w) * L.p[mine]
                if self.smaller_orders and 0 < self.top_part < 1 and alone.sum() > 0:
                    rest = orders * (1.0 - self.top_part) / self.top_part
                    ordered0[mine] += rest * alone / alone.sum()
                    orders += rest
            self.orders_part = float(orders / income) if income > 0 else 0.0
        else:
            self.jobs = 0.0
            self.orders_part = 0.0
        L.add_attribute(ORDERED, ordered0, 0.0, adds=True, owner=self.name)
        L.add_party(ARMED_FORCES, buys=True, orders=ORDERED)
        L._military_hires_fn = self.arriving_jobs
        return {c.key: c.value for c in self.readouts(L)}

    def propose(self, L, rng):
        A = L.accounts
        mine, w, top = self.contractors(L)
        employed, held = L.n.sum(), float((L.n[mine] * w).sum())     # the contractors' employees, each firm by its concert
        changes = []
        # Part 4: the military jobs on the books are jobs of this year's contractors.
        self.jobs = min(self.jobs, float(held))

        # Part 4, second half: the contractors carry out the plan published last year.
        done = 0.0
        if mine.size and self.planned > 0:
            workforce = L.shared["workforce"] * (1 + L.shared["workforce_growth"])
            done = min(self.planned, max(workforce * (1 - self.floor) - employed, 0.0))
        elif mine.size and self.planned < 0:
            done = -min(-self.planned, self.jobs, (1 - self.hold) * held)
        if done != 0.0:
            factor = np.ones(len(L))
            factor[mine] = 1 + done * w / held      # each contractor in proportion to its size times its concert
            changes.append(Scale("employees", factor, self.name))
        self.jobs += done

        # Parts 1 and 2: the demand for force and the level of force.
        unemp = float(A.get("unemployment", 0.0))
        emp_gap = max(unemp - self.usual_unemployment, 0.0) / (1.0 - self.usual_unemployment)
        slump_call = self.slump_force * emp_gap * float(A.get("in_concert", 0.0))
        call = float(np.clip(max(A.get("stagflation_intensity", 0.0), A.get("conflict", 0.0), slump_call), 0.0, 1.0))
        gap = call - self.level
        self.level = float(np.clip(self.level + gap * (1 / self.lag if gap > 0 else self.fade), 0.0, 1.0))

        # Part 4, first half: the plan for next year. At full force the orders are `military_part` of all income, and the
        # contractors' part of them pays for this many jobs at the contractors' prices.
        workforce = L.shared["workforce"]
        price = float((L.n[mine] * w * L.p[mine]).sum() / held) if held > 0 else float((L.n * L.p).sum() / employed)
        income = float(L.earnings().sum()) + L.wage_bill()
        if self.by_income:
            called = self.military_part * self.top_part * self.level * max(income, 0.0) / price if price > 0 else 0.0
        else:
            called = self.military_part * self.top_part * self.level * workforce
        wanted = called - self.jobs
        if wanted > 0:
            idle = workforce * (1 - self.floor) - (employed + done)
            wanted = min(wanted, self.take * max(idle, 0.0))
        self.planned = float(wanted)

        # Part 8: the tax that pays for the year's orders. The orders are the output of the military
        # jobs at the contractors' prices. A rate is charged on each firm's earnings before this tax, and
        # a rate on the wage bill and the pay of public employees.
        orders = self.jobs * price
        # Part 9: the rest of the orders, beyond the part `top_part` that the contractors receive, goes to the firms
        # that make arms outside the top 100. Each firm's part is in proportion to what it makes, in money.
        ordered = np.zeros(len(L))
        if held > 0:
            ordered[mine] = orders * L.n[mine] * w * L.p[mine] / (L.n[mine] * w * L.p[mine]).sum()
        alone = L.n[mine] * (1.0 - w) * L.p[mine]         # what the arms makers make, as far as they act alone
        if self.smaller_orders and 0 < self.top_part < 1 and orders > 0 and alone.sum() > 0:
            rest = orders * (1.0 - self.top_part) / self.top_part
            ordered[mine] += rest * alone / alone.sum()
            orders += rest
        changes.append(SetAttribute(ORDERED, ordered, self.name))
        self.orders_part = float(orders / income) if income > 0 else 0.0
        wages = L.wages_taxed()
        base = np.maximum(L.earnings() - L.n * L.components[TAX], 0.0)
        # The rate is set in law in the first year with orders, to cover them. The tax goes to the
        # government, which pays the armed forces for the orders. Owners lend the difference, or the
        # government repays them. Once in law, the rates move as the debt module orders after a surplus
        # or a deficit.
        if self.in_law:
            self.rate *= L.accounts.get("tax_kept_earnings", 1.0)
            self.wage_rate *= L.accounts.get("tax_kept_wages", 1.0)
        if not self.in_law and orders > 0:
            self.rate, self.in_law = float(self._opening_tax_cover * orders / (self.wage_tax * wages + base.sum())), True
            self.wage_rate = self.rate * self.wage_tax
        if self.in_law:
            taxed = (self.rate * base.sum(), self.wage_rate * wages)
            changes += [Transfer(TAX_EARNINGS, payer=self.rate * base, receiver=GOVERNMENT, source=self.name,
                                 tax_rate=self.rate),
                        Transfer(TAX_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name,
                                 amount=self.wage_rate * wages)]
            tax = self.rate * (wages + base.sum()) if self.wage_rate == self.rate else sum(taxed)
            changes += lend_to_government(LENT, float(orders - tax), L, GOVERNMENT, self.name, taxed, (base.sum(), wages))
            if orders > 0:
                changes.append(Transfer(ORDERS, payer=GOVERNMENT, receiver=ARMED_FORCES, source=self.name, amount=orders))
        return changes + self.readouts(L)
