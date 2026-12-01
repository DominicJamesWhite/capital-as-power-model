"""Module 16: coalitions inside dominant capital.

THE RULE IN PLAIN WORDS

Without this module dominant capital, the firms that act together, acts as one group. This module
gives every firm a coalition label and lets 2 coalitions inside dominant capital follow different
routes. A firm takes part in a coalition, and in dominant capital, as far as it acts in concert:
each firm counts with its concert as its weight (core.concert_of: the part of its industry with
which it sets its price, from the bodies of the sabotage module). No firm takes part by its rank.

  1. Labels. Every firm takes a label from its industry (or from the Census arms sub-industries).
     Oil firms (`oil_industries`: BEA `211` Oil and gas extraction, `213` Support activities for
     mining, and `324` Petroleum and coal products) and arms firms (`include_arms`: firms drawn in
     the 12 six-digit Census ordnance, guided missile, defence electronics, aircraft, naval ship
     and military vehicle industries inside BEA `332`, `334` and `3364OT`; see `industries.py`)
     are labelled as oil and arms firms. Civilian technology firms (`takeover_industries`: BEA
     `334` Computer and electronic products excluding arms firms, `511` Publishing and software,
     `513` Broadcasting and telecommunications, `514` Data processing and internet publishing, and
     `5415` Computer systems design) are labelled as technology and takeover firms. All other firms
     have no label. In the rule below, a coalition is the firms that carry its label, each weighted
     by its concert.
  2. The danger zone. Each year the module compares the earnings per employee of the oil and arms
     firms with the earnings per employee of all firms, each weighted by its concert. While the oil and arms firms
     earn less than that average, they are in the danger zone, and a level of conflict rises. It
     rises faster when the oil and arms firms are the larger coalition, and more slowly when the
     technology and takeover firms are. While the oil and arms firms earn the average or more, the
     level of conflict falls.
  3. Violence. The violence of a year is the level of conflict or the intensity of stagflation,
     whichever is higher. Stagflation is the book's name for inflation that comes with slow growth
     and high unemployment. The book says that every period of stagflation was "accompanied by
     heightened conflict and violence".
  4. What violence does for the oil and arms firms. They raise their prices by an extra amount in
     proportion to the violence, times their concert. They give up some employees for each price
     rise. No other firm gets this rise. The war premium of an oil and arms firm is how much more
     it earns per employee than the other firms, weighted by concert. In a year without violence the firm loses a
     fixed part of that premium. So the oil and arms firms drift back toward the average in quiet
     years, and they can fall into the danger zone again.
  5. The spark. The module passes the level of conflict to the stagflation module, scaled down
     while firms act little in concert (the employees' average concert). The stagflation module then acts as if the
     intensity of stagflation were at least that high. So the oil and arms firms can start a
     period of stagflation that dominant capital as a whole did not start.
  6. What quiet does for the technology and takeover firms. In a year without violence they try
     to buy more firms than other buyers do. The advantage shrinks in proportion to the violence
     and is gone at full violence. The module passes this to the merger module as a number for
     each industry.
  7. Readouts. The module publishes:
       - each label's part of all capitalization, the measure of Figure 17.3
       - each coalition's part of the capitalization of the top 100, the measure of Figure 5.9 in
         the 2002 book

The module never moves earnings from one coalition to the other. A coalition gains at the other's
expense in the differential sense of the theory: its part of the total rises and the other's part
falls.

WHAT IT IS BASED ON

  - Capital as Power, chapter 17, "Coalitions". The history of differential accumulation
    "depends crucially on what happens within dominant capital. This process includes the
    inner conflicts between various corporate-state coalitions and alliances that comprise
    the nuclei of dominant capital". "During the depth phase of the 1970s and 1980s,
    differential accumulation was led by a 'Weapondollar-Petrodollar Coalition' made up of
    large oil companies, armament contractors and OPEC". "The Weapondollar-Petrodollar
    Coalition, however, thrived, while the other members of dominant capital - although hit by
    the stagnation - ended up benefiting greatly from the consequent inflation". The challenge
    came from "a new 'Technodollar-Mergerdollar Alliance', a group based on civilian high-tech
    and corporate takeovers". Figure 17.3 measures each group's "share of global market
    capitalization": the oil and arms firms held "nearly 14 per cent" in 1981 and "a meagre
    4 per cent" in 2000, when the other alliance held 20 per cent. The chapter says that an
    analysis of the coalitions "is beyond the scope of this volume".
  - The same chapter, "The role of the Middle East": the depth regime of the 1970s "was
    accompanied by heightened conflict and violence", with "military conflict, especially in
    the Middle East, contributing to rising energy prices, and therefore to higher
    inflation". Part 3 is based on this.
  - The postscript of chapter 17. When mergers receded after 2000 and inflation fell, "it was
    the brinkmanship of the Weapondollar-Petrodollar Coalition that saved the day. The
    coalition managed to put the Bush clan back in the White House, inflame the Middle East,
    raise the price of oil and provide the necessary spark for inflation". Part 5 is based on this.
  - Nitzan and Bichler, "Bringing Capital Accumulation Back In" (1995), section 5. "As long as
    the Petro-Core's rate of return exceeds the big economy's average, the oil companies'
    performance will appear satisfactory or even superior, leading to a moderate stance on
    Middle Eastern affairs. When their performance falls below the 'normal', however, we enter
    the so-called 'danger zone': for the Petro-Core, the status quo of non-violent tension is
    no longer sufficient and open hostilities become increasingly appealing." The Petro-Core is
    the paper's name for the largest oil companies. The paper reports 3 regularities for 1966 to
    1991: "every 'danger zone' was followed by an outbreak of Middle East 'energy conflict'";
    after each conflict "the Petro-Core's rate of return moved to surpass or at least match the
    Fortune 500 average"; and "no 'energy conflict' erupted without the Petro-Core first falling
    into a 'danger zone'". Part 2 is this hypothesis. Section 4 of the paper describes the price:
    the onset of a war "generated a crisis atmosphere which was sufficient to create a fear of
    shortage and cause prices to rise", and with "the diffusion of a 'crisis' - either at the end
    of a war, or when it became clear that its continuation posed no danger to the flow of oil -
    the price began to stagnate or fall". The industry's price consensus includes "in addition to
    its 'peacetime' basis, also such items as 'embargo effects' and 'war premiums'". The paper
    adds that "the precise magnitude of such premiums cannot be easily determined". The rise and
    the fading of the premium in part 4 are based on this.
  - Nitzan and Bichler, The Global Political Economy of Israel (2002), chapter 5. The oil
    companies were content "as long as they accumulated differentially relative to dominant
    capital as a whole". For them hostilities "were beneficial only up to a point", because
    "excessively high oil prices tended to encourage energy substitution, weaken profits in
    downstream operations, and lure entry from potential competitors". The loss of employees
    in part 4 is based on this. The mechanism "was by no means eternal. Indeed, after the 1990/91
    Gulf War, a new 'danger zone' opened up - and yet this time there was no 'energy conflict'
    to close it". The reason given is a shift inside dominant capital: "from the viewpoint of
    dominant capital as a whole, that route was unattractive, and in fact dangerous. By the
    early 1990s, civilian business offered much better ways to beat the average. Furthermore,
    the new civilian avenues required relative openness and stability, the very opposite of
    the conflict and stagflation with which the Weapondollar-Petrodollar Coalition fuelled the
    earlier depth regime." The coalition "has lost its earlier primacy". Part 6, and the slower
    rise of conflict when the technology and takeover firms are the larger coalition, are based
    on these sentences. Figure 5.9 of that chapter measures the 2 groups as parts of the
    capitalization of the Standard and Poor's 500.
  - The same book, chapter 6, "The Technodollar-Mergerdollar Coalition". "Whereas the
    earlier, depth-oriented Weapondollar-Petrodollar Coalition thrived on military conflict
    and inflation, the interest of the new alliance lay in civilian 'high-tech' and the
    'natural right to buy' anything vendible. The differential prosperity of this new
    coalition rested on three breadth-related poles": capital decontrols, privatisation and
    expansion into emerging markets. Part 6 is based on this.

RULES MADE FOR THIS MODEL

The literature gives the hypothesis of the danger zone and the direction of every effect. It gives
no rates. Every number below is this model's own choice. The book gives no rule for these:

  - Which industries hold which coalition. Figure 17.3 of *Capital as Power* uses Datastream's
    integrated oil (`OILINWD`) and aerospace and defence (`AERSPWD`) indices for the
    Weapondollar-Petrodollar Coalition and its technology index (`TECNOWD`) for the
    Technodollar-Mergerdollar Alliance; *The Global Political Economy of Israel* (2002) uses S&P
    aerospace/defence and integrated oil (`SPAEROMV`, `SPOILDMV`, `SPOILIMV`) against S&P
    high-technology (`SPHTECHMV`, Figure 5.9), and defines the US Information Technology sector
    from hardware, software and services, communication equipment, and communication services
    (chapter 6, note 20, citing Margherio et al. 1998). Here oil and arms holds BEA `211`, `213`
    and `324` (`OIL_CODES`) together with the Census arms firms in `332`, `334` and `3364OT`
    (`industries.py`), and technology and takeover holds BEA `334` (civilian firms), `511`, `513`,
    `514` and `5415` (`TECH_CODES`). Mapping those indices onto BEA and Census codes is this
    model's own choice.
  - Comparing earnings per employee. The papers compare rates of return on equity. The list of
    firms has no equity on the books, so the rule uses earnings per employee, which is the book's
    measure of depth.
  - Measuring which coalition leads by its part of all capitalization, each firm weighted by its
    concert. The 2002 book measured the coalitions within the largest firms, after the fact.
  - Tracking each firm's accumulated war gain on top of its peacetime basis (Nitzan and Bichler
    1995, section 4), and fading that war gain at rate `fade * (1 - violence)` as violence subsides,
    whether the firm's markup sits above or below other firms' and without touching peacetime gains.
  - Scaling the spark by the employees' average concert. This copies module 7, which limits
    the intensity of stagflation in the same way.
  - The form of the extra appetite of the technology and takeover firms for buying firms. The
    literature says that this coalition was "based on" takeovers and gives no measure.

WHAT IS MISSING

  - OPEC, the governments that import arms and the governments that backed each coalition are
    not in the list of firms.
  - The model does not include the cycle of oil income and arms imports.
  - The book says that high technology was "firing up both investor's hype and the stock market".
    Hype is the book's measure of how far owners' expected earnings run above or below what firms
    earn. This model holds hype at 1, so the technology and takeover firms gain only through buying.
  - The technology and takeover firms do not press for the opening of boundaries here, although
    the 2002 book names capital decontrols as their first aim. The module publishes the numbers
    that a module for boundaries or for the armed forces would need to read the coalitions.
"""
import numpy as np
from core import Scale, MoveMarkup, SetAttribute, Publish, top_positions, concert_of
import industries as ind_table
from industries import OIL_CODES, TECH_CODES, ARMS, arms_firms

