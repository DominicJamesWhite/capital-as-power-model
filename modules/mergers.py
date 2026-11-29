"""Module 4: mergers and acquisitions (Capital as Power, chapters 14 and 15).

It can run in place of module 35 (second_country.py), which applies this rule to each of two
countries and runs by default.

Firms in dominant capital acquire firms they can reach. A firm can reach targets in its own
industry, and targets in its sector and in the rest of the nation to the extent that those
boundaries are open. The volume acquired falls as dominant capital comes to hold most of what
it can reach, so a merger wave inside closed boundaries runs out by itself.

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

With no source in the book: the base rate, the fall in risk, and the choice of targets at random.
"""
import numpy as np
from core import Merge, Publish, in_group, ACQUISITION_PREMIUM
from modules.sales import sought_by_buying


class Mergers:
    name = "mergers"
    replaces = ("second_country",)   # that module applies this rule to each country, so only one of them runs
    reads = ()
    supplies = ("merger_volume", "pool_open", "firms_bought")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "merger_volume": ("Merger volume", "rate", "Employees bought by the top 100 in the year, as a part of all employees."),
        'pool_open': ('Reach not yet held', 'share', "Part of the top 100's reach that it does not yet hold."),
    }

    def __init__(self, base_rate=0.15, risk_cut=0.99, premium=ACQUISITION_PREMIUM, counterforce=1.0, top=100):
        self.base_rate = base_rate    # employees a buyer seeks each year, as a fraction of its own, when targets are plentiful
        self.risk_cut = risk_cut      # the buyer's risk is multiplied by this after a merger
        self.premium = premium        # what a buyer pays above the target's worth, as a part of it (core.py, ACQUISITION_PREMIUM)
        self.counterforce = counterforce   # how strongly resistance slows mergers
        self.top = top
        self.max_targets = 200        # the most firms one buyer can absorb in a year

    def start(self, L):
        return {"merger_volume": 0.0, "pool_open": 1.0}

    def propose(self, L, rng):
        K, n, ind, sec = L.cap(), L.n, L.ind, L.sector
        count = len(L)
        top = in_group(L, self.top)          # None except in a test of which firms the rules treat as dominant (core.py)
        top = np.argsort(K)[::-1][:self.top] if top is None else top
        dominant = np.zeros(count, dtype=bool)
        dominant[top] = True
        open_sector = L.shared.get("perm_sector", 0.0)
        open_nation = L.shared.get("perm_nation", 0.0)
        slow = min(1.0, self.counterforce * L.accounts.get("roadblocks", 0.0))
        hyped = L.accounts.get("merger_hype", 1.0)     # takeover "thrives on investors' hype" (another module); 1 without it

        n_ind, n_sec = L.sector_of.size, int(L.sector_of.max()) + 1
        appetite = np.broadcast_to(np.asarray(L.accounts.get("merger_appetite", 1.0), dtype=float), n_sec)
        free_i = np.bincount(ind[~dominant], n[~dominant], n_ind)
        held_i = np.bincount(ind[dominant], n[dominant], n_ind)
        free_s = np.bincount(sec[~dominant], n[~dominant], n_sec)
        held_s = np.bincount(sec[dominant], n[dominant], n_sec)
        free_n, held_n = n[~dominant].sum(), n[dominant].sum()

        # Free firms of each industry, in random order, so that a target can be drawn quickly.
        free_pos = rng.permutation(np.flatnonzero(~dominant))
        free_pos = free_pos[np.argsort(ind[free_pos], kind="stable")]
        left = np.bincount(ind[free_pos], minlength=n_ind).astype(float)   # free firms left per industry
        nxt = np.concatenate([[0], np.cumsum(left)[:-1]]).astype(int)      # next free firm per industry

        buyers, targets, acquired = [], [], 0.0
        open_sum = weight_sum = 0.0
        # a barrier that holds the dominant firms of a sector inside their own industry (another module); 0 without it
        barred = np.broadcast_to(np.asarray(L.accounts.get("line_barrier", 0.0), dtype=float), n_sec)
        # employees that a buyer seeks by purchase in place of jobs it held back for want of sales, as a
        # fraction of its own (another module); 0 without it
        own = sought_by_buying(L)              # each buyer's own part, when each firm holds back for itself
        seek = self.base_rate + (L.accounts.get("bought_not_built", 0.0) if own is None else own)
        open_sector_all, open_nation_all = open_sector, open_nation
        for a in rng.permutation(top):
            i, s = ind[a], sec[a]
            open_sector, open_nation = open_sector_all * (1.0 - barred[s]), open_nation_all * (1.0 - barred[s])
            free = free_i[i] + open_sector * (free_s[s] - free_i[i]) + open_nation * (free_n - free_s[s])
            held = held_i[i] + open_sector * (held_s[s] - held_i[i]) + open_nation * (held_n - held_s[s])
            if free <= 0:
                weight_sum += n[a]
                continue
            open_sum += n[a] * free / (free + held); weight_sum += n[a]
            want = (seek if np.ndim(seek) == 0 else seek[a]) * n[a] * free / (free + held) * (1 - slow)
            want = want * appetite[s]      # a coalition's appetite for buying (another module); 1 without it
            want = want * hyped
            want = want * (1 - L.accounts.get("eruption_stops_buying", 0.0))   # an eruption suspends the buying of firms (another module); 0 without it
            reach = np.where(L.sector_of == s, open_sector, open_nation)   # openness toward each industry
            reach[i] = 1.0
            got = 0.0
            for _ in range(self.max_targets):
                w = left * reach
                total = w.sum()
                if got >= want or total <= 0:
                    break
                j = int(np.searchsorted(np.cumsum(w), rng.random() * total, side="right"))
                t = free_pos[nxt[j]]
                if got + n[t] > want and rng.random() > (want - got) / n[t]:
                    break
                nxt[j] += 1; left[j] -= 1
                buyers.append(a); targets.append(t)
                got += n[t]
            acquired += got
        volume = acquired / n.sum()
        changes = [Publish("merger_volume", volume, self.name),
                   # the part of dominant capital's reach that it does not yet hold
                   Publish("pool_open", open_sum / weight_sum if weight_sum else 0.0, self.name)]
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
