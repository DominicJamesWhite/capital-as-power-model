"""Module 3: green-field growth (Capital as Power, chapters 14 and 15).

Firms hire at the rates that the sabotage module supplies for their industry: one rate for
the firms that set their price together (members of their industry's body, core.acts_in_concert)
and one for the rest. Part of the hiring by small firms goes to newly founded
firms, each much smaller than the average, and less of it where a protection or an owner of
nature bars entry to the industry. The average size of a firm therefore falls as the economy grows.

Firms that act together through a body do not bar the founding of new firms (setting
entry_by_bodies, off). The book: capitalism is subject to "the inability of business enterprise to
control the overall number of independent capitalists on the scene" (chapter 15, "Running with the
pack"), and the many firms outside the core "cannot help but undermine the collusive underpinnings
of business 'sabotage'" (chapter 14, "Dominant capital"). Dominant capital keeps them "out of the
loop": the sabotage module holds their markups and their growth down. Of 79 international cartels
with a known end, 7 ended because firms outside them grew (Levenstein and Suslow 2011, Table 2). US
employer firms are founded at 8 to 14 per cent of firms a year. With the setting on, the body's part
of an industry bars that part of the founding of new firms there.

A new firm is staffed out of the year's new employment of the small firms of its industry and
takes nobody from an existing firm. It starts at the wage in force when it enters (`entry_wage`,
on), with its industry's unconcerted market-wide markup plus `newcomer_share` (`0.0` by default)
of the industry's firm-specific markup advantages, and with no hold-on-buyers premium or other
income that it does not hold. In US Census manufacturing data, entrants have slightly higher
physical productivity than mature plants yet only 41 per cent of their demand at a given price,
so they charge lower average prices and markups than incumbents (Foster, Haltiwanger and Syverson
2008, 2016); in UK universal company filings, entrants earn roughly a quarter less operating
return on assets than 5-to-10-year-old firms (Warusawitharana 2012); and in the US Census Annual
Survey of Entrepreneurs (2014), 27.3 per cent of employer firms under 2 years old made losses
against 18.2 to 19.0 per cent at 11 years or older. Bank credit cuts (`lenders_cut` from the
failure module) and non-bank owners' cash (`owners_money` from the sales module) limit how many
new firms can be financed (`credit_limits_entry`, on; `bank_entry_share` 0.37, Robb and Robinson
2010, Tables 4 and 7).

The buyers of a firm that closed (the failure module) turn to replacement entrants and the firms
left in its industry the next year (`taken_on`). With `replacement_entry = 0.85` (`0.0` hands all
re-served buyers to incumbents first), `0.85` of closed firms' re-served employment (less entry
barriers from protections, owners of nature, bank credit cuts, crisis and unsold-goods holdbacks)
goes directly to newly founded startups while incumbents take the remainder (or, with
`sector_fallback` on when no taker remains in an industry, takers in the same sector). In US Census
Business Dynamics Statistics (`data/new_firm_sizes.csv` and `data/firm_sizes.csv`, 1978 to 2023;
Haltiwanger, Jarmin and Miranda, Review of Economics and Statistics, 2013), 8.9 per cent of firms
exit annually (`~2.3` per cent of employment) while age-0 startups create 2.45 per cent of
employment (`9.8` per cent of firms), replacing roughly 85 per cent of vacated small-firm jobs
alongside `new_firm_share` (`0.35`) of net small-firm expansion so the number of firms grows rather
than collapsing under realistic closure churn (chapter 15: "From 1926 to 2008, the number of
corporations has risen nearly sixteenfold, whereas overall employment has grown only threefold").
The book says that "the number of firms in operation" is bounded "by what can be sold at a
'reasonable' profit" (chapter 12): a closure removes a seller, not what can be sold.

With the setting census_sizes on (the default), new firms differ in size as new US firms do. Each
new firm falls in a size class of the Census table of firms aged 0 (data/new_firm_sizes.csv) with the
part of new firms that the class holds, summed over 1978 to 2023, and takes the class's average
employees. In that table 75 per cent of new firms have 1 to 4 employees, 0.4 per cent have 100 or
more, and the average new firm has 5.5 employees, 0.25 of the 22.2 of the average firm
(data/firm_sizes.csv, over the same years). A Census employee counts as a fixed number of the model's
employees for the whole run (us_employee): 1 in a start from the Census table. The book says only that "newborn firms,
by their very nature, tend to be smaller than the average" (chapter 15, "Running with the pack").
With the setting off, every new firm has the same size, new_firm_size.

With no source in the book: the part of new employment that goes to new firms, the markup at which
a new firm starts, and the part of a closed firm's buyers that the others serve. The size of a new
firm has no source when census_sizes is off.
"""
import csv
from functools import lru_cache
from pathlib import Path
import numpy as np
from core import BASE, Scale, Found, Set, Publish, acts_in_concert
from modules.capacity import max_hiring_room
from modules.sabotage import own_hiring_rate
from modules.sales import held_back

