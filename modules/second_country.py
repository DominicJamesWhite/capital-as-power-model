"""Module 35: a second country behind capital controls.

Sources. Capital as Power (2009), chapter 14, Proposition 5; chapter 15, "Breaking the envelope", the
section "Globalization", and the footnote on South Africa. Nitzan and Bichler, "Going Global:
Differential Accumulation and the Great U-turn in South Africa and Israel" (2001), section 8.
Nitzan and Bichler, The Global Political Economy of Israel (2002), chapters 2, 3, 4 and 6.

What the literature says.
  - A country is a boundary around a set of firms, the last of the "successive social
    'envelopes' - from the industry, to the sector, to the nation-state, to the world as a whole".
  - Capital crossing a border is a change of owner and nothing else: "the only thing that happens
    is a reshuffle of ownership claims, in which foreign capitalists acquire an asset from (or
    sell one to) their domestic counterparts".
  - Under exchange controls in South Africa "large companies were prevented from expanding
    overseas. With capital trapped at home, they gobbled up all available companies in their
    industries before acquiring companies in other sectors and becoming conglomerates".
  - Dominant capital in such a country is measured against its own country: the Israel book
    takes "the five largest corporate groups" and compares them with the country's average.
  - The controls come from the country's political regime, and dominant capital itself has them lifted once
    it has "grown 'too big'" for its own economy: "the only way to continue and accumulate
    differentially is to break the domestic 'envelope'", and "if dominant capital were to expand
    beyond the country's border, capital movement had to be made free".
  - When the border opens, ownership moves both ways. Foreign owners buy local firms, local
    dominant capital buys abroad, and a merger between a firm of a large country and a firm of a
    small country "is likely to be not 'a merger of equals', but a takeover of the latter by
    the former".

Rule.
  1. The firms of a few sectors form the second country. Every firm carries a country number
     (1 for the first country, 2 for the second). A firm founded in an industry of the second
     country belongs to the second country.
  2. This module runs in place of the merger module. It applies the merger module's own rule
     twice: once to the firms of the first country with the first country's settings and its
     hundred largest firms, and once to the firms of the second country with the second
     country's settings and its five largest firms. Neither group can reach the other
     country's firms through this part of the rule.
  3. Inside the second country the boundary between industries opens when the five largest
     firms hold more than a set part of what they can reach, less the country's own roadblocks.
     This is conglomeration. The roadblocks of the second country rise with its own mergers.
  4. The border has a permeability between 0 (full controls) and 1. It starts at 0. It rises
     only after the internal boundary is fully open, and only while the five largest firms
     hold more than the set part of their whole country, less the roadblocks. It also rises
     when the first country's dominant capital has opened its own national boundary fully and
     holds more than the set part of its reach. It falls when roadblocks exceed the pressure by
     a margin.
  5. While the border is partly open, firms change owners across it. The first country's
     hundred largest firms buy small firms of the second country, the second country's five
     largest firms buy small firms of the first country, and each year each of the five
     may be absorbed whole by a larger firm of the first country's hundred. A purchase across
     the border is slowed by the roadblocks of both countries.
  6. The module publishes, for the sabotage module, the part of each industry of the second
     country that its five largest firms hold, and a shift in the strength of labour in the
     second country. It publishes differential capitalization for each country and for both.
  7. Every purchase is a sale that the core books (core.py): the buyer pays the target's owners
     its worth times one plus the premium of the merger rule. The module publishes the money paid
     for purchases across the border each way, which the currencies module reads.
  8. The core makes no purchase in which the buyer or the target closes that year. Each year the
     module reads the core's record of last year's purchases and takes those the core left out off
     its counts of employees bought across the border and off last year's rise in its roadblocks.

This model's own choices. The literature gives no rates and no rule for when controls are lifted.
Every number below is this model's own except the count of five. The form of parts 3 to 5 copies
module 9, which sets the boundaries between industries, sectors and countries, and whose rule is
also this model's own. All mergers are tagged "mergers", because the core (core.py, which keeps
the list of firms and does the bookkeeping) divides a year's merger gain equally among the tags it
finds.

What is missing. The second country has its own firms, its own dominant group, its own merger
settings, its own roadblocks, its own permeability and its own strength of labour. It does not
have its own wage, working population, unemployment, currency, choice between buying firms and
raising prices (module 7), stagflation or popular resistance. Each of those is one number for
both countries. The other modules still pick
their hundred largest firms from both countries together. Employees of a firm bought across
the border are counted in the buyer's industry afterwards, because a firm has one industry.
"""
import numpy as np
from core import Merge, Scale, Publish, SetAttribute, readouts, concert_of, MEMBER, ACQUISITION_PREMIUM
from modules.mergers import Mergers, bought_record
from modules.sales import sought_by_buying

