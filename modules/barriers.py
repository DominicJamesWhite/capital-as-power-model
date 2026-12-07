"""Module 25: specific barriers won by resistance.

THE RULE IN PLAIN WORDS

Without this module the model holds one number for all roadblocks against mergers. This module
turns that number into barriers against particular groups. A barrier here is a ban that keeps
the dominant firms (the 100 largest) of one sector inside their own industry. The module keeps
one barrier for each sector, a number between 0 and 1.

  1. The record of what was bought. Each year the merger module publishes which firms were
     bought and by whom (`firms_bought`). The module reads it the next year. For each buyer it
     keeps the part of its employees that it bought in each industry other than its own.
     These parts are the firm's outside holdings. A bought firm brings its employees in its own
     industry, and passes on any outside holdings it had itself. Sizes are those at the start
     of the year of the purchase. A firm that closed under the failure module was not bought,
     so it adds to nobody's holdings. The module gives every firm a number, so that it can
     find a buyer again a year later and drop the record of a firm that was bought or closed.
  2. What raises a barrier. The counter-force is the level of roadblocks plus a part of the
     level of popular resistance, and never more than 1. With `targeted` on, barriers arise
     only where the literature places them:
       - in finance (`NAICS 52`), when banks build non-financial (outside-sector) holdings
         above `outside_floor` of the sector's employees toward `sector_exposure` (0.15,
         matching the 15 per cent cap of the 1995 Brodet Report; Glass-Steagall Act of 1933);
       - in information and telecommunications (`NAICS 51`, named in Nitzan 2001 as triggering
         regulatory intervention on approaching "antitrust thresholds"), when sector employee
         concentration crosses `antitrust_hhi` (0.18, the US Department of Justice and Federal
         Trade Commission "highly concentrated" merger guideline) and outside-industry holdings
         rise from `outside_floor` to `sector_exposure` of the sector's employees;
       - in holding-company or economy-straddling conglomerates of any sector whose
         outside-sector holdings cross an economy-wide stranglehold (`stranglehold_floor`,
         0.02, to `stranglehold_full`, 0.06, of all employees; South African holding groups
         and Japanese Zaibatsu).
     With `targeted` off, exposure is all outside holdings of the sector's firms divided by
     `full_exposure` times all employees. Each year the barrier of a sector rises by
     `raise_rate` times the counter-force times the exposure. A sector whose firms never left
     their industries, or whose outside holdings have been divested back below the floor, gets
     no further rise.
  3. What a barrier does to buying. The merger module sees how open the sector boundary and
     the national boundary are for a buyer based in the sector. It multiplies both by one
     minus the barrier. Buying inside the buyer's own industry is not affected.
  4. Forced sales. While the barrier of a sector is above a threshold, each dominant firm
     based in the sector must sell a fixed part of each of its outside holdings every year.
     When that part would be smaller than the average firm, the firm sells the whole
     holding. A holding that is itself smaller than the average firm is not sold, and with
     `viable_rump` on, divestitures also leave the selling parent with at least the employees
     of an average firm (with `viable_rump` off, forced sales stop at `max_sold` of the seller's
     employees). Each sold holding becomes a new firm in the industry where it was bought. The new firm takes
     the seller's earnings per employee, price, hype and risk. So the sale changes who holds
     the employees and does not change total capitalization. Dominant firms under no barrier
     are free to buy the new firms again.
     The new firm's owners pay the seller for the part sold, in the year of the sale: its part
     of the seller's worth at the start of the year, by employees, times one plus the premium
     paid in acquisitions (`premium`; core.py, ACQUISITION_PREMIUM). They pay 0.83 of it with
     money they put in, out of the money owners have, and give the seller shares of the new firm
     for the rest (`stock`), as US buyers of subsidiaries do (core.py, SUBSIDIARY_STOCK_PART). The
     core books the money as a sale and the shares as an exchange of ownership. The new firm takes the
     part of the seller's debt, and of its interest, that goes with the employees it takes, and
     the seller keeps the rest.
  5. How large firms win a barrier back. With `targeted` on, firms boxed inside a barred
     sector press to have the prohibition relaxed as they exhaust targets in their home
     industries and act in concert with government agencies during breadth drives: once
     outside exposure falls back (`1 - exposure`), each year a barrier falls by `reclaim_rate`
     times `1 - exposure` times the larger of the economy-wide boundary push and the sector's
     own deregulation push (the larger of home-industry reach need and sector concert, times
     breadth commitment `1 - 0.3 * stagflation_intensity`), plus `wear_rate` times `push`
     times the barrier. Once forced sales have pared outside holdings back below the floor,
     deregulation brings the barrier back down below `sell_above` and to 0. With `targeted`
     off, each barrier falls only by `wear_rate * push * barrier`. A barrier does not fade
     without corporate push.
  6. The bargain. Dominant capital accepts forced sales in return for easier buying
     elsewhere. The module counts forced sales as a part of the employees of dominant capital.
     It publishes a running level of these sales, times a rate and never more than 1, as the
     bargain. The boundary contest module lowers its hold on the next boundary in that
     proportion. Module 9 does not read the bargain.
  7. Readouts. The module publishes:
       - the barrier of each sector
       - the average barrier as dominant capital meets it
       - the highest barrier, and the lowest among sectors that have a dominant firm
       - the number of sectors under forced sale
       - the part of dominant capital's employees in outside holdings
       - the year's forced sales as a part of all employees
       - the bargain

Everything comes from inside the model. Roadblocks rise with the number of mergers. Popular
resistance rises with inflation and unemployment. The push rises as fewer firms are left to buy.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 15, "Three transformations". Amalgamation (growth by
    buying other firms) "is restricted by the ability of broader state institutions to
    quickly accommodate the new corporate formations", and "as amalgamation builds up
    momentum, it also generates higher and higher roadblocks, contradictions and
    counter-forces". Part 2 is based on this: the barrier grows out of the roadblocks that
    mergers themselves raise.
  - The footnote to that sentence. "The 1933 Glass-Steagall Act, for instance, barred US banks
    from making industrial investments, a prohibition that only recently has been relaxed.
    Similar transformational effects were brought on by the post-war dismantling of the
    Japanese Zaibatsu, by the 1990s unbundling of South African holding groups and the
    divestment of Israeli banks of their 'non-financial' holdings". Part 3 is the ban in the
    first sentence. Part 4 is the dismantling, unbundling and divestment in the second. The
    words "only recently has been relaxed" are the reason for part 5.
  - Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), conclusion. "The more
    immediate barrier on further global amalgamation will likely be regulatory or financial.
    In many sectors global amalgamation is approaching 'antitrust thresholds' as they are now
    called, and in some of them ... it has already triggered regulatory intervention." The
    barrier is specific to a sector, and how far amalgamation has gone there triggers it.
    This is the reason for the exposure in part 2.
  - Nitzan and Bichler, "Going Global: Differential Accumulation and the Great U-turn in South
    Africa and Israel" (2001). Mergers are "inherently limited
    ... by societal and technological barriers on corporate concentration". In the new South
    Africa, "dominant capital accepts the need to unbundle its oligopolistic 'stranglehold'
    over the economy (selling parts of it to black entrepreneurs, including the unions) in
    return for gradual capital decontrols and the ability to diversify abroad". Anglo
    American "began to disentangle its complicated cross-ownership ties, divesting some of
    its holdings". The pact was made with the African National Congress and the unions. This
    is the reason popular resistance adds to the counter-force in part 2, and the reason for
    the new firms of part 4 and the bargain of part 6.
  - Bichler and Nitzan, The Global Political Economy of Israel (2002), chapter 6, on the Brodet
    Report of 1995. The banks were to "reduce their holdings in any 'real' company to 20 per
    cent or less". "The great octopus of domestic assets had to be first chopped down into
    vendible units." The committee "said nothing on how to prevent the divested companies
    from being re-amalgamated into different groupings", and its solutions "could be easily
    circumvented". "The real purpose of the report was never to lower concentration, but to
    change its nature." For this reason part 4 leaves the sold firms free to be bought again.
  - Capital as Power, chapter 15, "Breaking the envelope". The book's envelope is a boundary
    around an industry, a sector or a country. "Amalgamation is simply too important to give
    up." The same section says that the de-conglomeration of the global wave "is bound to
    become exhausted, pushing dominant capital back toward conglomeration". Part 5 is based
    on these: the push that opens boundaries also wears barriers down.
  - Chapter 13 treats corporations and government agencies as parts of one mode of power. So a
    barrier is not an act of a government against business. It is the form a counter-force
    takes inside the same order, and dominant capital wears it down from inside that order.

RULES MADE FOR THIS MODEL

The literature names the barriers, says that amalgamation generates them, and says that they
were relaxed or circumvented. It gives no rule for which group a barrier falls on, how fast it
rises or how it is worn down, and it gives no rates. The form of every part and every number
is this model's own choice. Two choices matter most:

  - The book says that the population is "impartial to breadth". The rule still lets popular
    resistance add to the counter-force, because of the South African pact. The setting for
    this can be set to zero.
  - The footnote speaks of banks and of holding groups. The rule applies one barrier to all
    the dominant firms based in a sector.

WHAT IS MISSING

  - A barrier stops the firms based in a sector from buying outside their industry. It does
    not stop outsiders from buying into the sector, although the separation of banking from
    industry worked in both directions.
  - An occupying power dismantled the Zaibatsu, and the rule has no place for one.
  - The Brodet Report made room for foreign buyers, and the model has one country.
  - The new owners of a sold firm are owners as a class, not particular owners. They put in all
    the money: the new firm borrows nothing for its price.
"""
import numpy as np
from core import (Scale, Found, Publish, Transfer, Exchange, OWNERS,
                  ACQUISITION_PREMIUM, SUBSIDIARY_STOCK_PART, concert_of, acts_in_concert)
