"""Module 4: mergers and acquisitions (Capital as Power, chapters 14 and 15).

It can run in place of module 35 (second_country.py), which applies this rule to each of two
countries and runs by default.

Firms buy firms as far as they act in concert. Each firm seeks to buy each year a part of its
own employees, times its concert (core.concert_of: the part of its industry with which it sets
its price, from the bodies of the sabotage module). The book: "Mergers and acquisitions alleviate
the problem whereas greenfield aggravates it" (chapter 14, Proposition 3), and too much new
production "would undermine tacit agreements and open cooperation" (chapter 12). A firm that sets
its price with much of its industry grows by buying, so as not to break that hold by building; a
small firm alone has no hold to keep, and builds. Small firms buy too: small listed acquirers made
46 per cent of the acquisitions of Moeller, Schlingemann and Stulz (2004, Table 2). No firm buys
because of its rank.

A firm can reach targets in its own industry, and targets in its sector and in the rest of the
nation to the extent that those boundaries are open. A target is worth less than its buyer, and
its size follows the buyer's (Moeller, Schlingemann and Stulz 2004: buyers of private firms held
assets of $964 million on average, buyers of listed firms $6,758 million; the price paid was a
median 0.085 and a mean 0.236 of the buyer's assets, Table 2). So a firm is drawn with a chance in
proportion to its employees (setting by_size, on), and a large buyer takes a few large firms and
not hundreds of the smallest. With US firm sizes, where 9 firms in 10 have fewer than 20
employees, a draw of each firm with the same chance made a buyer of 50,000 employees take up to
200 firms of a few employees each in a year, and firms bought 8 per cent of all firms a year.
Firms that act in concert are held and harder to take: a drawn firm is taken with the chance that
it acts alone.
The volume acquired falls as firms that act in concert come to hold most of what they can reach,
so a merger wave inside closed boundaries runs out by itself.

A merger adds employees and earnings and leaves total capitalization unchanged, then lowers
the buyer's risk a little. The module publishes which firms were bought and by whom
(`firms_bought`), so that other modules can tell a firm that was bought from one that closed.

The buyer pays for each firm it buys, in the year of the purchase. The core books the payment as a
sale (core.py): the buyer pays the target's owners the target's worth at the start of the year
times one plus a premium (`premium`). It pays from what it has, and lenders lend it the rest. The
sales module books that loan, and the failure module adds it to the buyer's debt. So money spent
on buying is not spent on the buyer's own equipment. A fund that holds part of the target is paid
for its part. The premium is 0.45, the average offer premium for US public targets (core.py,
ACQUISITION_PREMIUM, which gives the source and the range for firms that are not listed).

The module does not know which firms close in the year. The core makes no purchase in which the
buyer or the target closes, and takes such purchases off `firms_bought` and `merger_volume` before
other modules read them. Nobody pays for a purchase that was not made.

With no source in the book: the base rate, the fall in risk, the choice of targets at random, and
the rule that a buyer seeking less than the firm it can expect to draw in its industry buys one firm
with the chance of what it seeks against that firm's size.
"""
import numpy as np
from core import Merge, Publish, concert_of, ACQUISITION_PREMIUM
from modules.sales import sought_by_buying


