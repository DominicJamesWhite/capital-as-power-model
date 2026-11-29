"""Module 3: green-field growth (Capital as Power, chapters 14 and 15).

Firms hire at the rates that the sabotage module supplies for their industry: one rate for
dominant firms and one for the rest. Part of the hiring by small firms goes to newly founded
firms, each much smaller than the average, and less of it where entry to the industry is
barred. The average size of a firm therefore falls as the economy grows.

A new firm is staffed out of the year's new employment of the small firms of its industry and
takes nobody from an existing firm. It starts with the part of its industry's markup that any firm
can have, and with no premium or other income that it does not hold.

The buyers of a firm that closed (the failure module) turn to the firms left in its industry,
which hire for them the next year in proportion to their size. The book says that "the number
of firms in operation" is bounded "by what can be sold at a 'reasonable' profit" (chapter 12):
a closure removes a seller, not what can be sold.

With the setting census_sizes on (the default), new firms differ in size as new US firms do. Each
new firm falls in a size class of the Census table of firms aged 0 (data/new_firm_sizes.csv) with the
part of new firms that the class holds, summed over 1978 to 2023, and takes the class's average
employees. In that table 75 per cent of new firms have 1 to 4 employees, 0.4 per cent have 100 or
more, and the average new firm has 5.5 employees, 0.25 of the 22.2 of the average firm
(data/firm_sizes.csv, over the same years). The model keeps that ratio: a Census employee counts as
the model's working population for each firm divided by 22.2. The book says only that "newborn firms,
by their very nature, tend to be smaller than the average" (chapter 15, "Running with the pack").
With the setting off, every new firm has the same size, new_firm_size.

With no source in the book: the part of new employment that goes to new firms, the markup at which
a new firm starts, and the part of a closed firm's buyers that the others serve. The size of a new
firm has no source when census_sizes is off.
"""
import csv
from pathlib import Path
import numpy as np
from core import Scale, Found, Set, Publish, top_positions
from modules.sales import held_back

DATA = Path(__file__).resolve().parent.parent / "data"


