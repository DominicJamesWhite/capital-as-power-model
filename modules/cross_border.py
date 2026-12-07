"""Module 36: cross-border ownership.

THE RULE IN PLAIN WORDS

A border runs through the list of firms: the industries of the last few sectors lie in a second
country, as in the second_country module. This module lets ownership cross that border and
moves nothing else. Every firm carries one more number, which says whether the firm is owned
in the country where it sits (1) or by the dominant capital of the other country (2). A
purchase across the border changes that number from 1 to 2. The firm keeps its employees, its
industry, its price and its earnings per employee. No firm is merged and no employee moves.

  1. Each year the firms of each country seek firms across the border as far as they act in
     concert. The employees they seek are a set fraction of their employees times their concert
     (core.concert_of: the part of its industry with which each firm sets its price), times the
     openness of the border, times the part of the other country that is still locally owned
     and outside the bodies of that country's industries. No firm buys by its rank. Targets are drawn at random from those firms.
  2. The openness of the border is the number `border_open` when the second_country module
     supplies it. Without that module nothing in the model raises capital controls, and the
     border is taken to be open. In both cases buying is slowed by the roadblocks of both
     countries, and it follows the mood of the merger module (hype and eruptions), valuation
     confidence, stagflation crowding, military conflict and acute slump contractions.
  3. Foreign owners also sell back, for the four causes chapter 15 names ("instability,
     depression, wars and capital controls"), and not because of domestic resistance to mergers.
     With `retreat_by_causes` on (the default), each foreign-owned firm returns to local owners
     with a yearly chance equal to `retreat * (1 - border_open)` under capital controls, plus
     `war_retreat * force` in armed conflict (the force module), plus `slump_retreat` times the
     year's jump in unemployment or contraction in employment and `depression_retreat` times
     unemployment above `depression_at`, plus `currency_flight` (the currencies module) and
     `eruption_retreat * eruption_stops_buying` (the eruptions module). With `retreat_by_causes`
     off, it uses `retreat * (1 - openness)` from part 2. A
     foreign-owned firm that a local buyer absorbs in a merger also returns to local owners,
     because core.py leaves the buyer's ownership in place for the whole merged firm.
  4. Only dominant capital buys across the border, so all foreign earnings belong to the two
     dominant groups. The module does not add those earnings to any single firm. It reports
     them, and it reports differential capitalization for each dominant group twice: without
     its holdings abroad, and with them.
  5. A foreign-owned firm is a part of dominant capital inside the industry where it sits. The
     sabotage module therefore counts the foreign-owned part of each industry as held by
     dominant capital: entry is barred there and the markup is held toward the target.
  5a. Every purchase and every sale back is paid for, in the year it happens. The buying group's
     firms pay the firm's owners its worth at the start of the year times one plus the premium paid
     in acquisitions (`premium`; core.py, ACQUISITION_PREMIUM), in the buyer's own currency at the
     year's exchange rate (the currencies module; 1 without it). Each firm of the group pays in
     proportion to its employees. It pays 0.51 of the price in cash as far as it can without
     borrowing, and the rest in its own shares, as US buyers of private firms do (core.py,
     STOCK_PART); the core books the shares as an exchange of ownership. A fund that holds part of
     the firm keeps it, and the group buys the direct owners' part. In a sale back, the local owners pay the foreign group the same price in their own
     currency, and the group's firms receive it in proportion to their employees. When a local
     buyer absorbs a foreign-owned firm in a merger, the core pays the price to the owners from
     abroad. The module publishes the money that crossed the border each way, and the currencies
     module reads it.
  6. The module reports the flow each way in employees. The flow from a country is what its
     dominant group bought across the border less what it sold back or lost to local buyers.
     The gross flow is the sum of the two flows. The net flow is their difference. Both are
     given as a part of all employees and as a ratio to new hiring, which is this model's
     stand-in for green-field investment. The module also reports the foreign-owned share of
     all capitalization and of each country's capitalization.

With the second_country module on, this module takes over that module's purchases of small
firms across the border, which were mergers that carried the employees into the buyer's
country. The second_country module reads two numbers from this module so that its roadblocks
still rise with foreign purchases. It still handles the takeover of one of the five by a
larger foreign firm.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 15, "Globalization". "By definition, capital mobility is a
    purely pecuniary process. Usually, the only thing that happens is a reshuffle of ownership
    claims, in which foreign capitalists acquire an asset from (or sell one to) their domestic
    counterparts." "There is no cross-border flow of machines, structures, vehicles, technical
    know-how, or employees." "When ownership crosses a border, it alters the organization and
    institutions of power on both sides of that border." The ownership number, and the fact
    that nothing else moves, are based on this. Part 3 is based on "or sell one to".
  - Chapter 15, "Global production or global ownership?". "The key issue, therefore, is not the
    location of factories and employees, but of the capitalists." Between 1990 and 2006 "the
    global proportion of foreign-owned assets has nearly tripled, from 9 per cent to 26 per
    cent", and that of corporate stocks rose "from 9 to 27 per cent". The readout
    cb_foreign_share can be set against these figures.
  - Chapter 15, "Net or gross?". "Capitalist integration and globalization can move both ways,
    which means that the proper measure to use here is the gross flow - that is, the sum of
    inflow and outflow." "The net and gross magnitudes are the same when capital goes only in
    one direction". Flows are expressed "as a per cent of the G7's gross fixed capital
    formation", and "by 2007 the value of gross flows reached 82 per cent of green-field
    investment, compared to only 16 per cent" for net flows. "Even if the movement of capital
    indeed ebbs and flows, over time the impact it has on the level of capital stocks tends to
    be cumulative". Part 6 follows these definitions.
  - Chapter 15, "Foreign investment and differential accumulation". "Whereas exports augment
    the profits of small as well as large firms, the bulk of foreign earnings go to the largest
    corporations." "Free investment tends mostly to raise" differential accumulation. "Over 75
    per cent of all foreign direct investment takes the form of cross-border mergers and
    acquisitions." Capital mobility became "a 'necessity', mandated by the combination of
    excess capacity and the cumulative build-up of giant firms". Part 4 is based on the first
    sentence, and part 1 makes the buying grow with the size of the dominant group.
  - Chapter 15, "Capital flow and the creorder of global power". Foreign investment "consists
    of nothing more than the creation or alteration of legal entitlements", whose magnitude
    "is equal to the present value of their expected future earnings. And since the level and
    pattern of these earnings reflect the control of business over industry, it follows that
    cross-border flow of capital reflects the restructuring not of global production, but of
    global capitalist power". The share of foreign operations in United States corporate
    profit reached "one third of the total in recent years" (Figure 15.6). Part 5 is based on the
    second sentence, and the readout cb_foreign_earnings_home can be set against the third.
  - Nitzan and Bichler, The Global Political Economy of Israel (2002), chapter 6, on the
    report that invited foreign owners in: "there was complete silence on what would prevent
    foreign owners from cooperating with their domestic counterparts". Part 5 is also based on
    this.
  - Bichler and Nitzan, "New Imperialism or New Capitalism?" (2006), pages 66-68 and 79-80.
    Foreign assets were 20 per cent of world output in 1900, "a mere 5%" in 1945 and 92 per cent
    in 2000, and armed conflict is "detrimental to capital mobility, the lifeline of global
    breadth". Chapter 15 says of the first-half decline that "instability, depression, wars and
    capital controls hampered the movement of capital" (Figure 15.4, from Obstfeld and Taylor,
    "Globalization and Capital Markets", NBER 2002 Table 2 / 2004 Table 2-1). In Obstfeld and
    Taylor Table 2, world gross foreign assets fell from 18 to 8 per cent of world output across
    1914 to 1930 (4.9 per cent a year; German holdings fell 84 per cent, 10.7 per cent a year)
    and from 11 to 5 per cent across 1938 to 1945 (10.6 per cent a year), held flat at 5 to 6 per
    cent under Bretton Woods capital controls (1945 to 1960; developing-country liabilities fell
    from 11 per cent of world output in 1938 to 2 per cent in 1960), and fell 22 per cent for the
    United States ($14.7 billion to $11.5 billion, 3.0 per cent a year) and 36 per cent for
    Germany ($1.1 billion to $0.7 billion, 5.5 per cent a year) across the Great Depression
    (1930 to 1938). In Lane and Milesi-Ferretti, External Wealth of Nations (2026, 1970 to 2025),
    world gross foreign assets over world output fell 12.4 per cent in 2008 (foreign direct
    investment assets over output fell 16.2 per cent) and recovered in 2009. In Forbes and
    Warnock, "Capital Flow Waves" (Journal of International Economics, 2012, Tables 1, 3 and 4),
    stops of inflows and retrenchments of foreign holdings occur together under global risk and
    negative growth shocks and last 4.0 and 3.9 quarters (about one year) on average, with no
    significant acute effect of capital controls (`0.034`, SE `0.050`). Parts 2 and 3 calibrate
    each of the four causes to these figures.

RULES MADE FOR THIS MODEL

The literature gives definitions and directions and no rule or rate for cross-border buying.
The rates of part 3 are calibrated to Obstfeld and Taylor (2002), Lane and Milesi-Ferretti (2026)
and Forbes and Warnock (2012); the remaining numbers below are this model's own. The form of part 1 copies the second_country module,
whose rule is also this model's own. Giving all foreign earnings to dominant capital goes
further than the book's "the bulk". Part 3's additive hazard across capital controls, conflict,
slumps and instability is this model's own form. Part 5 is this model's own: the literature says foreign ownership changes power on both
sides of the border and does not say how markups respond. Counting flows in employees is this
model's own choice. It follows the way the model already measures mergers against new hiring.

WHAT IS MISSING

A firm is owned wholly at home or wholly abroad, so portfolio holdings of a part of a firm
are not shown. Foreign earnings are not credited to any single firm, so the model's own
differential capitalization does not include them; only the published readouts do. So the firms
of a group pay for what they buy abroad and receive none of its earnings. A direct
credit is not made, because the cost-cutting module pulls each firm's
earnings per employee back toward its industry and would erase it. The merger modules do not
know about ownership: a local dominant firm can absorb a foreign-owned firm like any other.
The flow counted for such absorptions is the number of firms lost times their present average
size, and it is reported a year late. The price paid for such a firm goes to the owners from
abroad as one party, which holds nothing, so it does not reach the group's firms or the count of
money that crossed the border. Debt does not cross the border. The core counts every payment in
one unit and does not convert it.
Without the second_country module the border has no controls behind it and no second set of
settings, and the module then shows only what a change of owners does by itself.
"""
import numpy as np
from core import Scale, Publish, Transfer, Exchange, concert_of, acts_in_concert, stakes, OWNERS, ACQUISITION_PREMIUM, STOCK_PART

