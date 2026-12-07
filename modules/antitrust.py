"""Module 47: antitrust law, executive enforcement, cartel fines, blocked mergers and rare breakups.

THE RULE IN PLAIN WORDS

Without this module, mergers meet only temporary institutional `roadblocks` that decay by 8 per cent
a year, no statute stays on the books after popular resistance fades, firms form price-fixing
industry bodies across two thirds of the economy as if the 1934 National Industrial Recovery Act
codes were always legal, and no monopolist is ever broken up.

This module adds contested antitrust law and its enforcement:

  1. The statute (`antitrust_law`). Popular legislative pressure (`law_forces` in `modules/laws.py`),
     together with public reaction against merger waves (`roadblock_push` times `roadblocks`), wins
     an antitrust statute (`Law`, from 0 to 1) such as the Sherman Act (1890), the Clayton Act (1914)
     and the Celler-Kefauver Anti-Merger Act (1950). Once enacted, the written statute stays on the
     books and erodes only slowly (`erode = 0.02`) under concerted business pressure.
  2. Executive control and one-step enforcement shifts (`antitrust_stance`, `antitrust_enforcement`,
     `antitrust_cartel_enforcement`). How strongly the statute is enforced depends on who controls
     the executive agencies. When owners' political pressure exceeds popular legislative defence by
     more than `shift_margin` (0.20), control of the agencies shifts in one step (`captured = True`):
       - merger and monopoly enforcement drops from `1.0` to `captured_stance` (0.12, matching the
         one-step drop in US Department of Justice Sherman §2 monopoly investigations from 65 in
         fiscal 1980 to 8 in fiscal 1981, `8 ÷ 65 = 0.123`, and the seven-fold drop in merger court
         challenges per Hart-Scott-Rodino notification from 1.21 per cent in 1980 to 0.17 per cent
         by 1989 in `data/antitrust.csv`);
       - cartel enforcement against multi-firm price-fixing bodies drops from `1.0` to
         `captured_cartel_stance` (0.35, matching the fall in Sherman §1 investigations from 267 a
         year in the 1970s to 93 by 1989 while criminal per-se cartel prosecution continued).
     Enforcement jumps back up to `1.0` in one step only when popular antitrust pressure exceeds
     owners' pressure by `shift_margin` (as in Thurman Arnold's 1938 revival of Sherman Act
     enforcement).
  3. Policing cartels and price-fixing bodies (Sherman Act §1). Under `antitrust_cartel_enforcement`,
     each bilateral coordination link among the `m_j` co-conspirators of an industry price-fixing body
     (`m_j * (m_j - 1) / 2` links for `m_j >= 2` members in the `sabotage` module; Stigler 1964) adds an
     annual leak and detection hazard `leak_rate` (0.03, giving an annual detection chance of
     `1 - (1 - 0.03)^6 = 0.167` for a four-firm cartel at full enforcement, matching Bryant and Eckard
     1991, 0.13 to 0.17). Under statutory treble damages (`fine_multiple`, 3.0, Clayton Act §4), large
     multi-firm NIRA-style industry codes become unprofitable and shrink to tight oligopolies (`sabotage`
     module), while active multi-firm bodies face stochastic annual prosecution here: caught members pay
     treble their price-fixing overcharge in fines to the government (`Transfer`), and the busted body's
     hold on industry markups is suspended for the year (`antitrust_cartel_broken`).
  4. Blocking and deterring anticompetitive mergers (Clayton Act §7). The `mergers` and
     `second_country` modules read `antitrust_enforcement` and challenge horizontal mergers whose
     combined industry share crosses the enforcement threshold (from `strict_share = 0.08` under full
     1968 Merger Guidelines enforcement to `lax_share = 0.35` when enforcement drops), as well as
     large cross-industry acquisitions under high Celler-Kefauver enforcement. Challenged deals are
     blocked or abandoned (`mergers_blocked`), which is the primary effect of merger enforcement.
  5. Rare court-ordered breakups of monopolists (Sherman Act §2). Breakups are rare events (Crandall
     2001: five or six landmark Sherman §2 breakups across more than a century, such as Standard Oil
     and American Tobacco in 1911, Alcoa and Paramount after 1945, and AT&T in 1982–1984). Only when
     `antitrust_enforcement` is at least `breakup_above` (0.45) and a non-bank firm holds at least
     `breakup_share` (0.60, Judge Learned Hand's benchmark in *United States v. Alcoa*, 1945) of its
     industry with at least `breakup_parts` (4) viable firm-sizes of employees, the agency files and
     wins a structural breakup decree with scale-invariant annual probability up to `breakup_rate`
     (0.05 a year at full enforcement). A decree entered in one year (`antitrust_decree_firm`) splits
     the monopolist in the following year into `breakup_parts` equal peer firms in its industry via a
     pro-rata share spin-off (`Found` with `parent` and `Exchange` at zero acquisition premium),
     dividing employees, equipment, working money and corporate debt evenly.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 12 ("predatory pricing, formal and informal collusion"), chapter
    13 (corporations and government agencies as parts of one mode of power), chapter 15 ("Three
    transformations", regulatory roadblocks and thresholds generated by amalgamation) and chapter 16
    ("to rein in the leading corporations").
  - Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), conclusion: "In many sectors
    global amalgamation is approaching 'antitrust thresholds' as they are now called, and in some of
    them ... it has already triggered regulatory intervention."
  - US Department of Justice, Antitrust Division, Workload Statistics, FY 1970 to FY 2024
    (`data/antitrust.csv`): Sherman §1, Sherman §2 and Clayton §7 investigations, Hart-Scott-Rodino
    premerger notifications (824 in 1980 to 4,926 in 2000), district-court merger cases (0 to 24 a
    year), abandoned or restructured mergers, civil monopoly suits and corporate cartel fines.
  - Richard A. Posner, "A Statistical Study of Antitrust Enforcement" (Journal of Law and Economics,
    1970), and Robert W. Crandall, "The Failure of Structural Remedies in Sherman Act Monopolization
    Cases" (Oregon Law Review, 2001), on the rarity of court-ordered breakups.
  - Harold L. Cole and Lee E. Ohanian, "New Deal Policies and the Persistence of the Great
    Depression" (Journal of Political Economy, 2004), and Ari Hyytinen, Frode Steen and Otto Toivanen,
    "Cartels Uncovered" (American Economic Journal: Microeconomics, 2018), on near-universal industry
    cartelization (~80 per cent of employees under the 1934 NIRA codes) when price-fixing is legal.
  - Peter G. Bryant and E. Woodrow Eckard, "Price Fixing: The Probability of Getting Caught" (Review
    of Economics and Statistics, 1991: 0.13 to 0.17 annual detection chance), and John M. Connor,
    "Price-Fixing Overcharges" (2014) and Connor and Robert H. Lande (2012), on cartel overcharges
    and treble-damage sanctions.

WHAT HAS NO SOURCE

The functional form of the state-control hysteresis switch (`shift_margin = 0.20`), the weight
`roadblock_push = 0.5` on merger roadblocks in winning the statute, the statutory erosion rate
`erode = 0.02`, and splitting every broken-up monopolist into `breakup_parts = 4` equal peers after a
one-year decree delay are modelling choices made for this simulation.
"""
import numpy as np
from core import Scale, Found, Publish, Transfer, Exchange, OWNERS, GOVERNMENT, MEMBER
from modules.laws import Law, LAW_READS, law_forces
from modules.failure import DEBT, INTEREST, WORTH_BEFORE, CORP_NET_CASH, HAS_BANK, LENDER_CUT
from modules.sales import UNCOVERED, PLANT_LENT, PRICE_LENT, MONEY, SALES_BANK_LENT, PARTS
from modules.capacity import PLANT, SPLIT
from modules.costcutting import CUT
from modules.wants import HOLD as WANTS_HOLD