HOME, SECOND = 1.0, 2.0      # the country numbers carried by each firm
GROUP = "second_country_group"   # 1 for a firm in the second country's dominant group at the start of the last year, 0 otherwise


class _View:
    """The firms of one country, presented to the merger rule as if they were the whole list of firms."""

    def __init__(self, L, pos, K, shared, accounts):
        self.pos, self.n, self.ind, self._K = pos, L.n[pos], L.ind[pos], K[pos]
        self.d, self.h = L.d[pos], L.h[pos]
        self._E = L.earnings()[pos]
        if "nrr" not in shared and "nrr" in L.shared:
            shared = dict(shared, nrr=L.shared["nrr"])
        self.sector_of, self.industries, self.shared, self.accounts = L.sector_of, getattr(L, "industries", None), shared, accounts
        self.extra = {name: values[pos] for name, values in L.extra.items()}

    def earnings(self):
        return self._E

    def __len__(self):
        return self.pos.size

    @property
    def sector(self):
        return self.sector_of[self.ind]

    def cap(self):
        return self._K


class SecondCountry:
    name = "second_country"
    replaces = ("mergers",)      # this module applies the merger rule to each country, so only one of them runs
    reads = ("roadblocks", "stagflation_intensity", "firms_bought", "bought_not_built",
             "cross_border_on", "cross_border_inward", "cross_border_outward", "merger_hype",
             "eruption_stops_buying", "line_barrier", "merger_appetite",
             "antitrust_enforcement", "antitrust_decree_firm")
    optional_reads = reads
    supplies = ("merger_volume", "pool_open", "firms_bought", "mergers_blocked", "mergers_blocked_volume",
                "second_money_inward", "second_money_outward",
                "second_country_held", "second_country_labour", "border_open", "second_conglomerate",
                "second_roadblocks", "second_pool_open", "second_merger_volume", "bought_inward", "bought_outward",
                "dk_home", "dk_second", "dk_both", "second_top_share", "home_top_share",
                "second_depth", "home_depth", "second_firms", "second_part_of_employees")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "merger_volume": ("Merger volume", "rate", "Employees bought in the year in both countries, as a part of all employees."),
        'pool_open': ('Reach not yet held', 'share', "Part of the first country's top 100's reach that it does not yet hold."),
        "mergers_blocked": ("Mergers blocked or abandoned", "number", "Acquisition attempts blocked or abandoned under antitrust merger enforcement in the first country."),
        "mergers_blocked_volume": ("Blocked merger volume", "rate", "Target employees in acquisitions blocked or abandoned under antitrust law, as a part of all employees."),
        "border_open": ("Opening of the border", "index", ""),
        'second_conglomerate': ("Second country's internal boundary", 'index', ''),
        "second_roadblocks": ("Roadblocks in the second country", "index", ""),
        "dk_home": ("Differential capitalization, first country", "times", ""),
        "dk_second": ("Differential capitalization, second country", "times", ""),
        "dk_both": ("Differential capitalization, both countries", "times", ""),
    }

    def __init__(self, sectors=2, top=5, base_rate=0.15, risk_cut=0.99, counterforce=1.0,
                 from_mergers=3.0, fade=0.08, threshold=0.5, speed=0.2, close_margin=0.3,
                 start_permeability=0.0, takeover=0.05, labour_shift=0.0, home=None, premium=ACQUISITION_PREMIUM,
                 max_targets=200, start_conglomerate=0.0):
        self.start_conglomerate = start_conglomerate  # opening permeability between industries inside the second country
        self.sectors = sectors              # how many sectors (the last ones) form the second country
        self.top = top                      # the second country's dominant capital: "the five largest corporate groups" (Israel book)
        self.from_mergers = from_mergers    # rise in the second country's roadblocks per unit of its own merger volume
        self.fade = fade                    # yearly decay of those roadblocks
        self.threshold = threshold          # part of its reach the dominant group must hold before a boundary gives way
        self.speed = speed                  # yearly movement of a boundary per unit of net pressure
        self.close_margin = close_margin    # how far roadblocks must exceed pressure to close a boundary
        self.permeability = start_permeability   # how freely firms are bought across the border; 0 is full controls
        self.takeover = takeover            # yearly chance, at a fully open border, that one of the five is absorbed by a larger foreign firm
        self.labour_shift = labour_shift    # added to the unemployment level at which wages keep pace with prices, in the second country only
        self.max_targets = max_targets      # the most firms one buyer can absorb in a year (no source)
        self.home = home or Mergers(max_targets=max_targets)   # the first country's merger settings
        # the second country's own merger settings: employees a buyer seeks each year, fall in risk after a merger, effect of roadblocks
        self.local = Mergers(base_rate=base_rate, risk_cut=risk_cut, counterforce=counterforce, premium=premium,
                             max_targets=max_targets)
        self.conglomerate = float(self.start_conglomerate)  # openness of the boundary between industries inside the second country
        self.roadblocks = 0.0               # the second country's own roadblocks to mergers
        self.bought_in = self.bought_out = 0.0   # employees acquired across the border so far, inward and outward
        self.planned = None                 # the purchases of last year that count in the module's own numbers, kept until the core's record is read
        self.within_made = 0.0              # employees bought inside the second country last year, in the purchases the core made, as a part of its employees

    def industries(self, L):
        """True for each industry that lies in the second country."""
        last = int(L.sector_of.max())
        return L.sector_of > last - self.sectors

    def start(self, L):
        second = self.industries(L)
        L.add_attribute("country", np.where(second[L.ind], SECOND, HOME), HOME)
        L.add_attribute(GROUP, 0.0, 0.0, owner=self.name)   # the sabotage module reads which firms hold an industry with the five
        self.local.start(L)
        out = dict(self.home.start(L))
        in_sec = second[L.ind]
        total = float(L.n.sum())
        out.update(second_country_held=np.zeros(second.size), second_country_labour=self.labour_shift * second,
                   border_open=self.permeability, second_conglomerate=self.conglomerate, second_roadblocks=0.0,
                   second_pool_open=1.0, second_merger_volume=0.0, bought_inward=0.0, bought_outward=0.0,
                   second_money_inward=0.0, second_money_outward=0.0,
                   dk_home=0.0, dk_second=0.0, dk_both=0.0,
                   second_top_share=0.0, home_top_share=0.0, second_depth=0.0, home_depth=0.0,
                   second_firms=int(in_sec.sum()),
                   second_part_of_employees=float(L.n[in_sec].sum()) / total if total > 0 else 0.0)
        return out

    @staticmethod
    def _buy(buyers, wants, pool, n, rng, most):
        """Each buyer takes firms from the pool, in random order, up to the employees it wants."""
        b_out, t_out, k, acquired = [], [], 0, 0.0
        pool = rng.permutation(pool)
        for j in rng.permutation(len(buyers)):
            got = 0.0
            for _ in range(most):
                if got >= wants[j] or k >= pool.size:
                    break
                t = pool[k]
                if got + n[t] > wants[j] and rng.random() > (wants[j] - got) / n[t]:
                    break
                k += 1
                b_out.append(buyers[j]); t_out.append(t)
                got += n[t]
            acquired += got
        return b_out, t_out, acquired

    def _take_off_left_out(self, A):
        """The core makes no purchase in which the buyer or the target closes that year. It leaves such a
        purchase out of `firms_bought`, which this module publishes. Each year the module reads last year's
        record and takes the employees of every target left out off its own numbers: the employees bought
        across the border so far, inward and outward, and last year's rise in the roadblocks."""
        plan, self.planned = self.planned, None
        if plan is None:
            return
        record = np.asarray(A.get("firms_bought", np.zeros((2, 0))), dtype=np.int64).reshape(2, -1)
        left_out = ~np.isin(plan["targets"], record[1])
        lost = np.bincount(plan["kind"][left_out], plan["n"][left_out], 3)   # within the second country, inward, outward
        self.within_made = (plan["within"] - lost[0]) / max(plan["n_second"], 1e-12)
        if not left_out.any():
            return
        self.bought_in -= lost[1]
        self.bought_out -= lost[2]
        r = plan["roadblocks"]
        self.roadblocks = float(np.clip(r + self.from_mergers * (plan["rise"] - lost[0] - lost[1]) / max(plan["n_second"], 1e-12)
                                        - self.fade * r, 0.0, 1.0))

    def propose(self, L, rng):
        K, n, A = L.cap(), L.n, L.accounts
        self._take_off_left_out(A)
        ind_second = self.industries(L)
        second = ind_second[L.ind]
        home_pos, sec_pos = np.flatnonzero(~second), np.flatnonzero(second)
        changes = []

        # part 1: a firm founded last year in an industry of the second country takes its country number
        wrong = second & (L.extra["country"] < 1.5)
        if wrong.any():
            changes.append(Scale("country", np.where(wrong, SECOND / HOME, 1.0), self.name))

        p, c = self.permeability, self.conglomerate
        # Each country's dominant group is its firms that belong to a body of their industry (the sabotage module), and
        # each firm buys across the border as far as it acts in concert. No firm is in a group by its rank.
        conc = concert_of(L)
        member = (L.extra[MEMBER] > 0.5) if MEMBER in L.extra else np.zeros(len(L), dtype=bool)
        decree_id = int(A.get("antitrust_decree_firm", -1))
        at_nums = L.extra.get("antitrust_firm_number")
        decree_mask = (np.asarray(at_nums, dtype=np.int64) == decree_id) if (decree_id >= 0 and at_nums is not None) else None
        top1 = home_pos[member[home_pos] & ~decree_mask[home_pos]] if decree_mask is not None else home_pos[member[home_pos]]
        top2 = sec_pos[member[sec_pos]]

        # part 5, first half: "a takeover of the latter by the former"
        val_exp = self.home.valuation
        depth_crowd = self.home.depth_crowd
        disc0 = self.home._discount_anchor(L) if val_exp != 0.0 else 1.0
        nrr = float(L.shared.get("nrr", 0.05))
        si = float(np.clip(A.get("stagflation_intensity", 0.0), 0.0, 1.0))
        regime_fit = max(0.0, 1.0 - depth_crowd * si)
        esb = 1.0 - float(A.get("eruption_stops_buying", 0.0))
        rb_both = ((1.0 - min(1.0, self.home.counterforce * A.get("roadblocks", 0.0)))
                   * (1.0 - min(1.0, self.local.counterforce * self.roadblocks)))
        legacy_cross = (val_exp == 0.0 and depth_crowd == 0.0 and not self.home.fresh_envelopes)
        cross_b, cross_t, absorbed_n = [], [], 0.0
        if p > 0:
            if legacy_cross:
                for t in top2:
                    larger = top1[K[top1] > K[t]]
                    if rng.random() < p * self.takeover and larger.size:
                        cross_b.append(int(rng.choice(larger))); cross_t.append(int(t))
                        absorbed_n += n[t]
            elif esb > 0 and regime_fit > 0 and rb_both > 0:
                for t in top2:
                    larger = top1[K[top1] > K[t]]
                    if larger.size:
                        b_pick = int(rng.choice(larger))
                        v_b = min(2.0, (disc0 / max(float(L.d[b_pick]) * nrr, 1e-6)) ** val_exp) if val_exp != 0.0 else 1.0
                        if rng.random() < p * self.takeover * esb * rb_both * regime_fit * v_b:
                            cross_b.append(b_pick); cross_t.append(int(t))
                            absorbed_n += n[t]
        gone = np.zeros(len(L), dtype=bool)
        gone[cross_t] = True

        # part 2: the merger rule, once for each country
        def apply(rule, pos, shared, accounts, bought=None):
            view = _View(L, pos, K, shared, accounts)
            published, b, t = {}, np.zeros(0, int), np.zeros(0, int)
            for ch in rule.propose(view, rng, bought=bought):
                if isinstance(ch, Publish):
                    published[ch.key] = ch.value
                elif isinstance(ch, Merge):
                    b, t = pos[ch.buyers], pos[ch.targets]
            return published, b, t

        # A firm of the first country that has already bought across the border this year is not itself bought at home.
        pub1, b1, t1 = {}, np.zeros(0, int), np.zeros(0, int)
        if home_pos.size:
            pub1, b1, t1 = apply(self.home, home_pos, L.shared, A,
                                 bought=np.isin(home_pos, cross_b) if cross_b else None)
        own = dict(A)
        own["roadblocks"] = self.roadblocks
        own["antitrust_enforcement"] = 0.0
        own["antitrust_decree_firm"] = -1
        stay = sec_pos[~gone[sec_pos]]
        pub2, b2, t2 = {}, np.zeros(0, int), np.zeros(0, int)
        if stay.size:                                    # nothing to do once every firm of the country has been bought
            pub2, b2, t2 = apply(self.local, stay, {"perm_sector": c, "perm_nation": c}, own)
        if t1.size:
            changes.append(Merge(b1, t1, "mergers", self.home.risk_cut, self.home.premium))
        if t2.size:
            changes.append(Merge(b2, t2, "mergers", self.local.risk_cut, self.local.premium))

        # part 5, second half: small firms change owners across the border
        n_home, n_second = n[home_pos].sum(), n[sec_pos].sum()
        inward = outward = 0.0
        ot = []                                          # the firms of the first country that firms of the second buy
        # the cross-border ownership module takes over these purchases and moves no employees; 0 without it
        if p > 0 and home_pos.size and sec_pos.size and n_home > 0 and n_second > 0 and not A.get("cross_border_on", 0.0):
            # a firm bought this year is not bought again or made a buyer, and a firm that bought this year
            # is not bought; the merger rule ranks each country's firms afresh, so its buyers and targets can
            # differ from top1 and top2 when firms tie in capitalization
            bought = gone.copy()
            if decree_mask is not None:
                bought[decree_mask] = True
            bought[t1] = True; bought[t2] = True
            taken = bought.copy()
            taken[b1] = True; taken[b2] = True; taken[top1] = True; taken[top2] = True
            free1, free2 = home_pos[~taken[home_pos]], sec_pos[~taken[sec_pos]]
            mood = A.get("merger_hype", 1.0) * esb * rb_both * regime_fit   # as in the merger module; 1 without those modules
            # the first country's hundred largest also seek abroad the firms they buy in place of jobs held back
            # for want of sales (the sales module; 0 without it), as the merger rule has them do at home
            own = sought_by_buying(L)          # each buyer's own part, when each firm holds back for itself
            hb1 = (A.get("bought_not_built", 0.0) if own is None else own[home_pos]) * regime_fit
            val1 = np.minimum(2.0, (disc0 / np.maximum(L.d[home_pos] * nrr, 1e-6)) ** val_exp) if val_exp != 0.0 else 1.0
            seek = (self.home.base_rate * conc[home_pos] + hb1) * val1
            want1 = seek * n[home_pos] * p * n[free2].sum() / n_second * mood
            able1 = ~bought[home_pos]
            b, t, inward = self._buy(home_pos[able1], want1[able1], free2, n, rng, self.home.max_targets)
            cross_b += [int(x) for x in b]; cross_t += [int(x) for x in t]
            buyers2 = sec_pos[~bought[sec_pos] & ~np.isin(sec_pos, t)]
            val2 = np.minimum(2.0, (disc0 / np.maximum(L.d[buyers2] * nrr, 1e-6)) ** val_exp) if val_exp != 0.0 else 1.0
            want2 = self.local.base_rate * conc[buyers2] * val2 * n[buyers2] * p * n[free1].sum() / n_home * mood
            free1 = free1[~np.isin(free1, b)]               # a firm that bought across the border is not bought
            ob, ot, outward = self._buy(buyers2, want2, free1, n, rng, self.local.max_targets)
            if ot:
                changes.append(Merge(np.array(ob), np.array(ot), "mergers", self.local.risk_cut, self.local.premium))
        if cross_t:
            changes.append(Merge(np.array(cross_b), np.array(cross_t), "mergers", self.home.risk_cut, self.home.premium))
        # the money that crossed the border for these purchases, as the core books it (core.py, Model._merger_sales)
        money_in = float(K[np.asarray(cross_t, dtype=int)].sum()) * (1.0 + self.home.premium)
        money_out = float(K[np.asarray(ot, dtype=int)].sum()) * (1.0 + self.local.premium)
        inward += absorbed_n
        # employees whose firms changed owners across the border without a merger (another module); 0 without it
        inward += A.get("cross_border_inward", 0.0) * n.sum()
        outward += A.get("cross_border_outward", 0.0) * n.sum()
        self.bought_in += inward
        self.bought_out += outward

        # parts 3 and 4: the second country's roadblocks, its internal boundary and its border
        within = pub2.get("merger_volume", 0.0) * n[stay].sum()     # employees acquired inside the second country
        # what the module counts, kept so that next year it can take off the purchases the core left out
        targets = np.concatenate([np.asarray(t2, int), np.asarray(cross_t, int), np.asarray(ot, int)])
        self.planned = {"targets": targets,
                        "kind": np.repeat([0, 1, 2], [len(t2), len(cross_t), len(ot)]),
                        "n": n[targets], "within": within, "rise": within + inward, "n_second": n_second,
                        "roadblocks": self.roadblocks}
        self.roadblocks = float(np.clip(self.roadblocks + self.from_mergers * (within + inward) / max(n_second, 1e-12)
                                        - self.fade * self.roadblocks, 0.0, 1.0))
        home_po = pub1.get("pool_open", 0.0)
        if self.home.fresh_envelopes and p > 0 and n_second > 0 and n_home > 0:
            free_sec_cty = float((n[sec_pos] * (1.0 - conc[sec_pos])).sum())
            held_cross = min(n_second, self.bought_in * self.home.worth_multiple)
            w_for = p * (n_second / max(n_home, 1e-12))
            for_po = free_sec_cty / max(free_sec_cty + held_cross, 1e-12)
            eff_home_po = (home_po + w_for * for_po) / (1.0 + w_for)
        else:
            eff_home_po = home_po
        inside = 1.0 - pub2.get("pool_open", 1.0)        # the part of its reach that the second country's dominant group holds
        outside = 1.0 - eff_home_po                      # the same for the first country's dominant capital
        push_in = inside - self.threshold - self.roadblocks
        dom_ready = (not self.home.fresh_envelopes) or ("pressure" not in A) or (L.shared.get("perm_nation", 0.0) >= 1.0)
        push_out = outside - self.threshold - self.roadblocks if L.shared.get("perm_nation", 0.0) >= 1.0 else 0.0
        if push_in > 0 and c < 1.0:                      # the nearest closed boundary gives way first: conglomeration
            self.conglomerate = min(1.0, c + self.speed * push_in)
        elif dom_ready and max(push_in, push_out) > 0:   # then the border, once domestic envelopes have opened
            self.permeability = min(1.0, p + self.speed * max(push_in, push_out))
        elif self.roadblocks - inside > self.close_margin:   # the roadblocks win: the border closes first
            back = self.speed * (self.roadblocks - inside - self.close_margin)
            if p > 0:
                self.permeability = max(0.0, p - back)
            else:
                self.conglomerate = max(0.0, c - back)

        # what the other modules read
        total = float(n.sum())
        volume = (pub1.get("merger_volume", 0.0) * n_home + within + inward + outward) / total if total > 0 else 0.0
        k = ind_second.size
        dominant2 = np.zeros(len(L), dtype=bool)
        dominant2[top2] = True
        n_ind = np.maximum(np.bincount(L.ind, n, k), 1e-12)
        held = np.where(ind_second, np.bincount(L.ind[dominant2], n[dominant2], k) / n_ind, 0.0)
        empty = {"dk": 0.0, "top_share_employees": 0.0, "depth": 0.0, "firms": 0}
        r1 = readouts(L, 100, mask=~second) if home_pos.size else empty   # readouts only: the 100 largest firms of the first country
        r2 = readouts(L, self.top, mask=second) if sec_pos.size else empty
        both = readouts(L, 100) if len(L) else empty
        for key, value in (
                ("merger_volume", volume),
                ("mergers_blocked", float(pub1.get("mergers_blocked", 0.0))),
                ("mergers_blocked_volume", float(pub1.get("mergers_blocked_volume", 0.0)) * n_home / total if total > 0 else 0.0),
                ("second_money_inward", money_in),                    # paid by the first country's buyers for firms of the second
                ("second_money_outward", money_out),                  # paid by the second country's buyers for firms of the first
                ("pool_open", eff_home_po),                           # the part of its reach that the first country's top 100 do not yet hold; module 9 moves its boundaries
                ("second_country_held", held),                        # the sabotage module holds these industries toward the target markup
                ("second_country_labour", self.labour_shift * ind_second),
                ("border_open", self.permeability),
                ("second_conglomerate", self.conglomerate),
                ("second_roadblocks", self.roadblocks),
                ("second_pool_open", pub2.get("pool_open", 1.0)),
                ("second_merger_volume", self.within_made),           # last year's, once the core's record shows which purchases it made
                ("bought_inward", self.bought_in / total if total > 0 else 0.0),   # employees acquired across the border so far, as a part of all employees
                ("bought_outward", self.bought_out / total if total > 0 else 0.0),
                ("dk_home", r1["dk"]), ("dk_second", r2["dk"]), ("dk_both", both["dk"]),
                ("second_top_share", r2["top_share_employees"]),      # the five's part of their country's employees
                ("home_top_share", r1["top_share_employees"]),
                ("second_depth", r2["depth"]), ("home_depth", r1["depth"]),
                ("second_firms", r2["firms"]),
                ("second_part_of_employees", n_second / total if total > 0 else 0.0)):
            changes.append(Publish(key, value, self.name))
        changes.append(SetAttribute(GROUP, dominant2.astype(float), self.name))
        # which firms were bought in either country or across the border, and by whom, as the merger module publishes it
        changes.append(bought_record([(c.buyers, c.targets) for c in changes if isinstance(c, Merge)], self.name))
        return changes