class Mergers:
    name = "mergers"
    replaces = ("second_country",)   # that module applies this rule to each country, so only one of them runs
    reads = ()
    supplies = ("merger_volume", "pool_open", "firms_bought")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "merger_volume": ("Merger volume", "rate", "Employees bought in the year, as a part of all employees."),
        'pool_open': ('Reach not yet held', 'share', "Part of the reach of firms acting in concert that firms acting in concert do not yet hold, weighted by concert."),
    }

    def __init__(self, base_rate=0.15, risk_cut=0.99, premium=ACQUISITION_PREMIUM, counterforce=1.0, by_size=True):
        self.by_size = by_size        # True: a firm is drawn as a target with a chance in proportion to its employees; False: each firm with the same chance
        self.base_rate = base_rate    # employees a firm acting with its whole industry seeks each year, as a fraction of its own, when targets are plentiful
        self.risk_cut = risk_cut      # the buyer's risk is multiplied by this after a merger
        self.premium = premium        # what a buyer pays above the target's worth, as a part of it (core.py, ACQUISITION_PREMIUM)
        self.counterforce = counterforce   # how strongly resistance slows mergers
        self.max_targets = 200        # the most firms one buyer can absorb in a year

    def start(self, L):
        return {"merger_volume": 0.0, "pool_open": 1.0}

    def propose(self, L, rng, bought=None):
        K, n, ind, sec = L.cap(), L.n, L.ind, L.sector
        count = len(L)
        c = concert_of(L)                    # the part of its industry with which each firm sets its price
        open_sector = L.shared.get("perm_sector", 0.0)
        open_nation = L.shared.get("perm_nation", 0.0)
        slow = min(1.0, self.counterforce * L.accounts.get("roadblocks", 0.0))
        hyped = L.accounts.get("merger_hype", 1.0)     # takeover "thrives on investors' hype" (another module); 1 without it

        n_ind, n_sec = L.sector_of.size, int(L.sector_of.max()) + 1
        raw_app = np.asarray(L.accounts.get("merger_appetite", 1.0), dtype=float)
        if raw_app.ndim == 0:
            firm_appetite = float(raw_app)
        elif raw_app.size == n_ind:
            firm_appetite = raw_app[ind]
            if "coalition" in L.extra:
                firm_appetite = np.where(L.extra["coalition"] == 1, 1.0, firm_appetite)
        else:
            firm_appetite = np.broadcast_to(raw_app, n_sec)[sec]
        # The employees of firms that act alone are free; those of firms that act in concert are held, each firm in
        # proportion to its concert.
        free_w, held_w = n * (1.0 - c), n * c
        free_i, held_i = np.bincount(ind, free_w, n_ind), np.bincount(ind, held_w, n_ind)
        free_s, held_s = np.bincount(sec, free_w, n_sec), np.bincount(sec, held_w, n_sec)
        free_n, held_n = free_w.sum(), held_w.sum()
        # a barrier that holds the dominant firms of a sector inside their own industry (another module); 0 without it
        barred = np.broadcast_to(np.asarray(L.accounts.get("line_barrier", 0.0), dtype=float), n_sec)
        o_sec = open_sector * (1.0 - barred[sec])
        o_nat = open_nation * (1.0 - barred[sec])
        free = free_i[ind] + o_sec * (free_s[sec] - free_i[ind]) + o_nat * (free_n - free_s[sec])
        held = held_i[ind] + o_sec * (held_s[sec] - held_i[ind]) + o_nat * (held_n - held_s[sec])
        # a free part no larger than rounding of the sums is none, so that rounding never makes a firm a buyer
        part = np.where(free > 1e-12 * (free + held), free / np.maximum(free + held, 1e-300), 0.0)
        # employees that a buyer seeks by purchase in place of jobs it held back for want of sales, as a fraction
        # of its own (another module); 0 without it
        own = sought_by_buying(L)              # each buyer's own part, when each firm holds back for itself
        held_back = L.accounts.get("bought_not_built", 0.0) * (c > 0) if own is None else own
        want = (self.base_rate * c + held_back) * n * part * (1 - slow) * firm_appetite * hyped
        want = want * (1 - L.accounts.get("eruption_stops_buying", 0.0))   # an eruption suspends the buying of firms (another module); 0 without it
        weight = n * c
        pool_open = float((weight * part).sum() / weight.sum()) if weight.sum() > 0 else 0.0

        # Every firm may be bought. Each industry keeps its firms in a list from which a purchase removes the target.
        lists = [list(x) for x in np.split(np.argsort(ind, kind="stable"), np.cumsum(np.bincount(ind, minlength=n_ind))[:-1])]
        sizes = np.array([len(x) for x in lists], dtype=float)
        # what each list offers to a draw: its employees when a firm is drawn by its employees, its firms otherwise
        offer = np.bincount(ind, n, n_ind).astype(float) if self.by_size else sizes.copy()
        weight_of = (lambda t: n[t]) if self.by_size else (lambda t: 1.0)
        # the size of the firm a buyer can expect to draw in its industry: employees per firm, or with draws by
        # employees, the sum of squared employees over employees
        drawn_n = (np.bincount(ind, n * n, n_ind) if self.by_size else np.bincount(ind, n, n_ind)) / np.maximum(
            np.bincount(ind, n, n_ind) if self.by_size else sizes, 1e-300)
        mean_n = np.where(sizes > 0, drawn_n, 0.0)
        taken = np.zeros(count, dtype=bool)        # bought this year
        # bought a firm this year (here, or across the border in second_country), so it is not bought itself
        bought = np.zeros(count, dtype=bool) if bought is None else np.asarray(bought, dtype=bool).copy()

        def draw(a, i, s):
            """One firm drawn for buyer a, or -1: from its industry, its sector or the economy as far as each is open,
            each firm with a chance in proportion to its employees (by_size) or with the same chance. The firm must be
            worth less than the buyer, not yet bought, not a buyer this year, and it is taken with the chance that it
            acts alone (1 less its concert)."""
            if o_sec[a] == 0.0 and o_nat[a] == 0.0:
                j = i
                if not lists[j]:
                    return -1
            else:
                reach = np.where(L.sector_of == s, o_sec[a], o_nat[a])
                reach[i] = 1.0
                w = offer * reach
                total = w.sum()
                if total <= 0:
                    return -1
                j = int(np.searchsorted(np.cumsum(w), rng.random() * total, side="right"))
                j = min(j, n_ind - 1)
                if not lists[j]:
                    return -1
            if self.by_size:
                here = n[lists[j]]
                r = min(int(np.searchsorted(np.cumsum(here), rng.random() * here.sum(), side="right")), len(lists[j]) - 1)
            else:
                r = int(rng.integers(len(lists[j])))
            t = lists[j][r]
            # worth less than the buyer by more than rounding, so that firms of equal worth never buy each other
            if t == a or taken[t] or bought[t] or K[t] >= K[a] * (1.0 - 1e-9) or rng.random() >= 1.0 - c[t]:
                return -1
            lists[j][r] = lists[j][-1]
            lists[j].pop()
            sizes[j] -= 1
            offer[j] -= weight_of(t)
            return t

        buyers, targets, acquired = [], [], 0.0
        for a in rng.permutation(np.flatnonzero(want > 0)):
            if taken[a]:
                continue
            i, s = ind[a], sec[a]
            got = 0.0
            if want[a] < mean_n[i]:
                # A buyer that seeks less than an average firm of its industry buys one firm with the chance of what it
                # seeks against that average, so that what it buys is what it seeks on average.
                if rng.random() < want[a] / mean_n[i]:
                    t = draw(a, i, s)
                    if t >= 0:
                        taken[t] = True; bought[a] = True
                        buyers.append(a); targets.append(t); got = n[t]
            else:
                for _ in range(self.max_targets):
                    if got >= want[a]:
                        break
                    t = draw(a, i, s)
                    if t < 0:
                        continue
                    if got + n[t] > want[a] and rng.random() > (want[a] - got) / n[t]:
                        lists[ind[t]].append(t); sizes[ind[t]] += 1; offer[ind[t]] += weight_of(t)       # put back the firm it did not take
                        break
                    taken[t] = True; bought[a] = True
                    buyers.append(a); targets.append(t)
                    got += n[t]
            acquired += got
        volume = acquired / n.sum()
        changes = [Publish("merger_volume", volume, self.name),
                   # the part of the reach of the firms that act in concert that is still free, weighted by their concert
                   Publish("pool_open", pool_open, self.name)]
        changes.append(bought_record([(buyers, targets)], self.name))
        if targets:
            changes.append(Merge(np.array(buyers), np.array(targets), self.name, self.risk_cut, self.premium))
        return changes


def bought_record(pairs, source):
    """Which firms were bought in the year and by whom, published every year as `firms_bought`. It has two
    rows: the buyers, then the firms they bought, as positions in the list of firms at the start of the
    year. `pairs` holds the buyers and targets of each Merge the module proposes."""
    buyers = np.concatenate([np.asarray(b, dtype=np.int64) for b, _ in pairs] + [np.zeros(0, np.int64)])
    targets = np.concatenate([np.asarray(t, dtype=np.int64) for _, t in pairs] + [np.zeros(0, np.int64)])
    return Publish("firms_bought", np.vstack([buyers, targets]), source)