ID = "antitrust_firm_number"               # tracks a monopolist across the one-year breakup decree
COMPONENT = "fined under antitrust law"    # income component recording settled cartel fines paid by firms
FINED = "antitrust fines on cartels"

# Cartel detection and penalty constants shared with `Sabotage.join` / `Sabotage.bodies_formed`:
CARTEL_LEAK_RATE = 0.03       # per-bilateral-link annual leak hazard -> 1 - 0.97^6 = 0.167 at 4 firms (Stigler 1964; Bryant and Eckard 1991: 0.13 to 0.17)
CARTEL_FINE_MULTIPLE = 3.0    # Clayton Act §4 treble damages on the price-fixing overcharge


def cartel_detection_chance(member_counts, cartel_enforcement, leak_rate=CARTEL_LEAK_RATE):
    """Annual probability in `[0, 1]` that an industry body of `member_counts` firms is uncovered and
    fined under Sherman §1 enforcement level `cartel_enforcement`. Coordination among `m` co-conspirators
    exposes `m * (m - 1) / 2` bilateral links (Stigler 1964)."""
    e = float(np.clip(cartel_enforcement, 0.0, 1.0))
    if e <= 0.0 or leak_rate <= 0.0:
        return np.zeros_like(member_counts, dtype=float)
    mc = np.asarray(member_counts, dtype=float)
    links = np.where(mc >= 2.0, 0.5 * mc * (mc - 1.0), 0.0)
    q = float(np.clip(leak_rate * e, 0.0, 1.0))
    return np.where(links > 0.0, 1.0 - (1.0 - q) ** links, 0.0)


