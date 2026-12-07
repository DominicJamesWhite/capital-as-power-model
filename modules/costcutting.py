"""Module 5: cost cutting (Capital as Power, chapters 14 and 16).

Every firm tries to cut costs, and each year each firm draws a small gain in earnings per
employee. The gains do not last: methods spread and cheaper inputs become available to all, so
each firm's earnings per employee drift back toward the level of its industry. A large firm is many parts whose luck partly cancels
out, so its draw is smaller (Amaral and others, 1997: the spread of firms' yearly growth falls as size
to the power -0.18; the book: mergers "stabilize earnings growth", chapter 15). The luck of the draws
therefore does less for the largest firms. Cost cutting lets dominant capital "meet the average, not beat
it", and the module exists to show that.

The book gives no size for the draws and no speed for the spread. Both are unsourced. They are taken from a
study outside the tradition that measures a plant's sales or value added for each unit of its inputs: Syverson,
"What determines productivity?" (2011), finds that within industries "the average difference in logged total factor
productivity (TFP) between an industry's 90th and 10th percentile plants is 0.651", and the yearly persistence is
"on the order of 0.6 to 0.8". In terms of power: for the same people and equipment one firm obtains almost twice
what a neighbour obtains, and the difference fades as methods spread. The draws are sized each year so that all the
firms of an industry, large and small together, lie that far apart once the drift back has acted. With `L.allow_losses`
on, the relative productivity `s / level` acts on the wage part of value added (`wage * own_pay * (rel - 1)`) as well
as on the markup (`EDGE`), balancing to zero across each industry's payroll while letting lagging firms suffer genuine
operating losses when their unit costs exceed their sales (see the failure and sales modules).

The module owns one markup component, the cost-cutting edge, and tracks each firm's standing cost
advantage (before the core's netting of opposite moves) in its own attribute. The drift back acts
on that cost advantage alone, so advantages that come from power — the degree of monopoly in the
base, a price lead from stagflation, a war premium, a resource premium, or a hold on buyers — are
never worn down by the copying of methods.

The module also owns one cost component, the cost difference. Chapter 16 writes earnings per
employee as "(unit price - unit cost) x units per employee" and lists "lowering unit cost faster
than the average" as a route apart from "increasing unit price faster than the average". Cutting
costs therefore moves a firm's earnings and leaves its price where it was. The core works the
price out as cost plus markup, so the module has to say which of its movements are movements of
cost. It does so in two steps. The book gives no rule, so neither step has a source.

  1. The yearly draw is a movement of cost. A firm that draws a gain has lower costs, and its
     cost difference falls by the amount its markup rose. Its price does not move. With the setting
     saving_by_cost on, the saving is the gain times the firm's cost of production divided by that
     cost plus the gain. A gain small against the cost comes out of the cost almost whole. A gain
     much larger than the cost takes about the cost's worth, and the rest is a rise of the firm's
     price. Otherwise the cost of a firm alone in its industry, with no neighbours to drift back to,
     can be squared each year until the computer cannot hold it. This is this model's own choice.
  2. The drift back first removes the cost difference that stands. A firm whose costs are below
     those of its industry loses that saving as "improvements ... proliferate". The drift back
     takes away no more saving than the firm has, and it turns no saving into a lag. Whatever
     the drift back moves beyond that is a movement of the firm's price toward the prices of
     its industry.

A cut is paid for with equipment in money (`by_saving` on). Chapters 8 and 10 show that a deflated
"real" quantity of capital cannot be defined apart from prices, and chapters 12 and 16 note that
unit-cost reductions come from reorganising social knowledge and squeezing input prices as well as
buying new machinery, without giving a ratio of equipment spending to cost saved. Nor do national
or corporate accounts separate equipment bought to lower unit costs from replacement and expansion.
With `by_saving` on (the default), a firm whose production cost falls in the year, by its draw or
by copying its industry's methods when it lags, orders equipment worth `cut_spend` (`1.0`, a
neutral setting with no source; `0` switches off) times the money saved on its annual production
cost (`employees * max(old_cost - new_cost, 0)`, counted in wages), converted into job-equivalents
at `Sales.job_cost` (`1.6` when `Sales` is off) so the sales module orders that exact sum in money.
A cost that rises orders nothing. With `by_saving` off (kept for comparisons only), equipment rises
by `deepening` (`0.83`, BEA deflated fixed assets over deflated business value added, 1950 to 2019)
times the logarithmic rise in `old_cost / new_cost`.
"""
import numpy as np
from core import MoveMarkup, ScaleComponent, SetAttribute, SetComponent, squeeze, ROUNDING

