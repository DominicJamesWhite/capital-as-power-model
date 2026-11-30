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
     A protection lasts 15 years.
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
  5. Lapse and renewal. When the 15 years are over, the protection is renewed for another
     15 with a probability equal to the firm's tie. Otherwise it lapses. The premium of a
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

The module keeps on each firm the years its protection has left. In a merger the buyer keeps
its own number. So a protected buyer extends its protection over what it buys, and the
protection of a bought firm ends.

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
  - Chapter 16, "Cost cutting". "Unlike final commodities that can often be protected through
    patents, copyrights and other exclusionary threats, improvements in the social
    organization of production tend to proliferate easily, and this rapid spread quickly
    dilutes the initial advantage of whoever implemented them first." The cost cutting module
    already erodes any difference between a firm and its industry. A protection stops that.
  - Chapter 14. "The fact that a certain corporation was granted a patent, that it had the
    government move to its side ... cannot, in and of itself, tell us much about that
    company's rate of differential accumulation." "In principle there is nothing to prevent
    ... a university dropout from incorporating Microsoft." So part 2 lets a small firm get
    a protection, and the module does not promise that a protected firm gains against the
    average.
  - Chapter 15, footnote to "Differential advantage": consolidation "makes it easier for
    firms to collude as well as to fuse with government organs". This is why the tie in
    part 1 grows with size.
  - Bichler and Nitzan, The Global Political Economy of Israel (2002). In the 1950s the
    government worked "through the selective handout of exclusive concessions, certificates
    and licences", and "these property rights quickly turned into gold mines for those lucky
    enough to get them". In the financial sector "the core groups reigned supreme, with a
    government 'licence' against domestic competition". In the 1990s the cable companies
    fought "to renew their exclusive free licence to deliver cable services for another 15
    years" and "to extend this licence into internet and telephone services", each side
    working through its own minister. The term of 15 years comes from this. On patents:
    "if technology advances in leaps and bounds, but its protection consolidates even faster,
    the result would be fatter margins", and of all innovations "only a fraction could be
    'protected' by intellectual property rights".
  - Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). Microsoft's profit and
    capitalization "were entirely dependent on intellectual property rights, on the state
    sanction that backed up these rights, and on Microsoft's ability to harness this sanction
    to its own differential ends". "The only barrier preventing this latter act is the law."
  - Baines and Hager, "Rentiership and Intellectual Monopoly in Contemporary Capitalism"
    (2023). "Without the legal protection that patents provide to make their products
    artificially scarce, the rents of pharmaceutical companies would quickly evaporate." The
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
taken away. The literature gives no rule and no rate for who gets a protection, how much it
raises a markup, or how often it is renewed. So the form of every part is this model's own
choice, and so is every number except the term of 15 years. That term is the term of one
Israeli cable licence, applied to every protection. These are also this model's own
choices:
  - measuring a firm's tie for a firm-specific protection by its own share of its industry's
    employees
  - letting popular resistance weaken enforcement, in the same form that the sabotage
    module uses for the hold of dominant capital (the 100 largest firms)
  - measuring the limit on entry by the protected firms' share of the industry's employees

WHAT IS MISSING

  - A protection does not lower the risk of its holder, although chapter 13 says that
    government power bears on "earnings and risk".
  - Rival firms do not contest a grant or a renewal, although the Israeli cable case is
    such a contest.
  - A dominant firm cannot buy a small firm to take over its protection, although the 2002
    book describes this. The core, the part of the code in core.py that keeps the list of
    firms and does the bookkeeping, lets a buyer keep only its own added numbers.
  - All protections have the same strength and term.
  - Protections do not differ between countries, because the model has one country.
