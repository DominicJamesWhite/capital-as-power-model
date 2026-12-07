"""Module 1: business-as-usual sabotage (Capital as Power, chapter 12).

Sabotage works through price. A firm's price is its cost plus a markup, and its earnings
per employee are the markup times the wage. The core works the price out from the wage and the
markup (see "How the price is worked out" in modules.md), so a movement of the markup under
this rule is a movement of the price against the wage, and the module proposes no price. Nobody steers the economy. Each industry follows its
own conditions, and unemployment and the capitalist share of income are totals that come out.

The rule has six parts, each tied to a passage of the book (see modules.md):
  1. Earnings come from a markup.
  2. Where an industry is not concentrated, growth of capacity beyond the normal pace of hiring
     (`hiring_growth`: natural increase plus people drawn into wage work) wears the markup down
     (sellers undercut each other). The growth counted is the hiring that firms set out to do, so
     the markup also wears down when firms seek more people than there are and bid against each
     other for them. Where hiring falls short of `hiring_growth`, unorganised sellers recover only
     up to the normal markup (setting undercut_to_normal, on; chapter 12, "Is free competition
     free of power?").
  3. Small firms expand while the markup is above the normal level and cut back below it.
  4. Where firms that act together hold an industry, the other firms' extra hiring is barred and the
     markup is held toward a target. Raising the markup costs those firms some volume. The founding of
     new firms is not barred by bodies (the green-field module's entry_by_bodies).
  5. Unemployment weakens wages against prices up to the point where production is restricted too far,
     beyond which excessive sabotage lowers owners' share of income (chapter 12, "Business as usual",
     Figures 12.1 and 12.2; Bichler and Nitzan, "Nonlinearities of the Sabotage-Redistribution Process",
     2014). Each level of unemployment has a level of the capitalist share of income that goes with it,
     and markups move toward that level over some years. The authors measure a delay for the United
     States ("Can Capitalists Afford Recovery?", 2014: the share follows unemployment three years
     earlier, as five-year averages). Closing one part in three of the gap each year is this model's
     own reading of that delay. From the postwar United States national accounts (1948 to 2019, where
     annual unemployment stayed below 10 per cent, peaking at 9.7 per cent in 1982 and 9.6 per cent in
     2010), above the unemployment at which wages keep pace with prices the level rises 0.75 for each
     point of unemployment, close to the authors' own 0.8; below it wage earners can press for more,
     and the level falls 2.6 for each point. Above `excessive_at` (0.10, separating postwar strategic
     sabotage from the 1931 to 1940 Great Depression years of 14.3 to 24.9 per cent unemployment in
     Bichler and Nitzan 2014, Figures 1 to 3), each point of unemployment lowers the target share by
     `excessive_loss` (0.63, from the 1930 to 2019 United States national accounts error-correction and
     trailing-average fits on `data/capitalist_share.csv`, down to the normal-return share) and weakens
     bodies' pricing grip in proportion, taking the fall out of above-normal margins so unconcerted
     sellers at or below the normal markup are not pushed below it.
  6. With the setting own_markups on (the default), each firm moves its own markup. Parts 2, 4 and 5 are worked out
     from the firm's own markup and from the part of its industry with which it sets its price (its
     concert): for a member of its industry's body (part 7), the part the members hold; for any other
     firm, its own share. The book: "Dominant capital, to the extent that it acts in concert, can benefit from higher
     prices ... But small companies have little political leverage and usually are unable to collude"
     (chapter 14, "Regimes of differential accumulation"); for Kalecki the markup is "a measure of
     power ... the higher the markup and its associated rate of return, the greater the implied power of
     those who set it" (chapter 12, "The markup and the target rate of return"). That markups rise with
     a firm's share inside an industry comes from US data (De Loecker, Eeckhout and Unger 2020;
     Hottman, Redding and Weinstein 2014). Traina (2018) finds the opposite: markups equal within
     industries. Using the share itself as the measure is this model's
     own choice. Part 2 undercuts each firm in proportion to its own markup against its industry's average
     (setting undercut_by_margin, on), so undercutting wears every seller's margin down by the same part,
     as it does with own_markups off. Part 5 moves each firm's markup in that same proportion when
     unemployment moves, for rises as well as falls (settings press_by_margin and press_rises_by_margin,
     both on). That is NOT a point in Capital as Power — "Can Capitalists Afford Recovery?" (2014) measures
     only the total capitalist share against unemployment. Scaling rises as well as falls by the firm's
     markup is this model's own choice, based on micro pass-through data: small firms with little share pass
     cost shifts through to prices almost in full and keep near-constant markups, while firms with high
     shares and markups have incomplete pass-through and absorb cost shifts in their margins (Amiti, Itskhoki
     and Konings, American Economic Review, 2019; De Loecker, Eeckhout and Unger 2020, section 4). It also
     keeps unemployment cycles from ratcheting high markups down against low ones inside an industry (in US
     data, 1951 to 2010, the correlation between the top 100's differential profit growth and the change in
     unemployment three years earlier is +0.08). With `respect_advantages` on, the routine target of part 4 and
     the normal floor of part 2 are scaled by each firm's standing advantages from other rules (holds on buyers,
     relative cost-cutting edge, inflation lead and war premium), and concerted resource firms held above that
     target by the nature module are not pulled down, so routine target-return pricing neither erodes advantages
     won under other rules nor subsidises lags. The module proposes each firm's
     change as an amount, and the core adds it to the amounts of the stagflation and coalitions modules for
     the same firm (MoveMarkup in core.py). With the setting own_markups off, every firm of an industry
     follows the industry's markup.

  7. Firms act together through a body of their industry that they join and pay for (#93). The book:
     exclusion "requires relentless formation and reformation of 'distributional coalitions'", which
     "has to be dynamically recreated through ever-shifting alliances" (chapter 14, "Differential
     accumulation and dominant capital"), and "collaboration is usually difficult and often impossible
     in large groups" (chapter 12). Each year a firm belongs when a year of the premium the body holds,
     on its own employees and for the part of the industry the members hold beyond its own share, is
     at least what belonging costs it. The cost is a fixed sum: lobbying, one thing such a body does,
     has "up-front costs" and is "strongly associated with firm size" (Kerr, Lincoln and Mishra 2011);
     cartels mostly include "all major firms" of their industry (Levenstein and Suslow 2011). The sum
     is DUES_YEARS. A member pays it each year to the body, which pays its staff (wage earners). Each year
     the body is the largest one in which every member gains, so a body that broke up forms again once its
     members would gain from it. A body grows as its members grow, and loses members when its industry
     fragments, when resistance weakens its grip, or when a member shrinks. No firm acts with others
     because of its rank.

Every other rate below is this model's own choice, with no source.
"""
import numpy as np
from core import (ScaleComponent, MoveMarkup, Publish, SetAttribute, Transfer, acts_in_concert, squeeze, BASE, MEMBER,
                  CONCERT, WAGE_EARNERS)