# What still stands of a firm's edge over its industry from cutting costs, or of its lag behind
# it. A markup component that multiplies with the base. The drift back toward the industry is proposed to this
# component; the core then takes it out of whatever gain or loss it wears away (Model._net).
EDGE = "cost-cutting edge"

# The cost difference: the amount, for each employee and counted in wages, by which the firm's
# cost stands above or below the wage as a result of its yearly draws. Below 0: the firm has cut
# its costs and the saving still stands. Above 0: the firm lags. A cost component.
COST = "cost difference"

# The equipment that each firm needs for the cut in its cost this year, in jobs' worth of standard equipment. The
# capacity module adds it to the firm's equipment the next year, and the sales module has owners buy it. An attribute.
CUT = "plant for a cost cut"

# Each firm's standing cost advantage from past draws and copying, kept apart from Model._net so that netting
# opposite moves in the markup record never changes the drift back. An attribute.
OWN_EDGE = "standing cost edge"

# Operating loss per employee (negative or zero, in money per employee) when a firm's value-added productivity
# lags behind its industry's methods (`s / level < 1`, Syverson 2004/2011) so its costs exceed its sales.
COST_LOSS = "cost lag beyond markup"


def normal_below(z):
    """The part of a normal distribution with mean 0 and spread 1 that lies below z, from the approximation to the error
    function in Abramowitz and Stegun (1964), 7.1.26, which is out by less than 1.5e-7."""
    a = np.abs(z) / np.sqrt(2.0)
    t = 1.0 / (1.0 + 0.3275911 * a)
    erf = 1.0 - t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429)))) * np.exp(-a * a)
    return 0.5 * (1.0 + np.sign(z) * erf)