ATTRIBUTE = "owned_abroad"      # 1 when a firm is owned in the country where it sits, 2 when the other country's dominant capital owns it
LOCAL, ABROAD = 1.0, 2.0
FOREIGN = "owners from abroad"  # a party: the foreign groups as owners of the firms they hold abroad, paid when a local buyer absorbs one
DIRECT = "held_directly"        # the owners module's number on each firm: the part that its own owners hold directly


class CrossBorder:
    name = "cross_border"
    reads = ("border_open", "roadblocks", "second_roadblocks", "stagflation_intensity", "new_hires", "moved_to",
             "merger_hype", "eruption_stops_buying", "currency_second",
             "currency_buying_1", "currency_buying_2", "currency_flight_1", "currency_flight_2",
             "force", "unemployment")
    optional_reads = ("border_open", "roadblocks", "second_roadblocks", "stagflation_intensity", "new_hires",
                      "merger_hype", "eruption_stops_buying", "currency_second",
                      "currency_buying_1", "currency_buying_2", "currency_flight_1", "currency_flight_2",
                      "force", "unemployment")
    supplies = ("cross_border_on", "cross_border_inward", "cross_border_outward", "foreign_held",
                "cb_gross_flow", "cb_net_flow", "cb_gross_to_hiring", "cb_net_to_hiring",
                "cb_flow_from_home", "cb_flow_from_second",
                "cb_foreign_share", "cb_foreign_share_home", "cb_foreign_share_second",
                "cb_foreign_earnings_home", "cb_foreign_earnings_second",
                "cb_foreign_earnings_top_home", "cb_foreign_earnings_top_second",
                "cb_dk_home", "cb_dk_home_with_foreign", "cb_dk_second", "cb_dk_second_with_foreign",
                "cb_open", "cb_money_into_second", "cb_money_into_home")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "cross_border_on": ("Cross-border buying on", "number", "1 while the module is on."),
        "cross_border_inward": ("Buying into the second country", "rate", "Employees of second-country firms bought by foreign owners, as a part of all employees."),
        'cross_border_outward': ('Buying into the first country', 'rate', "Employees of first-country firms bought by the second country's owners, as a part of all employees."),
        "cb_gross_flow": ("Gross flow across the border", "rate", "As a part of all employees."),
        "cb_net_flow": ("Net flow across the border", "rate", "As a part of all employees."),
        "cb_gross_to_hiring": ("Gross flow against hiring", "times", "Gross flow divided by new hires."),
        "cb_net_to_hiring": ("Net flow against hiring", "times", "Net flow divided by new hires."),
        "cb_flow_from_home": ("Net buying by the first country", "rate", "Bought less sold, as a part of all employees."),
        "cb_flow_from_second": ("Net buying by the second country", "rate", "Bought less sold, as a part of all employees."),
        "cb_foreign_share": ("Foreign-owned capitalization", "share", "Part of all capitalization owned abroad."),
        'cb_foreign_share_home': ('Foreign-owned, first country', 'share', "Part of the first country's capitalization owned abroad."),
        'cb_foreign_share_second': ('Foreign-owned, second country', 'share', "Part of the second country's capitalization owned abroad."),
        'cb_foreign_earnings_home': ('Foreign earnings, first country', 'share', "Foreign earnings as a part of all earnings of the first country's owners."),
        'cb_foreign_earnings_second': ('Foreign earnings, second country', 'share', "Foreign earnings as a part of all earnings of the second country's owners."),
        'cb_foreign_earnings_top_home': ('Foreign earnings of the top group, first country', 'share', "The same for the first country's dominant group alone."),
        'cb_foreign_earnings_top_second': ('Foreign earnings of the top group, second country', 'share', "The same for the second country's dominant group alone."),
        "cb_dk_home": ("Differential capitalization, first country", "times", ""),
        "cb_dk_home_with_foreign": ("Differential capitalization with foreign holdings, first country", "times", ""),
        "cb_dk_second": ("Differential capitalization, second country", "times", ""),
        "cb_dk_second_with_foreign": ("Differential capitalization with foreign holdings, second country", "times", ""),
        "cb_open": ("Openness of the border", "index", ""),
        "cb_money_into_second": ("Money paid into the second country", "number", "What the first country's group paid for firms in the second country, less what it received for firms sold back, in the first country's currency."),
        "cb_money_into_home": ("Money paid into the first country", "number", "What the second country's group paid for firms in the first country, less what it received for firms sold back, in the second country's currency."),
    }

    def __init__(self, sectors=2, top_home=100, top_second=5, rate=0.02, retreat=0.02,
                 counterforce=1.0, open_alone=1.0, premium=ACQUISITION_PREMIUM, stock=STOCK_PART,
                 valuation=1.0, depth_crowd=0.85, retreat_by_causes=True,
                 war_retreat=0.11, war_crowd=1.0, slump_retreat=2.0,
                 depression_retreat=0.30, depression_at=0.15, eruption_retreat=0.10,
                 start_foreign_home=0.0, start_foreign_second=0.0):
        self.start_foreign_home = start_foreign_home      # opening share of first-country capitalization owned abroad
        self.start_foreign_second = start_foreign_second  # opening share of second-country capitalization owned abroad
        self.stock = stock                # the part of the price paid in the buyers' own shares (core.py, STOCK_PART)
        self.premium = premium            # what a buyer pays above the worth of a firm it buys, as a part of it (core.py)
        self.sectors = sectors            # how many sectors (the last ones) lie in the second country; must match the second_country module
        self.top_home = top_home          # for the readouts only: the first country's hundred largest firms, as in the book
        self.top_second = top_second      # for the readouts only: the second country's five largest firms, as in the second_country module
        self.rate = rate                  # employees a dominant group seeks across the border each year, as a fraction of its own, at an open border with everything still to buy
        self.retreat = retreat            # yearly chance that a foreign-owned firm is sold back under full capital controls (`border_open = 0`; Obstfeld and Taylor 2002 Table 2 and Bichler and Nitzan 2006 p. 63: 0.00 to 0.05)
        self.retreat_by_causes = retreat_by_causes  # True: sell back on capital controls (`1 - border_open`), conflict (`force`), slumps and instability, never on domestic merger roadblocks; False: legacy `retreat * (1 - openness)`
        self.war_retreat = war_retreat    # yearly chance of sell-back at full military force (`force = 1`; Obstfeld and Taylor 2002 Table 2: 0.106/yr in 1938-1945, range 0.049/yr in 1914-1930 to 0.107/yr)
        self.war_crowd = war_crowd        # fraction of cross-border buying stopped at full military force (Bichler and Nitzan 2006 p. 79; Forbes and Warnock 2012 Table 3)
        self.slump_retreat = slump_retreat  # sell-back chance per unit of one-year unemployment rise or employment contraction (Lane and Milesi-Ferretti 2026: 12.4% drop on ~5-6% contraction in 2008, recovering in 1 year per Forbes and Warnock 2012 Table 1; range 1.0 to 3.2)
        self.depression_retreat = depression_retreat  # yearly sell-back chance per unit of unemployment above `depression_at` (Obstfeld and Taylor 2002 Table 2: 3.0%/yr US and 5.5%/yr Germany across 1930-1938; range 0.20 to 0.55)
        self.depression_at = depression_at  # unemployment threshold for prolonged depression divestment (`0.15`, above postwar recessions and below the 1931-1940 average of 0.189)
        self.eruption_retreat = eruption_retreat  # yearly sell-back chance during a systemic political eruption (`eruption_stops_buying = 1`; Bichler and Nitzan 2010)
        self.counterforce = counterforce  # how strongly roadblocks slow buying across the border, as in the merger module
        self.open_alone = open_alone      # openness of the border when no second_country module supplies it
        self.valuation = valuation        # elasticity of cross-border buying to customary discount rate over current d * nrr (0 switches off)
        self.depth_crowd = depth_crowd    # fraction of cross-border openness crowded out at stagflation_intensity = 1 (0 switches off)
        self.customary_discount = None
        self.prev_unemp = None
        self.prev_total = None
        self.expected = None              # foreign-owned firms each group should hold at the next start of year, if none is absorbed
        self.last_owned = None            # start-of-year positions of each group's foreign holdings after its deals
        self._step_plan = None

    def _discount_anchor(self, L):
        if self.customary_discount is None:
            if len(L):
                eh = np.maximum(L.earnings(), 1e-12) * L.h
                d0 = float(eh.sum() / np.maximum((eh / L.d).sum(), 1e-300))
            else:
                d0 = 2.0
            self.customary_discount = d0 * float(L.shared.get("nrr", 0.05))
        return self.customary_discount

    def industries(self, L):
        """True for each industry that lies in the second country."""
        last = int(L.sector_of.max())
        return L.sector_of > last - self.sectors

    def start(self, L):
        self.customary_discount = None
        self._discount_anchor(L)
        wf0 = float(L.shared.get("workforce", 0.0))
        tot0 = float(L.n.sum())
        self.prev_unemp = float(L.accounts.get("unemployment", max(0.0, 1.0 - tot0 / wf0) if wf0 > 0 else 0.0))
        self.prev_total = tot0 if tot0 > 0 else None
        self.expected = None
        self.last_owned = None
        attr = np.full(len(L), LOCAL)
        if (self.start_foreign_home > 0.0 or self.start_foreign_second > 0.0) and len(L):
            in_sec = self.industries(L)[L.ind]
            K, E = L.cap(), L.earnings()
            dom = acts_in_concert(L)
            rng0 = np.random.default_rng([len(L), 9031])
            for want_sh, mask in ((self.start_foreign_home, ~in_sec), (self.start_foreign_second, in_sec)):
                if want_sh > 0.0 and mask.any():
                    cand = np.flatnonzero(mask & ~dom & (K > 0))
                    if cand.size == 0:
                        cand = np.flatnonzero(mask & (K > 0))
                    if cand.size:
                        order = cand[rng0.permutation(cand.size)]
                        target_k = float(want_sh) * float(K[mask].sum())
                        csum = np.cumsum(K[order])
                        n_pick = int(np.searchsorted(csum, target_k, side="right"))
                        if n_pick < order.size and (n_pick == 0 or abs(csum[n_pick] - target_k) < abs(csum[n_pick - 1] - target_k)):
                            n_pick += 1
                        attr[order[:n_pick]] = ABROAD
            abroad = attr > 1.5
            if DIRECT in L.extra and abroad.any():
                L.extra[DIRECT][abroad] = 1.0
            sits = {1: ~in_sec, 2: in_sec}
            self.last_owned = {c: np.flatnonzero(sits[3 - c] & abroad) for c in (1, 2)}
            self.expected = {c: int(self.last_owned[c].size) for c in (1, 2)}
        L.add_attribute(ATTRIBUTE, attr, LOCAL)      # a new firm begins in the hands of owners of its own country
        L.add_party(FOREIGN)
        L.add_stakes(self.name, lambda L: {FOREIGN: (L.extra[ATTRIBUTE] > 1.5).astype(float)})
        out = {key: 0.0 for key in self.supplies}
        out["cross_border_on"] = 1.0
        abroad0 = attr > 1.5
        n_ind = np.maximum(np.bincount(L.ind, L.n, L.sector_of.size), 1e-12)
        out["foreign_held"] = np.bincount(L.ind[abroad0], L.n[abroad0], L.sector_of.size) / n_ind
        if abroad0.any():
            K0, E0 = L.cap(), L.earnings()
            in_sec0 = self.industries(L)[L.ind]
            out["cb_foreign_share"] = float(K0[abroad0].sum() / max(float(K0.sum()), 1e-300))
            for c, label, m_cty in ((1, "home", ~in_sec0), (2, "second", in_sec0)):
                if m_cty.any():
                    out["cb_foreign_share_" + label] = float(K0[m_cty & abroad0].sum() / max(float(K0[m_cty].sum()), 1e-300))
        out["cb_open"] = float(L.accounts.get("border_open", self.open_alone))
        return out

    def propose(self, L, rng):
        K, E, n, A = L.cap(), L.earnings(), L.n, L.accounts
        in_second = self.industries(L)[L.ind]          # where each firm sits
        abroad = L.extra[ATTRIBUTE] > 1.5              # whether the other country's dominant capital owns it
        total = float(n.sum())

        # part 2: how open the border is this year
        p = float(np.clip(A.get("border_open", self.open_alone), 0.0, 1.0))
        slow = (1 - min(1.0, self.counterforce * A.get("roadblocks", 0.0)))
        slow = slow * (1 - min(1.0, self.counterforce * A.get("second_roadblocks", 0.0)))
        si = float(np.clip(A.get("stagflation_intensity", 0.0), 0.0, 1.0))
        regime_fit = max(0.0, 1.0 - self.depth_crowd * si)
        if self.valuation != 0.0 and len(L):
            disc0 = self._discount_anchor(L)
            eh = np.maximum(E, 1e-12) * L.h
            d_avg = float(eh.sum() / np.maximum((eh / L.d).sum(), 1e-300))
            val_avg = min(2.0, (disc0 / max(d_avg * float(L.shared.get("nrr", 0.05)), 1e-6)) ** self.valuation)
        else:
            val_avg = 1.0
        erupt = float(np.clip(A.get("eruption_stops_buying", 0.0), 0.0, 1.0))
        force = float(np.clip(A.get("force", 0.0), 0.0, 1.0))
        wf = float(L.shared.get("workforce", 0.0))
        unemp = float(np.clip(A.get("unemployment", max(0.0, 1.0 - total / wf) if wf > 0 else 0.0), 0.0, 1.0))
        du = max(0.0, unemp - self.prev_unemp) if self.prev_unemp is not None else 0.0
        dn = max(0.0, 1.0 - total / self.prev_total) if self.prev_total is not None and self.prev_total > 0 else 0.0
        slump_shock = max(du, dn)
        self.prev_unemp = unemp
        self.prev_total = total if total > 0 else self.prev_total
        mood = float(A.get("merger_hype", 1.0)) * (1.0 - erupt) * regime_fit * val_avg
        if self.retreat_by_causes:
            mood = mood * max(0.0, 1.0 - self.war_crowd * force) * max(0.0, 1.0 - self.slump_retreat * slump_shock)
        openness = float(np.clip(p * slow * mood, 0.0, 1.0))

        # the two countries: where their firms sit, their dominant groups, and what each group owns abroad
        sits = {1: ~in_second, 2: in_second}
        # Each country's firms buy across the border as far as they act in concert: each firm's weight is its employees
        # times its concert (core.concert_of). The members of the bodies are held, and are not bought. The largest
        # firms of each country (`tops`) are kept for the readouts only.
        conc = concert_of(L)
        dominant = acts_in_concert(L) & ~abroad
        tops, owned, buyers, wts = {}, {}, {}, {}
        for c, most in (1, self.top_home), (2, self.top_second):
            cand = np.flatnonzero(sits[c] & ~abroad)
            tops[c] = cand[np.argsort(K[cand])[::-1][:most]]        # readouts only
            buyers[c] = cand[(n * conc)[cand] > 0]
            wts[c] = (n * conc)[buyers[c]]
            owned[c] = np.flatnonzero(sits[3 - c] & abroad)

        x = float(A.get("currency_second", 1.0))       # the second currency in units of the first (the currencies module)
        # what each firm can pay in cash without borrowing (the sales module); a fund keeps its part of a firm bought
        avail0 = np.full(len(L), np.inf) if L.cash_rule is None else np.maximum(np.asarray(L.cash_rule(L), dtype=float), 0.0)
        held = sum((parts for _, parts in stakes(L)), np.zeros(len(L)))
        direct = np.clip(1.0 - held, 0.0, 1.0)
        moved_to = A.get("moved_to")
        buy_map, sell_map, lost_map = {}, {}, {}
        for c in (1, 2):
            other = 3 - c
            # firms this group held abroad last year that are no longer there: absorbed by local buyers (excluding closures)
            lost = 0.0
            if self.expected is not None and owned[c].size:
                closed_abroad = 0
                if self.last_owned is not None and moved_to is not None:
                    prev_pos = self.last_owned[c]
                    closed_abroad = int((np.asarray(moved_to, dtype=int)[prev_pos] < 0).sum())
                lost = max(0, self.expected[c] - closed_abroad - owned[c].size) * float(n[owned[c]].mean())
            lost_map[c] = lost
            # part 1: purchases across the border
            pool = np.flatnonzero(sits[other] & ~abroad & ~dominant)
            n_other = n[sits[other]].sum()
            want = self.rate * float(wts[c].sum()) * openness * (n[pool].sum() / n_other if n_other > 0 else 0.0)
            want = want * A.get("currency_buying_%d" % c, 1.0)     # a cheap currency raises buying, flight lowers it (the currencies module); 1 without it
            pool = rng.permutation(pool)
            run = np.cumsum(n[pool])
            k = int(np.searchsorted(run, want, side="right"))      # firms that fit whole within what is sought
            if k < pool.size:                                      # the next one is bought with a chance equal to the part that fits
                left = want - (run[k - 1] if k else 0.0)
                if rng.random() < left / n[pool[k]]:
                    k += 1
            buy_map[c] = pool[:k]
            # part 3: sales back to local owners (capital controls, wars, slumps and instability, not domestic roadblocks)
            if self.retreat_by_causes:
                base_sell = (self.retreat * (1.0 - p)
                             + self.war_retreat * force
                             + self.slump_retreat * slump_shock
                             + self.depression_retreat * max(0.0, unemp - self.depression_at)
                             + self.eruption_retreat * erupt)
            else:
                base_sell = self.retreat * (1.0 - openness)
            sell_chance = min(1.0, base_sell + float(A.get("currency_flight_%d" % c, 0.0)))
            sell_map[c] = owned[c][rng.random(owned[c].size) < sell_chance]

        self._step_plan = {
            "K": K, "E": E, "n": n, "A": A, "sits": sits, "abroad": abroad, "tops": tops, "owned": owned,
            "buyers": buyers, "wts": wts, "buy_map": buy_map, "sell_map": sell_map, "lost_map": lost_map,
            "openness": openness, "x": x, "avail0": avail0, "direct": direct,
        }
        return self._emit(L, self._step_plan)

    def _emit(self, L, plan):
        K, E, n, A = plan["K"], plan["E"], plan["n"], plan["A"]
        sits, abroad, tops, owned = plan["sits"], plan["abroad"], plan["tops"], plan["owned"]
        buyers, wts = plan["buyers"], plan["wts"]
        buy_map, sell_map, lost_map = plan["buy_map"], plan["sell_map"], plan["lost_map"]
        openness, x, direct = plan["openness"], plan["x"], plan["direct"]
        avail = plan["avail0"].copy()
        total = n.sum()
        factor = np.ones(len(L))
        flow, bought_n, expected, last_owned, money = {}, {}, {}, {}, {}
        pays = []
        for c in (1, 2):
            buy = buy_map[c] if buyers[c].size else np.zeros(0, dtype=int)
            sell = sell_map[c] if buyers[c].size else np.zeros(0, dtype=int)
            factor[buy] = ABROAD / LOCAL
            factor[sell] = LOCAL / ABROAD
            # part 5a: the price of what was bought and sold back, in the buyer's currency: a firm's worth is in the
            # currency of the country where it sits
            into_other = x if c == 1 else 1.0 / x       # one unit of the other country's currency, in this group's
            weights = wts[c] / max(float(wts[c].sum()), 1e-300)
            prices = np.zeros(len(L))
            prices[buy] = K[buy] * direct[buy] * (1.0 + self.premium) * into_other
            if buy.size and buyers[c].size and prices.sum() > 0:
                # the buyers pay the cash part by their employees times concert, as far as each can without borrowing, and
                # the rest in their own shares
                wanted = np.zeros(len(L))
                wanted[buyers[c]] = weights * float(prices.sum()) * (1.0 - self.stock)
                cash = np.minimum(wanted, avail)
                avail = avail - cash
                given = np.zeros(len(L))
                given[buyers[c]] = weights * float(prices.sum())
                given = given - cash
                label = "firms bought across the border"
                if cash.sum() > 0:
                    pays.append(Transfer(label, payer=cash, receiver=OWNERS, source=self.name, sale=True, of_firms=prices))
                if given.sum() > 0:
                    pays.append(Exchange(label, payer=given, receiver=OWNERS, source=self.name, of_firms=prices))
            sell_prices = np.zeros(len(L))
            sell_prices[sell] = K[sell] * (1.0 + self.premium)
            back = float(sell_prices.sum())             # paid by local owners in their own currency
            if back > 0 and buyers[c].size:
                to_group = np.zeros(len(L))
                to_group[buyers[c]] = weights
                pays.append(Transfer("firms sold back across the border", payer=OWNERS, receiver=to_group,
                                     source=self.name, amount=back, sale=True, of_firms=sell_prices))
            money[c] = float(prices.sum()) - back * into_other if buyers[c].size else 0.0    # cash and shares alike cross the border
            bought_n[c] = float(n[buy].sum())
            flow[c] = bought_n[c] - float(n[sell].sum()) - lost_map[c]
            after_mask = np.zeros(len(L), dtype=bool)
            after_mask[owned[c]] = True
            after_mask[sell] = False
            after_mask[buy] = True
            last_owned[c] = np.flatnonzero(after_mask)
            expected[c] = int(last_owned[c].size)
        self.expected = expected
        self.last_owned = last_owned

        # part 6: flows, in employees
        gross = abs(flow[1]) + abs(flow[2])
        net = abs(flow[1] - flow[2])
        hires = float(A.get("new_hires", 0.0))

        # parts 4 and 6: stocks, foreign earnings and differential capitalization, at the start of the year
        def part(a, b):
            return float(a / b) if b > 0 else 0.0

        out = {}
        for c, label in (1, "home"), (2, "second"):
            mine = np.flatnonzero(sits[c] & ~abroad)             # firms of this country that its own owners hold
            t, f = tops[c], owned[c]
            out["cb_foreign_share_" + label] = part(K[sits[c] & abroad].sum(), K[sits[c]].sum())   # part of this country's capitalization owned abroad
            out["cb_foreign_earnings_" + label] = part(E[f].sum(), E[mine].sum() + E[f].sum())      # foreign earnings as a part of all earnings of this country's owners
            out["cb_foreign_earnings_top_" + label] = part(E[f].sum(), E[t].sum() + E[f].sum())     # the same for its dominant group alone
            average = K[mine].sum() / max(mine.size, 1)
            average_with = (K[mine].sum() + K[f].sum()) / max(mine.size, 1)
            out["cb_dk_" + label] = part(K[t].sum() / max(t.size, 1), average)
            out["cb_dk_" + label + "_with_foreign"] = part((K[t].sum() + K[f].sum()) / max(t.size, 1), average_with)
        k_ind = L.sector_of.size
        n_ind = np.maximum(np.bincount(L.ind, n, k_ind), 1e-12)
        out.update(
            cross_border_on=1.0,
            cross_border_inward=bought_n[1] / total,       # employees whose firms foreign owners bought in the second country, as a part of all employees
            cross_border_outward=bought_n[2] / total,      # the same for firms the second country's five bought in the first country
            foreign_held=np.bincount(L.ind[abroad], n[abroad], k_ind) / n_ind,   # part 5: the foreign-owned part of each industry
            cb_flow_from_home=flow[1] / total, cb_flow_from_second=flow[2] / total,
            cb_gross_flow=gross / total, cb_net_flow=net / total,
            cb_gross_to_hiring=part(gross, hires), cb_net_to_hiring=part(net, hires),
            cb_foreign_share=part(K[abroad].sum(), K.sum()),
            cb_open=openness,
            cb_money_into_second=money[1],                 # in the first country's currency
            cb_money_into_home=money[2])                   # in the second country's currency

        changes = [Publish(key, value, self.name) for key, value in out.items()]
        if (factor != 1.0).any():
            changes.append(Scale(ATTRIBUTE, factor, self.name))
        return changes + pays

    def drop_closing(self, L, changes, closing):
        """A firm that closes in the year is neither bought across the border, sold back, nor counted among the buyers."""
        plan, self._step_plan = self._step_plan, None
        if plan is None:
            return changes
        touched = any(closing[plan[k][c]].any() for k in ("buy_map", "sell_map", "buyers") for c in (1, 2) if plan[k][c].size)
        if not touched:
            return changes
        updated = dict(plan,
                       buyers={c: plan["buyers"][c][~closing[plan["buyers"][c]]] for c in (1, 2)},
                       wts={c: plan["wts"][c][~closing[plan["buyers"][c]]] for c in (1, 2)},
                       buy_map={c: plan["buy_map"][c][~closing[plan["buy_map"][c]]] for c in (1, 2)},
                       sell_map={c: plan["sell_map"][c][~closing[plan["sell_map"][c]]] for c in (1, 2)})
        rebuilt = self._emit(L, updated)
        return [c for c in changes if c.source != self.name] + rebuilt
