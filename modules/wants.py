"""Module 30: the shaping of wants.

THE RULE IN PLAIN WORDS

Every firm spends money each year to shape what buyers want: advertising, sales promotion
and the restyling of goods. The outlay buys no earnings by itself. It buys a hold on buyers,
and a hold counts only against the holds of the other sellers in the same industry. The
module never changes the earnings of an industry as a whole. It moves earnings between the
firms of one industry, it lowers the risk of the firms that hold more of the buyers than
of the capacity, and it puts the outlay of the industry into the industry's price.

  1. The outlay. Each firm spends a part of its earnings. The usual part (setting `customary`)
     is one third, the figure that follows from chapter 9 of the book. A firm whose markup is
     below the markup of its industry raises its part by a step in that year. Every part
     above the usual one fades back toward it a little each year. The part is never below
     the usual part and never above a ceiling. No firm chooses a best outlay. A firm that
     trails spends more, and nothing else.
  2. The weight of a campaign. The weight of a firm's campaign among the buyers of its
     industry is its outlay raised to a power above one. A large campaign therefore counts
     for more than the same money divided among many small campaigns. The firm's part of the
     summed weights of its industry is its part of this year's persuasion.
  3. The hold. Each firm carries a hold on the buyers of its industry. Each year the hold
     moves a fixed part of the way toward the firm's part of this year's persuasion. A hold
     is therefore built over years and lost over years. A newly founded firm starts with no
     hold. A buyer in a merger keeps its own hold and does not receive the hold of the firm
     it buys.
  4. The lead. A firm's hold-to-capacity ratio `r` is its part of all the holds in its industry
     divided by its part of the industry's employees. With `bounded_lead` on, the firm's lead is
     the inverse hyperbolic sine `arcsinh(r - 1)`: equal to `r - 1` with zero curvature around
     `r = 1`, symmetric between gains above `1` and shortfalls below `1` (`+0.88` at `r = 2` and
     `-0.88` at `r = 0`), and growing logarithmically rather than exploding if a firm shrinks its
     workforce faster than its hold decays, without a `most_lead` cap. With `bounded_lead` off,
     the lead is `r - 1` clipped at `most_lead`. When every firm of an industry has a hold in
     proportion to its size, every lead is zero and nothing follows from all the outlay except
     its cost.
  5. The markup. The module works out, for each firm, the difference from its industry's markup
     that its lead and its outlay call for. The difference is a fixed fraction of the lead,
     less the amount by which the firm's outlay part exceeds the average outlay part of its
     industry. A firm that spends more than is usual in its industry pays the excess
     out of its own earnings. The module owns one markup component, the premium from the
     hold on buyers, and each year it sets that premium to this difference. It
     changes no other part of any firm's earnings. What it adds to some firms it takes
     from the other firms of the same industry. The premium is one of the three parts of the
     markup that hold the same buyers (size, protection, wants), kept as the group "hold on
     buyers" (see "How modules share a quantity" in modules.md).
  6. The price. The average outlay of an industry is a cost that every seller puts into the
     price. The module owns one cost component, the outlay on wants. Each year it sets that
     cost, for every firm of an industry, to the industry's average outlay part times the
     industry's priced markup (`priced_outlay` on: the markup that counts in prices, with
     overridden premiums and unpriced sales shortfalls excluded). Newly founded firms inherit
     their industry's outlay from their first year (`newcomer_outlay` on). The result is the
     industry's outlay for each employee, counted in wages. The core (the part of the code in
     core.py that keeps the list of firms and does the bookkeeping) adds it to the wage and the
     markup when it works out the price. The price of every firm in the industry therefore rises
     when the industry's outlay rises and falls when it falls. Buyers pay for their own
     persuasion. The cost is a level, so the usual outlay is in the price from the first year,
     and the cost moves with the industry's markup as well as with the outlay part.
  7. The risk. Buyers who are held are predictable. Each year a firm with `r > 1` loses a part of
     the amount by which its risk is above 1: with `bounded_lead` on, the rate `steady` times
     `1 - 1 / r` (the excess share of its held buyers beyond its share of capacity, naturally in
     `[0, 1)`); with `bounded_lead` off, `steady` times `lead` clipped at 1. A firm without a lead
     gets no relief.
  8. Readouts. The module publishes the outlay of all firms as a part of all earnings, the
     average outlay part of the firms outside the hundred largest, the average lead of the
     hundred largest firms, the difference in markup that the rule calls for in the hundred
     largest firms, and the year's fall in the risk of the hundred largest firms from part 7.

Nothing comes from outside. The module reads only the list of firms. It reads no account of another
module, and no other module reads what it publishes.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 9, "Human beings", the passage on the consumer. "Capitalism seems able to shape 'preferences' as effectively as any
    authoritarian regime ... But capitalism does much more than that: it makes these
    'preferences' sufficiently predictable for capitalists to translate them into expected
    profit discountable to present value." "And it is this shaping - i.e. the very creation of
    a predictable 'representative' consumer - that gets capitalized." Parts 3 and 7 are based
    on these two sentences: the hold is what is capitalized, and predictability lowers risk.
  - The same passage gives the only figures. "Capitalists worldwide are estimated to spend up
    to $600 billion annually just to remind us of these options. If we assume a 15 per cent
    markup on these advertising expenditures, we get $90 billion of net profit. This sum
    represents roughly 5 per cent of global net corporate income". Ninety billion dollars is
    5 per cent of 1,800 billion, so the outlay of 600 billion is one third of net corporate
    income. The usual part in part 1 is this one third. The passage adds that the
    estimate excludes "sales promoting expenditures buried in the 'cost of production'".
    Part 6 treats the outlay as such a cost.
  - Chapter 12, "The differential underpinnings of universal sabotage". "For the profits of
    one owner (or a coalition of owners) to beat the average, others must be prevented from
    accessing the same earnings." "The means of achieving this differential end ... include
    direct limitations, such as predatory pricing, formal and informal collusion, advertising
    and exclusive contracts." "For the benefiting owner, the differential gain accrues because
    the necessary industrial limitation is borne by other owners." Parts 4 and 5 are based on this:
    what one firm gains from its hold, the other firms of its industry lose.
  - Chapter 12, "Strategic sabotage": with the modern corporation "open violence has been
    replaced by latent threats underwritten by hefty advertising budgets".
  - Chapter 12, "The markup and the target rate of return": firms work out cost and add a
    markup. Part 6 uses this account of price.
  - Chapter 7, "Financial intermediation, advertising and insurance". Advertising, "like every
    social activity", is "invariably differential". "The overall sales effort creates what
    John Kenneth Galbraith (1967) called the 'propaganda on behalf of goods in general'. But
    the consequences of this general propaganda vary". The chapter also reports that the
    "incessant remodelling" of goods "according to some estimates accounts for over 25 per
    cent of the cost of production".
  - Chapter 11, "The degree of confidence": the large capitalists "try to tame volatility.
    They are not only risk takers, they are also risk shapers." Part 7 is based on this.
  - Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). The differential profit of
    General Motors "depends on a sophisticated propaganda war which creates wants and shapes
    desires". Advertising firms "do not sell a product; they sell power - the power to shape
    the minds of human beings".
  - Bichler and Nitzan, "Growing Through Sabotage" (2020), lists among studies of sabotage
    "the advertising that has entire societies dance to the capitalized tune of the
    advertisers" and the restrictions on film making "that debilitate audiences while
    reducing the differential risk of the major studios".
  - David Troy Cochrane, "Differentiating Diamonds" (Working Papers on Capital as Power,
    2017). "In order to beat the average, capitalists engage in a
    struggle of differentiation. Advertising is part of that process." The ideal response to
    an advertisement "is a differential purchase. In other words, sellers wish for buyers to
    choose their product rather than another." Consumerism is best understood as one of "the
    emergent outcomes of the differential struggle among capitalists". The relative profit of
    De Beers declined until its national campaign of 1939 and gained for three decades after
    it, and advertising was "an important, but uncertain, piece" of that reversal.
  - James McMahon, "Is Hollywood a Risky Business?" (2018). The
    confidence of owners rises when the "broader social world of mass culture are ordered by
    capitalist power". The major studios "lowered [their] risk" after 1980 "both absolutely
    and differentially, relative to dominant capital", by making the behaviour of audiences
    "more predictable", and their earnings depend on "the habitual return of audiences".
    Part 7 gives relief from risk to the firms with a lead, and not to all, because McMahon
    measures a differential fall.

RULES MADE FOR THIS MODEL

The literature says that wants are shaped, that the shaping is differential, that it makes
buyers predictable, that predictability is capitalized, and that other owners bear the
limitation it imposes. It gives one figure, from which the usual outlay of one third is
taken. It gives no rule. The form of every part and every other number is this model's own
choice. Four of these choices matter most:

  - The power above one in part 2 is the only reason a large firm gains a lead from the same
    outlay part as a small one. No passage states it. Without it every lead would be zero and
    the module would show only the cost.
  - A trailing firm raises its outlay. This applies the book's "not to maximize but to exceed"
    to this one tool.
  - Part 6 passes the whole average outlay into price.
  - Part 5 sets the module's own premium and leaves every other difference between the firms
    of an industry alone, so that it does not undo the lead that the stagflation module gives
    the hundred largest firms. The premium is set afresh each year, so a firm's difference
    disappears in the year it loses its hold.

WHAT IS MISSING

Buyers pay the outlay in the price, and the sellers of persuasion receive it. Chapter 9 counts
"a 15 per cent markup on these advertising expenditures", so the outlay is the sales of the
firms that sell advertising. Those sellers are firms in the list of firms, and the module tells
the core so. The sales module therefore counts the outlay as goods that firms buy from firms. The
sellers of persuasion are not told apart from other firms, so the 5 per cent of corporate
income that the book ascribes to them does not appear as theirs. The general effect that the book describes, a whole population made
predictable for all sellers, is left out, because the rule lets gains cancel when all firms
do the same. The module does not make the markup of a firm steadier from year to year. The
relief of part 7 takes the place of that. The hold does not bar entry into an industry: a new
firm is founded as it is without this module and then earns less than its neighbours. A hold cannot be bought
with the firm that built it. Fear and the news, which the book names as the second path
beside the promise of pleasure, are not in the rule.
"""
import numpy as np
from core import Scale, SetComponent, Publish, top_positions, HOLD_ON_BUYERS, ROUNDING