class CostCutting:
    name = "cost cutting"
    reads = ("moved_to", "moved_bought", "split_from")
    supplies = ()
    figures = {}           # nothing it supplies is a single yearly figure

    def __init__(self, gap=0.651, spread=0.3, size_scale=0.18, whole_spread=True, gain=0.18,
                 cut_spend=1.0, by_saving=True, deepening=0.83, drift_as_amount=True,
                 saving_by_cost=True, erode_only_cost=True, start_spread=False):
        self.start_spread = bool(start_spread)   # True: draw opening within-industry cost edges from the stationary Syverson spread; False: start every firm at 1
        self.saving_by_cost = saving_by_cost     # on: a saving (step 1) is the gain times the cost of production divided by
                                                 # that cost plus the gain. Off: every firm takes the whole amount its markup
                                                 # rose out of its cost. This model's own choice, no source
        self.drift_as_amount = drift_as_amount   # on: the drift back is proposed as an amount added to the markup that
                                                 # the firm's price asks (MoveMarkup), worked out on the markup at the
                                                 # start of the year. The core adds it to the year's other amounts and
                                                 # moves the markup once. The draw stays a ratio. Off, kept for
                                                 # comparisons: the drift back is a ratio, which the core applies after
                                                 # the year's amounts
        self.cut_spend = cut_spend   # money ordered for equipment per unit of annual production cost saved in money (no source; 1.0 is a neutral default, 0 switches off)
        self.by_saving = bool(by_saving)  # True (default): order equipment in money as cut_spend times annual cost saved, without deflated real capital quantities (chapters 8 and 10); False: legacy deepening power on old_cost / new_cost
        self.deepening = deepening   # only when by_saving is False: logarithmic ratio of BEA deflated fixed assets to deflated output per employee, 1950 to 2019
        self.gap = gap          # how far apart the firms of one industry lie, in logarithms of their markups, between the
                                # 90th and the 10th percentile: Syverson (2011) finds 0.651 between the plants of one industry
        self.spread = spread    # part of any difference from the industry that disappears each year: 1 less the
                                # yearly persistence of 0.6 to 0.8 that Syverson (2011) reports
        self.whole_spread = whole_spread   # on: each year the draws are sized so that all firms together, large and small,
                                           # lie `gap` apart once the drift back has acted (step 1b). Off, kept for
                                           # comparisons: the firm of median size draws `gain`
        self.gain = gain        # with `whole_spread` off, the yearly gain or loss of a firm of median size, in logarithms of its
                                # markup: 0.651 is a spread of 0.254, and 0.254 x sqrt(1 - 0.7 x 0.7) = 0.18
        self.size_scale = size_scale   # how fast the draw shrinks with the size of a firm, against the typical (median)
                                       # firm: Amaral and others (1997) find the spread of firms' yearly growth falls as
                                       # size to the power -0.18 +/- 0.03, measured in employees. Independent parts
                                       # would give 0.5; 0 gives every firm the same draw. Using a power measured on
                                       # employees for changes of a markup is this model's own choice
        self.erode_only_cost = erode_only_cost   # on: the drift back acts on each firm's standing cost advantage only,
                                                 # leaving power advantages untouched. Off, kept for comparisons: the
                                                 # drift back is reckoned on the whole stacking markup.
        self._prev_s = None
        self._prev_w = None
        self._seen_mt = None

    def typical_gain(self, shrink):
        """The draw of a firm of median size that sets all firms `gap` apart (step 1b). A firm whose draws have a spread
        g x shrink, and which loses `spread` of its difference each year, settles at a spread of g x shrink / sqrt(1 - p^2),
        where p = 1 - spread. All firms together are a mixture of such spreads. The point x that 90 per cent of that mixture
        lies below is found by halving, for g = 1, and g is then gap / (2 x)."""
        settle = np.sqrt(1.0 - (1.0 - self.spread) ** 2)
        low, high = 0.0, 10.0 * shrink.max()
        for _ in range(60):
            x = 0.5 * (low + high)
            if normal_below(x / shrink).mean() < 0.9:
                low = x
            else:
                high = x
        return self.gap * settle / (2.0 * 0.5 * (low + high))

    def register(self, L):
        if not self.start_spread or len(L) == 0:
            self._edge0 = None
            return
        n = L.n
        typical = np.median(n[n > 0]) if (n > 0).any() else 1.0
        parts = np.where(n > 0, n / typical, 1.0)
        shrink = parts ** -self.size_scale
        g = self.typical_gain(shrink) if self.whole_spread else self.gain
        sigma_stat = (g / np.sqrt(max(1.0 - (1.0 - self.spread) ** 2, 1e-12))) * shrink
        rng0 = np.random.default_rng([len(L), 4409])
        raw = np.exp(np.clip(rng0.normal(0.0, sigma_stat, len(L)), -1.5, 1.5))
        k = L.sector_of.size
        ind_n = np.maximum(np.bincount(L.ind, n, k), 1e-12)
        ind_mean = np.bincount(L.ind, n * raw, k) / ind_n
        edge0 = np.where(ind_mean[L.ind] > 0, raw / ind_mean[L.ind], 1.0)
        base0 = L.priced_markup()
        cost0 = np.clip(-base0 * (edge0 - 1.0), -0.5, 2.0)
        self._edge0 = edge0
        L.add_component(EDGE, self.name, values=edge0, market_wide=False)
        L.add_component(COST, self.name, kind="cost", values=cost0)

    def start(self, L):
        if getattr(self, "_edge0", None) is None:
            L.add_component(EDGE, self.name, market_wide=False)
            L.add_component(COST, self.name, kind="cost")
            own0 = 1.0
        else:
            own0 = self._edge0.copy()
        L.add_component(COST_LOSS, self.name, kind="income")
        L.add_attribute(CUT, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(OWN_EDGE, own0, 1.0, owner=self.name)
        self._prev_s = None
        self._prev_w = None
        self._seen_mt = None
        return {}

    def _current_edge(self, L):
        s = L.extra[OWN_EDGE].copy()
        mt = L.accounts.get("moved_to")
        if (self._prev_s is not None and mt is not None and mt is not self._seen_mt
                and self._prev_s.size == mt.size):
            self._seen_mt = mt
            bought = L.accounts.get("moved_bought")
            if bought is not None and bought.any():
                alive = mt >= 0
                w_sum = np.bincount(mt[alive], self._prev_w[alive], len(L))
                ws_sum = np.bincount(mt[alive], self._prev_w[alive] * self._prev_s[alive], len(L))
                mb = np.unique(mt[bought & alive])
                mb = mb[w_sum[mb] > 0]
                s[mb] = ws_sum[mb] / w_sum[mb]
            for child, parent, _, _ in L.accounts.get("split_from", ()):
                ok = parent >= 0
                s[child[ok]] = s[parent[ok]]
        return s

    def propose(self, L, rng):
        k = L.sector_of.size
        # The drift back is reckoned on each firm's standing cost advantage alone, so the spread of
        # production methods wears down only cost advantages and leaves every power advantage alone.
        if self.erode_only_cost and OWN_EDGE in L.extra:
            s = self._current_edge(L)
            level = np.bincount(L.ind, L.n * s, k) / np.maximum(np.bincount(L.ind, L.n, k), 1e-12)
            back = (level[L.ind] / np.maximum(s, 1e-300)) ** self.spread
        else:
            s = None
            m = L.stacking_markup()
            level = np.bincount(L.ind, L.n * m, k) / np.maximum(np.bincount(L.ind, L.n, k), 1e-12)
            back = (level[L.ind] / m) ** self.spread
        # A firm is many parts, and the luck of its parts partly averages out: the typical (median) firm draws a gain g,
        # and a firm k times its size draws g / k^size_scale (step 1a). A firm with no employees has no parts to average.
        # g is set so that all the firms together lie as far apart as Syverson's plants (step 1b), so firms smaller
        # than the median lie further apart than that and larger firms closer.
        n = L.n
        typical = np.median(n[n > 0]) if (n > 0).any() else 1.0
        parts = np.where(n > 0, n / typical, 1.0)
        shrink = parts ** -self.size_scale
        gain = self.typical_gain(shrink) if self.whole_spread else self.gain
        draw = np.exp(rng.normal(0.0, gain, len(L)) * shrink)
        # The edge multiplies with the base, so the firm's whole markup moves by the same factor as the edge. The
        # movement is divided into the draw and the drift back, each as an amount in wages.
        whole = L.markup()
        drawn = whole * (draw - 1.0)                   # step 1: the draw is a movement of cost
        drift = whole * draw * (back - 1.0)            # the drift back, reckoned after the draw
        # A saving is taken out of the firm's cost of production, the wage and this module's own cost difference,
        # as a part of it, by the core's rule for a fall (squeeze), so that cost is never cut through nothing. Other
        # costs, such as an outlay on wants, are not costs of production and are not cut. A small saving comes to
        # almost the whole draw. What a large saving leaves of the draw is a rise of the firm's price, because the
        # core adds markup and cost.
        if L.linear_squeeze and L.pays_own():
            own_fn = getattr(L, "_own_pay_fn", None)
            own_p = np.minimum(L.own_pay(), own_fn()) if own_fn is not None else L.own_pay()
            pay_base = np.maximum(own_p, ROUNDING)
        else:
            pay_base = 1.0
        unit = np.maximum(pay_base + L.components[COST], ROUNDING) if L.linear_squeeze else (1.0 + L.components[COST])
        saving = np.where(drawn > 0, drawn, 0.0)
        if self.saving_by_cost:
            # The saving is the gain times the cost of production divided by that cost plus the gain. It is never larger
            # than the gain, so the price never falls. With `linear_squeeze` on, subtracting the saving leaves
            # `unit * unit / (unit + drawn)`, the exact cost of production when output per employee rises by `drawn / unit`.
            saving = saving * unit / (unit + saving)
        cost = squeeze(unit, np.where(drawn > 0, -saving, -drawn), linear=L.linear_squeeze) - pay_base
        # step 2: the drift back removes the cost difference that stands, and no more than stands.
        # A drift downward removes a saving (a cost below 0); a drift upward removes a lag (a cost
        # above 0). The rest of the drift moves the price, because the core adds markup and cost.
        removes = (drift * cost) > 0
        removed = np.where(removes, np.sign(drift) * np.minimum(np.abs(drift), np.abs(cost)), 0.0)
        # A fall of the cost of production is a rise of units per employee at the same price. The firm's equipment
        # for each employee rises by `deepening` times that, in logarithms, from the equipment of a standard job.
        denom = np.maximum(pay_base + cost - removed, ROUNDING) if L.linear_squeeze else (1.0 + cost - removed)
        if self.by_saving:
            # Equipment ordered in money: cut_spend times the annual production cost saved in money (counted in wages),
            # expressed in standard job-equivalents (`L._job_cost`, 1.6 when Sales is off) so Sales orders that exact sum.
            job_cost = float(getattr(L, "_job_cost", 1.6))
            cost_saved = L.n * np.maximum(unit - denom, 0.0)
            cut = (self.cut_spend / job_cost) * cost_saved if job_cost > 0 and self.cut_spend > 0 else np.zeros(len(L))
        else:
            more_units = np.log(unit / denom)
            cut = L.n * (np.exp(self.deepening * np.maximum(more_units, 0.0)) - 1.0)
        priced = L.priced_markup()
        if self.drift_as_amount:
            # A ratio worked out on the markup at the start of the year would act on the markup after the year's
            # amounts. On a markup near zero that the amounts raise again, the ratio would multiply the new markup by
            # as much as 1e27. Proposed as an amount, the drift back is what the ratio would add to the markup at the
            # start of the year, and it adds to the other amounts.
            moves = [MoveMarkup(EDGE, priced * (back - 1.0), self.name), ScaleComponent(EDGE, draw, self.name)]
        else:
            moves = [ScaleComponent(EDGE, back * draw, self.name)]
        tail = [SetComponent(COST, cost - removed, self.name), SetAttribute(CUT, cut, self.name)]
        if s is not None:
            eff_back = squeeze(np.ones(len(L)), back - 1.0, linear=L.linear_squeeze) if self.drift_as_amount else back
            s_next = s * eff_back * draw
            self._prev_s = s_next.copy()
            self._prev_w = (L.n * np.maximum(priced, 1e-30)).copy()
            tail.append(SetAttribute(OWN_EDGE, s_next, self.name))
            if L.allow_losses:
                w_va = L.n * pay_base
                lvl_next = np.bincount(L.ind, w_va * s_next, k) / np.maximum(np.bincount(L.ind, w_va, k), 1e-12)
                rel = np.where(lvl_next[L.ind] > 0, s_next / np.maximum(lvl_next[L.ind], 1e-300), 1.0)
                cost_va = L.shared["wage"] * pay_base * (rel - 1.0)
                tail.append(SetComponent(COST_LOSS, cost_va, self.name))
            elif np.any(L.components[COST_LOSS] != 0.0):
                tail.append(SetComponent(COST_LOSS, 0.0, self.name))
        return moves + tail