DATA = Path(__file__).resolve().parent.parent / "data"


@lru_cache(maxsize=None)
def census_new_firms():
    """The Census size classes of new firms, summed over every year of the table: the part of new firms in
    each class, the average employees of a new firm in each class, and the average employees of all firms
    over the same years. Cells the Census hides are left out."""
    firms, employees, years = {}, {}, set()
    with open(DATA / "new_firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            years.add(int(row["year"]))
            if row["firms"] and row["employees"]:
                band = row["employees_per_firm"]
                firms[band] = firms.get(band, 0) + int(row["firms"])
                employees[band] = employees.get(band, 0) + int(row["employees"])
    all_firms = all_employees = 0
    with open(DATA / "firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if int(row["year"]) in years:
                all_firms += int(row["firms"])
                all_employees += int(row["employees"])
    bands = [b for b in firms if firms[b] > 0]
    count = np.array([firms[b] for b in bands], float)
    return count / count.sum(), np.array([employees[b] / firms[b] for b in bands]), all_employees / all_firms


def us_employee(L):
    """The model's employees for one employee of the Census tables (L.shared["us_employee"]).

    It is a unit, so it stays the same for the whole run. A start that draws its firms from the Census table
    sets it to 1 (starts.py). For any other list of firms it is measured once, at the first reading, as the
    working population for each firm against the employees of the average US firm, 1978 to 2023, and kept.
    It is not measured again as firms close or are bought: in the Census tables the average firm grew from
    19.6 employees in 1978 to 24.5 in 2023 while the average new firm went from 5.2 to 4.8, so new firms do not
    grow with the average firm."""
    if "us_employee" not in L.shared:
        L.shared["us_employee"] = L.shared["workforce"] / max(len(L), 1) / census_new_firms()[2]
    return L.shared["us_employee"]


class Greenfield:
    name = "greenfield"
    reads = ("hire_small", "hire_dominant", "entry_open")   # it also reads failed_by_industry when the failure module is on
    supplies = ("new_hires", "jobs_created", "industry_growth", "industry_sought")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "new_hires": ("New hires", "number", "Employees added by hiring in the year."),
        "jobs_created": ("Jobs created", "number", "Employees added by the firms that grew, before the cutbacks of other firms are taken off."),
    }

    def __init__(self, new_firm_share=0.35, new_firm_size=0.15, taken_on=1.0, taken_by_top=True, floor=0.0,
                 census_sizes=True, entry_by_bodies=False, newcomer_share=0.0, entry_wage=True,
                 credit_limits_entry=True, bank_entry_share=0.37, startup_job_cost=0.66, own_hiring=True,
                 capacity_first=True, sector_fallback=True, replacement_entry=0.85, carry_unfounded=True):
        self.carry_unfounded = carry_unfounded      # True: carry an industry's unstaffed startup hiring forward to later years so small industries found firms over time; False: drop unstaffed startup hiring each year
        self.replacement_entry = replacement_entry  # part of closed firms' re-served employment contested directly by replacement startups (`0.85`, Census BDS and Haltiwanger, Jarmin and Miranda 2013; `0.0` hands all of it to incumbents first)
        self.sector_fallback = sector_fallback   # True: when the last firm in an industry closes, buyers turn to takers in the same sector rather than vanishing; False: orphaned industry demand is lost
        self.entry_by_bodies = entry_by_bodies   # True: the part of an industry that a body holds bars that part of the founding of new firms; False: bodies bar none of it
        self.census_sizes = census_sizes       # True: each new firm's size is drawn from the Census table of new firms; False: every new firm has new_firm_size
        if census_sizes:
            self.class_part, self.class_size = census_new_firms()[:2]
        self.new_firm_share = new_firm_share   # part of small firms' new employment that goes to new firms
        self.taken_on = taken_on               # part of the buyers of firms that closed whom the firms left in the industry serve, and hire for, the year after
        self.taken_by_top = taken_by_top       # True: the firms that act together take on their part too, in proportion to size; False: only the other firms do
        self.new_firm_size = new_firm_size     # size of a new firm with census_sizes off, as a fraction of the working population for each firm in the first year (the average firm if everybody had work)
        self.floor = floor                       # lowest unemployment allowed (0.0 leaves only the physical working population; sabotage, proletarianization, equipment capacity and entry finance restrain hiring inside the model)
        self.capacity_first = capacity_first     # True: apply paid-for equipment limits (`max_hiring_room`) before checking whether hiring exceeds the working population; False: check raw desired hiring first
        self.newcomer_share = newcomer_share     # share of its industry's firm-specific markup advantages a new firm starts with (0.0: market-wide markup only; 1.0: whole industry stacking markup)
        self.entry_wage = entry_wage             # True: set a new firm's dimensionless base markup directly so same-year wage rises do not erode it; False: fix money earnings at the start-of-year wage
        self.credit_limits_entry = credit_limits_entry   # True: bank lending cuts (`lenders_cut`) and depleted `owners_money` limit new-firm founding; False: finance never limits founding
        self.bank_entry_share = bank_entry_share         # formal bank-credit share of first-year startup capital (Robb and Robinson 2010, Tables 4 and 7: $39,850 / $109,016 = 0.37)
        self.startup_job_cost = startup_job_cost         # startup capital per initial job in years of the economy-wide wage (Census ASE 2014: $31,898 per employee / $48,465 SUSB mean pay = 0.66)
        self.own_hiring = own_hiring             # True: read each unconcerted firm's own hiring rate from `sabotage` so thin-markup firms cut back first; False: use the industry average `hire_small`
        self.founded = 0      # new firms founded so far in this run
        self.withheld = 0     # new firms that the rounding asked for and the year's hiring could not staff
        self.floor_hits = 0   # years in which `floor` limited hiring
        self.carried = None   # unstaffed new-firm hiring carried forward by industry
        self.next_size = None # pending drawn startup size for each industry saving up in `carried`

    def start(self, L):
        k = L.sector_of.size
        self.carried = np.zeros(k)
        self.next_size = np.zeros(k)
        return {"new_hires": 0.0, "jobs_created": 0.0}

    def propose(self, L, rng):
        k, ind, n = L.sector_of.size, L.ind, L.n
        employed = n.sum()
        workforce = L.shared["workforce"] * (1 + L.shared["workforce_growth"])
        workforce = workforce + L.accounts.get("public_workforce_change", 0.0)   # people entering from, or leaving for, publicly run employment (another module); 0 without it
        # The firms that set their price together (the sabotage module's bodies) hire at the rate of that group; every
        # other firm hires at the rate of small firms, and only their hiring founds new firms.
        dominant = acts_in_concert(L)
        A = L.accounts
        own_rate = own_hiring_rate(L) if self.own_hiring else None
        rate = np.where(dominant, A["hire_dominant"][ind], own_rate if own_rate is not None else A["hire_small"][ind])
        # The buyers of a firm that closed last year turn to the firms that are left in its industry, and those
        # firms take on people to serve them, in proportion to their size. The failure module publishes the part
        # of each industry's employees whose firms closed; 0 when no firm closed.
        closed = np.zeros(k) + A.get("failed_by_industry", 0.0)
        here = np.bincount(ind, n, k)
        takers = np.ones(len(L), dtype=bool) if self.taken_by_top else ~dominant
        among = np.bincount(ind[takers], n[takers], k)
        closed_emp = np.zeros(k) + A.get("closed_employees", 0.0)
        taken = np.where(among > 0, self.taken_on * closed_emp / np.where(among > 0, among, 1.0), 0.0)
        taken_firm = np.where(takers, taken[ind], 0.0)
        orphan = closed_emp * (among <= 0)
        if self.sector_fallback and orphan.sum() > 0 and among.sum() > 0:
            n_sec = int(L.sector_of.max()) + 1 if L.sector_of.size else 1
            sec_orphan = np.bincount(L.sector_of, orphan, n_sec)
            sec_among = np.bincount(L.sector_of[ind[takers]], n[takers], n_sec)
            sec_rate = np.where(sec_among > 0, self.taken_on * sec_orphan / np.where(sec_among > 0, sec_among, 1.0), 0.0)
            taken_firm = taken_firm + np.where(takers, sec_rate[L.sector_of[ind]], 0.0)
            rem_orphan = float(sec_orphan[sec_among <= 0].sum())
            if rem_orphan > 0:
                taken_firm = taken_firm + np.where(takers, self.taken_on * rem_orphan / float(among.sum()), 0.0)
        taken = taken_firm
        rate = rate + taken
        rate = rate - A.get("crisis", 0.0)                      # stagflation's cut in hiring: the crisis
        own = held_back(L)
        cut = np.where(dominant, A.get("sales_cut", 0.0), 0.0) if own is None else own
        rate = rate - cut * (1 + rate)
        jobs = rate * n
        up = jobs > 0
        safe = np.maximum(here, 1e-12)
        hired = np.bincount(ind, taken * n, k)
        served = hired
        sought = (np.bincount(ind, jobs, k) - served) / safe + np.where(hired > 0, closed * served / np.where(hired > 0, hired, 1.0), 0.0)
        room = workforce * (1 - self.floor) - employed - jobs[~up].sum()
        room = room - A.get("force_hires", 0.0)                  # military hiring planned for this year (another module)
        room = room - A.get("privatisation_jobs", 0.0)           # privatised employees arrive with their jobs (another module); 0 without it
        entry = A["entry_open"] if self.entry_by_bodies else np.ones(k)
        entry = entry * A.get("protection_open", 1.0)             # protections bar entry (another module); 1 without it
        entry = entry * A.get("nature_open", 1.0)                 # owners of nature bar entry too (another module); 1 without it
        if self.credit_limits_entry:
            lcut = float(np.clip(A.get("lenders_cut", 0.0), 0.0, 1.0))
            entry = entry * max(0.0, 1.0 - self.bank_entry_share * lcut)
        rep_frac = np.clip(self.replacement_entry * entry, 0.0, 1.0)
        room_cap = max_hiring_room(L)
        room_scale = 1.0
        if self.capacity_first and room_cap is not None:
            if self.replacement_entry > 0.0:
                tk_c = np.minimum(taken * (1.0 - cut) * n, np.maximum(jobs + 0.95 * n, 0.0))
                ns_c = np.where(up & ~dominant, np.maximum(jobs - tk_c, 0.0), 0.0)
                new_c = np.where(up, np.minimum(jobs, tk_c * rep_frac[ind] + ns_c * (self.new_firm_share * entry[ind])), 0.0)
                wanted_up = np.where(up, np.minimum(jobs - new_c, np.maximum(room_cap, 0.0)) + new_c, 0.0)
            else:
                new_frac = np.where(up & ~dominant, self.new_firm_share * entry[ind], 0.0)
                wanted_up = np.where(up, np.minimum(jobs * (1.0 - new_frac), np.maximum(room_cap, 0.0)) + jobs * new_frac, 0.0)
            if wanted_up.sum() > room:
                self.floor_hits += 1
                room_scale = max(room, 0.0) / wanted_up.sum() if wanted_up.sum() > 0 else 0.0
                jobs[up] = wanted_up[up] * room_scale
        elif jobs[up].sum() > room:                              # hiring cannot exceed the working population
            self.floor_hits += 1
            room_scale = max(room, 0.0) / jobs[up].sum() if jobs[up].sum() > 0 else 0.0
            jobs[up] *= room_scale
        if self.replacement_entry > 0.0:
            taken_jobs = np.minimum(taken * (1.0 - cut) * n * np.where(up, room_scale, 1.0), np.maximum(jobs + 0.95 * n, 0.0))
            net_small = np.where(up & ~dominant, np.maximum(jobs - taken_jobs, 0.0), 0.0)
            pool_firm = taken_jobs + net_small
            to_new = taken_jobs * rep_frac[ind] + net_small * (self.new_firm_share * entry[ind])
        else:
            pool_firm = np.where(up & ~dominant, jobs, 0.0)
            to_new = pool_firm * (self.new_firm_share * entry[ind])
        if self.credit_limits_entry and A.get("money_stocks_on", 0.0) > 0 and to_new.sum() > 0:
            owners_avail = max(float(A.get("owners_money", 0.0)), 0.0)
            nb_per_emp = max(0.0, 1.0 - self.bank_entry_share) * self.startup_job_cost * L.shared["wage"]
            if nb_per_emp > 0 and to_new.sum() * nb_per_emp > owners_avail:
                to_new = to_new * (owners_avail / (to_new.sum() * nb_per_emp))
        hiring = np.bincount(ind, pool_firm, k)
        given = np.bincount(ind, to_new, k)
        orphan_from = None
        if self.replacement_entry > 0.0 and self.sector_fallback and orphan.sum() > 0 and pool_firm.sum() > 0:
            orph_pool = np.minimum(self.taken_on * orphan, float(pool_firm.sum()) * orphan / float(orphan.sum()))
            orph_give = orph_pool * rep_frac
            if owners_avail_scale := (to_new.sum() / max(float((taken_jobs * rep_frac[ind] + net_small * (self.new_firm_share * entry[ind])).sum()), 1e-30)):
                orph_give = orph_give * min(1.0, owners_avail_scale)
            scale_keep = max(0.0, 1.0 - float(orph_pool.sum()) / float(pool_firm.sum()))
            scale_give = max(0.0, 1.0 - float(orph_give.sum()) / max(float(to_new.sum()), 1e-30)) if to_new.sum() > 0 else 0.0
            orphan_from = pool_firm * (1.0 - scale_keep)
            pool_firm = pool_firm * scale_keep
            to_new = to_new * scale_give
            hiring = np.bincount(ind, pool_firm, k) + orph_pool
            given = np.bincount(ind, to_new, k) + orph_give
        if self.replacement_entry > 0.0 and (closed_emp > 0).any():
            unit_s = us_employee(L)
            cap_each = min(8.0 * unit_s, float(pool_firm.sum()) / max(k, 1))
            min_staff = np.minimum(cap_each, 2.5 * self.taken_on * closed_emp)
            staff_cap = np.where((closed_emp > 0) & (hiring < min_staff), min_staff, hiring)
        else:
            staff_cap = hiring
        if self.carry_unfounded:
            if self.carried is None or self.carried.size != k:
                self.carried = np.zeros(k)
                self.next_size = np.zeros(k)
            total_pool = float(pool_firm.sum()) + (0.0 if orphan_from is None else float(orphan_from.sum()))
            max_carry_use = max(total_pool - float(given.sum()), 0.0)
            carry_sum = float(self.carried.sum())
            usable_carry = (self.carried * min(1.0, max_carry_use / carry_sum)
                            if carry_sum > 0.0 else np.zeros(k))
            locked_carry = self.carried - usable_carry
            avail_given = usable_carry + given
            avail_staff = usable_carry + staff_cap
            if self.census_sizes:
                sizes, where, carried_out = self.draw_sizes(avail_given, avail_staff, us_employee(L), rng,
                                                            from_carry=usable_carry)
                count = np.bincount(where, minlength=k)
                founded = np.bincount(where, sizes, k)
            else:
                size = self.new_firm_size * us_employee(L) * census_new_firms()[2]
                u_rand = rng.random(k)
                whole = np.minimum(np.floor(avail_given / size).astype(int),
                                   np.floor(avail_staff / size).astype(int))
                rem = np.maximum(avail_given - whole * size, 0.0)
                can_extra = ((whole + 1) * size <= avail_staff) & ((whole > 0) | (usable_carry <= 0.0))
                want_extra = u_rand >= 1.0 - rem / size
                self.withheld += int((want_extra & ((whole + 1) * size > avail_staff)).sum())
                extra = (want_extra & can_extra).astype(int)
                count = whole + extra
                founded = count * size
                carried_out = np.where((whole == 0) & ~can_extra, rem, 0.0)
                where = np.repeat(np.arange(k), count)
                sizes = np.full(where.size, size)
            self.carried = locked_carry + carried_out
        else:
            if self.census_sizes:
                sizes, where = self.draw_sizes(given, staff_cap, us_employee(L), rng)
                count = np.bincount(where, minlength=k)
                founded = np.bincount(where, sizes, k)
            else:
                size = self.new_firm_size * us_employee(L) * census_new_firms()[2]   # a part of the average firm, in the fixed unit
                wanted = given / size
                count = np.floor(wanted + rng.random(k)).astype(int)
                staffed = np.floor(staff_cap / size).astype(int)
                self.withheld += int(np.maximum(count - staffed, 0).sum())   # a count kept for reports; nothing reads it
                count = np.minimum(count, staffed)
                founded = count * size
                where = np.repeat(np.arange(k), count)
                sizes = np.full(where.size, size)
        self.founded += int(count.sum())
        if self.replacement_entry > 0.0 or self.carry_unfounded:
            inc_h = np.bincount(ind, pool_firm, k)
            inc_g = np.bincount(ind, to_new, k)
            used_given = np.minimum(founded, inc_g)
            back = np.where(inc_g > 0, used_given / np.where(inc_g > 0, inc_g, 1.0), 0.0)
            rem_pool = np.maximum(inc_h - inc_g, 0.0)
            rem_used = np.minimum(np.maximum(founded - inc_g, 0.0), rem_pool)
            back_rem = np.where(rem_pool > 0, rem_used / np.where(rem_pool > 0, rem_pool, 1.0), 0.0)
            yielded = to_new * back[ind] + (pool_firm - to_new) * back_rem[ind]
            if orphan_from is not None and orphan_from.sum() > 0.0:
                orph_used = float(founded[among <= 0].sum())
                yielded = yielded + orphan_from * min(1.0, orph_used / float(orphan_from.sum()))
            spill = float(np.maximum(founded - np.where(among <= 0, hiring, inc_h), 0.0).sum())
            avail_left = np.maximum((pool_firm + (0.0 if orphan_from is None else orphan_from)) - yielded, 0.0)
            if spill > 0.0 and avail_left.sum() > 0.0:
                yielded = yielded + avail_left * min(1.0, spill / float(avail_left.sum()))
            kept = jobs - yielded
            if room_cap is not None:
                kept = np.where(kept > 0, np.minimum(kept, room_cap), kept)
            ind_jobs = np.bincount(ind, kept, k) + founded
            tot_jobs = float(kept.sum() + founded.sum())
            tot_up = float(np.maximum(kept, 0.0).sum() + founded.sum())
        else:
            back = np.where(given > 0, founded / np.where(given > 0, given, 1.0), 0.0)   # rounding returns the remainder
            kept = jobs - to_new * back[ind]
            if room_cap is not None:
                kept = np.where(kept > 0, np.minimum(kept, room_cap), kept)
                jobs = kept + to_new * back[ind]
                up = jobs > 0
            ind_jobs = np.bincount(ind, jobs, k)
            tot_jobs = float(jobs.sum())
            tot_up = float(jobs[up].sum())

        changes = [Set("workforce", workforce, self.name),
                   Publish("new_hires", tot_jobs, self.name),
                   # the jobs added by the firms that grew, before the cutbacks of other firms are taken off
                   Publish("jobs_created", tot_up, self.name),
                   Publish("industry_growth", ind_jobs / safe, self.name),
                   Publish("industry_sought", sought, self.name),
                   Scale("employees", 1 + kept / n, self.name)]
        if count.sum():
            n_j = np.maximum(here, 1e-12)
            EH = (L.n * L.expected_epe() if L.allow_losses else L.earnings()) * L.h
            total = int(count.sum())
            # A new firm starts with its industry's unconcerted market-wide markup plus `newcomer_share` of the
            # industry's firm-specific multiplying advantages, and with no hold-on-buyers premium or other income.
            # If replacement entry re-populates an emptied industry (`here == 0`), fall back to the economy-wide market markup.
            mm = L.market_markup()
            econ_mm = max(float((n * mm).sum() / max(employed, 1e-12)) if employed > 0 else float(A.get("sabotage_normal", 0.10)), 1e-6)
            all_m = np.where(here > 0, np.bincount(ind, n * L.stacking_markup(), k) / n_j, econ_mm)
            if self.newcomer_share >= 1.0:
                start_m = all_m[where]
            else:
                free = ~dominant
                free_n = np.bincount(ind[free], n[free], k)
                free_m = np.bincount(ind[free], (n * mm)[free], k)
                every_mm = np.where(here > 0, np.bincount(ind, n * mm, k) / n_j, econ_mm)
                mkt_m = np.where(free_n > 0, free_m / np.where(free_n > 0, free_n, 1.0), every_mm)
                start_m = (mkt_m + self.newcomer_share * (all_m - mkt_m))[where]
            if self.replacement_entry > 0.0:
                start_m = np.maximum(start_m, 1e-6)
            risk_val = EH.sum() / max(float((EH / L.d).sum()), 1e-30)
            if self.entry_wage:
                changes.append(Found(
                    employees=sizes,
                    epe=None,
                    hype=np.ones(total),
                    risk=np.full(total, risk_val),                         # the average risk
                    industry=where, source=self.name, components={BASE: start_m}))
            else:
                changes.append(Found(
                    employees=sizes,
                    epe=L.shared["wage"] * start_m,
                    hype=np.ones(total),
                    risk=np.full(total, risk_val),                         # the average risk
                    industry=where, source=self.name))
        return changes

    def draw_sizes(self, given, hiring, unit, rng, from_carry=None):
        """New firms for each industry, with sizes drawn from the Census table of new firms.

        `given` is the employment each industry's small firms put into new firms this year (plus any carry when
        `from_carry` is supplied), `hiring` all their available staffing room, and `unit` the model's employees for
        one Census employee. Firms are drawn one after another until the next would take more than is given. When
        the industry can staff that next firm and was not already saving up in `from_carry`, it is founded with the
        chance that the rest of what is given is of its size; when the industry cannot yet staff it and `from_carry`
        is supplied, the remainder and the drawn size carry forward to next year."""
        sizes, where = [], []
        carried_out = np.zeros(given.size) if from_carry is not None else None
        mean = float(self.class_part @ self.class_size) * unit
        # Each industry draws from a stream of its own, and the year's stream gives the same number of draws
        # whatever is given. So a difference in the last digits of what is given cannot shift the draws of
        # other industries or of later years.
        chance = rng.random(given.size)
        streams = rng.integers(0, 2**63, size=given.size)
        for j in np.flatnonzero(given > 0):
            own = np.random.default_rng(int(streams[j]))
            drawn = self.class_size[own.choice(self.class_size.size, size=int(3 * given[j] / mean) + 3, p=self.class_part)] * unit
            if from_carry is not None and self.next_size[j] > 0.0:
                drawn = np.concatenate([[self.next_size[j]], drawn])
            total = np.cumsum(drawn)
            while total[-1] <= given[j]:          # more draws, in the rare case that the first were all small
                more = self.class_size[own.choice(self.class_size.size, size=drawn.size, p=self.class_part)] * unit
                drawn = np.concatenate([drawn, more]); total = np.cumsum(drawn)
            take = int(np.searchsorted(total, given[j], side="right"))   # the firms that fit inside what is given
            used = float(total[take - 1]) if take else 0.0
            while take > 0 and used > hiring[j]:
                take -= 1
                used = float(total[take - 1]) if take else 0.0
            nxt = float(drawn[take])
            rem = max(float(given[j]) - used, 0.0)
            if from_carry is None:
                if chance[j] >= 1.0 - rem / nxt:   # the chance (given - used) / size
                    if used + nxt <= hiring[j]:
                        take += 1
                    else:
                        self.withheld += 1         # a count kept for reports; nothing reads it
            elif used + nxt <= hiring[j] and (take > 0 or from_carry[j] <= 0.0):
                if chance[j] >= 1.0 - rem / nxt:
                    take += 1
                self.next_size[j] = 0.0
            else:
                if used + nxt > hiring[j] and chance[j] >= 1.0 - rem / nxt:
                    self.withheld += 1
                if take == 0 and (hiring[j] - from_carry[j] < mean or from_carry[j] > 0.0):
                    carried_out[j] = rem
                    self.next_size[j] = nxt
                else:
                    self.next_size[j] = 0.0
            sizes.append(drawn[:take]); where.append(np.full(take, j))
        if not sizes:
            empty = (np.zeros(0), np.zeros(0, int))
            return (*empty, carried_out) if from_carry is not None else empty
        out = (np.concatenate(sizes), np.concatenate(where).astype(int))
        return (*out, carried_out) if from_carry is not None else out
