"""Module 34: ownership of nature.

THE RULE IN PLAIN WORDS

A few industries represent the industries that sell what is taken from nature, such as oil. The module holds no reserves, no output in barrels and no physical limit of any
kind. It holds only the cohesion of the owners of each of these industries, which is a number
between 0 and 1. The markup of a resource industry follows that number and nothing else.

  1. The resource industries. A setting names them. All firms in a named industry are owners
     of the resource, whatever their size, and a firm founded in the industry is an owner too.
  2. Tight ownership. Each year the module measures, for each resource industry, the part of
     the industry's employees that its seven largest firms hold. This part is the tightness
     of ownership. It rises when firms of the industry are bought up, and it falls when new
     firms enter the industry.
  3. The atmosphere of crisis. The module reads the violence of the year. The violence is the
     intensity of stagflation, or the level of conflict of the coalitions module, or the level
     of force of module 17 (war and the armed forces), whichever is highest. Dominant capital produces all three, and none
     comes from outside. When the violence rises from one year to the next, an atmosphere of
     crisis rises by the same amount. Every year the atmosphere loses a fixed part of itself,
     whether the violence has ended or goes on. A crisis that continues without getting worse
     therefore stops frightening buyers and stops uniting sellers.
  4. Cohesion. The cohesion of the owners of a resource industry is the tightness of ownership,
     plus the atmosphere of crisis applied to the part that tight ownership leaves open. Few
     owners can act together without a crisis. Many owners can act together only while a
     crisis lasts.
  5. The markup. With no cohesion the industry sells at the free-flow markup, which is the
     normal markup of the sabotage module. With full cohesion it sells at the limited-flow
     markup, at which its price is a fixed multiple of the free-flow price. The markup the
     owners aim at lies between the two in proportion to their cohesion. Each year the markup
     of the industry closes a fixed part of the gap to that aim. Every firm of the industry
     receives the same proportional change. The price moves with the markup and the wage does
     not. No quantity of the resource appears anywhere in this part.
  6. Restriction. In a year when the markup rises, every firm of the industry gives up
     employees in proportion to the rise of its price. The owners limit the flow. Nature does
     not.
  7. Entry. Ownership keeps others out. The module publishes, for each industry, the part that
     is open to newcomers. It is one minus the cohesion in a resource industry, and 1 in every
     other industry. The green-field module founds fewer new firms in proportion, and the
     sabotage module allows less of the extra hiring that a high markup would otherwise bring.
     When cohesion breaks, the high markup draws many newcomers, and the sabotage module's
     own rule for undercutting lowers the markup.
  8. Readouts, published every year and measured at the start of the year:
       nature_cohesion               average cohesion of the owners of the resource industries
       nature_tightness              average tightness of ownership (part 2)
       nature_atmosphere             the atmosphere of crisis (part 3)
       nature_markup                 markup of the resource industries taken together
       nature_relative_price         their price divided by the price level of all firms
       nature_differential_earnings  their earnings per employee divided by that of all firms
       nature_share                  their part of all capitalization
       nature_top                    their firms' part of the capitalization of the top hundred
       nature_open                   the number of part 7, one for each industry

The module does not start any crisis. It turns a crisis that dominant capital has produced into
a higher price for the owners of nature. If the coalitions module is on, the owners of oil can
also produce the crisis themselves, because that module raises its level of conflict when the
oil and arms firms earn less than the top hundred.

WHAT IT IS BASED ON

  - Capital as Power, chapter 16, the footnote on "peak commodities". "Mother Nature does
    impose real limits, but natural limits do not determine prices. Ownership does. Recall
    that price implies restriction, and restriction presupposes ownership. This prerequisite
    means that natural limits can have no bearing on prices unless they are mediated through
    the power conferred by ownership. The ozone layer, clean water and ocean fish stocks, to
    name a few obvious examples, are as physically limited as oil is. Yet having no owners to
    restrict their use and therefore no prices, they cannot be made 'scarce'. By contrast, oil
    is tightly owned, mostly by governments of oil-producing countries and large petroleum
    companies. And it is the historical variations in the relative power of these owners -
    exercised mostly through the high politics of crisis and war - that explains why the price
    of oil varies so dramatically while its actual 'availability' does not". "Note that even
    when oil finally becomes nearly exhausted, there will be nothing to prevent its owners
    from giving it away for free if they so wished." Parts 5 and 7 are based on this, and so is
    the absence of any physical quantity.
  - The same chapter, "The stagflation norm". Crises "enable a consensus to emerge within
    dominant capital", and "'peak commodities' in the late 2000s" is in its list of
    "inflation-triggering crises". Part 3 is based on this.
  - Nitzan and Bichler, "Bringing Capital Accumulation Back In" (1995), section 4.
    In the "free-flow" era "the
    international petroleum arena was all but completely dominated by the large companies",
    the "Seven Sisters". Later "the growing number of independent producers exerted downward
    pressure on prices". "The relentless search for new reserves and the incessant
    proliferation of technology created a constant menace of excess capacity and falling
    prices. With a growing number of actors, counteracting this threat solely via corporate
    collusion became increasingly difficult". Parts 2 and 7 are based on this.
  - The same paper, section 5, "Scarcity, anxiety and the price of oil". The ratio of proven
    reserves to production "rose by a quarter" while "the real price of crude oil was three to
    four times higher than what it was in the 1960s", "an increase which must hence be
    ascribed to institutional factors". The chart of inventories "does not betray any
    systematic relationship between 'scarcity' and price movement". The number of players
    grew "from less than a dozen in the 1960s, to over 150 by the late 1970s", and yet
    "collective action was in fact more effective with hundreds of participants during the
    1970s and 1980s, than with only a handful before the onset of the crisis", because the
    price depends "also on the nature of perceived scarcity associated with 'external'
    circumstances". Militarization "helped maintain prices even in the absence of tight
    producer coordination". "Despite the absence of any real shortage, the onset of these wars
    generated a crisis atmosphere which was sufficient to create a fear of shortage and cause
    prices to rise. Similarly, the diffusion of a 'crisis' - either at the end of a war, or
    when it became clear that its continuation posed no danger to the flow of oil - the price
    began to stagnate or fall." Parts 3 and 4 are these sentences. The multiple of part 5 is
    the "three to four times" of this section.
  - Nitzan and Bichler, The Global Political Economy of Israel (2002), chapter 5.
    In the 1980s "the OPEC front was no longer
    united and two important members of the cartel were themselves military foes". "Rivalry
    prevailed instead of cooperation, and with no end in sight to the hostilities, the
    likelihood of restoring OPEC's earlier cohesion seemed remote." The war "forced both to
    stretch production to the limit, creating a gushing flow of 'distress oil'", so that "from
    a certain point onward, the Iran-Iraq War turned from a blessing to a curse". The fading
    of the atmosphere while the violence goes on is based on this. High prices also "induced
    greater energy efficiency, substitution to alternative sources, and further exploration
    and output by non-OPEC producers", and Saudi Arabia "had to reduce its output from 9.8
    million barrels a day in 1981, to 6.5 million in 1982 and, finally, to a mere 3.2 million
    in 1985" to hold the price. Parts 6 and 7 are based on this.
  - Bichler and Nitzan, "Still About Oil?" (2015), record 432 of the authors' archive.
    "The price of oil has
    little to do with the commodity's actual scarcity, however estimated. But it has plenty to
    do with its perceived scarcity." In the limited-flow regime the oil "was now fine-tuned by
    OPEC quotas to fit 'what the market can bear'", and "OPEC and the companies concentrated
    on raising oil prices to profit from the sabotage of inflation and stagnation they
    inflicted on the rest of the world". "In the oil sector, profits and incomes are 'all in
    the price'": the differential earnings per share of the integrated oil companies and the
    relative price of oil have a correlation of 0.83, and the figure for the whole oil and gas
    sector is "practically the same". Giving every firm of the industry the same change
    (part 5) and the two readouts of relative price and differential earnings are based on this.
    The energy conflict "serves not the end users of oil, but its owners, sellers and
    associated allies; and it does so not by cheapening oil, but by making it more expensive".

RULES MADE FOR THIS MODEL

The literature gives the direction of every part and one figure, the price multiple. It gives
no rule. These things are this model's own choices:
  - The choice of industries: BEA `211` (Oil and gas extraction), `212` (Mining, except oil and
    gas), `213` (Support activities for mining) and `324` (Petroleum and coal products), from the
    run's industry table (`industries.RESOURCE_CODES`).
  - Measuring tight ownership by the part of an industry's employees that its seven largest
    firms hold. Seven is the number of the Seven Sisters. The measure itself is this model's own.
  - The form of part 4, in which crisis supplies the cohesion that tight ownership lacks. The
    1995 paper says both that a rapid rise needs "a tight institutional framework" and that
    crisis kept prices up without "tight producer coordination". The rule follows the second.
  - Making the atmosphere rise with the yearly rise in violence and fade at a fixed rate.
  - Setting `price_multiple` to a neutral 2.0 (no source; the 1995 paper's "three to four
    times" compared one historical period of crude oil with another, and not a general limit).
  - Moving each resource firm's own priced markup toward its industry's cohesion aim (`MoveMarkup`),
    at the speed `speed`, with the employees given up for a price rise (the figure of the sabotage
    module), and the linear form of parts 5 and 7.

WHAT IS MISSING

The governments of the producing countries, which the book names first among the owners of oil,
are not in the list of firms, and neither is OPEC. The owners here are firms only. The cycle
in which oil income pays for arms imports is not modelled. The owners do not start a conflict in
this module. The "relative power of these owners" is measured only by their cohesion, and not by
their standing with government agencies. The 2002 book says that high oil prices "weaken profits in
downstream operations". The model records no purchases between firms, so no other firm pays more
for the resource and the stagflation module is not told of the price rise. The resistance module
is not told of it either. Things that have no owner, which the book says "cannot be made
'scarce'", have no firm in the list of firms and so do not appear at all.
"""
import numpy as np
from core import Scale, ScaleComponent, MoveMarkup, Publish, top_positions, squeeze
import industries as ind_table
from industries import RESOURCE_CODES

