"""Module 20: risk shaping.

THE RULE IN PLAIN WORDS

A firm's risk term is the book's risk coefficient. It is 1 when owners are fully confident of
the earnings they expect, and larger when they are less confident. Other modules raise the
risk of firms acting in concert under inflation and under resistance, and
only a merger lowers it. This module adds what the book says the largest owners do about
their own risk: they shape it, by fusing with government agencies. Every input to the rule
comes from inside the model. Other rules produce the tie, the crisis and the resistance.

  1. The tie. Each firm has its own tie to government agencies, from 0 to 1: how much others
     would lose if it failed. It is the larger of two parts. The first is its share of its own
     industry's employees: the product and the jobs that would go. The second is, for a lender,
     its part of the lending of the lenders of its own industry: what its creditors and borrowers
     would lose. Both are parts of the firm's industry, so they do not shrink as a run has more
     firms: a run has more industries, each with as many firms (starts.industries_for), and a
     lender's part of all lending would fall with the number of industries. These are the
     grounds on which the US government chose whom to rescue: "to assure continuation of a
     product or service", "to maintain existing levels of employment", "to protect those with
     an economic stake in the recipient from disastrous losses" and "to prevent a broader
     financial collapse" (GAO, "Guidelines for Rescuing Large Failing Firms and
     Municipalities", GGD-84-34, 1984). For Continental Illinois the reason was "systemic risk":
     "almost 2,300" banks had funds in it, 66 of them more than all their own capital (FDIC,
     History of the Eighties, chapter 7). No firm is tied to government by its rank.
  2. The crisis. The level of crisis in a year is the largest of three numbers, each between
     0 and 1:
       - unemployment above its usual level, where 5 points above counts as a complete crisis
       - the intensity of stagflation (rising prices with falling output)
       - the level of systemic fear, if the eruptions module is on
  3. Popular resistance. Government agencies protect dominant capital less when popular
     resistance is high. The module multiplies the protection by 1 minus the level of
     popular resistance.
  4. Routine protection. Each year every firm loses a small part of the amount by which its
     risk is above 1. The part is a routine rate, times its own tie, times the number in part 3. This represents the regulation, policy and stabilisation that the
     firms and government agencies, fused together, set for themselves.
  5. Guarantees and bailouts. In a crisis every firm loses a further part of the amount by
     which its risk is above 1. The part is a bailout rate, times the level of crisis, times its
     own tie, times the number in part 3. A firm with a small share of its industry and no
     lending receives almost nothing.
  5a. What a bailout is. A bailout is a guarantee by government agencies, and it works by
     lowering risk: the owners of the firms tied to government become more confident of the
     earnings they expect. Part 5 books it once, as that fall in risk, and their capitalization
     rises with it. No money moves in the year, so nobody pays, nobody receives and the
     government does not borrow. The module works out what the guarantee is worth, the amount
     by which part 5 raises the capitalization of all firms in the year, and publishes
     it as a readout only.
  5b. A guarantee is worth what the taxes behind it are worth. The public debt module
     publishes the part of last year's interest that the government was able to pay. The
     module multiplies the bailout in part 5 by that part. It is 1 when every taxpayer could
     pay, and the module takes it as 1 when the public debt module is off.
  6. Anger at the bailout. The module works out how far part 5 alone lowered the risk of
     all firms in the year, as a fall in the logarithm of their risk, weighted as the core
     weights it. It
     publishes that fall times an anger rate. The resistance module adds the published
     number to the yearly rise of popular resistance. This is the only change to another
     module, and the number is 0 when this module is off. Popular resistance then weakens
     the next year's protection through part 3. The resistance module also raises the risk
     of dominant capital, as it does for any rise in resistance.
  7. Readouts. The module publishes:
       - the tie, averaged over all firms by capitalization
       - the level of crisis
       - the yearly fall in the risk of all firms from routine protection, and from bailouts
       - the anger
       - the risk of dominant capital divided by the risk of all firms
       - what the guarantee in part 5a is worth

The module changes only the risk term, through Scale. The core does not let risk fall below 1.

WHAT IT IS BASED ON

  - Chapter 11, "The degree of confidence". "Sometimes capitalist power is sufficiently
    secure to make capitalists certain of their strategy and the earnings it will generate;
    at other times, their power is tenuous and future predictions more hesitant. The degree
    of confidence that emerges from these considerations is expressed, inversely, by the
    'risk coefficient'. When capitalists are fully confident, [it] is 1." "Big capitalists do
    not take the odds as given; they try to change them. They struggle to increase their
    earnings and surrounding hype, and they similarly try to tame volatility. They are not
    only risk takers, they are also risk shapers." "For the large capitalists, reducing
    earning volatility is a major obsession." The same section says of the benchmark rate
    that "the absence of 'risk' here is secured by ... the government!" Parts 4 and 5 act on
    the amount by which risk is above 1, because 1 is the book's mark of full confidence.
  - Chapter 11, "Risk and power": "earnings are a matter of power and conflict; the conflict
    over earnings invites resistance; and resistance breeds volatility and uncertainty".
    Parts 3 and 6 are based on this.
  - Chapter 12, "The rise of the modern corporation": "although incorporation certainly reduces risk, as we have
    argued in Chapter 11 and will show further in Chapter 13, risk reduction has more to do
    with power than with efficiency".
  - Chapter 15, "Differential advantage": "by making the fused entities ever larger,
    increasingly intertwined with other larger firms and government bodies, and more involved
    in setting polices and regulations, mergers stabilize earnings growth and therefore reduce
    differential risk". The footnote adds that consolidation "makes it easier for firms to
    collude as well as to fuse with government organs", and that after Standard Oil absorbed
    the independent refiners "the political-economic regime imposed by Standard Oil brought a
    more stable flow of earnings and greatly reduced risk". This is why the tie in part 1
    grows with the size of dominant capital. Part 4 puts this passage into the model.
  - Chapter 13, "Owners and technocrats", with Figure 13.1: "the volatility of the income
    share ... has declined. Given that capitalization is boosted by higher earnings and lower
    risk, the combination of these two processes attests to the extent to which the
    mega-machine of capital has strengthened its grip over society." The same chapter says:
    "capital must be seen as incorporating government power. In that sense, the government
    has become part of capital."
  - Chapter 17, postscript: "governments the world over have suspended their commitment to
    'free markets' and 'sound finance' in favour of massive bailout packages for dominant
    capital". Part 5 gives the bailout to each firm by its tie, so it goes to the firms whose failure others
    could not bear, which is how the GAO and the FDIC describe their choices.
    A footnote to the same chapter reports Kalecki's view of governments as "torn between
    their need to maintain their popular legitimacy on the one hand and to protect the
    capitalist class on the other". Part 3 is based on that sentence.
  - Chapter 16, "Capitalization risk": "If the perceived increase in risk for dominant
    capital exceeds that of the business sector, the negative effect can outweigh the positive
    gain in differential earnings, causing differential capitalization to decline." And, in
    "The politics of inflation": the government "risks losing its legitimacy as a 'neutral'
    body".
  - Bichler and Nitzan, The Global Political Economy of Israel (2002), chapter 4. "When the
    crash finally came, dominant capital was bailed out by the government, whereas most of
    the less fortunate investors, including some moderately big players, realised they were
    left out". "To prevent a decumulation meltdown, the government stepped in with a massive
    bailout plan, which turned the banking stocks into government bonds". "But capitalist
    confidence was seriously shaken, and with the middle class badly hurt and no longer
    willing to hold shares, the income redistribution mechanism from labour to capital was
    beginning to crack." Chapter 1 of that book adds that "those who benefit from instability
    are often different from those who foot up the bill". Part 5a is based on the words
    "turned the banking stocks into government bonds": the owners gave up shares that had lost
    their worth, and took bonds in their place. Their worth was the worth of the bonds, once,
    and not the worth of the shares and of the bonds together. Part 5a books a bailout once in
    the same way. The model has no government that holds firms' shares, so the bailout is
    booked as what the guarantee does to the shares: it lowers their risk.
  - Capital as Power, chapter 13, "The government bond". The bond "marks the first systematic
    capitalization of power, namely, the power of government to tax". Part 5b is based on
    this: a guarantee by the government is a promise of future taxes, and it is worth what the
    taxes are worth.
  - Tim Di Muzio and Richard H. Robbins, Debt as Power (2016), chapter 1: in the contraction
    of 2007 and 2008 "the claims of capital or creditors were the first honored, even if
    that required taxpayer bailouts, or the taking of money from other public resources
    (e.g., education health and welfare) or from labor's share of the national income".
  - Bichler and Nitzan, "Systemic Fear, Modern Finance and the Future of Capitalism" (2010):
    "the broader consolidation of power relations and the establishment of capital-friendly
    regulations and macro stabilization policies helped them reduce earning volatility - and,
    by extension, their own perceptions of risk".
  - Bichler and Nitzan, "A CasP Model of the Stock Market" (2016): "The greater the power,
    the greater the resistance to power." When income volatility is already low, increasing
    power further "becomes harder and harder".
  - Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014): "if we take volatility as
    a proxy for risk, we would conclude that the risk facing capitalists has declined".
  - Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015): in the crisis after
    2007 "it is overwhelmingly large corporations at the top of the business hierarchy that
    have enjoyed the current 'flight to safety'" into federal bonds.

RULES MADE FOR THIS MODEL

The literature says four things. Large owners shape their risk. They do it through size and
through fusion with government. Bailouts go to dominant capital. Power meets resistance. It
gives no rule and no rate. So the whole form of the rule, and every number in it, is this
model's own choice. In particular:
  - Measuring the tie by the larger of a firm's share of its industry and its part of its industry's lending, and
    weighting the two alike, is this model's own choice; the GAO and FDIC give the grounds and no weights.
  - Working out crisis from unemployment, the intensity of stagflation and systemic fear is
    this model's own choice.
  - No passage in the literature says that bailouts raise popular resistance. Part 6 applies
    the general statements about power and resistance to bailouts. It is the least supported
    part of the rule.
  - For part 5a, the literature says that the government guarantees dominant capital in a
    crisis and that taxpayers and wage earners bear the cost. In the Israeli case the bonds
    took the place of the shares. Booking the bailout as a fall in risk alone, with no debt,
    is this model's own choice. Taking its worth to be the rise in capitalization that it
    brings is also this model's own choice, and it uses no number.
  - The book gives no rule for part 5b.

WHAT IS MISSING

  - A guarantee is never called on. The government never pays out on it, so no tax and no
    public debt ever pays for a bailout, although the literature says that taxpayers bear it.
    Booking that cost would need a payment by the government to the guaranteed firms, made
    when their earnings fall, and a loan to the government that matches it.
  - The rule does not pass risk on to smaller firms, although the Israeli case suggests that
    smaller owners were left with the losses.
  - The rule protects all 100 firms alike. No single firm is more closely tied to government
    than another.
  - The rule lowers the risk coefficient directly. It does not lower the year-to-year
    variation of earnings, which is what Figure 13.1 measures.
"""
import numpy as np
from core import Scale, Publish, top_positions
from modules.failure import FUNDING