from modules.failure import DEBT, INTEREST, WORTH_BEFORE, CORP_NET_CASH, HAS_BANK, LENDER_CUT
from modules.sales import UNCOVERED, PLANT_LENT, PRICE_LENT, MONEY, SALES_BANK_LENT
from modules.capacity import PLANT, SPLIT
from modules.costcutting import CUT
from modules.sales import PARTS
from modules.wants import HOLD as WANTS_HOLD

ID = "barrier_firm_number"     # a number for each firm that lets the module see which firms disappeared


class Barriers:
    name = "barriers"
    reads = ("pressure", "roadblocks", "resistance", "stagflation_intensity", "antitrust_decree_firm")
    optional_reads = ("stagflation_intensity", "antitrust_decree_firm")
    supplies = ("line_barrier", "barrier_bargain", "barrier_level", "barrier_highest", "barrier_lowest", "barrier_sectors_selling",
                "barrier_outside_part", "barrier_sales")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "barrier_bargain": ("Bargain", "index", "How much the top 100 give up of their hold on the next boundary in return for forced sales: a running level of forced sales, times a rate."),
        "barrier_level": ("Average barrier", "index", "Average barrier as the top 100 meet it."),
        "barrier_highest": ("Highest barrier", "index", ""),
        "barrier_lowest": ("Lowest barrier", "index", "Lowest barrier among sectors that have a top 100 firm."),
        "barrier_sectors_selling": ("Sectors under forced sale", "number", ""),
        'barrier_outside_part': ('Top 100 employees in outside holdings', 'share', "Part of the top 100's employees in outside holdings."),
        'barrier_sales': ('Forced sales', 'rate', "The year's forced sales as a part of all employees."),
    }

    def __init__(self, raise_rate=0.3, full_exposure=0.01, popular_part=0.5, wear_rate=0.05, sell_above=0.5,
                 sell_part=0.25, bargain_rate=1.0, bargain_keep=0.8, top=100, premium=ACQUISITION_PREMIUM,
                 stock=SUBSIDIARY_STOCK_PART, max_sold=0.9, viable_rump=True,
                 targeted=True, antitrust_hhi=0.18, sector_exposure=0.15, outside_floor=0.02,
                 stranglehold_floor=0.02, stranglehold_full=0.06, reclaim_rate=0.15,
                 start_finance_barrier=0.0):
        self.start_finance_barrier = start_finance_barrier  # opening regulatory barrier on cross-sector holdings in finance (such as the Glass-Steagall Act in 1950)
        self.stock = stock                # the part of the price paid in shares of the new firm (core.py, SUBSIDIARY_STOCK_PART)
        self.premium = premium            # what the new owners pay above the worth of the part sold, as a part of it (core.py)
        self.raise_rate = raise_rate      # yearly rise of a barrier at full counter-force and full exposure
        self.full_exposure = full_exposure   # legacy (`targeted` off): a sector's exposure is complete when outside holdings reach this part of all employees
        self.popular_part = popular_part  # how much of popular resistance counts toward the counter-force beside roadblocks; 0 leaves roadblocks alone
        self.wear_rate = wear_rate        # part of a barrier that dominant capital wears away in a year at full push
        self.sell_above = sell_above      # height of a barrier above which the sector's dominant firms must sell outside holdings
        self.sell_part = sell_part        # part of each outside holding sold in a year of forced sale
        self.bargain_rate = bargain_rate  # fall in the hold on the next boundary per unit of forced sales, as a part of dominant capital's employees
        self.bargain_keep = bargain_keep  # part of the running level of forced sales that carries over to the next year
        self.max_sold = max_sold          # largest fraction of a seller's employees divested in one year when viable_rump is False (no source)
        self.viable_rump = viable_rump    # True: stop divesting only when another viable spin-off would leave the seller smaller than an average firm; False: cap at max_sold
        self.targeted = targeted          # True: barriers arise only in finance, information/telecom above antitrust_hhi, or cross-sector strangleholds, and relax via reclaim_rate; False: legacy rule
        self.antitrust_hhi = antitrust_hhi  # 0.18: US DOJ/FTC Horizontal Merger Guidelines §1.5 "highly concentrated" threshold (1,800 HHI; Nitzan 2001 "antitrust thresholds")
        self.sector_exposure = sector_exposure  # 0.15: outside-holding share of sector employees at full exposure (Brodet Report 1995: 15% cap on banks' real holdings)
        self.outside_floor = outside_floor      # 0.02: de minimis outside-holding share of sector employees below which residual holdings raise no barrier
        self.stranglehold_floor = stranglehold_floor  # 0.02: cross-sector outside holdings as a share of all employees before economy-wide stranglehold exposure begins
        self.stranglehold_full = stranglehold_full    # 0.06: cross-sector outside holdings as a share of all employees at full stranglehold exposure
        self.reclaim_rate = reclaim_rate        # yearly linear barrier rollback at full deregulation push (this model's own choice)
        self.top = top
        self.barrier = None               # one barrier per sector
        self.outside = {}                 # firm number -> the part of the firm's employees bought in each industry other than its own
        self.sold_level = 0.0             # running level of forced sales, as a part of dominant capital's employees
        self.next_number = 1
        self.prev = None                  # last year's firms, to read the merger module's record of who bought whom

    # ------------------------------------------------------------------ start

    def start(self, L):
        L.add_attribute(ID, np.arange(1, len(L) + 1, dtype=float), -1.0)   # a new firm carries -1 until it is numbered
        self.next_number = len(L) + 1
        n_sec = int(L.sector_of.max()) + 1
        self.barrier = np.zeros(n_sec)
        if self.start_finance_barrier > 0.0:
            from industries import finance_industries
            fin_ind = finance_industries(L)
            if fin_ind.any():
                self.barrier[np.unique(L.sector_of[fin_ind])] = float(np.clip(self.start_finance_barrier, 0.0, 1.0))
        return {"line_barrier": self.barrier.copy(), "barrier_bargain": 0.0,
                "barrier_level": float(self.barrier.mean()),
                "barrier_highest": float(self.barrier.max()), "barrier_lowest": float(self.barrier.min()),
                "barrier_sectors_selling": float((self.barrier > self.sell_above).sum()),
                "barrier_outside_part": 0.0, "barrier_sales": 0.0}

    # ------------------------------------------------------------------ part 1: what each buyer bought

    def update_record(self, L, numbers):
        """Add last year's purchases to each buyer's outside holdings. The merger module's record says which
        firms were bought and by whom, as positions in last year's list of firms. A firm that closed is not in it."""
        P = self.prev
        if P is None:
            return
        where = np.full(self.next_number, -1, dtype=np.int64)
        where[numbers.astype(np.int64)] = np.arange(len(L))
        # who bought whom last year (the merger module); nothing without it
        record = np.asarray(L.accounts.get("firms_bought", np.zeros((2, 0))), dtype=np.int64)
        if record.size:
            buyers, targets = record
            ub, row = np.unique(buyers, return_inverse=True)
            got = np.zeros((ub.size, L.sector_of.size))                        # employees each buyer took over, by industry
            for k, t in enumerate(targets):
                parts = self.outside.get(int(P["numbers"][t]))                  # a bought firm's own outside holdings
                if parts is not None:
                    got[row[k]] += P["n"][t] * parts                           # go to its buyer
                    got[row[k], P["ind"][t]] += P["n"][t] * (1.0 - parts.sum())
                else:
                    got[row[k], P["ind"][t]] += P["n"][t]
            for r, b in enumerate(ub):
                number = int(P["numbers"][b])
                if where[number] < 0:
                    continue                                                    # the buyer closed in the same year
                before = P["n"][b]                                              # its employees before the year's buying
                old = self.outside.get(number)
                held = got[r] + (0.0 if old is None else old * before)          # employees held in each industry
                held[P["ind"][b]] = 0.0                                         # buying in the home industry is not an outside holding
                if old is None and held.sum() <= 0:
                    continue
                self.outside[number] = held / (before + got[r].sum())
        # A firm that was bought or closed leaves the record. A bought firm's holdings went to its buyer above.
        self.outside = {k: v for k, v in self.outside.items() if where[int(k)] >= 0}

    # ------------------------------------------------------------------ the yearly step

    def propose(self, L, rng):
        A = L.accounts
        count, n_ind, n_sec = len(L), L.sector_of.size, int(L.sector_of.max()) + 1
        changes = []

        # Number the firms that were founded last year.
        numbers = L.extra[ID].copy()
        fresh = np.flatnonzero(numbers < 0)
        if fresh.size:
            given = self.next_number + np.arange(fresh.size, dtype=float)
            numbers[fresh] = given
            factor = np.ones(count)
            factor[fresh] = -given                                             # -1 times -number gives the number
            changes.append(Scale(ID, factor, self.name))
            self.next_number += fresh.size

        self.update_record(L, numbers)                                          # part 1

        # The firms a barrier binds: every firm that holds parts outside its own line, through the firms it bought, and
        # is worth something to sell from. A law that bars holdings outside a line binds whoever holds them; no firm is
        # bound because of its rank.
        K = L.cap()
        holds_outside = np.isin(numbers, np.fromiter(self.outside.keys(), dtype=float, count=len(self.outside)))
        top = np.flatnonzero(holds_outside & (K > 0))
        dominant = np.zeros(count, dtype=bool)
        dominant[top] = True
        sec_top, n_top = L.sector[top], L.n[top]
        held = n_top.sum()
        out_part = np.array([self.outside[k].sum() if k in self.outside else 0.0 for k in numbers[top]])

        # Part 4: forced sales, under the barrier in force at the start of the year.
        decree_id = int(A.get("antitrust_decree_firm", -1))
        at_nums = L.extra.get("antitrust_firm_number")
        under_decree = (np.asarray(at_nums, dtype=np.int64) == decree_id) if (decree_id >= 0 and at_nums is not None) else None
        in_force = self.barrier
        factor = np.ones(count)
        new_n, new_ind, new_from = [], [], []
        smallest = L.n.mean() if count else 0.0                                  # a sold holding below the size of an average firm stays where it is
        for pos, number, s in zip(top, numbers[top], sec_top):
            if (under_decree is not None and under_decree[pos]) or in_force[s] <= self.sell_above or number not in self.outside:
                continue
            parts = self.outside[number]
            sold_total = 0.0
            for j in np.argsort(parts)[::-1]:                                  # largest outside holding first
                if parts[j] * L.n[pos] < smallest or parts[j] <= 0:
                    break                                                      # too small to make a firm
                if not self.viable_rump and sold_total + parts[j] > self.max_sold:
                    break                                                      # legacy cap on the part sold
                sold = self.sell_part * parts[j]
                if sold * L.n[pos] < smallest:
                    sold = parts[j]                                            # a small holding is sold whole
                if self.viable_rump and (1.0 - sold_total - sold) * L.n[pos] < smallest:
                    room_left = (1.0 - sold_total) - smallest / max(L.n[pos], 1e-300)
                    if room_left * L.n[pos] < smallest:
                        break                                                  # another viable spin-off would leave the seller below smallest
                    sold = room_left
                new_n.append(sold * L.n[pos]); new_ind.append(j); new_from.append(pos)
                parts[j] -= sold
                sold_total += sold
            if sold_total > 0:
                factor[pos] = 1 - sold_total
                self.outside[number] = parts / (1 - sold_total)
        sales = float(np.sum(new_n))
        if new_n:
            src = np.array(new_from)
            changes.append(Scale("employees", factor, self.name))
            # A sold holding keeps every component of the firm that sold it: markup, other income and named
            # costs. So its price is the seller's. The core (the part of the code in core.py that keeps the list
            # of firms and does the bookkeeping) works it out. The core starts the components that record
            # transfers at 0, because the seller paid and received the year's transfers.
            # With the capacity module on, the holding takes its part of the seller's equipment: a forced sale
            # moves equipment from one owner to another and builds none.
            extra = None
            if PLANT in L.extra:
                extra = {}
                # the equipment for jobs and for cost cuts, last year's orders of each, the equipment for this year's cut, and,
                # with the sales module's account firm by firm, the payout and the unpaid part of each order
                for name in SPLIT + tuple(x for x in (CUT,) + PARTS if x in L.extra):
                    changes.append(Scale(name, factor, self.name))
                    extra[name] = L.extra[name][src] * np.array(new_n) / L.n[src]
            if HAS_BANK in L.extra or LENDER_CUT in L.extra:
                extra = {} if extra is None else extra
                for name in (HAS_BANK, LENDER_CUT):
                    if name in L.extra:
                        extra[name] = L.extra[name][src].copy()
            if WANTS_HOLD in L.extra and self.viable_rump:
                extra = {} if extra is None else extra
                changes.append(Scale(WANTS_HOLD, factor, self.name))
                extra[WANTS_HOLD] = np.maximum(L.extra[WANTS_HOLD][src] * np.array(new_n) / L.n[src], 1e-12)
            # The new firm takes the debt, the interest, the working money and last year's loans that go with its
            # employees (failure and sales modules), and its part of the seller's worth a year before.
            part = np.array(new_n) / L.n[src]
            split = tuple(x for x in (DEBT, INTEREST, WORTH_BEFORE, UNCOVERED, PLANT_LENT, PRICE_LENT,
                                      MONEY, SALES_BANK_LENT, CORP_NET_CASH) if x in L.extra)
            changes.append(Found(np.array(new_n), None, L.h[src].copy(), L.d[src].copy(),
                                 np.array(new_ind, dtype=int), self.name, extra=extra,
                                 components=L.components_of(src), parent=src, part=part, split=split))
            # The new firm's owners pay the seller its part of the seller's worth, with the premium.
            price = np.zeros(count)
            np.add.at(price, src, part * K[src] * (1.0 + self.premium))
            # They pay a part in cash and the rest in shares of the new firms, as US buyers pay for subsidiaries (core.py)
            label = "parts of firms sold under a barrier"
            changes.append(Transfer(label, payer=OWNERS, receiver=price, source=self.name,
                                    amount=float(price.sum()) * (1.0 - self.stock), sale=True, of_firms=price))
            if self.stock > 0:
                changes.append(Exchange(label, payer=OWNERS, receiver=price, source=self.name,
                                        value=float(price.sum()) * self.stock, of_firms=price))

        # Part 2: the counter-force and each sector's exposure raise its barrier.
        counter = min(1.0, A["roadblocks"] + self.popular_part * A["resistance"])
        held_s = np.bincount(sec_top, n_top, n_sec)
        out_s = np.bincount(sec_top, n_top * out_part, n_sec)
        push = float(np.clip(A.get("boundary_push", A["pressure"]), 0.0, 1.0))
        if self.targeted:
            n_now = L.n * factor
            n_s = np.bincount(L.sector, n_now, n_sec)
            out_now = np.array([self.outside[k].sum() if k in self.outside else 0.0 for k in numbers[top]])
            cross_now = np.array([self.outside[k][L.sector_of != s].sum() if k in self.outside else 0.0
                                  for k, s in zip(numbers[top], sec_top)])
            out_s_now = np.bincount(sec_top, n_now[top] * out_now, n_sec)
            cross_s_now = np.bincount(sec_top, n_now[top] * cross_now, n_sec)
            hhi_s = np.bincount(L.sector, n_now * n_now, n_sec) / np.maximum(n_s * n_s, 1e-300)
            tab = getattr(L, "industries", None)
            is_fin = (np.bincount(L.sector_of, tab.finance.astype(int), n_sec) > 0
                      if tab is not None and hasattr(tab, "finance")
                      else np.zeros(n_sec, dtype=bool))
            is_info = (np.bincount(L.sector_of, tab.matching("51").astype(int), n_sec) > 0
                       if tab is not None and hasattr(tab, "matching")
                       else np.ones(n_sec, dtype=bool))
            span = max(self.sector_exposure - self.outside_floor, 1e-12)
            fin_exp = np.clip((cross_s_now / np.maximum(n_s, 1e-300) - self.outside_floor) / span, 0.0, 1.0)
            anti_exp = np.where(is_info & (hhi_s >= self.antitrust_hhi),
                                np.clip((out_s_now / np.maximum(n_s, 1e-300) - self.outside_floor) / span, 0.0, 1.0), 0.0)
            econ_cross = cross_s_now / max(float(n_now.sum()), 1e-300)
            str_span = max(self.stranglehold_full - self.stranglehold_floor, 1e-12)
            strangle_exp = np.clip((econ_cross - self.stranglehold_floor) / str_span, 0.0, 1.0)
            exposure = np.where(is_fin, np.maximum(fin_exp, strangle_exp), np.maximum(anti_exp, strangle_exp))
            # Part 5: trapped sectors press to relax barriers as home-industry reach fills during breadth drives.
            c_firm = concert_of(L)
            in_body = acts_in_concert(L).astype(float)
            body_s = np.bincount(L.sector, n_now * in_body, n_sec) / np.maximum(n_s, 1e-300)
            conc_s = np.bincount(L.sector, n_now * c_firm, n_sec) / np.maximum(n_s, 1e-300)
            sec_need = np.clip((body_s - 0.5) / 0.5, 0.0, 1.0)
            commitment = 1.0 - 0.3 * float(np.clip(A.get("stagflation_intensity", 0.0), 0.0, 1.0))
            reclaim = np.maximum(push, np.maximum(sec_need, conc_s) * commitment)
            self.barrier = np.clip(self.barrier + self.raise_rate * counter * exposure
                                   - self.reclaim_rate * reclaim * (1.0 - exposure) - self.wear_rate * push * self.barrier, 0.0, 1.0)
        else:
            exposure = np.minimum(1.0, out_s / (self.full_exposure * L.n.sum()))
            # Part 5: the push of dominant capital wears every barrier down.
            self.barrier = np.clip(self.barrier + self.raise_rate * counter * exposure
                                   - self.wear_rate * push * self.barrier, 0.0, 1.0)

        # Part 6: the bargain.
        sold_before = self.sold_level
        self.sold_level = self.bargain_keep * sold_before + (sales / held if held > 0 else 0.0)
        bargain = float(min(1.0, self.bargain_rate * self.sold_level))

        # Remember this year's firms for next year's record: their numbers, industries, and employees after forced sales.
        self.prev = {"numbers": numbers.astype(np.int64), "n": L.n * factor, "ind": L.ind.copy()}
        self._step_plan = ({"src": np.array(new_from, dtype=int), "new_n": np.array(new_n, dtype=float),
                            "held": held, "sold_before": sold_before, "factor": factor.copy()}
                           if new_n else None)

        # Part 7: readouts.
        out = {"line_barrier": self.barrier.copy(),
               "barrier_bargain": bargain,
               "barrier_level": float((self.barrier * held_s).sum() / held) if held > 0 else 0.0,
               "barrier_highest": float(self.barrier.max()),
               "barrier_lowest": float(self.barrier[held_s > 0].min()) if held > 0 else 0.0,
               "barrier_sectors_selling": float((self.barrier > self.sell_above).sum()),
               "barrier_outside_part": float((n_top * out_part).sum() / held) if held > 0 else 0.0,
               "barrier_sales": sales / L.n.sum()}
        return changes + [Publish(k, v, self.name) for k, v in out.items()]

    def drop_closing(self, L, changes, closing):
        """When a parent firm closes in the same year, its forced spin-offs are dropped by the core; keep `sold_level`,
        `barrier_bargain` and `prev` aligned with the spin-offs actually made."""
        plan, self._step_plan = self._step_plan, None
        if plan is None or not closing[plan["src"]].any():
            return changes
        keep = ~closing[plan["src"]]
        sales = float(plan["new_n"][keep].sum())
        held = plan["held"]
        self.sold_level = self.bargain_keep * plan["sold_before"] + (sales / held if held > 0 else 0.0)
        bargain = float(min(1.0, self.bargain_rate * self.sold_level))
        self.prev["n"] = L.n * np.where(closing, 1.0, plan["factor"])
        return [Publish("barrier_bargain", bargain, self.name)
                if isinstance(c, Publish) and c.source == self.name and c.key == "barrier_bargain" else c
                for c in changes]