DUES = "dues to industry bodies"   # this module's part of income: what each member pays its industry's body
HIRE_JOBS = "planned unconcerted hires"   # each firm's unconcerted hiring rate times its employees (`own_hiring`)
HIRE_OF = "employees for planned hires"   # the employees `HIRE_JOBS` was worked out on (`adds=True` in mergers)


def own_hiring_rate(L):
    """Each unconcerted firm's planned hiring rate from its own markup (`Sabotage.own_hiring`), read by `greenfield`.
    Returns None when `own_hiring` or `own_markups` is off."""
    if HIRE_JOBS not in L.extra:
        return None
    of = L.extra[HIRE_OF]
    ind, k = L.ind, L.sector_of.size
    g = L.shared["hiring_growth"]
    norm = L.accounts["sabotage_normal"] * np.broadcast_to(L.accounts.get("policy_rate_markup", 1.0), k)[ind]
    excess = L.priced_markup() - norm
    unbarred = (np.broadcast_to(L.accounts.get("protection_open", 1.0), k)
                * np.broadcast_to(L.accounts.get("nature_open", 1.0), k))[ind]
    fresh = g + L.accounts["sabotage_response"] * excess * np.where(excess > 0, L.accounts["entry_open"][ind] * unbarred, 1.0)
    return np.where(of > 0, L.extra[HIRE_JOBS] / np.where(of > 0, of, 1.0), fresh)

# The yearly cost to a firm of taking part in a body that acts for its members: the median yearly lobbying spending of
# the US listed firms that lobby, 1998 to 2006, $164,000 in dollars of 1998 (Kerr, Lincoln and Mishra, "The dynamics of
# firm lobbying", NBER working paper 17577, 2011, Table 1), against wages and salaries of $35,038 for each full-time
# employee of private industries in 1998 (BEA, national accounts table 6.6D): 4.7 years of an employee's pay. Lobbying
# is one of the things such a body does (#93); the source gives no figure for trade association dues or for the cost of
# keeping prices up together, and none for the one-time cost of starting to lobby, which it finds larger.
DUES_YEARS = 4.7