class RiskShaping:
    name = "risk shaping"
    reads = ("unemployment",)
    supplies = ("government_tie", "crisis_level", "risk_relief_routine", "risk_relief_bailout",
                "protection_anger", "risk_differential", "bailout_worth")
    figures = {                   # what the workbench calls each published number: label, unit, note
        'government_tie': ('Tie to government', 'share', "Each firm's tie, averaged over all firms by capitalization."),
        "crisis_level": ("Level of crisis", "index", ""),
        'risk_relief_routine': ('Risk relief from routine protection', 'rate', "Yearly fall in all firms' risk from routine protection, on a log scale."),
        'risk_relief_bailout': ('Risk relief from bailouts', 'rate', "Yearly fall in all firms' risk from bailouts, on a log scale."),
        "protection_anger": ("Anger at bailouts", "number", "Rise in popular resistance caused by bailouts."),
        "risk_differential": ("Differential risk", "times", "Risk of the top 100 divided by the risk of all firms: a readout."),
        "bailout_worth": ("Worth of the bailout", "number", "What the year's bailout adds to all firms' capitalization, in money. Nobody pays it and the government does not borrow it."),
    }

    def __init__(self, routine=0.05, bailout=0.5, anger=1.0, usual_unemployment=0.05,
                 crisis_span=0.05, top=100):
        self.routine = routine     # yearly part of a dominant firm's risk above 1 that routine protection removes, at a complete tie and with no resistance (this model's own choice)
        self.bailout = bailout     # further yearly part removed in a complete crisis, at a complete tie and with no resistance (this model's own choice)
        self.anger = anger         # rise in popular resistance per unit fall in the logarithm of dominant capital's risk that bailouts bring (this model's own choice)
        self.usual_unemployment = usual_unemployment   # unemployment that counts as no crisis; the same setting as in the resistance module (this model's own choice)
        self.crisis_span = crisis_span   # points of unemployment above the usual level that count as a complete crisis; the same figure as in the version of module 15 that waits for a consensus (this model's own choice)
        self.top = top             # for the readout of differential risk only: the 100 largest firms by worth

    def start(self, L):
        return {"government_tie": 0.0, "crisis_level": 0.0, "risk_relief_routine": 0.0,
                "risk_relief_bailout": 0.0, "protection_anger": 0.0, "risk_differential": 1.0,
                "bailout_worth": 0.0}

    @staticmethod
    def _risk(EH, d, idx):
        """The risk of a group of firms, worked out as the core's readouts work it out."""
        return EH[idx].sum() / (EH[idx] / d[idx]).sum()

    def propose(self, L, rng):
        A = L.accounts
        K, d = L.cap(), L.d
        count = len(L)
        top = top_positions(K, np.arange(count), self.top)          # a readout only
        everyone = np.arange(count)
        EH = (L.n * L.expected_epe() if L.allow_losses else L.earnings()) * L.h

        # part 1: each firm's tie, the larger of its share of its industry's employees and its part of its industry's lending
        k = L.sector_of.size
        share = L.n / np.maximum(np.bincount(L.ind, L.n, k), 1e-300)[L.ind]
        funding = L.extra.get(FUNDING)                            # what each lender owes its funders (the failure module)
        if funding is not None and funding.sum() > 0:
            by_industry = np.bincount(L.ind, funding, k)[L.ind]
            lending = np.where(by_industry > 0, funding / np.where(by_industry > 0, by_industry, 1.0), 0.0)
        else:
            lending = np.zeros(count)
        tie_firm = np.maximum(share, lending)
        Kpos = np.maximum(K, 0.0)
        tie = float((Kpos * tie_firm).sum() / Kpos.sum()) if Kpos.sum() > 0 else 0.0
        # part 2: the crises that the model itself produces
        slack = (A["unemployment"] - self.usual_unemployment) / self.crisis_span
        crisis = float(np.clip(max(slack, A.get("stagflation_intensity", 0.0),
                                   A.get("systemic_fear", 0.0)), 0.0, 1.0))
        # part 3: popular resistance limits what government agencies can grant
        allowed = 1.0 - min(1.0, max(0.0, A.get("resistance", 0.0)))

        # parts 4 and 5: the parts of the risk above 1 that are removed
        cut_routine = np.minimum(1.0, self.routine * tie_firm * allowed)
        # part 5b: a guarantee is worth what the taxes behind it are worth (1 without the public debt module)
        backed = float(np.clip(A.get("public_debt_service", 1.0), 0.0, 1.0))
        cut_bailout = np.minimum(1.0 - cut_routine, self.bailout * crisis * tie_firm * allowed * backed)
        excess = d - 1.0
        after_routine = 1.0 + excess * (1.0 - cut_routine)
        after_bailout = 1.0 + excess * (1.0 - cut_bailout)
        after_both = 1.0 + excess * (1.0 - cut_routine - cut_bailout)

        before = self._risk(EH, d, everyone)
        relief_routine = float(np.log(before / self._risk(EH, after_routine, everyone)))
        relief_bailout = float(np.log(before / self._risk(EH, after_bailout, everyone)))
        # part 5a: what the guarantee is worth is the capitalization it adds; a readout only, as no money moves
        worth = float((K * (d / after_both - d / after_routine)).sum())

        changes = [Publish("government_tie", tie, self.name),
                   Publish("crisis_level", crisis, self.name),
                   Publish("risk_relief_routine", relief_routine, self.name),
                   Publish("risk_relief_bailout", relief_bailout, self.name),
                   # part 6: the bailout is seen, and it is resented
                   Publish("protection_anger", self.anger * relief_bailout, self.name),
                   Publish("risk_differential", float(self._risk(EH, d, top) / before), self.name),
                   Publish("bailout_worth", worth, self.name)]      # a readout; no module reads it
        if (cut_routine + cut_bailout).max() > 0:
            changes.append(Scale("risk", after_both / d, self.name))
        return changes
