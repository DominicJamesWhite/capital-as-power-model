"""Module 23: protections as barred entry.

THE RULE IN PLAIN WORDS

A protection is a patent, a copyright, a licence, a concession or an exclusive contract. It
is a right, enforced by government agencies, to keep others out. A firm that holds one sells at
a markup above the markup of its unprotected neighbours, and other firms cannot enter beside
it. The module holds no knowledge, invention or productivity. It holds only the protection,
which is what the book says is capitalized.

  1. The tie. Each firm has a tie to government agencies, between 0 and 1: its own share of its
     industry's employees (setting `tie_by_own_share`, on; with it off for comparisons, its
     concert from the bodies of the sabotage module). Whereas trade associations lobby together
     for sector-wide rules, individual firms lobby alone for firm-specific protections that keep
     rivals out (Bombardini and Trebbi 2012), and lobbying is "highly persistent" and "strongly
     associated with firm size" because of its "up-front costs" (Kerr, Lincoln and Mishra 2011).
     A firm's worth does not enter its tie, so no firm wins a protection because it ranks high.
  2. Grants. Each year a firm that holds no protection gets one with a small probability.
     The probability has a part that every firm has and a part in proportion to the tie.
     A protection lasts `term` years (10 by default).
  3. What a protection does to the markup. The module owns one part of the markup, the
     protection premium. Each year it sets the premium of a protected firm to a fixed number
     above 1, and the premium of every other firm to 1. The premium multiplies the firm's
     own markup. The module changes nothing else in a firm's earnings. The premium is one of
     the three parts of the markup that hold the same buyers, with the premiums of the price
     leaders and wants modules (see "How modules share a quantity" in modules.md). The
     firm's price moves with its markup, and the wage does not. In the year of the grant the
     firm gives up employees in proportion to the rise of its price.
  4. What a protection does to entry. The module publishes, for each industry, the part of
     the industry that is not under protection. The part under protection is the protected
     firms' share of the industry's employees. In proportion to that part:
       - the green-field module founds fewer new firms
       - the sabotage module allows less of the extra hiring that a high markup would
         otherwise bring
     Both modules read the number, and it is 1 when this module is off.
  5. Lapse and renewal. When the term is over, the protection is renewed for another
     `term` years with a probability equal to the firm's tie. Otherwise it lapses. The premium of a
     firm whose protection lapses goes back to 1 at once.
  6. Enforcement. A protection is worth what its enforcement is worth. The module multiplies
     the extra markup in part 3 and the limit on entry in part 4 by 1 minus the level of
     popular resistance.
  7. Readouts. The module publishes:
       - the part of all employees that works for protected firms
       - the part of the 100 largest firms that hold a protection, as a readout
       - the average tie of the 100 largest, as a readout
       - the markup of protected firms against their unprotected neighbours, at the start of
         the year
       - the numbers of grants, renewals and lapses

The module keeps on each firm the years its protection has left and (`keep_on_merge` on) the
share of its employees covered by a protection. In a merger, the buyer keeps whichever
remaining protection term is longer — its own or that of any firm it bought — weighted across
the patented share of the merged firm's employees, so a large buyer that acquires a protected
startup keeps that startup's patent and patent earnings for its remaining years without turning
its existing unpatented divisions into a patent monopoly. With `keep_on_merge` off, the buyer
keeps only its own number and a bought firm's protection ends.

WHAT IT IS BASED ON

  - Chapter 12, "Immaterial assets". "The real issue is not whether Microsoft's knowledge
    'originates' inside or outside the company, but whether that knowledge - whatever its
    source - can be protected. Note that on its books, Microsoft - like any other corporation
    - capitalizes not the invention itself, but the patent or copyright that defends it. And
    by now the reason shouldn't be surprising: unless the innovation is protected, everyone
    can use it, and what everyone can use nobody can profit from. Conclusion: a corporation -
    no matter how 'innovative' it claims to be - can only capitalize the protection of
    knowledge, never the knowledge itself." This is why part 3 gives the extra markup to the
    protection and to nothing else.
  - Chapter 12, "The differential underpinnings of universal sabotage". "For the profits of one
    owner (or a coalition of owners) to beat the average, others must be prevented from
    accessing the same earnings." The means "include direct limitations, such as predatory
    pricing, formal and informal collusion, advertising and exclusive contracts. They also
    include broader strategies like targeted education, patent and copyright laws, industrial
    policies, financial regulations, preferential tax treatment, legal monopolies". "For the
    benefiting owner, the differential gain accrues because the necessary industrial
    limitation is borne by other owners." And: "when exclusion cannot be ensured, like in the
    case of software development or the manufacturing of microchips, soaring production often
    overshoots into excess capacity and falling profits". Part 4 is based on these sentences.
  - Chapter 13, "Government capitalized". "The owners of Microsoft can profit differentially
    from this software only insofar as they can prevent others from using it without pay. And
    this prevention depends crucially on the existence and enforcement of intellectual
    property rights - that is, on the extent to which Microsoft can harness the government
    apparatus to its own end. Now negate this ability and assume that the government no longer
    protects Microsoft's software. The most likely result is that Microsoft's earnings and
    capitalization will drop sharply if not collapse altogether. The magnitude of the drop
    represents the extent to which Microsoft capitalizes the government." Part 5 turns this
    thought experiment into something that can happen in any year. The footnote adds that
    Microsoft earns most of its profit where "software piracy can cost the trespasser up to
    five years in jail", and that elsewhere the governments' "contribution to Microsoft's
    bottom line is likely to remain negligible". Part 6 is based on the footnote.
  - Chapter 9. Businesses "dealing with patents and copyrights depend on the enforcement of
    intellectual property rights, and in that sense capitalize both the law and the extent to
    which it is enforced".
  - Chapter 16, "Cost cutting" and "'Productivity' gains". "Unlike final commodities that can
    often be protected through patents, copyrights and other exclusionary threats, improvements
    in the social organization of production tend to proliferate easily, and this rapid spread
    quickly dilutes the initial advantage of whoever implemented them first." And: "In many
    cases, large firms find it cheaper to let smaller companies incur the R&D cost and then
    buy the more promising startups - sometimes just to keep their technology from spreading
    too quickly." The cost cutting module already erodes any difference between a firm and its
    industry. A protection stops that, and in a merger the buyer keeps the bought firm's
    remaining protection years (`keep_on_merge`).
  - Chapter 14. "The fact that a certain corporation was granted a patent, that it had the
    government move to its side ... cannot, in and of itself, tell us much about that
    company's rate of differential accumulation." "In principle there is nothing to prevent
    ... a university dropout from incorporating Microsoft." So part 2 lets a small firm get
    a protection, and the module does not promise that a protected firm gains against the
    average.
  - Chapter 15, footnote to "Differential advantage": consolidation "makes it easier for
    firms to collude as well as to fuse with government organs". This is why the tie in
    part 1 grows with size.
  - Bichler and Nitzan, The Global Political Economy of Israel (2002), chapters 3, 4 and 6.
    In the 1950s the government worked "through the selective handout of exclusive concessions,
    certificates and licences", and "these property rights quickly turned into gold mines for
    those lucky enough to get them". In the financial sector "the core groups reigned supreme,
    with a government 'licence' against domestic competition". In the 1990s the cable companies
    fought "to renew their exclusive free licence to deliver cable services for another 15
    years" and "to extend this licence into internet and telephone services", each side
    working through its own minister. On patents and acquisitions: "even if dominant firms are
    unable to develop new technology in house, they can always buy it through corporate
    takeover", as Cisco did when "almost all of Cisco's subsequent technology came from the
    companies it bought"; "if technology advances in leaps and bounds, but its protection
    consolidates even faster, the result would be fatter margins", and of all innovations
    "only a fraction could be 'protected' by intellectual property rights".
  - Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). Microsoft's profit and
    capitalization "were entirely dependent on intellectual property rights, on the state
    sanction that backed up these rights, and on Microsoft's ability to harness this sanction
    to its own differential ends". "The only barrier preventing this latter act is the law."
  - Baines and Hager, "Rentiership and Intellectual Monopoly in Contemporary Capitalism"
    (2023). "Without the legal protection that patents provide to make their products
    artificially scarce, the rents of pharmaceutical companies would quickly evaporate." Lead
    firms "concentrate control over core intangible assets, while outsourcing riskier R&D
    activities to smaller innovators" and acquiring intangibles through takeovers. The
    top tenth of pharmaceutical firms "record the highest profit margins of any company
    grouping in this study", and the bottom half record "by far the lowest".
  - Bombardini and Trebbi, "Competition and Political Organization: Together or Alone, How Do
    Industries Lobby?" (2012; NBER working paper 14771, 2009). Competitive sectors with
    substitutable products lobby together through sector-wide trade associations, whereas
    firms in concentrated and differentiated markets lobby individually for product-specific
    protections that raise their own prices and profits.
  - Dinlersoz, Goldschlag, Myers and Zolas, "An Anatomy of U.S. Firms Seeking Trademark
    Registration" (USPTO / Census Bureau working paper, 2018), Table 4: only 0.40 to 0.60 per
    cent of US employer firms from 1997 to 2011 ever applied for a patent.

RULES MADE FOR THIS MODEL

The literature says four things. A protection is what is capitalized. It works by keeping
others out. It depends on enforcement by government agencies. Earnings collapse when it is
taken away. The literature gives no rule and no rate for who gets a protection, how long it lasts, how
much it raises a markup, or how often it is renewed. So the form of every part and every
number (including the default `term` of 10 years) is this model's own choice, with no source.
These are also this model's own choices:
  - measuring a firm's tie for a firm-specific protection by its own share of its industry's
    employees
  - letting popular resistance weaken enforcement, in the same form that the sabotage
    module uses for the hold of dominant capital (the 100 largest firms)
  - measuring the limit on entry by the protected firms' share of the industry's employees
  - extending the longer remaining protection term across the merged firm when a buyer acquires
    a protected target (`keep_on_merge`)

WHAT IS MISSING

  - A protection does not lower the risk of its holder, although chapter 13 says that
    government power bears on "earnings and risk".
  - Rival firms do not contest a grant or a renewal, although the Israeli cable case is
    such a contest.
  - All protections have the same strength and term.
  - Protections do not differ between countries, because the model has one country.
"""
import numpy as np
from core import Scale, SetAttribute, SetComponent, Publish, top_positions, concert_of, HOLD_ON_BUYERS