PREMIUM = "resource premium"    # this module's part of the markup; it multiplies with the other parts


def resource_industries(L, named=None, part=3 / 400):
    """The numbers of the industries that represent resource industries: the `named` ones (codes, names or indices)
    matched in the industry table, or when `named` is None, `RESOURCE_CODES` (`211`, `212`, `213`, `324`) when the
    list of firms has an industry table, and otherwise the first industries of sector 0 making up `part` of all."""
    k = L.sector_of.size
    if named is not None:
        if len(named) == 0:
            return np.zeros(0, dtype=int)
        return ind_table.of(L).indices(*named)
    if getattr(L, "industries", None) is not None:
        return L.industries.indices(*RESOURCE_CODES)
    first = np.flatnonzero(L.sector_of == 0)
    return first[:int(round(part * k))]


class Nature:
    name = "nature"
    reads = ("stagflation_intensity",)
    supplies = ("nature_open", "nature_cohesion", "nature_tightness", "nature_atmosphere",
                "nature_markup", "nature_relative_price", "nature_differential_earnings",
                "nature_share", "nature_top")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "nature_cohesion": ("Cohesion of resource owners", "index", "Average cohesion of the owners of resource industries."),
        "nature_tightness": ("Tightness of resource ownership", "index", ""),
        "nature_atmosphere": ("Atmosphere of crisis", "index", ""),
        "nature_markup": ("Markup of resource industries", "number", "Markup of the resource industries taken together."),
        "nature_relative_price": ("Relative price of resources", "times", "Their price divided by the price level of all firms."),
        "nature_differential_earnings": ("Differential earnings of resources", "times", "Their earnings per employee divided by that of all firms."),
        'nature_share': ("Resources' share of capitalization", 'share', 'Part of all capitalization.'),
        'nature_top': ("Resources' share of the top 100", 'share', "Part of the top 100's capitalization."),
    }

    def __init__(self, industries=None, part=3 / 400, core_owners=7, free_flow_markup=0.10,
                 price_multiple=2.0, speed=0.25, alarm=1.0, diffusion=0.3, volume_cost=0.5,
                 keep=0.5, top=100, per_firm_aim=True):
        self.industries = None if industries is None else tuple(industries)   # BEA codes, names or indices of the resource industries; None: industries.RESOURCE_CODES (211, 212, 213, 324)
        self.part = part                           # fallback part of all industries on hand-made test ledgers with no industry table
        self.core_owners = core_owners             # the number of largest firms whose part of the industry measures tight ownership; 7 for the "Seven Sisters" (1995 paper); the measure is this model's own, and so is the number: seven is the count of one historical group of oil companies, and the paper does not give it as a measure of tight ownership
        self.free_flow_markup = free_flow_markup   # markup of a resource industry whose owners have no cohesion; the normal markup of the sabotage module; this model's own choice
        self.price_multiple = price_multiple       # price at full cohesion as a multiple of the free-flow price (no source; 2.0 is a neutral doubling)
        self.speed = speed                         # part of the gap between the markup and the owners' aim that is closed in a year; this model's own choice
        self.alarm = alarm                         # rise in the atmosphere of crisis per unit of yearly rise in violence; this model's own choice
        self.diffusion = diffusion                 # part of the atmosphere of crisis that is lost each year; this model's own choice
        self.volume_cost = volume_cost             # employees given up per unit of proportional price rise; the figure of the sabotage module; this model's own choice
        self.keep = keep                           # smallest part of its employees a firm keeps in one year of restriction; this model's own choice
        self.top = top                             # the number of largest firms that count as dominant capital
        self.per_firm_aim = per_firm_aim           # True: move each resource firm's own priced markup toward `aim`; False: comparison industry ratio
        self.atmosphere = 0.0                      # the atmosphere of crisis, from 0 to 1
        self.last_violence = None                  # the violence of the year before; None in the first year, which counts no rise
        self._seed_history = None                  # set by a historical start: inflation and military force in the years before the first

    # ------------------------------------------------------------------ pieces of the rule

    def resource_industries(self, L):
        """Part 1: the numbers of the resource industries (resource_industries)."""
        return resource_industries(L, self.industries, self.part)

    def limited_flow_markup(self):
        """Part 5: the markup at which the price is the set multiple of the free-flow price."""
        return self.price_multiple * (1 + self.free_flow_markup) - 1

    def violence(self, L):
        """Part 3: the highest of the three kinds of violence that other modules publish."""
        A = L.accounts
        return float(np.clip(max(A.get("stagflation_intensity", 0.0), A.get("conflict", 0.0),
                                 A.get("force", 0.0)), 0.0, 1.0))

    def measure(self, L):
        """The state of each resource industry and the readouts, from the list of firms as it stands."""
        A = L.accounts
        k = L.sector_of.size
        res = self.resource_industries(L)
        wage = L.shared["wage"]
        n = np.bincount(L.ind, L.n, k)
        earnings = np.bincount(L.ind, L.n * (wage * L.priced_markup()), k)   # earnings from the markup as priced, as in the sabotage module
        markup = np.where(n > 0, earnings / (wage * np.maximum(n, 1e-12)), self.free_flow_markup)
        tight = np.zeros(k)
        for r in res:                                                     # part 2
            sizes = L.n[L.ind == r]
            if sizes.size:
                c = min(self.core_owners, sizes.size)
                tight[r] = np.partition(sizes, -c)[-c:].sum() / sizes.sum()
        cohesion = np.zeros(k)
        cohesion[res] = tight[res] + (1 - tight[res]) * self.atmosphere   # part 4
        owner = np.isin(L.ind, res)
        K, top = L.cap(), top_positions(L.cap(), np.arange(len(L)), self.top)
        has = owner.any()
        own_n = L.n[owner].sum() if has else 1.0
        out = {"res": res, "n": n, "markup": markup, "tight": tight, "cohesion": cohesion, "owner": owner}
        out["readouts"] = {
            "nature_cohesion": float(cohesion[res].mean()) if res.size else 0.0,
            "nature_tightness": float(tight[res].mean()) if res.size else 0.0,
            "nature_atmosphere": float(self.atmosphere),
            "nature_markup": float(L.markup_earnings()[owner].sum() / (wage * own_n)) if has else 0.0,
            "nature_relative_price": float((L.p[owner] * L.n[owner]).sum() / own_n
                                           / ((L.p * L.n).sum() / L.n.sum())) if has else 1.0,
            "nature_differential_earnings": float(L.earnings()[owner].sum() / own_n
                                                  / (L.earnings().sum() / L.n.sum())) if has else 1.0,
            "nature_share": float(K[owner].sum() / K.sum()),
            "nature_top": float(K[top][owner[top]].sum() / K[top].sum()),
            "nature_open": 1.0 - cohesion,                               # part 7
        }
        return out

    # ------------------------------------------------------------------ start and yearly step

    def start(self, L):
        L.add_component(PREMIUM, self.name)
        if self._seed_history:
            self.replay(self._seed_history)
        return self.measure(L)["readouts"]

    def replay(self, past):
        """Run part 3 over the years before a historical start, so the atmosphere of crisis starts where those years
        leave it. The violence of a year is the higher of military force (defence spending over the force module's
        `military_part`, from 1948) and the intensity of stagflation (consumer price inflation over the stagflation
        module's `max_rise`). Years before 1948 have only inflation. Conflict between coalitions has no series."""
        last = None
        for intensity, force in zip(past["intensity"], past["force"]):
            violence = float(np.clip(max(float(intensity), force if force is not None else 0.0), 0.0, 1.0))
            if last is not None:
                self.atmosphere = float(np.clip(self.atmosphere * (1 - self.diffusion)
                                                + self.alarm * max(0.0, violence - last), 0.0, 1.0))
            last = violence

    def propose(self, L, rng):
        # Part 3: the atmosphere of crisis rises with the onset of violence and diffuses every year.
        violence = self.violence(L)
        last = violence if self.last_violence is None else self.last_violence
        self.atmosphere = float(np.clip(self.atmosphere * (1 - self.diffusion)
                                        + self.alarm * max(0.0, violence - last), 0.0, 1.0))
        self.last_violence = violence

        m = self.measure(L)
        changes = [Publish(key, value, self.name) for key, value in m["readouts"].items()]
        res = m["res"][m["n"][m["res"]] > 0]
        if res.size == 0:
            return changes

        # Part 5: the markup follows the cohesion of the owners.
        aim = self.free_flow_markup + (self.limited_flow_markup() - self.free_flow_markup) * m["cohesion"]
        if self.per_firm_aim:
            pm = L.priced_markup()
            in_res = m["owner"]
            move = np.where(in_res, self.speed * (aim[L.ind] - pm), 0.0)
            new_pm = squeeze(pm, move, linear=L.linear_squeeze)
            # Part 6: a price rise is paid for with restriction.
            price = (1.0 + new_pm) / (1.0 + pm)
            limit = np.where(in_res, np.maximum(1.0 - self.volume_cost * np.maximum(price - 1.0, 0.0), self.keep), 1.0)
            changes += [MoveMarkup(PREMIUM, move, self.name),
                        Scale("employees", limit, self.name)]
            return changes
        markup = m["markup"]
        new = markup.copy()
        new[res] = markup[res] + self.speed * (aim[res] - markup[res])   # between the markup and the aim, both above zero
        # Part 6: a price rise is paid for with restriction.
        price = (1 + new) / (1 + markup)
        limit = np.maximum(1 - self.volume_cost * np.maximum(price - 1, 0.0), self.keep)
        ind = L.ind
        # The move of the industry's markup toward the owners' aim is made to this module's own part of the markup.
        changes += [ScaleComponent(PREMIUM, (new / markup)[ind], self.name),   # the price follows: the core (core.py, which keeps the list of firms and does the bookkeeping) works it out
                    Scale("employees", limit[ind], self.name)]
        return changes