class Antitrust:
    name = "antitrust"
    reads = LAW_READS + ("roadblocks", "sabotage_normal", "sabotage_target")
    optional_reads = reads
    supplies = ("antitrust_law", "antitrust_stance", "antitrust_enforcement", "antitrust_cartel_enforcement",
                "antitrust_cartels_fined", "antitrust_fines_paid", "antitrust_cartel_broken",
                "antitrust_breakups", "antitrust_breakups_total", "antitrust_breakup_employees",
                "antitrust_decree_firm")
    figures = {
        "antitrust_law": ("Strength of antitrust law", "index", "The part of antitrust statute written into law, from 0 to 1."),
        "antitrust_stance": ("Executive antitrust stance", "index", "How vigorously the executive enforces the antitrust law on the books (1 under reform control, captured_stance when owners capture the agencies)."),
        "antitrust_enforcement": ("Antitrust merger and monopoly enforcement", "index", "Effective enforcement against mergers and monopolies (statute strength times executive stance), from 0 to 1."),
        "antitrust_cartel_enforcement": ("Antitrust cartel enforcement", "index", "Effective Sherman §1 enforcement against multi-firm price-fixing bodies, from 0 to 1."),
        "antitrust_cartels_fined": ("Cartels prosecuted", "number", "Industry price-fixing bodies uncovered and fined in the year."),
        "antitrust_fines_paid": ("Antitrust cartel fines", "share", "Cartel fines asked of prosecuted members, as a part of all corporate earnings."),
        "antitrust_breakups": ("Firms broken up", "number", "Dominant monopolists broken up into peer firms in the year."),
        "antitrust_breakups_total": ("Cumulative breakups", "number", "Total dominant monopolists broken up over the run so far."),
        "antitrust_breakup_employees": ("Employees in antitrust breakups", "rate", "Employees spun off into new peer firms under a breakup decree, as a part of all employees."),
    }

    def __init__(self, win=0.08, erode=0.02, strength=0.0, roadblock_push=0.5,
                 captured=False, captured_stance=0.12, captured_cartel_stance=0.35, shift_margin=0.20,
                 leak_rate=CARTEL_LEAK_RATE, fine_multiple=CARTEL_FINE_MULTIPLE,
                 breakup_share=0.60, breakup_above=0.45, breakup_rate=0.05, breakup_parts=4):
        self.law = Law(win=win, erode=erode, strength=strength)
        self.roadblock_push = roadblock_push                  # weight on merger roadblocks alongside popular legislative push in winning antitrust law
        self.captured = bool(captured)                        # True when business pressure has captured executive antitrust enforcement
        self.captured_stance = captured_stance                # merger/monopoly enforcement multiplier when captured (DOJ Sherman §2 investigations: 8 in FY 1981 vs 65 in FY 1980, 0.123)
        self.captured_cartel_stance = captured_cartel_stance  # cartel enforcement multiplier when captured (DOJ Sherman §1 investigations: 93 in FY 1989 vs 267/yr in FY 1970-79, 0.35)
        self.shift_margin = shift_margin                      # lead in political pressure needed to flip executive agency control in one step
        self.leak_rate = leak_rate                            # per-co-conspirator annual cartel leak probability at full enforcement (Bryant and Eckard 1991)
        self.fine_multiple = fine_multiple                    # Clayton Act §4 treble-damage fine multiple on cartel overcharges
        self.breakup_share = breakup_share                    # minimum single-firm share of home-industry employees for a Sherman §2 breakup (Alcoa 1945: ~0.60)
        self.breakup_above = breakup_above                    # minimum effective enforcement required to bring a structural breakup decree
        self.breakup_rate = breakup_rate                      # maximum yearly national hazard of a court-ordered monopoly breakup at full enforcement (Crandall 2001)
        self.breakup_parts = int(max(2, breakup_parts))       # equal peer firms into which a broken-up monopolist is divided
        self.next_number = 1
        self.pending_decree = -1                              # `antitrust_firm_number` under a pending breakup decree for next year, or -1
        self.total_breakups = 0
        self._step_breakup_src = None

    @property
    def win(self):
        return self.law.win

    @win.setter
    def win(self, value):
        self.law.win = value

    @property
    def erode(self):
        return self.law.erode

    @erode.setter
    def erode(self, value):
        self.law.erode = value

    @property
    def strength(self):
        return self.law.strength

    @strength.setter
    def strength(self, value):
        self.law.strength = value

    def _stances(self):
        stance = float(self.captured_stance if self.captured else 1.0)
        c_stance = float(self.captured_cartel_stance if self.captured else 1.0)
        return stance, c_stance

    def register(self, L):
        s = float(self.law.strength)
        stance, c_stance = self._stances()
        L.accounts["antitrust_law"] = s
        L.accounts["antitrust_stance"] = stance
        L.accounts["antitrust_enforcement"] = s * stance
        L.accounts["antitrust_cartel_enforcement"] = s * c_stance

    def start(self, L):
        L.add_component(COMPONENT, self.name, kind="income", transfers=True)
        L.add_attribute(ID, np.arange(1, len(L) + 1, dtype=float), -1.0)
        self.next_number = len(L) + 1
        self.pending_decree = -1
        self.total_breakups = 0
        self._step_breakup_src = None
        s = float(self.law.strength)
        stance, c_stance = self._stances()
        n_ind = L.sector_of.size
        return {
            "antitrust_law": s,
            "antitrust_stance": stance,
            "antitrust_enforcement": s * stance,
            "antitrust_cartel_enforcement": s * c_stance,
            "antitrust_cartels_fined": 0.0,
            "antitrust_fines_paid": 0.0,
            "antitrust_cartel_broken": np.zeros(n_ind, dtype=float),
            "antitrust_breakups": 0.0,
            "antitrust_breakups_total": 0.0,
            "antitrust_breakup_employees": 0.0,
            "antitrust_decree_firm": -1,
        }

    def propose(self, L, rng):
        A = L.accounts
        count, n_ind = len(L), L.sector_of.size
        changes = []

        # Number any firms founded last year.
        numbers = L.extra[ID].copy()
        fresh = np.flatnonzero(numbers < 0)
        if fresh.size:
            given = self.next_number + np.arange(fresh.size, dtype=float)
            numbers[fresh] = given
            factor_id = np.ones(count)
            factor_id[fresh] = -given
            changes.append(Scale(ID, factor_id, self.name))
            self.next_number += fresh.size

        # Part 1: move the antitrust statute on the books.
        pop_win, owners_power, pop_def = law_forces(L, use_exit=False)
        rb = float(np.clip(A.get("roadblocks", 0.0), 0.0, 1.0))
        antitrust_push = float(np.clip(pop_win + self.roadblock_push * rb * (1.0 - pop_win), 0.0, 1.0))
        s = self.law.step(antitrust_push, owners_power, defence=pop_def)

        # Part 2: executive control shifts sharply in one step when one side's lead crosses shift_margin.
        if s < 0.05:
            self.captured = False
        elif not self.captured and (owners_power - pop_def) > self.shift_margin:
            self.captured = True
        elif self.captured and (antitrust_push - owners_power) > self.shift_margin:
            self.captured = False
        stance, c_stance = self._stances()
        enf = s * stance
        cartel_enf = s * c_stance

        # Part 5a: execute any breakup decree ordered last year before picking a new decree.
        broken_count = 0.0
        spun_employees = 0.0
        self._step_breakup_src = None
        if self.pending_decree >= 0 and count > 0:
            decree_id, self.pending_decree = self.pending_decree, -1
            hits = np.flatnonzero(numbers.astype(np.int64) == int(decree_id))
            smallest = float(L.n.mean()) if count else 0.0
            K = L.cap()
            if hits.size == 1:
                pos = int(hits[0])
                m = self.breakup_parts
                if K[pos] > 0.0 and L.n[pos] >= m * max(smallest, 1e-9):
                    part_each = 1.0 / m
                    new_k = m - 1
                    src = np.full(new_k, pos, dtype=int)
                    new_n = np.full(new_k, L.n[pos] * part_each, dtype=float)
                    part_arr = np.full(new_k, part_each, dtype=float)
                    emp_factor = np.ones(count)
                    emp_factor[pos] = part_each
                    changes.append(Scale("employees", emp_factor, self.name))

                    extra = None
                    if PLANT in L.extra:
                        extra = {}
                        for name in SPLIT + tuple(x for x in (CUT,) + PARTS if x in L.extra):
                            changes.append(Scale(name, emp_factor, self.name))
                            extra[name] = L.extra[name][src] * part_arr
                    if HAS_BANK in L.extra or LENDER_CUT in L.extra:
                        extra = {} if extra is None else extra
                        for name in (HAS_BANK, LENDER_CUT):
                            if name in L.extra:
                                extra[name] = L.extra[name][src].copy()
                    if "country" in L.extra:
                        extra = {} if extra is None else extra
                        extra["country"] = L.extra["country"][src].copy()
                    if WANTS_HOLD in L.extra:
                        extra = {} if extra is None else extra
                        changes.append(Scale(WANTS_HOLD, emp_factor, self.name))
                        extra[WANTS_HOLD] = np.maximum(L.extra[WANTS_HOLD][src] * part_arr, 1e-12)
                    from modules.sabotage import HIRE_JOBS, HIRE_OF
                    split = tuple(x for x in (DEBT, INTEREST, WORTH_BEFORE, UNCOVERED, PLANT_LENT, PRICE_LENT,
                                              MONEY, SALES_BANK_LENT, CORP_NET_CASH, HIRE_JOBS, HIRE_OF)
                                  if x in L.extra)
                    changes.append(Found(new_n, None, L.h[src].copy(), L.d[src].copy(),
                                         np.full(new_k, int(L.ind[pos]), dtype=int), self.name, extra=extra,
                                         components=L.components_of(src), parent=src, part=part_arr, split=split))
                    price = np.zeros(count)
                    price[pos] = (new_k * part_each) * K[pos]
                    changes.append(Exchange("firms broken up under antitrust law", payer=OWNERS, receiver=price,
                                            source=self.name, value=float(price.sum()), of_firms=price))
                    broken_count = 1.0
                    spun_employees = float(new_n.sum())
                    self.total_breakups += 1
                    self._step_breakup_src = pos

        # Part 3: Sherman §1 prosecution of active multi-firm price-fixing bodies.
        cartel_broken = np.zeros(n_ind, dtype=float)
        cartels_fined = 0.0
        fines_asked = 0.0
        if cartel_enf > 0.0 and self.fine_multiple > 0.0 and MEMBER in L.extra and count > 0:
            member = L.extra[MEMBER] > 0.5
            if "country" in L.extra:
                member = member & (L.extra["country"] < 1.5)
            m_counts = np.bincount(L.ind[member], minlength=n_ind)
            p_det = cartel_detection_chance(m_counts, cartel_enf, self.leak_rate)
            active = np.flatnonzero(m_counts >= 2)
            if active.size:
                draws = rng.random(active.size)
                caught_inds = active[draws < p_det[active]]
                if caught_inds.size:
                    cartel_broken[caught_inds] = 1.0
                    cartels_fined = float(caught_inds.size)
                    in_caught = member & np.isin(L.ind, caught_inds)
                    n_j = np.maximum(np.bincount(L.ind, L.n, n_ind), 1e-300)
                    share = L.n / n_j[L.ind]
                    held_j = np.bincount(L.ind[member], share[member], n_ind)
                    norm_m = float(A.get("sabotage_normal", 0.10))
                    targ_m = float(A.get("sabotage_target", 0.30))
                    overcharge = (L.shared["wage"] * L.n * max(targ_m - norm_m, 0.0)
                                  * np.maximum(held_j[L.ind] - share, 0.0))
                    base_e = np.maximum(L.earnings() - L.n * L.components[COMPONENT], 0.0)
                    fine_vec = np.where(in_caught, np.minimum(self.fine_multiple * overcharge, base_e), 0.0)
                    fines_asked = float(fine_vec.sum())
                    if fines_asked > 0.0:
                        changes.append(Transfer(FINED, payer=fine_vec, receiver=GOVERNMENT, source=self.name))

        # Part 5b: rare Sherman §2 breakup decree ordered for next year when enforcement is strong.
        decree_firm_id = -1
        if (self.pending_decree < 0 and broken_count == 0.0 and enf >= self.breakup_above
                and self.breakup_rate > 0.0 and count > 0):
            n_j = np.maximum(np.bincount(L.ind, L.n, n_ind), 1e-300)
            share = L.n / n_j[L.ind]
            smallest = float(L.n.mean())
            K = L.cap()
            eligible = (share >= self.breakup_share) & (L.n >= self.breakup_parts * max(smallest, 1e-9)) & (K > 0.0)
            from industries import finance_industries
            fin_ind = finance_industries(L)
            if fin_ind.any():
                eligible = eligible & ~fin_ind[L.ind]
            if "country" in L.extra:
                eligible = eligible & (L.extra["country"] < 1.5)
            cand = np.flatnonzero(eligible)
            if cand.size:
                span = max(1.0 - self.breakup_share, 1e-6)
                excess = np.clip((share[cand] - self.breakup_share) / span, 0.0, 1.0)
                hazard = float(np.clip(self.breakup_rate * enf * (0.5 + 0.5 * float(excess.max())), 0.0, 1.0))
                if rng.random() < hazard:
                    weights = L.n[cand] * (share[cand] - self.breakup_share + 0.01)
                    pick = int(cand[int(np.searchsorted(np.cumsum(weights), rng.random() * float(weights.sum()), side="right"))
                                    if cand.size > 1 else 0])
                    self.pending_decree = int(numbers[pick])
                    decree_firm_id = self.pending_decree

        tot_e = max(float(np.maximum(L.earnings(), 0.0).sum()), 1e-300)
        tot_n = max(float(L.n.sum()), 1e-300)
        out = {
            "antitrust_law": s,
            "antitrust_stance": stance,
            "antitrust_enforcement": enf,
            "antitrust_cartel_enforcement": cartel_enf,
            "antitrust_cartels_fined": cartels_fined,
            "antitrust_fines_paid": fines_asked / tot_e if fines_asked > 0.0 else 0.0,
            "antitrust_cartel_broken": cartel_broken,
            "antitrust_breakups": broken_count,
            "antitrust_breakups_total": float(self.total_breakups),
            "antitrust_breakup_employees": spun_employees / tot_n,
            "antitrust_decree_firm": decree_firm_id,
        }
        return changes + [Publish(k, v, self.name) for k, v in out.items()]

    def drop_closing(self, L, changes, closing):
        """If a firm scheduled to break up closes in the same year, the core drops its spin-offs; keep
        the breakup counts aligned."""
        pos, self._step_breakup_src = self._step_breakup_src, None
        if pos is None or not closing[pos]:
            return changes
        self.total_breakups = max(0, self.total_breakups - 1)
        out = []
        for c in changes:
            if isinstance(c, Publish) and c.source == self.name:
                if c.key == "antitrust_breakups":
                    c = Publish("antitrust_breakups", 0.0, self.name)
                elif c.key == "antitrust_breakups_total":
                    c = Publish("antitrust_breakups_total", float(self.total_breakups), self.name)
            out.append(c)
        return out