PREMIUM = "war premium"    # this module's part of the markup. It multiplies the other parts
WAR = "war gain"           # each firm's accumulated war price gain in logarithms, kept apart from Model._net

NONE, CONFLICT, TAKEOVER = 0, 1, 2
UNSET = -1          # a firm founded after the start; it takes the label of its industry and arms mark


class Coalitions:
    name = "coalitions"
    reads = ("in_concert", "stagflation_intensity", "moved_to", "moved_bought", "split_from")
    optional_reads = ("in_concert", "stagflation_intensity")
    supplies = ("conflict", "conflict_spark", "merger_appetite", "danger_zone",
                "coalition_conflict_share", "coalition_takeover_share",
                "coalition_conflict_top", "coalition_takeover_top")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "conflict": ("Level of conflict", "index", "Rises while the oil and arms firms earn less per employee than dominant capital, both weighted by concert."),
        "conflict_spark": ("Spark from conflict", "index", "The level of conflict passed to the stagflation module."),
        'danger_zone': ('Danger zone', 'share', "How far the earnings per employee of the oil and arms firms fall below dominant capital's, both weighted by concert."),
        'coalition_conflict_share': ("Oil and arms coalition's share of capitalization", 'share', 'Its part of all capitalization.'),
        'coalition_takeover_share': ("Technology and takeover coalition's share of capitalization", 'share', 'Its part of all capitalization.'),
        'coalition_conflict_top': ("Oil and arms coalition's share of the top 100", 'share', "Its part of the top 100's capitalization."),
        'coalition_takeover_top': ("Technology and takeover coalition's share of the top 100", 'share', "Its part of the top 100's capitalization."),
    }

    def __init__(self, oil_industries=OIL_CODES, include_arms=True, takeover_industries=TECH_CODES,
                 conflict_sectors=None, takeover_sectors=None, rise=0.5, fall=0.15,
                 price_rise=0.06, fade=0.2, volume_cost=0.5, spark=0.5, concert=4.0, takeover_edge=0.5, top=100,
                 own_war_premium=True):
        # top: for the readouts of each coalition's part of the 100 largest firms only; no rule uses it
        self.oil_industries = tuple(oil_industries)          # BEA codes or names of the oil industries in the oil and arms coalition
        self.include_arms = include_arms                     # True: firms marked as arms makers (industries.ARMS) also belong to the oil and arms coalition
        self.takeover_industries = tuple(takeover_industries)  # BEA codes or names of the civilian technology industries in the technology and takeover coalition
        self.conflict_sectors = conflict_sectors             # optional sector numbers for comparisons with numbered sectors; None uses oil_industries and include_arms
        self.takeover_sectors = takeover_sectors             # optional sector numbers for comparisons with numbered sectors; None uses takeover_industries
        self.rise = rise                # yearly rise in the level of conflict in the danger zone, when the oil and arms firms are the only coalition
        self.fall = fall                # yearly fall in the level of conflict outside the danger zone
        self.price_rise = price_rise    # extra yearly price rise of the oil and arms firms at full violence
        self.fade = fade                # part of a firm's war premium that is lost in a year without violence
        self.volume_cost = volume_cost  # employees given up per unit of that price rise (the same figure as in the sabotage module)
        self.spark = spark              # part of the level of conflict that reaches the stagflation module when firms act much in concert
        self.concert = concert          # the spark is complete when the employees' average concert (sabotage module) is 1 part in this many (as in module 7)
        self.takeover_edge = takeover_edge   # extra buying sought by the technology and takeover firms in a year without violence (0.5 means half as much again)
        self.top = top
        self.own_war_premium = own_war_premium  # True: fade each firm's own accumulated war gain; False: comparison rule against other firms
        self.conflict = 0.0             # the level of conflict, from 0 to 1
        self._prev_war = None
        self._prev_w = None
        self._seen_mt = None

    def _by_sectors(self, L):
        return (self.conflict_sectors is not None or self.takeover_sectors is not None
                or (getattr(L, "industries", None) is None and ARMS not in L.extra
                    and self.oil_industries == OIL_CODES and self.takeover_industries == TECH_CODES))

    def sector_labels(self, L):
        n_sec = int(L.sector_of.max()) + 1
        lab = np.full(n_sec, NONE)
        cs = (0, 1) if self.conflict_sectors is None else self.conflict_sectors
        ts = (2, 3) if self.takeover_sectors is None else self.takeover_sectors
        lab[[s for s in cs if s < n_sec]] = CONFLICT
        lab[[s for s in ts if s < n_sec]] = TAKEOVER
        return lab

    def firm_labels(self, L):
        """Opening or newly-founded coalition label of each firm, from its industry and arms mark."""
        if self._by_sectors(L):
            return self.sector_labels(L)[L.sector]
        tab = ind_table.of(L)
        in_oil = tab.matching(*self.oil_industries)[L.ind] if self.oil_industries else np.zeros(len(L), dtype=bool)
        in_arms = arms_firms(L) if self.include_arms else np.zeros(len(L), dtype=bool)
        in_tech = tab.matching(*self.takeover_industries)[L.ind] if self.takeover_industries else np.zeros(len(L), dtype=bool)
        conflict = in_oil | in_arms
        return np.where(conflict, CONFLICT, np.where(in_tech, TAKEOVER, NONE))

    def labels(self, L):
        """The coalition label of every firm."""
        lab = L.extra["coalition"]
        if not np.any(lab == UNSET):
            return lab
        return np.where(lab == UNSET, self.firm_labels(L), lab)

    def appetite(self, L, violence):
        edge = 1.0 + self.takeover_edge * (1.0 - violence)
        if self._by_sectors(L):
            n_sec = int(L.sector_of.max()) + 1
            a = np.ones(n_sec)
            ts = (2, 3) if self.takeover_sectors is None else self.takeover_sectors
            a[[s for s in ts if s < n_sec]] = edge
            return a
        tab = ind_table.of(L)
        a = np.ones(L.sector_of.size)
        if self.takeover_industries:
            a[tab.matching(*self.takeover_industries)] = edge
        return a

    def measure(self, L):
        K, E, n = L.cap(), L.earnings(), L.n
        lab = self.labels(L)
        w = concert_of(L)                                  # how far each firm acts in concert, its weight in a coalition
        top = top_positions(K, np.arange(len(L)), self.top)   # readouts only
        out = {"lab": lab, "weight": w}
        for key, code in ("conflict", CONFLICT), ("takeover", TAKEOVER):
            out[key + "_share"] = float(K[lab == code].sum() / K.sum())
            out[key + "_top"] = float(K[top][lab[top] == code].sum() / K[top].sum())      # a readout
            out[key + "_weight"] = float((K * w)[lab == code].sum() / (K * w).sum()) if (K * w).sum() > 0 else 0.0
        mine = lab == CONFLICT
        out["members"] = mine
        # earnings per employee of the oil and arms firms against that of all firms, each weighted by its concert
        nw = (n * w)[mine].sum()
        out["ratio"] = float(((E * w)[mine].sum() / nw) / ((E * w).sum() / (n * w).sum())) if nw > 0 else 1.0
        out["active"] = bool(nw > 0)
        return out

    def start(self, L):
        L.add_attribute("coalition", self.firm_labels(L), UNSET)
        L.add_component(PREMIUM, self.name, market_wide=False)      # the war premium: this module's part of the markup. It multiplies the other parts
        L.add_attribute(WAR, 0.0, 0.0, owner=self.name)
        self._prev_war = None
        self._prev_w = None
        self._seen_mt = None
        m = self.measure(L)
        return {"conflict": 0.0, "conflict_spark": 0.0, "danger_zone": 0.0,
                "merger_appetite": self.appetite(L, 0.0),
                "coalition_conflict_share": m["conflict_share"], "coalition_takeover_share": m["takeover_share"],
                "coalition_conflict_top": m["conflict_top"], "coalition_takeover_top": m["takeover_top"]}

    def _current_war(self, L):
        war = L.extra[WAR].copy()
        mt = L.accounts.get("moved_to")
        if (self._prev_war is not None and mt is not None and mt is not self._seen_mt
                and self._prev_war.size == mt.size):
            self._seen_mt = mt
            bought = L.accounts.get("moved_bought")
            if bought is not None and bought.any():
                alive = mt >= 0
                w_sum = np.bincount(mt[alive], self._prev_w[alive], len(L))
                ww_sum = np.bincount(mt[alive], self._prev_w[alive] * self._prev_war[alive], len(L))
                mb = np.unique(mt[bought & alive])
                mb = mb[w_sum[mb] > 0]
                war[mb] = ww_sum[mb] / w_sum[mb]
            for child, parent, _, _ in L.accounts.get("split_from", ()):
                ok = parent >= 0
                war[child[ok]] = war[parent[ok]]
        return war

    def propose(self, L, rng):
        A = L.accounts
        m = self.measure(L)
        both = m["conflict_weight"] + m["takeover_weight"]
        primacy = m["conflict_weight"] / both if both > 0 else 0.0   # 1 when the oil and arms firms are the only coalition
        danger = m["active"] and m["ratio"] < 1.0 - 1e-9            # earning less than dominant capital as a whole
        if danger:
            self.conflict = min(1.0, self.conflict + self.rise * primacy)
        else:
            self.conflict = max(0.0, self.conflict - self.fall)
        violence = float(np.clip(max(self.conflict, A.get("stagflation_intensity", 0.0)), 0.0, 1.0))
        spark = self.spark * self.conflict * min(1.0, self.concert * A.get("in_concert", 0.0))

        changes = [Publish("conflict", self.conflict, self.name),
                   Publish("conflict_spark", spark, self.name),
                   Publish("danger_zone", 1.0 - m["ratio"] if danger else 0.0, self.name),
                   Publish("merger_appetite", self.appetite(L, violence), self.name),
                   Publish("coalition_conflict_share", m["conflict_share"], self.name),
                   Publish("coalition_takeover_share", m["takeover_share"], self.name),
                   Publish("coalition_conflict_top", m["conflict_top"], self.name),
                   Publish("coalition_takeover_top", m["takeover_top"], self.name)]
        r = self.price_rise * violence
        if self.own_war_premium and WAR in L.extra:
            markup = L.priced_markup()        # the markup in each firm's price. The module works out the price rise on it
            # At most ln(1 + markup) of war gain can still stand in a firm's price once other rules have worn its margin down.
            war = np.minimum(self._current_war(L), np.log1p(np.maximum(markup, 0.0)))
            if m["active"] or np.any(war > 1e-15):
                in_coal, w = m["members"], m["weight"]
                # Each oil and arms firm adds ln(1 + w * r) to its war gain during violence and loses
                # fade * (1 - violence) of its own accumulated war gain as violence subsides. Working in
                # expm1 keeps a markup near 0 exact without losing 1e-19 to rounding of 1 + markup - 1.
                gain_i = np.where(in_coal, np.log1p(w * r), 0.0)
                fade_part = self.fade * (1.0 - violence)
                delta = gain_i - fade_part * war
                move = (1.0 + markup) * np.expm1(delta)
                # Where a peacetime fall is softened by `squeeze`, subtract only the log price drop actually taken so
                # the remaining war gain continues to fade in subsequent years back to the peacetime basis.
                from core import squeeze
                after_m = squeeze(markup, move, linear=L.linear_squeeze)
                actual_delta = np.where(move < 0.0, np.log((1.0 + after_m) / (1.0 + markup)), delta)
                rem = war + actual_delta
                new_war = np.where(rem > 1e-16, rem, 0.0)
                self._prev_war = new_war.copy()
                self._prev_w = (L.n * np.maximum(markup, 1e-30)).copy()
                changes += [MoveMarkup(PREMIUM, move, self.name),
                            SetAttribute(WAR, new_war, self.name),
                            Scale("employees", np.where(in_coal, 1.0 - self.volume_cost * r * w, 1.0), self.name)]
            elif np.any(war != 0.0):
                zeros = np.zeros(len(L))
                self._prev_war = zeros
                self._prev_w = np.maximum(L.n, 1e-30)
                changes.append(SetAttribute(WAR, zeros, self.name))
            return changes
        if m["active"]:
            mine, w = m["members"], m["weight"]
            markup = L.priced_markup()        # the markup in each firm's price. The module works out the price rise on it
            # Comparison rule: how far an oil and arms firm's markup is above the markup of the other firms.
            rest_w = (L.n * w)[~mine].sum()
            usual = (L.n * w * markup)[~mine].sum() / rest_w if rest_w > 0 else np.inf
            premium = np.where(mine, np.maximum(markup - usual, 0.0), 0.0)
            move = r * (1 + markup) - self.fade * (1 - violence) * premium * (1 + r)
            move = np.where(mine, w * move, 0.0)       # each firm as far as it acts in concert
            changes += [MoveMarkup(PREMIUM, move, self.name),
                        Scale("employees", np.where(mine, 1 - self.volume_cost * r * w, 1.0), self.name)]
        return changes