class Sabotage:
    name = "sabotage"
    reads = ("unemployment", "industry_growth", "industry_sought",
             "antitrust_cartel_enforcement", "antitrust_cartel_broken")
    optional_reads = ("antitrust_cartel_enforcement", "antitrust_cartel_broken")
    supplies = ("hire_small", "hire_dominant", "entry_open", "body_share", "members_part", "members", "in_concert",
                "sabotage_normal", "sabotage_target", "sabotage_response")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "members_part": ("Employees of members of bodies", "share", "Part of all employees who work for firms that belong to their industry's body."),
        "members": ("Members of bodies", "number", "Firms that belong to their industry's body and pay for it."),
        "in_concert": ("Concert", "share", "Each industry's Herfindahl-Hirschman index with each body counted as one seller, averaged over industries by employees."),
    }

    def __init__(self, normal_markup=0.10, target_markup=0.30, erosion=1.0, response=0.5,
                 hold=0.1, share_gain=0.75, labour_gain=2.6, gain_years=3.0, labour_holds_at=0.05, volume_cost=0.5,
                 own_markups=True, undercut_by_margin=True, dues=DUES_YEARS, press_by_margin=True,
                 press_rises_by_margin=True, undercut_to_normal=True, respect_advantages=True, own_hiring=True,
                 excessive_at=0.10, excessive_loss=0.63, resistance_shift=0.05):
        self.normal_markup = normal_markup    # the markup at which small firms neither expand nor cut back
        self.target_markup = target_markup    # the markup dominant capital holds an industry toward
        self.erosion = erosion                # fall in the markup per unit of capacity growth beyond the growth of the working population (part 2)
        self.response = response              # extra hiring by small firms per unit of markup above normal (part 3)
        self.hold = hold                      # yearly speed at which a fully held industry approaches the target (part 4)
        self.volume_cost = volume_cost        # employment given up by dominant firms per unit of price rise (part 4)
        self.share_gain = share_gain          # rise in the capitalist share that goes with each unit of unemployment between labour_holds_at and excessive_at (part 5)
        self.labour_gain = labour_gain        # fall in that level for each unit of unemployment below the level below: the strength of wage earners when few are without work (part 5)
        self.excessive_at = excessive_at      # unemployment beyond which restricting production further turns from strategic to excessive sabotage (Bichler and Nitzan 2014)
        self.excessive_loss = excessive_loss  # fall in the capitalist share's target level per unit of unemployment above excessive_at (1930-2019 US national accounts; 0 switches excessive sabotage off)
        self.gain_years = gain_years          # years that the share lags behind unemployment: each year 1 / gain_years of the gap is closed
        self.standing = 0.0                   # the gain in the share that unemployment has brought so far, by industry
        self._seed_standing = None
        self.labour_holds_at = labour_holds_at  # unemployment at which wages keep pace with prices: the strength of labour
        self.resistance_shift = resistance_shift  # rise in that level of unemployment at full resistance (no source)
        self.dues = dues                      # yearly cost of belonging to a body, in years of a US employee's pay (DUES_YEARS)
        self.press_by_margin = press_by_margin  # True: with own_markups, when wage earners press (part 5), each firm's margin falls in
                                              # proportion to its own markup against its industry's. False: every firm by the same amount.
        self.press_rises_by_margin = press_rises_by_margin  # True: with own_markups and press_by_margin, rises from part 5 also move in
                                              # proportion to each firm's markup against its industry's, conserving the industry's share move.
        self.undercut_to_normal = undercut_to_normal  # True: when hiring falls short of workforce growth, part 2 restores markups only up to
                                              # the normal markup. False: part 2 raises markups above normal as well.
        self.respect_advantages = respect_advantages  # True: with own_markups, routine target-return pricing (part 4) and normal recovery (part 2) scale the target and normal level by each firm's standing non-base advantages, without pulling down resource firms held above target by the nature module. False: compare the whole priced markup against the flat target.
        self.own_hiring = own_hiring          # True: with own_markups, each unconcerted firm sets its hiring and cutback rate from its own markup against normal, so firms with the thinnest markups cut back production first (chapter 12, "Is free competition free of power?"). False: every unconcerted firm in an industry hires at the industry average.
        self.bodies = []                      # this year's changes to the bodies, returned with the year's other changes
        self.own_markups = own_markups        # True: each firm moves its own markup from its own position (part 6).
                                              # False: every firm of an industry follows the industry's markup.
        self.undercut_by_margin = undercut_by_margin  # True: with own_markups, part 2 undercuts each firm in proportion to its
                                              # markup against its industry's. False: every firm by the same amount.

    def industry_state(self, L, member=None):
        """Employees, the part held by the largest seller, and markup, for each industry.

        A seller is a body with its members (`member`, default: the record MEMBER) or a firm that belongs to none, so
        the part held is the larger of the part the members of the industry's body hold and the largest share of a
        firm outside it. It is raised to the part held by a second country's own group and by dominant capital
        across a border."""
        k = L.sector_of.size
        if member is None:
            member = (L.extra[MEMBER] > 0.5) if MEMBER in L.extra else np.zeros(len(L), dtype=bool)
        n = np.bincount(L.ind, L.n, k)
        held = np.bincount(L.ind[member], L.n[member], k)
        alone = np.zeros(k)
        np.maximum.at(alone, L.ind[~member], L.n[~member])
        held = np.maximum(held, alone)
        priced = L.markup_earnings()          # earnings from the markup alone: interest and other income are left out
        # The rule works on the markup that firms price for. Where goods were unsold (another module), each
        # firm's earnings are divided by the part of them that it received; without that module the division is by 1.
        priced = priced / L.components.get("sales shortfall", 1.0)
        earnings = np.bincount(L.ind, priced, k)
        safe = np.maximum(n, 1e-12)
        markup = np.where(n > 0, earnings / (L.shared["wage"] * safe), self.normal_markup)
        held = held / safe
        held = np.maximum(held, L.accounts.get("second_country_held", 0.0))   # the part held by a second country's own dominant group (another module); 0 without it
        held = np.minimum(1.0, held + L.accounts.get("foreign_held", 0.0))   # the part owned by dominant capital across a border (another module); 0 without it
        return n, held, markup

    def hiring(self, L, held, markup, held_rise, dominant_markup=None):
        g = L.shared["hiring_growth"]
        # the normal markup moves with the normal rate of return (another module); the number is 1 without it
        excess = markup - self.normal_markup * L.accounts.get("policy_rate_markup", 1.0)
        unbarred = L.accounts.get("protection_open", 1.0)   # part of each industry not under a protection (another module); 1 without it
        unbarred = unbarred * L.accounts.get("nature_open", 1.0)   # part of each industry that owners of nature leave open (another module); 1 without it
        small = g + self.response * excess * np.where(excess > 0, (1 - held) * unbarred, 1.0)   # entry barred where held
        n = np.bincount(L.ind, L.n, L.sector_of.size)
        pack = (small * n * (1 - held)).sum() / max((n * (1 - held)).sum(), 1e-12)
        dominant = min(g, pack) - self.volume_cost * held_rise / (1 + (markup if dominant_markup is None else dominant_markup))
        return small, dominant

    def staff(self, L):
        """Model employees for one US employee, the unit the green-field module measures new firms in
        (greenfield.us_employee), fixed for the run."""
        from modules.greenfield import us_employee
        return us_employee(L)

    def _cartel_keep(self, L, counts):
        """Fraction of a body's price-fixing gain left after expected Sherman §1 treble-damage fines
        (`antitrust` module; 1 when no antitrust cartel enforcement is in force or in a second country)."""
        e = float(np.clip(L.accounts.get("antitrust_cartel_enforcement", 0.0), 0.0, 1.0))
        if e <= 0.0:
            return np.ones_like(counts, dtype=float)
        from modules.antitrust import cartel_detection_chance, CARTEL_LEAK_RATE, CARTEL_FINE_MULTIPLE
        keep = 1.0 - CARTEL_FINE_MULTIPLE * cartel_detection_chance(counts, e, CARTEL_LEAK_RATE)
        return keep

    def join(self, L, member, grip):
        """Part 7: who belongs to the body of each industry this year.

        A firm belongs when what it gains by setting its price with the members, net of any expected
        antitrust cartel fine (`antitrust_cartel_enforcement`), is at least what belonging costs it.
        What it gains is a year of the premium that the body holds over the normal markup (`target_markup`
        less `normal_markup`, times the grip that resistance and antitrust prosecutions leave), on its own
        employees, for the part of its industry that the members hold beyond its own share, with itself
        among them. What it costs is `dues` years of a US employee's pay, counted in model employees
        (staff). A firm whose earnings at the start of the year do not cover that cost cannot pay it, and
        does not belong. `member` is the body the firm weighs belonging to (bodies_formed). Returns who
        belongs."""
        k = L.sector_of.size
        n_j = np.maximum(np.bincount(L.ind, L.n, k), 1e-300)
        share = L.n / n_j[L.ind]
        held = np.bincount(L.ind[member], share[member], k)
        with_it = held[L.ind] + np.where(member, 0.0, share)
        g = grip[L.ind] if np.ndim(grip) else grip
        gain = L.shared["wage"] * L.n * (self.target_markup - self.normal_markup) * g * (with_it - share)
        e = float(np.clip(L.accounts.get("antitrust_cartel_enforcement", 0.0), 0.0, 1.0))
        if e > 0.0:
            counts = np.bincount(L.ind[member], minlength=k)[L.ind] + np.where(member, 0, 1)
            keep = self._cartel_keep(L, counts)
            if "country" in L.extra:
                keep = np.where(L.extra["country"] > 1.5, 1.0, keep)
            gain = gain * keep
        dues = self.dues * self.staff(L) * L.shared["wage"]
        return (gain >= dues) & (L.earnings() >= dues)

    def bodies_formed(self, L, grip):
        """Part 7: the members of each industry's body this year, as firms form and re-form bodies.

        Every firm is first counted as a member, and firms leave until each that stays gains at least what
        belonging costs it (join). This is the largest body in which every member gains. So a body that broke up,
        for example when an eruption or an antitrust prosecution suspended the hold, forms again once its members
        would gain from it: exclusion "requires relentless formation and reformation of 'distributional coalitions'"
        (chapter 14, "Differential accumulation and dominant capital"). Where cartels were legal, in Finnish
        manufacturing from 1951 to 1990 (Hyytinen, Steen and Toivanen 2018) and under the 1934 US NIRA codes
        (Cole and Ohanian 2004), nearly all major industries cartelized; under Sherman §1 enforcement, multi-firm
        exposure risk shrinks large NIRA-style associations down to tight oligopolies where every member's net
        gain still covers `dues`."""
        e = float(np.clip(L.accounts.get("antitrust_cartel_enforcement", 0.0), 0.0, 1.0))
        if e <= 0.0 and not np.ndim(grip):
            member = np.ones(len(L), dtype=bool)
            for _ in range(len(L) + 1):
                stays = self.join(L, member, grip)
                if np.array_equal(stays, member):
                    break
                member = stays
            return member
        count, k = len(L), L.sector_of.size
        if count == 0:
            return np.zeros(0, dtype=bool)
        dues = self.dues * self.staff(L) * L.shared["wage"]
        able = np.flatnonzero(L.earnings() >= dues)
        if not able.size:
            return np.zeros(count, dtype=bool)
        n_j = np.maximum(np.bincount(L.ind, L.n, k), 1e-300)
        order = able[np.lexsort((-L.n[able], L.ind[able]))]
        ind_o = L.ind[order]
        share_o = L.n[order] / n_j[ind_o]
        # Grouped rank (1, 2, ..., M_j) and cumulative share H_r within each industry.
        starts = np.r_[0, np.flatnonzero(ind_o[1:] != ind_o[:-1]) + 1]
        first_idx = np.repeat(starts, np.diff(np.r_[starts, order.size]))
        rank = np.arange(order.size) - first_idx + 1
        csum = np.cumsum(share_o)
        base_csum = np.where(starts > 0, csum[np.maximum(starts - 1, 0)], 0.0)
        H_r = csum - np.repeat(base_csum, np.diff(np.r_[starts, order.size]))
        g_o = grip[ind_o] if np.ndim(grip) else grip
        gain_o = L.shared["wage"] * L.n[order] * (self.target_markup - self.normal_markup) * g_o * (H_r - share_o)
        keep_o = self._cartel_keep(L, rank)
        if "country" in L.extra:
            keep_o = np.where(L.extra["country"][order] > 1.5, 1.0, keep_o)
        ok = (gain_o * keep_o >= dues) & (keep_o >= 0.0)
        best_r = np.zeros(k, dtype=int)
        if np.any(ok):
            np.maximum.at(best_r, ind_o[ok], rank[ok])
        member = np.zeros(count, dtype=bool)
        member[order[rank <= best_r[ind_o]]] = True
        return member

    def acting_with(self, L, n, held, member):
        """The part of its industry with which each firm sets its price (CONCERT): for a firm that acts in concert
        (core.acts_in_concert), the part the members of its industry's body hold, raised to the part held by a second
        country's own group and by dominant capital across a border; its own share for any other firm."""
        k = L.sector_of.size
        safe = np.maximum(n, 1e-12)
        own = L.n / safe[L.ind]
        group = np.bincount(L.ind[member], L.n[member], k) / safe
        group = np.maximum(group, L.accounts.get("second_country_held", 0.0))
        group = np.minimum(1.0, group + L.accounts.get("foreign_held", 0.0))
        return np.where(acts_in_concert(L, member), np.maximum(group[L.ind], own), own)

    def readouts(self, L, n, held, member, acts_with):
        """The bodies' readouts: the part of each industry that the firms acting together hold, the part of all
        employees who work for members of a body, the number of members, and the employees' average concert. For
        each industry that average is the Herfindahl-Hirschman index with each body counted as one seller; the
        readout averages it over industries by their employees."""
        total = max(float(L.n.sum()), 1e-300)
        return {"body_share": held, "members_part": float(L.n[member].sum() / total),
                "members": float(member.sum()), "in_concert": float((L.n * acts_with).sum() / total)}

    def _own_hiring(self, L, n, held, member, firm_markup, top_rise, top_markup):
        """Each unconcerted firm's hiring rate from its own markup (`own_hiring`), and the resulting industry rates."""
        ind, k = L.ind, L.sector_of.size
        at = lambda x: x[ind] if np.ndim(x) else x
        g = L.shared["hiring_growth"]
        norm = self.normal_markup * at(L.accounts.get("policy_rate_markup", 1.0))
        excess = firm_markup - norm
        unbarred = at(L.accounts.get("protection_open", 1.0)) * at(L.accounts.get("nature_open", 1.0))
        own_small = g + self.response * excess * np.where(excess > 0, (1.0 - at(held)) * unbarred, 1.0)
        free = ~acts_in_concert(L, member)
        n_free = np.bincount(ind[free], L.n[free], k)
        ind_markup = np.where(n > 0, np.bincount(ind, L.n * firm_markup, k) / np.maximum(n, 1e-12), self.normal_markup)
        fallback = g + self.response * (ind_markup - self.normal_markup * L.accounts.get("policy_rate_markup", 1.0))
        small = np.where(n_free > 0, np.bincount(ind[free], (L.n * own_small)[free], k) / np.maximum(n_free, 1e-12), fallback)
        pack = (small * n * (1.0 - held)).sum() / max((n * (1.0 - held)).sum(), 1e-12)
        dominant = min(g, pack) - self.volume_cost * top_rise / (1.0 + top_markup)
        return own_small, small, dominant

    def start(self, L):
        # This module owns the base markup. The base is a level: the markup a firm would have if no
        # gain or loss made by another rule stood on top of it. It multiplies with the other components.
        L.add_component(BASE, self.name)
        self.standing = 0.0 if self._seed_standing is None else float(self._seed_standing)
        # Part 7: the bodies, formed as in every later year (bodies_formed). In a merger the buyer keeps its own place
        # until the next year's decision; a new firm belongs to nothing until it decides to join.
        L.add_component(DUES, self.name, kind="income", transfers=True)
        member = self.bodies_formed(L, 1.0)
        L.add_attribute(MEMBER, member.astype(float), 0.0, owner=self.name)
        n, held, markup = self.industry_state(L, member)
        acts_with = self.acting_with(L, n, held, member)
        L.add_attribute(CONCERT, acts_with, 0.0, owner=self.name)
        if self.own_markups and self.own_hiring:
            own_small, small, dominant = self._own_hiring(L, n, held, member, L.priced_markup(), np.zeros_like(markup), markup)
            L.add_attribute(HIRE_JOBS, L.n * own_small, 0.0, adds=True, owner=self.name)
            L.add_attribute(HIRE_OF, L.n.copy(), 0.0, adds=True, owner=self.name)
        else:
            small, dominant = self.hiring(L, held, markup, np.zeros_like(markup))
        return {"hire_small": small, "hire_dominant": dominant, "entry_open": 1 - held,
                "sabotage_normal": float(self.normal_markup), "sabotage_target": float(self.target_markup),
                "sabotage_response": float(self.response),
                "industry_growth": np.full(markup.size, L.shared["hiring_growth"]),
                **self.readouts(L, n, held, member, acts_with)}

    def propose(self, L, rng):
        grip = 1 - min(1.0, L.accounts.get("resistance", 0.0))                    # coordination weakens under resistance
        grip = grip * (1 - L.accounts.get("eruption_frees_markups", 0.0))         # an eruption suspends the hold (another module); 0 without it
        if self.excessive_loss > 0:
            exc_u = max(0.0, float(L.accounts["unemployment"]) - max(self.labour_holds_at, self.excessive_at))
            grip = grip * max(0.0, 1.0 - (self.excessive_loss / max(self.target_markup - self.normal_markup, 1e-6)) * exc_u)
        broken = L.accounts.get("antitrust_cartel_broken", 0.0)
        if np.any(np.asarray(broken) > 0.0):
            grip = grip * np.clip(1.0 - np.broadcast_to(np.asarray(broken, dtype=float), L.sector_of.size), 0.0, 1.0)
        # Part 7: each firm decides whether to belong to its industry's body this year, and each member pays its dues
        # to the body, which pays them to its staff.
        member = self.bodies_formed(L, grip)
        dues = np.where(member, self.dues * self.staff(L) * L.shared["wage"], 0.0)
        n, held, markup = self.industry_state(L, member)
        acts_with = self.acting_with(L, n, held, member)
        self.bodies = [SetAttribute(MEMBER, member.astype(float), self.name), SetAttribute(CONCERT, acts_with, self.name)]
        self.bodies += [Publish(key, value, self.name) for key, value in self.readouts(L, n, held, member, acts_with).items()]
        if dues.sum() > 0:
            self.bodies.append(Transfer(DUES, payer=dues, receiver=WAGE_EARNERS, source=self.name))
        g, u = L.shared["hiring_growth"], L.accounts["unemployment"]
        # Part 2 works on the hiring that firms set out to do. In a year when they sought more people than the
        # working population held, they hired fewer than they sought, and they bid against each other for them.
        growth = L.accounts.get("industry_sought", L.accounts["industry_growth"])
        # Firms that closed took their capacity out of the industry (the failure module). Their buyers turn to the
        # firms that are left, so the part of the industry's employees that closed firms had counts as growth
        # that did not take place; 0 when no firm failed.
        growth = growth - L.accounts.get("failed_by_industry", 0.0)
        # Resistance strengthens labour: wages then keep pace with prices at a higher level of unemployment.
        # The strength of organised labour in each industry (another module) takes the place of popular resistance here.
        labour = L.accounts.get("labour_strength_by_industry", L.accounts.get("resistance", 0.0))
        holds_at = self.labour_holds_at + self.resistance_shift * labour
        holds_at = holds_at + L.accounts.get("second_country_labour", 0.0)       # a second country's own strength of labour (another module); 0 without it
        # Part 5. Unemployment sets a level for the capitalist share, and the share moves toward it. What has
        # been gained so far is remembered, so a year of unchanged unemployment adds only what is still missing.
        # When fewer people are without work than at that level, employers compete for them and wage earners press
        # for higher wages; each point of unemployment below the level then lowers the share by labour_gain.
        # Beyond excessive_at, restricting output further cuts into owners' share by excessive_loss down to the
        # normal-return share (chapter 12, Figures 12.1 and 12.2; Bichler and Nitzan 2014).
        if self.excessive_loss > 0:
            peak_at = np.maximum(holds_at, self.excessive_at)
            strat = np.minimum(u, peak_at) - holds_at
            exc = np.maximum(u - peak_at, 0.0)
            level = np.where(strat > 0, self.share_gain * strat, self.labour_gain * strat) - self.excessive_loss * exc
            norm_m = self.normal_markup * L.accounts.get("policy_rate_markup", 1.0)
            norm_s = norm_m / (1.0 + norm_m)
            cur_s = markup / (1.0 + markup)
            level = np.where(exc > 0, np.maximum(level, self.standing - np.maximum(cur_s - norm_s, 0.0)), level)
        else:
            exc = np.zeros_like(holds_at)
            gap = u - holds_at
            level = np.where(gap > 0, self.share_gain * gap, self.labour_gain * gap)
        gain = (level - self.standing) / self.gain_years
        self.standing = self.standing + gain
        wages = gain * (1 + markup) ** 2          # a share s is a markup of s / (1 - s), so a small rise ds of the share is ds (1 + markup)^2 of markup
        wages = wages + L.accounts.get("currency_markup", 0.0)                    # a devaluation raises prices against wages (the currencies module); 0 without it
        undercut = -(1 - held) * self.erosion * (growth - g)                     # part 2
        if self.undercut_to_normal:
            normal = self.normal_markup * L.accounts.get("policy_rate_markup", 1.0)
            undercut = np.where(undercut > 0, np.minimum(undercut, np.maximum(normal - markup, 0.0)), undercut)
        held_rise = held * self.hold * (self.target_markup * grip + self.normal_markup * (1 - grip) - markup)   # part 4
        if self.own_markups:
            return self.firm_by_firm(L, n, held, gain, growth - g, grip, acts_with, member, exc) + self.bodies
        # Part 4 adds the three changes. A rise is added; a fall is taken out of the margin as a part of what
        # is left, so it can take the markup close to nothing but never through it (squeeze in core.py).
        change = wages + undercut + held_rise
        new = squeeze(markup, change, linear=L.linear_squeeze)
        # Wage earners take back only what owners still hold. Where the squeeze left part of a fall untaken, the
        # part of it that wage earners pressed for is not counted as taken back, and stays in the share's gain.
        untaken = np.maximum(new - (markup + change), 0.0)
        share_fall = np.minimum(gain * (1 + markup) ** 2, 0.0)
        falls = (share_fall + np.minimum(wages - gain * (1 + markup) ** 2, 0.0) + np.minimum(undercut, 0.0)
                 + np.minimum(held_rise, 0.0))
        pressed = np.where(falls < 0, share_fall / np.where(falls < 0, falls, 1.0), 0.0)
        self.standing = self.standing + pressed * untaken / (1 + markup) ** 2
        eff_held = (np.minimum(np.maximum(held_rise, 0.0), np.maximum(new - markup, 0.0))
                    if self.excessive_loss > 0 else np.maximum(held_rise, 0.0))
        small, dominant = self.hiring(L, held, new, eff_held)
        # The rule moves the markup of the industry as a whole. The change is proposed to the base
        # markup of every firm in the industry, in proportion. At the end of the year the core sets
        # the movement against what stands in the firm's other components that multiply with the base: a fall
        # first takes away standing gains (such as a lead from price rises), and a rise first
        # restores standing losses (such as what was given up for unsold goods). Only the rest
        # stays in the base. See Model._net in core.py and "What each component that multiplies the markup
        # holds" in modules.md. No firm's markup is changed by that reckoning.
        return [ScaleComponent(BASE, (new / markup)[L.ind], self.name),   # the price follows: the core works it out
                Publish("hire_small", small, self.name),
                Publish("hire_dominant", dominant, self.name),
                Publish("entry_open", 1 - held, self.name)] + self.bodies

    def firm_by_firm(self, L, n, held, gain, outgrown, grip, acts_with, member, exc=0.0):
        """Part 6: each firm moves its own markup, from its own position in its industry.

        The three changes of parts 2, 4 and 5 are worked out for each firm from its own markup and from the
        part of its industry with which it sets its price. For a firm that sets its price together with the
        group that holds its industry (core.acts_in_concert), that part is the part the group holds. For any other
        firm it is the firm's own share of its industry's employees. So a firm with a large share, or one
        that acts with others, holds its markup towards the target and is little undercut. A small firm on
        its own is undercut in full and holds almost nothing. The industry's markup is the average of its
        firms' markups, weighted by employees; the hiring rates of part 3 read it."""
        ind, k = L.ind, L.sector_of.size
        at = lambda x: x[ind] if np.ndim(x) else x          # an industry's number, for each of its firms
        safe = np.maximum(n, 1e-12)
        m = L.priced_markup()                                        # each firm's markup, as its price asks it
        group = acts_in_concert(L, member)                           # acts_with: the part of its industry a firm sets its price with
        pressed_share = at(gain) * (1 + m) ** 2                                       # part 5, at the firm's own markup
        clipped = np.zeros(len(L))
        exc_down = (self.excessive_loss > 0) & np.asarray((exc > 0) & (gain < 0))
        if self.press_by_margin:
            # Wage earners take back only what owners still hold: when they press, each firm's margin falls by the same
            # part, in proportion to its own markup against its industry's average weighted by employees. A firm with
            # almost no margin left gives up almost nothing, where an equal fall would square its markup every year.
            # With press_rises_by_margin on, rises when unemployment weakens wages move in the same proportion, so the
            # industry's share move is conserved and relative markups inside an industry are unchanged, as with
            # own_markups off.
            average_m = np.bincount(ind, L.n * m, k) / safe
            ratio = np.where(at(average_m) > 0, m / np.where(at(average_m) > 0, at(average_m), 1.0), 1.0)
            if self.press_rises_by_margin:
                pressed_share = at(gain * (1 + average_m) ** 2) * ratio
            else:
                pressed_share = np.where(pressed_share < 0, pressed_share * ratio, pressed_share)
            if np.any(exc_down):
                norm_f = self.normal_markup * at(L.accounts.get("policy_rate_markup", 1.0))
                above = np.maximum(m - norm_f, 0.0)
                above_avg = np.bincount(ind, L.n * above, k) / safe
                above_ratio = np.where(at(above_avg) > 0, above / np.where(at(above_avg) > 0, at(above_avg), 1.0), 0.0)
                raw_exc = at(gain * (1 + average_m) ** 2) * above_ratio
                exc_fall = np.maximum(raw_exc, -above)
                clipped = np.where(at(exc_down), exc_fall - raw_exc, 0.0)
                pressed_share = np.where(at(exc_down), exc_fall, pressed_share)
        elif np.any(exc_down):
            norm_f = self.normal_markup * at(L.accounts.get("policy_rate_markup", 1.0))
            above = np.maximum(m - norm_f, 0.0)
            exc_fall = np.maximum(pressed_share, -above)
            clipped = np.where(at(exc_down), exc_fall - pressed_share, 0.0)
            pressed_share = np.where(at(exc_down), exc_fall, pressed_share)
        wages = pressed_share + at(L.accounts.get("currency_markup", 0.0))
        undercut = -(1 - acts_with) * self.erosion * at(outgrown)                      # part 2
        if self.undercut_by_margin:
            # Undercutting wears every seller's margin down by the same part: a firm is undercut in proportion to its
            # own markup against its industry's average markup, weighted by employees. A firm at the average is
            # undercut by the whole amount, and a firm with almost no margin left by almost nothing. Only a fall is
            # shared so. Where the industry's firms hired more slowly than the working population grew, a rise in
            # proportion to a firm's markup against an average that one large firm with almost no margin holds down
            # would multiply the markups of the small firms of its industry many times in a year.
            average = np.bincount(ind, L.n * m, k) / safe
            ratio = np.where(at(average) > 0, m / np.where(at(average) > 0, at(average), 1.0), 1.0)
            undercut = np.where(undercut < 0, undercut * ratio, undercut)
        if self.respect_advantages:
            sm = np.maximum(L.stacking_markup(), 1e-300)
            mult = m / sm
            if "standing cost edge" in L.extra:
                s = L.extra["standing cost edge"]
                lvl = np.bincount(ind, L.n * s, k) / safe
                mult = mult * np.where(lvl[ind] > 0, s / np.maximum(lvl[ind], 1e-300), 1.0)
            price_lead = np.zeros(len(L))
            if "ahead of wages" in L.extra:
                price_lead = price_lead + np.minimum(L.extra["ahead of wages"], np.log1p(np.maximum(m, 0.0)))
            if "war gain" in L.extra:
                price_lead = price_lead + np.minimum(L.extra["war gain"], np.log1p(np.maximum(m, 0.0)))
            with_advantages = lambda level: ((1.0 + at(level)) * np.exp(price_lead) - 1.0) * mult
        else:
            with_advantages = lambda level: at(level)
        if self.undercut_to_normal:
            # Unwillingness to sell below a normal return restores an unorganised seller's markup only as far as the
            # normal markup (chapter 12, "Is free competition free of power?"); holding or raising markups above normal
            # comes from acting in concert (part 4, and the stagflation module) or from unemployment weakening wages.
            normal = with_advantages(self.normal_markup * L.accounts.get("policy_rate_markup", 1.0))
            undercut = np.where(undercut > 0, np.minimum(undercut, np.maximum(normal - m, 0.0)), undercut)
        target = with_advantages(self.target_markup * grip + self.normal_markup * (1 - grip))
        held_rise = acts_with * self.hold * (target - m)                              # part 4
        if self.respect_advantages:
            nature_held = at(np.asarray(L.accounts.get("nature_open", 1.0)) < 1.0)
            held_rise = np.where(nature_held & (m > target), 0.0, held_rise)
        change = wages + undercut + held_rise
        new = squeeze(m, change, linear=L.linear_squeeze)
        # Wage earners take back only what owners still hold, as in the rule for a whole industry. The part of a
        # firm's fall that the squeeze left untaken and that wage earners pressed for stays in the share's gain
        # of the firm's industry, as an average over its firms weighted by employees.
        untaken = np.maximum(new - (m + change), 0.0)
        share_fall = np.minimum(pressed_share, 0.0)
        falls = share_fall + np.minimum(wages - pressed_share, 0.0) + np.minimum(undercut, 0.0) + np.minimum(held_rise, 0.0)
        pressed = np.where(falls < 0, share_fall / np.where(falls < 0, falls, 1.0), 0.0)
        self.standing = self.standing + np.bincount(ind, L.n * (pressed * untaken + clipped) / (1 + m) ** 2, k) / safe
        # The industry's new markup, read by the hiring rates. The firms that act together give up hiring for their
        # own rise.
        markup = np.where(n > 0, np.bincount(ind, L.n * new, k) / safe, self.normal_markup)
        top = group
        n_top = np.bincount(ind[top], L.n[top], k)
        top_safe = np.maximum(n_top, 1e-12)
        eff_held = (np.minimum(np.maximum(held_rise[top], 0.0), np.maximum((new - m)[top], 0.0))
                    if self.excessive_loss > 0 else np.maximum(held_rise[top], 0.0))
        top_rise = np.bincount(ind[top], L.n[top] * eff_held, k) / top_safe
        top_markup = np.where(n_top > 0, np.bincount(ind[top], L.n[top] * new[top], k) / top_safe, markup)
        extra = []
        if self.own_hiring and HIRE_JOBS in L.extra:
            own_small, small, dominant = self._own_hiring(L, n, held, member, new, top_rise, top_markup)
            extra = [SetAttribute(HIRE_JOBS, L.n * own_small, self.name),
                     SetAttribute(HIRE_OF, L.n.copy(), self.name)]
        else:
            small, dominant = self.hiring(L, held, markup, top_rise, top_markup)
        # The module proposes the amount. The core adds it to the amounts that other modules propose for the same
        # firm in the year (the stagflation and coalitions modules) and moves the markup once by the sum.
        return [MoveMarkup(BASE, change, self.name),   # the price follows: the core works it out
                Publish("hire_small", small, self.name),
                Publish("hire_dominant", dominant, self.name),
                Publish("entry_open", 1 - held, self.name),
                Publish("sabotage_normal", float(self.normal_markup), self.name),
                Publish("sabotage_target", float(self.target_markup), self.name),
                Publish("sabotage_response", float(self.response), self.name)] + extra