"""
import numpy as np
from core import Scale, SetComponent, Publish, top_positions, concert_of, HOLD_ON_BUYERS

PREMIUM = "protection premium"    # this module's part of the markup; one of the three parts of the markup that hold the same buyers (this model's own choice)


class Protections:
    name = "protections"
    reads = ()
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

    def __init__(self, premium=0.5, term=15, grant_any=0.002, grant_tied=0.10, renew=1.0,
                 bar=1.0, volume_cost=0.5, top=100, against="own", tie_by_own_share=True):
        self.premium = premium        # excess of a protected firm's markup over what its markup would be without the protection, as a fraction
                                      # of that, under full enforcement (0.5 means one and a half times) (this model's own choice)
        self.term = int(term)         # years a protection lasts. The value is this model's own choice: 15 years is the renewal that the Israeli cable companies sought for one licence in Bichler and Nitzan (2002), which is one case, and the literature gives no general term
        self.grant_any = grant_any    # yearly probability that any unprotected firm obtains a protection, whatever its tie (this model's own choice)
        self.grant_tied = grant_tied  # further yearly probability at a complete tie to government agencies (this model's own choice)
        self.renew = renew            # probability that a lapsing protection is renewed, at a complete tie (this model's own choice)
        self.bar = bar                # part of entry that is barred in an industry wholly under protection, under full enforcement (this model's own choice)
        self.volume_cost = volume_cost  # employees given up per unit of price rise in the year of the grant
                                        # (the same figure as the cost of a price rise in the sabotage module) (this model's own choice)
        self.top = top                # for the readouts of the 100 largest firms only
        if against not in ("own", "neighbours"):
            raise ValueError("protections: against must be 'own' or 'neighbours'")
        self.against = against        # what the premium is measured against (this model's own choice).
                                      # "own": the premium multiplies the firm's own markup, so a protected firm keeps
                                      # its own cost-cutting edge and its own lead from price rises. "neighbours" is for
                                      # comparisons: the premium is set so that the parts of the firm's markup that
                                      # multiply together, times the premium, are 1 plus the setting times the average
                                      # of those parts over the unprotected firms of its industry.
        self.tie_by_own_share = tie_by_own_share  # True: each firm's tie for a firm-specific protection is its own share of its industry's employees (Bombardini and Trebbi 2012); False: its concert from industry bodies

    ATTRIBUTE = "protection_years"    # one plus the years of protection a firm has left; 1 means no protection

    def start(self, L):
        L.add_attribute(self.ATTRIBUTE, 1.0, 1.0)      # nobody holds a protection at the start
        L.add_component(PREMIUM, self.name, group=HOLD_ON_BUYERS)
        return {"protection_open": np.ones(L.sector_of.size), "protected_share": 0.0, "protected_top": 0.0,
                "protection_tie_top": 0.0, "protection_premium": 1.0, "protection_grants": 0.0,
                "protection_renewals": 0.0, "protection_lapses": 0.0}

    def propose(self, L, rng):
        A = L.accounts
        k, ind, n = L.sector_of.size, L.ind, L.n
        count = len(L)
        stored = L.extra[self.ATTRIBUTE]
        years = np.rint(stored - 1.0)                  # years left, counting this year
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
        granted = ~holds & (draw_grant < self.grant_any + self.grant_tied * tie)
        ending = holds & (years <= 1)
        renewed = ending & (draw_renew < self.renew * tie)
        lapsed = ending & ~renewed
        protected = (holds & ~lapsed) | granted        # firms that hold a protection through this year
        new_years = np.where(granted | renewed, float(self.term),
                             np.where(lapsed, 0.0, np.where(holds, years - 1.0, 0.0)))

        # part 3: the markup of a protected firm against its unprotected neighbours
        m = L.markup()
        free_n = np.bincount(ind[~holds], n[~holds], k)
        free_m = np.bincount(ind[~holds], (n * m)[~holds], k)
        every_m = np.bincount(ind, n * m, k) / np.maximum(n_j, 1e-12)
        ref = np.where(free_n > 0, free_m / np.maximum(free_n, 1e-12), every_m)[ind]
        # The module sets its own component and nothing else: the premium of a protected firm is
        # one plus the setting, under full enforcement, and the premium of every other firm is 1.
        # A lapse returns the premium to 1.
        value = np.where(protected, 1.0 + self.premium * enforced, 1.0)
        if self.against == "neighbours":               # for comparisons: the premium measured against the firm's neighbours
            r = L.stacking_markup()                    # worked out on the parts of the markup that multiply together, so the module reads no other part that holds the same buyers
            free_r = np.bincount(ind[~holds], (n * r)[~holds], k)
            every_r = np.bincount(ind, n * r, k) / np.maximum(n_j, 1e-12)
            ref_r = np.where(free_n > 0, free_r / np.maximum(free_n, 1e-12), every_r)[ind]
            value = np.where(protected, value * ref_r / r, 1.0)
        new = L.markup_with(PREMIUM, value)            # the firm's markup if nothing else changed
        price = (1.0 + new) / (1.0 + m)
        # "the specific level at which they set the price already embodies the power to incapacitate"
        gives_up = np.where(granted, self.volume_cost * np.maximum(price - 1.0, 0.0), 0.0)

        # part 4: the part of each industry that is not under protection
        covered = np.bincount(ind[protected], n[protected], k) / np.maximum(n_j, 1e-12)
        open_part = 1.0 - np.clip(self.bar * enforced * covered, 0.0, 1.0)

        top = top_positions(K, np.arange(count), self.top)
        mr = L.priced_markup()
        if "lenders' margin in sales" in L.components:
            mr = mr / np.maximum(L.components["lenders' margin in sales"], 1e-30)
        free_mr = np.bincount(ind[~holds], (n * mr)[~holds], k)
        every_mr = np.bincount(ind, n * mr, k) / np.maximum(n_j, 1e-12)
        ref_mr = np.where(free_n > 0, free_mr / np.maximum(free_n, 1e-12), every_mr)[ind]
        was = holds & (ref_mr > 0)
        premium_now = float((n[was] * mr[was] / ref_mr[was]).sum() / n[was].sum()) if was.any() else 1.0
        changes = [Publish("protection_open", open_part, self.name),
                   Publish("protected_share", float(n[protected].sum() / n.sum()), self.name),
                   Publish("protected_top", float(protected[top].mean()), self.name),
                   Publish("protection_tie_top", float(tie[top].mean()), self.name),
                   Publish("protection_premium", premium_now, self.name),
                   Publish("protection_grants", float(granted.sum()), self.name),
                   Publish("protection_renewals", float(renewed.sum()), self.name),
                   Publish("protection_lapses", float(lapsed.sum()), self.name)]
        if protected.any() or lapsed.any():
            changes += [SetComponent(PREMIUM, value, self.name),   # the price follows: the core works it out
                        Scale(self.ATTRIBUTE, (1.0 + new_years) / stored, self.name)]
            if gives_up.any():
                changes.append(Scale("employees", 1.0 - gives_up, self.name))
        return changes