PREMIUM = "protection premium"    # this module's part of the markup; one of the three parts of the markup that hold the same buyers (this model's own choice)


class Protections:
    name = "protections"
    reads = ("resistance",)
    optional_reads = ("resistance",)
    supplies = ("protection_open", "protected_share", "protected_top", "protection_tie_top",
                "protection_premium", "protection_grants", "protection_renewals", "protection_lapses")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "protected_share": ("Employees in protected firms", "share", "Part of all employees who work for protected firms."),
        "protected_top": ("Top 100 with a protection", "share", "Part of the top 100 that hold a protection."),
        "protection_tie_top": ("Tie of the top 100", "index", "Average tie of the top 100."),
        "protection_premium": ("Protection premium", "times", "Markup of protected firms against their unprotected neighbours."),
        "protection_grants": ("Protections granted", "number", "Number granted in the year."),
        "protection_renewals": ("Protections renewed", "number", "Number renewed in the year."),
        "protection_lapses": ("Protections lapsed", "number", "Number lapsed in the year."),
    }

    def __init__(self, premium=0.5, term=10, grant_any=0.002, grant_tied=0.10, renew=1.0,
                 bar=1.0, volume_cost=0.5, top=100, tie_by_own_share=True,
                 keep_on_merge=True, start_steady=False):
        self.start_steady = bool(start_steady)  # True: seed opening protections across 1..term at steady-state grant rates; False: start with none
        self.premium = premium        # excess of a protected firm's markup over what its markup would be without the protection, as a fraction
                                      # of that, under full enforcement (0.5 means one and a half times) (this model's own choice)
        self.term = int(term)         # years a protection lasts (no source; 10 is a neutral default)
        self.grant_any = grant_any    # yearly probability that any unprotected firm obtains a protection, whatever its tie (this model's own choice)
        self.grant_tied = grant_tied  # further yearly probability at a complete tie to government agencies (this model's own choice)
        self.renew = renew            # probability that a lapsing protection is renewed, at a complete tie (this model's own choice)
        self.bar = bar                # part of entry that is barred in an industry wholly under protection, under full enforcement (this model's own choice)
        self.volume_cost = volume_cost  # employees given up per unit of price rise in the year of the grant
                                        # (the same figure as the cost of a price rise in the sabotage module) (this model's own choice)
        self.top = top                # for the readouts of the 100 largest firms only
        self.tie_by_own_share = tie_by_own_share  # True: each firm's tie for a firm-specific protection is its own share of its industry's employees (Bombardini and Trebbi 2012); False: its concert from industry bodies
        self.keep_on_merge = keep_on_merge        # True: in a merger, the buyer keeps the longer remaining protection term of itself and its targets (chapter 16); False: a bought firm's protection ends

    ATTRIBUTE = "protection_years"    # one plus the years of protection a firm has left; 1 means no protection
    COVERAGE = "protection_coverage"  # share of a firm's employees covered by an active protection (keep_on_merge on)

    def register(self, L):
        if not self.start_steady or len(L) == 0:
            self._init_prot = None
            return
        k, ind, n = L.sector_of.size, L.ind, L.n
        n_j = np.bincount(ind, n, k)
        tie = n / np.maximum(n_j, 1e-300)[ind]
        p_g = np.clip(self.grant_any + self.grant_tied * tie, 0.0, 1.0)
        p_l = (1.0 - np.clip(self.renew * tie, 0.0, 1.0)) / max(self.term, 1)
        p_ss = np.where(p_g + p_l > 0, p_g / (p_g + p_l), 0.0)
        rng0 = np.random.default_rng([len(L), 7717])
        active = rng0.random(len(L)) < p_ss
        rem_years = np.where(active, rng0.integers(1, max(self.term, 1) + 1, size=len(L)), 0)
        cov0 = active.astype(float)
        self._init_prot = (1.0 + rem_years.astype(float), cov0, tie)
        L.add_component(PREMIUM, self.name, group=HOLD_ON_BUYERS, values=1.0 + cov0 * self.premium)

    def start(self, L):
        init = getattr(self, "_init_prot", None)
        if init is None:
            L.add_attribute(self.ATTRIBUTE, 1.0, 1.0, keeps_max=self.keep_on_merge)   # nobody holds a protection at the start
            if self.keep_on_merge:
                L.add_attribute(self.COVERAGE, 0.0, 0.0, by_employees=True, owner=self.name)
            L.add_component(PREMIUM, self.name, group=HOLD_ON_BUYERS)
            return {"protection_open": np.ones(L.sector_of.size), "protected_share": 0.0, "protected_top": 0.0,
                    "protection_tie_top": 0.0, "protection_premium": 1.0, "protection_grants": 0.0,
                    "protection_renewals": 0.0, "protection_lapses": 0.0}
        attr0, cov0, tie = init
        L.add_attribute(self.ATTRIBUTE, attr0, 1.0, keeps_max=self.keep_on_merge)
        if self.keep_on_merge:
            L.add_attribute(self.COVERAGE, cov0, 0.0, by_employees=True, owner=self.name)
        k, ind, n = L.sector_of.size, L.ind, L.n
        n_j = np.maximum(np.bincount(ind, n, k), 1e-12)
        prot_ind = np.bincount(ind, n * cov0, k) / n_j
        top = top_positions(L.cap(), np.arange(len(L)), self.top)
        return {"protection_open": np.clip(1.0 - self.bar * prot_ind, 0.0, 1.0),
                "protected_share": float((n * cov0).sum() / max(float(n.sum()), 1e-300)),
                "protected_top": float(cov0[top].mean()) if top.size else 0.0,
                "protection_tie_top": float(tie[top].mean()) if top.size else 0.0,
                "protection_premium": 1.0 + self.premium,
                "protection_grants": 0.0, "protection_renewals": 0.0, "protection_lapses": 0.0}

    def propose(self, L, rng):
        A = L.accounts
        k, ind, n = L.sector_of.size, L.ind, L.n
        count = len(L)
        stored = L.extra[self.ATTRIBUTE]
        years = np.rint(stored - 1.0)                  # years left, counting this year
        if self.keep_on_merge:
            cov = np.clip(L.extra[self.COVERAGE], 0.0, 1.0)
            holds = (years >= 1) & (cov > 0.0)
        else:
            cov = None
            holds = years >= 1
        K = L.cap()
        n_j = np.bincount(ind, n, k)

        # part 1: a firm's tie for a firm-specific protection is its own share of its industry's employees
        tie = n / np.maximum(n_j, 1e-300)[ind] if self.tie_by_own_share else concert_of(L)
        # part 6: popular resistance weakens enforcement
        enforced = 1.0 - min(1.0, max(0.0, A.get("resistance", 0.0)))

        # parts 2 and 5: grants, renewals and lapses, each drawn for every firm so that the
        # draws do not depend on who holds what
        draw_grant, draw_renew = rng.random(count), rng.random(count)
        if self.keep_on_merge:
            unprot = np.where(holds, 1.0 - cov, 1.0)
            granted = (unprot > 1e-9) & (draw_grant < (self.grant_any + self.grant_tied * tie) * unprot)
            ending = holds & ~granted & (years <= 1)
        else:
            granted = ~holds & (draw_grant < self.grant_any + self.grant_tied * tie)
            ending = holds & (years <= 1)
        renewed = ending & (draw_renew < self.renew * tie)
        lapsed = ending & ~renewed
        protected = (holds & ~lapsed) | granted        # firms that hold a protection through this year
        new_years = np.where(granted | renewed, float(self.term),
                             np.where(lapsed, 0.0, np.where(holds, years - 1.0, 0.0)))
        new_cov = np.where(granted, 1.0, np.where(protected, cov, 0.0)) if self.keep_on_merge else None

        # part 3: the markup of a protected firm against its unprotected neighbours
        m = L.markup()
        free_n = np.bincount(ind[~holds], n[~holds], k)
        free_m = np.bincount(ind[~holds], (n * m)[~holds], k)
        every_m = np.bincount(ind, n * m, k) / np.maximum(n_j, 1e-12)
        ref = np.where(free_n > 0, free_m / np.maximum(free_n, 1e-12), every_m)[ind]
        # The module sets its own component and nothing else: the premium of a protected firm is
        # one plus the setting (scaled by its covered employee share when keep_on_merge is on),
        # under full enforcement, and the premium of every other firm is 1. A lapse returns it to 1.
        eff_prem = self.premium * enforced * (new_cov if self.keep_on_merge else 1.0)
        value = np.where(protected, 1.0 + eff_prem, 1.0)
        new = L.markup_with(PREMIUM, value)            # the firm's markup if nothing else changed
        price = (1.0 + new) / (1.0 + m)
        # "the specific level at which they set the price already embodies the power to incapacitate"
        gives_up = np.where(granted, self.volume_cost * np.maximum(price - 1.0, 0.0), 0.0)

        # part 4: the part of each industry that is not under protection
        prot_emp = n * new_cov if self.keep_on_merge else np.where(protected, n, 0.0)
        covered = np.bincount(ind, prot_emp, k) / np.maximum(n_j, 1e-12)
        open_part = 1.0 - np.clip(self.bar * enforced * covered, 0.0, 1.0)

        top = top_positions(K, np.arange(count), self.top)
        mr = L.priced_markup()
        if "lenders' margin in sales" in L.components:
            mr = mr / np.maximum(L.components["lenders' margin in sales"], 1e-30)
        free_mr = np.bincount(ind[~holds], (n * mr)[~holds], k)
        every_mr = np.bincount(ind, n * mr, k) / np.maximum(n_j, 1e-12)
        ref_mr = np.where(free_n > 0, free_mr / np.maximum(free_n, 1e-12), every_mr)[ind]
        was = holds & (ref_mr > 0)
        w_was = (n * cov)[was] if self.keep_on_merge else n[was]
        premium_now = float((w_was * mr[was] / ref_mr[was]).sum() / w_was.sum()) if was.any() and w_was.sum() > 0 else 1.0
        changes = [Publish("protection_open", open_part, self.name),
                   Publish("protected_share", float(prot_emp.sum() / n.sum()), self.name),
                   Publish("protected_top", float(protected[top].mean()), self.name),
                   Publish("protection_tie_top", float(tie[top].mean()), self.name),
                   Publish("protection_premium", premium_now, self.name),
                   Publish("protection_grants", float(granted.sum()), self.name),
                   Publish("protection_renewals", float(renewed.sum()), self.name),
                   Publish("protection_lapses", float(lapsed.sum()), self.name)]
        if protected.any() or lapsed.any() or (self.keep_on_merge and ((L.components[PREMIUM] != 1.0).any() or (cov > 0).any())):
            changes += [SetComponent(PREMIUM, value, self.name),   # the price follows: the core works it out
                        Scale(self.ATTRIBUTE, (1.0 + new_years) / stored, self.name)]
            if self.keep_on_merge:
                changes.append(SetAttribute(self.COVERAGE, new_cov, self.name))
            if gives_up.any():
                changes.append(Scale("employees", 1.0 - gives_up, self.name))
        return changes