def census_new_firms():
    """The Census size classes of new firms, summed over every year of the table: the part of new firms in
    each class, the average employees of a new firm in each class, and the average employees of all firms
    over the same years. Cells the Census hides are left out."""
    firms, employees = {}, {}
    with open(DATA / "new_firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["firms"] and row["employees"]:
                band = row["employees_per_firm"]
                firms[band] = firms.get(band, 0) + int(row["firms"])
                employees[band] = employees.get(band, 0) + int(row["employees"])
    all_firms = all_employees = 0
    with open(DATA / "firm_sizes.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            all_firms += int(row["firms"])
            all_employees += int(row["employees"])
    bands = [b for b in firms if firms[b] > 0]
    count = np.array([firms[b] for b in bands], float)
    return count / count.sum(), np.array([employees[b] / firms[b] for b in bands]), all_employees / all_firms


class Greenfield:
    name = "greenfield"
    reads = ("hire_small", "hire_dominant", "entry_open")   # it also reads failed_by_industry when the failure module is on
    supplies = ("new_hires", "jobs_created", "industry_growth", "industry_sought")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "new_hires": ("New hires", "number", "Employees added by hiring in the year."),
        "jobs_created": ("Jobs created", "number", "Employees added by the firms that grew, before the cutbacks of other firms are taken off."),
    }

    def __init__(self, new_firm_share=0.35, new_firm_size=0.15, taken_on=1.0, taken_by_top=True, floor=0.005, top=100,
                 census_sizes=True):
        self.census_sizes = census_sizes       # True: each new firm's size is drawn from the Census table of new firms; False: every new firm has new_firm_size
        if census_sizes:
            self.class_part, self.class_size, self.census_per_firm = census_new_firms()
        self.new_firm_share = new_firm_share   # part of small firms' new employment that goes to new firms
        self.taken_on = taken_on               # part of the buyers of firms that closed whom the firms left in the industry serve, and hire for, the year after
        self.taken_by_top = taken_by_top       # True: the top 100 take on their part too, in proportion to size; False: only the other firms do
        self.new_firm_size = new_firm_size     # size of a new firm with census_sizes off, as a fraction of the working population for each firm (the average firm if everybody had work)
        self.floor = floor                       # unemployment cannot fall below this
        self.top = top
        self.founded = 0      # new firms founded so far in this run
        self.withheld = 0     # new firms that the rounding asked for and the year's hiring could not staff

    def start(self, L):
        return {"new_hires": 0.0, "jobs_created": 0.0}

    def propose(self, L, rng):
        k, ind, n = L.sector_of.size, L.ind, L.n
        employed = n.sum()
        workforce = L.shared["workforce"] * (1 + L.shared["workforce_growth"])
        workforce = workforce + L.accounts.get("public_workforce_change", 0.0)   # people entering from, or leaving for, publicly run employment (another module); 0 without it
        dominant = np.zeros(len(L), dtype=bool)
        dominant[top_positions(L.cap(), np.arange(len(L)), self.top)] = True
        A = L.accounts
        rate = np.where(dominant, A["hire_dominant"][ind], A["hire_small"][ind])
        # The buyers of a firm that closed last year turn to the firms that are left in its industry, and those
        # firms take on people to serve them, in proportion to their size. The failure module publishes the part
        # of each industry's employees whose firms closed; 0 when no firm closed.
        closed = np.zeros(k) + A.get("failed_by_industry", 0.0)
        here = np.bincount(ind, n, k)
        takers = np.ones(len(L), dtype=bool) if self.taken_by_top else ~dominant
        among = np.bincount(ind[takers], n[takers], k)
        # the employees to be taken on, as a part of the employees of the firms that take them on; an industry
        # in which no such firm is left takes on nobody
        taken = np.where(among > 0, self.taken_on * (np.zeros(k) + A.get("closed_employees", 0.0)) / np.maximum(among, 1e-300), 0.0)
        taken = np.where(takers, taken[ind], 0.0)
        rate = rate + taken
        rate = rate - A.get("crisis", 0.0)                      # stagflation's cut in hiring: the crisis
        # production held back for want of sales (another module); 0 without it. It is a part of what the firm
        # would otherwise employ, so a firm that holds back everything keeps nobody and never fewer.
        # With each firm holding back for its own unsold goods, the sales module keeps each firm's part.
        own = held_back(L)
        cut = np.where(dominant, A.get("sales_cut", 0.0), 0.0) if own is None else own
        rate = rate - cut * (1 + rate)
        jobs = rate * n
        up = jobs > 0
        kept_on = np.where(up, 1 - min(1.0, A.get("hiring_drag", 0.0)), 1.0)
        jobs = jobs * kept_on                                    # money spent on buying is not spent on building
        # What the firms of each industry set out to hire, before the size of the working population limits it.
        # The sabotage module reads it: firms that seek more people than there are bid against each other.
        # It also takes off the part of the industry's employees whose firms closed, as capacity that left. The
        # hiring that takes on their buyers is therefore counted as that same part, so that capacity that only
        # moved from one firm to another counts as no growth.
        safe = np.maximum(here, 1e-12)
        hired = np.bincount(ind, taken * n, k)
        served = np.bincount(ind, taken * kept_on * n, k)
        sought = (np.bincount(ind, jobs, k) - served) / safe + closed * served / np.maximum(hired, 1e-300)
        room = workforce * (1 - self.floor) - employed - jobs[~up].sum()
        room = room - A.get("force_hires", 0.0)                  # military hiring planned for this year (another module)
        room = room - A.get("privatisation_jobs", 0.0)           # privatised employees arrive with their jobs (another module); 0 without it
        if jobs[up].sum() > room:                                # hiring cannot exceed the working population
            jobs[up] *= max(room, 0.0) / jobs[up].sum()

        # part of small firms' hiring founds new firms, less where entry is barred
        entry = A["entry_open"] * A.get("protection_open", 1.0)   # protections bar entry too (another module); 1 without it
        entry = entry * A.get("nature_open", 1.0)                 # owners of nature bar entry too (another module); 1 without it
        to_new = np.where(up & ~dominant, jobs * self.new_firm_share * entry[ind], 0.0)
        # A new firm is measured against the working population for each firm, not against the people whom
        # existing firms still employ: what it takes to enter an industry does not shrink when the firms
        # in it dismiss people.
        # The people who staff a new firm are people whom the small firms of its industry would
        # otherwise have hired this year: small firms grow "in number (through the birth of new
        # firms) as well as in size (by hiring more workers)" (chapter 15, "Running with the pack").
        # A birth is part of the year's new employment and takes nobody from an existing firm. So an
        # industry cannot found more firms in a year than its small firms' new employment can
        # staff. Without this, the rounding below could found a firm in an industry whose small
        # firms hired less than one new firm employs, and take the difference out of those firms.
        hiring = np.bincount(ind, np.where(up & ~dominant, jobs, 0.0), k)
        given = np.bincount(ind, to_new, k)
        if self.census_sizes:
            sizes, where = self.draw_sizes(given, hiring, workforce / len(L) / self.census_per_firm, rng)
            count = np.bincount(where, minlength=k)
            founded = np.bincount(where, sizes, k)
        else:
            size = self.new_firm_size * workforce / len(L)
            wanted = given / size
            count = np.floor(wanted + rng.random(k)).astype(int)
            staffed = np.floor(hiring / size).astype(int)
            self.withheld += int(np.maximum(count - staffed, 0).sum())   # a count kept for reports; nothing reads it
            count = np.minimum(count, staffed)
            founded = count * size
            where = np.repeat(np.arange(k), count)
            sizes = np.full(where.size, size)
        self.founded += int(count.sum())
        back = np.where(given > 0, founded / np.maximum(given, 1e-12), 0.0)   # rounding returns the remainder
        kept = jobs - to_new * back[ind]

        changes = [Set("workforce", workforce, self.name),
                   Publish("new_hires", float(jobs.sum()), self.name),
                   # the jobs added by the firms that grew, before the cutbacks of other firms are taken off
                   Publish("jobs_created", float(jobs[up].sum()), self.name),
                   Publish("industry_growth", np.bincount(ind, jobs, k) / np.maximum(np.bincount(ind, n, k), 1e-12),
                           self.name),
                   Publish("industry_sought", sought, self.name),
                   Scale("employees", 1 + kept / n, self.name)]
        if count.sum():
            n_j = np.maximum(np.bincount(ind, n, k), 1e-12)
            EH = L.earnings() * L.h
            total = int(count.sum())
            # A new firm starts with the part of its industry's markup that any firm can have, averaged
            # over the industry's employees. It takes no part of a premium that depends on a hold on buyers
            # (a protection, a size premium, a hold on wants) and no other income, because it holds
            # none of these. The module hands the core the earnings per employee that this markup
            # gives at the wage of the start of the year, and the core places them in the new
            # firm's base markup. Every other component of the new firm takes its starting value.
            # The figure is an amount of money fixed at the start of the year: in a year
            # when the wage rises, the new firm's markup is lower by the rise.
            # The core works out the new firm's price from the wage and that markup, so no price
            # is handed over. A new firm starts with no named cost of any module.
            stacking = n * (L.shared["wage"] * L.stacking_markup())   # earnings from the part of the markup that any firm can have
            changes.append(Found(
                employees=sizes,
                epe=(np.bincount(ind, stacking, k) / n_j)[where],
                hype=np.ones(total),
                risk=np.full(total, EH.sum() / (EH / L.d).sum()),      # the average risk
                industry=where, source=self.name))
        return changes

    def draw_sizes(self, given, hiring, unit, rng):
        """New firms for each industry, with sizes drawn from the Census table of new firms.

        `given` is the employment each industry's small firms put into new firms this year, `hiring` all their
        new employment, and `unit` the model's employees for one Census employee. Firms are drawn one after
        another until the next would take more than is given. That one is founded with the chance that the
        rest of what is given is of its size, so that on average the new firms employ what is given. It is
        founded only if the industry's new employment can staff it. Returns the sizes and the industry of each."""
        sizes, where = [], []
        mean = float(self.class_part @ self.class_size) * unit
        # Each industry draws from a stream of its own, and the year's stream gives the same number of draws
        # whatever is given. So a difference in the last digits of what is given cannot shift the draws of
        # other industries or of later years.
        chance = rng.random(given.size)
        streams = rng.integers(0, 2**63, size=given.size)
        for j in np.flatnonzero(given > 0):
            own = np.random.default_rng(int(streams[j]))
            drawn = self.class_size[own.choice(self.class_size.size, size=int(3 * given[j] / mean) + 3, p=self.class_part)] * unit
            total = np.cumsum(drawn)
            while total[-1] <= given[j]:          # more draws, in the rare case that the first were all small
                more = self.class_size[own.choice(self.class_size.size, size=drawn.size, p=self.class_part)] * unit
                drawn = np.concatenate([drawn, more]); total = np.cumsum(drawn)
            take = int(np.searchsorted(total, given[j], side="right"))   # the firms that fit inside what is given
            used = total[take - 1] if take else 0.0
            if chance[j] >= 1.0 - (given[j] - used) / drawn[take]:   # the chance (given - used) / size
                if used + drawn[take] <= hiring[j]:
                    take += 1
                else:
                    self.withheld += 1               # a count kept for reports; nothing reads it
            sizes.append(drawn[:take]); where.append(np.full(take, j))
        if not sizes:
            return np.zeros(0), np.zeros(0, int)
        return np.concatenate(sizes), np.concatenate(where).astype(int)