PREMIUM = "wants premium"   # this module's markup component; one of the three parts of the markup that hold the same buyers (no source)
OUTLAY = "outlay on wants"  # this module's cost component: the industry's outlay for each employee, counted in wages

HOLD = "wants_hold"      # the firm's hold on the buyers of its industry
KEPT = "wants_difference"  # only when the setting `fade` is below 1: the difference in markup that stood last year (stored as its exponential)
PART = "wants_outlay"    # the part of its earnings that the firm spends on shaping wants


class Wants:
    name = "wants"
    reads = ()
    supplies = ("wants_outlay_part", "wants_outlay_small", "wants_lead", "wants_premium",
                "wants_risk_relief")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "wants_outlay_part": ("Outlay on wants", "share", "Outlay of all firms as a part of all earnings."),
        "wants_outlay_small": ("Outlay on wants outside the top 100", "share", "Average outlay part of firms outside the top 100."),
        "wants_lead": ("Lead of the top 100 on buyers", "number", "Average lead of the top 100 in their hold on buyers."),
        "wants_premium": ("Markup gap from wants", "number", "Difference in markup that the rule calls for in the top 100."),
        'wants_risk_relief': ('Risk relief from wants', 'rate', "The year's fall in the top 100's risk, on a log scale."),
    }

    def __init__(self, customary=1 / 3, ceiling=0.5, step=0.10, ease=0.05, reach=1.25, build=0.2,
                 tilt=0.2, most_lead=1.0, steady=0.1, top=100, fade=1.0, bounded_lead=True,
                 priced_outlay=True, newcomer_outlay=True):
        self.customary = customary   # usual outlay as a part of earnings. The value is this model's own choice, worked out from chapter 9,
                                     # which prints no such ratio. The book says that capitalists worldwide spend "up to $600 billion"
                                     # a year on advertising, and its "roughly 5 per cent" implies net corporate income of 1,800 billion.
                                     # It calls these sums "tentative". An upper estimate for the world in one year is used here as
                                     # the usual level of every firm.
        self.ceiling = ceiling       # the largest part of its earnings a firm will spend (no source)
        self.step = step             # proportional rise in a firm's outlay part in a year when its markup trails its industry's (no source)
        self.ease = ease             # yearly part of the outlay above the usual level that lapses (no source)
        self.reach = reach           # power to which an outlay is raised to give the weight of a campaign; above 1, a large
                                     # campaign counts for more than the same money in small campaigns (no source)
        self.build = build           # part of the way a hold moves each year toward this year's part of persuasion (no source)
        self.tilt = tilt             # difference from the industry's markup, as a fraction of it, per unit of lead (no source)
        self.most_lead = most_lead   # the largest lead counted when bounded_lead is False (no source)
        self.bounded_lead = bounded_lead  # True: lead is arcsinh(r - 1) and risk relief uses 1 - 1 / max(r, 1), needing no cap; False: clip(r - 1, -1, most_lead)
        self.steady = steady         # yearly part of a firm's risk above 1 that is removed per unit of lead (no source)
        self.top = top               # the number of firms counted as dominant capital, as in the book
        self.fade = fade             # part of the way the difference in markup moves each year toward the difference that the
                                     # hold and the outlay call for (no source). 1 is the rule: the
                                     # difference is set afresh each year, so it ends in the year the hold is lost. A value
                                     # below 1 is for comparisons: the difference then fades over years. No source gives a rate.
        self.priced_outlay = bool(priced_outlay)      # True: calculate OUTLAY on the markup that counts in prices (L.priced_markup()); False: L.markup()
        self.newcomer_outlay = bool(newcomer_outlay)  # True: newly founded firms carry their industry's advertising cost from their first year; False: 0 until next year

    # ------------------------------------------------------------------ helpers

    def persuasion(self, L, part, earning=None):
        """Each firm's part of this year's persuasion in its industry (part 2). Firms sitting on the core's
        zero-earnings rounding allowance (`ROUNDING`) spent nothing on persuasion."""
        k, ind = L.sector_of.size, L.ind
        if earning is None:
            settled = sum((L.components[nm] for nm, c in L.info.items() if c.settled), np.zeros(len(L)))
            earning = L.e > 10.0 * ROUNDING * np.maximum(L.e - settled, L.p)
        logw = np.where(earning, self.reach * np.log(np.maximum(part * L.earnings(), 1e-300)), -np.inf)
        high = np.full(k, -np.inf)
        np.maximum.at(high, ind, logw)
        has_any = np.isfinite(high)[ind]
        w = np.where(has_any & np.isfinite(logw), np.exp(logw - np.where(has_any, high[ind], 0.0)), 0.0)
        tot = np.bincount(ind, w, k)[ind]
        if has_any.all():
            return w / tot
        # Industry where every firm earned nothing this year: leave relative holds unchanged (or uniform if none yet).
        hold = L.extra.get(HOLD)
        if hold is not None:
            htot = np.bincount(ind, hold, k)[ind]
            fallback = np.where(htot > 0, hold / np.maximum(htot, 1e-300), 1.0 / np.maximum(np.bincount(ind, minlength=k)[ind], 1))
        else:
            fallback = 1.0 / np.maximum(np.bincount(ind, minlength=k)[ind], 1)
        return np.where(has_any, w / np.maximum(tot, 1e-300), fallback)

    def register(self, L):
        # The outlay is in the price from the first year: every firm spends the usual part.
        # The core calls this before the start() of any module, so that every module reads the
        # same opening prices whatever the order in which the modules are listed.
        n_j = np.bincount(L.ind, L.n, L.sector_of.size)
        m0 = L.priced_markup() if self.priced_outlay else L.markup()
        M = np.bincount(L.ind, L.n * m0, L.sector_of.size) / np.maximum(n_j, 1e-12)
        # The outlay is spent on what firms sell: the sellers of persuasion are in the list of firms.
        L.add_component(OUTLAY, self.name, kind="cost", values=(self.customary * M)[L.ind],
                        bought_from_firms=True, industry_default=self.newcomer_outlay)

    def start(self, L):
        part = np.full(len(L), self.customary)
        L.add_attribute(PART, part, self.customary)
        # Firms that exist at the start are established sellers: their hold is what their outlay supports.
        # A firm founded later starts with a hold that is nil for every purpose (it must be above 0 to be scaled).
        L.add_attribute(HOLD, self.persuasion(L, part), 1e-12)
        L.add_component(PREMIUM, self.name, group=HOLD_ON_BUYERS, zero_sum=True)
        if self.fade < 1:            # for comparisons only: remember each firm's difference from year to year
            L.add_attribute(KEPT, 1.0, 1.0)
        return {"wants_outlay_part": self.customary, "wants_outlay_small": self.customary,
                "wants_lead": 0.0, "wants_premium": 0.0, "wants_risk_relief": 0.0}

    # ------------------------------------------------------------------ the yearly step

    def propose(self, L, rng):
        k, ind, n = L.sector_of.size, L.ind, L.n
        part, hold = L.extra[PART], L.extra[HOLD]
        E = L.earnings()
        n_j = np.bincount(ind, n, k)
        safe = np.maximum(n_j, 1e-12)
        m = L.markup()                                                # each firm's markup
        M = np.maximum(np.bincount(ind, n * m, k) / safe, 1e-12)      # each industry's markup
        # The premium is worked out against the parts of the markup that multiply together, so it does
        # not depend on the other parts of the markup that hold the same buyers.
        rest = L.stacking_markup()                                    # each firm's markup apart from every hold on buyers

        # part 1: a firm that trails its industry spends more next year; outlay above the usual level lapses
        raised = np.where(m < M[ind] * (1 - 1e-9), part * (1 + self.step), part)
        new_part = np.clip(self.customary + (raised - self.customary) * (1 - self.ease), self.customary, self.ceiling)

        # parts 2 and 3: the hold moves toward the firm's part of this year's persuasion
        settled = sum((L.components[nm] for nm, c in L.info.items() if c.settled), np.zeros(len(L)))
        earning = L.e > 10.0 * ROUNDING * np.maximum(L.e - settled, L.p)
        new_hold = (1 - self.build) * hold + self.build * self.persuasion(L, part, earning)

        # part 4: the lead compares the firm's part of the industry's holds with its part of the industry's employees
        H = np.maximum(np.bincount(ind, hold, k), 1e-300)
        r = (hold / H[ind]) / np.maximum(n / safe[ind], 1e-300)
        if self.bounded_lead:
            lead = np.arcsinh(r - 1.0)
        else:
            lead = np.clip(r - 1, -1.0, self.most_lead)

        # part 5: the difference in markup that the lead and the outlay call for
        E_earn = np.where(earning, E, 0.0)
        E_j = np.bincount(ind, E_earn, k)
        avg_part = np.where(E_j > 0, np.bincount(ind, E_earn * part, k) / np.maximum(E_j, 1e-300),
                            np.where(n_j > 0, np.bincount(ind, n * part, k) / safe, self.customary))
        x = self.tilt * lead - (part - avg_part[ind])
        x = x - (np.bincount(ind, n * x, k) / safe)[ind]              # what one firm gains the others lose
        if self.fade < 1:                                             # for comparisons: the difference fades over years
            kept = np.log(L.extra[KEPT])
            x = kept + self.fade * (x - kept)
            x = x - (np.bincount(ind, n * x, k) / safe)[ind]
        # The module sets its own component and nothing else. The difference is a ratio: a firm's markup apart
        # from every hold on buyers is multiplied by about (1 + x), as the price leaders module multiplies it.
        # The premiums are then scaled so that the industry earns what it did: what one firm gains the
        # others lose, and no firm can lose more than a part of its own markup.
        raw = np.exp(x)
        premium = raw * (np.bincount(ind, n * rest, k) / np.maximum(np.bincount(ind, n * rest * raw, k), 1e-300))[ind]
        if L.allow_losses and L.balance_zero_sum:
            L._raw_zero_sum = getattr(L, "_raw_zero_sum", {})
            L._raw_zero_sum[PREMIUM] = raw

        # part 6: the industry's average outlay is a cost in its price, for each employee and counted in wages,
        # worked out on the markup that counts in prices (priced_markup: overriding holds only, without unpriced shortfalls)
        M_cost = np.maximum(np.bincount(ind, n * L.priced_markup(), k) / safe, 1e-12) if self.priced_outlay else M
        outlay = np.where(n_j > 0, M_cost * avg_part, 0.0)

        # part 7: held buyers are predictable buyers
        d = L.d
        cut = self.steady * (1.0 - 1.0 / np.maximum(r, 1.0) if self.bounded_lead else np.clip(lead, 0.0, 1.0))
        new_d = 1 + (d - 1) * (1 - cut)

        # part 8: readouts
        top = top_positions(L.cap(), np.arange(len(L)), self.top)
        small = np.ones(len(L), dtype=bool)
        small[top] = False
        e_pos = np.maximum(E, 0.0)
        EH = e_pos * L.h
        eh_top = float(EH[top].sum())
        e_tot = float(e_pos.sum())
        e_sm = float(e_pos[small].sum())
        n_top = float(n[top].sum())

        def risk(dd):
            return eh_top / float((EH[top] / dd[top]).sum()) if eh_top > 0 else float(dd[top].mean())

        out = {"wants_outlay_part": float((e_pos * part).sum() / e_tot) if e_tot > 0 else self.customary,
               "wants_outlay_small": float((e_pos[small] * part[small]).sum() / e_sm) if e_sm > 0 else self.customary,
               "wants_lead": float((n[top] * (r[top] - 1)).sum() / n_top) if n_top > 0 else 0.0,
               "wants_premium": float((n[top] * x[top]).sum() / n_top) if n_top > 0 else 0.0,
               "wants_risk_relief": float(np.log(risk(d) / risk(new_d))) if top.size else 0.0}

        changes = [Scale(PART, new_part / part, self.name),
                   Scale(HOLD, new_hold / hold, self.name),
                   SetComponent(PREMIUM, premium, self.name),
                   SetComponent(OUTLAY, outlay[ind], self.name)]
        if self.fade < 1:
            changes.append(Scale(KEPT, np.exp(x) / L.extra[KEPT], self.name))
        if (cut > 0).any() and (d > 1).any():
            changes.append(Scale("risk", new_d / d, self.name))
        return changes + [Publish(key, v, self.name) for key, v in out.items()]
