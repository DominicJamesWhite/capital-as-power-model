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
  2. The crisis. For guarantees that compress risk across dominant capital (part 5), the level of
     crisis in a year is the larger of two numbers, each between 0 and 1:
       - unemployment above its usual level (where 5 points above counts as 1), damped down to 0
         as concerted inflation (`inflation_push`) reaches 5 per cent, because under stagflation
         policy tightens into the slowdown rather than guaranteeing valuations (`bailout_in_stagflation`
         False by default)
       - the level of systemic fear, if the eruptions module is on
     For cash rescues of distressed firms that suffer operating or loan losses (part 5c, such as
     Lockheed in 1971 or Chrysler in 1979), unemployment slack counts without the inflation damping.
  3. Popular resistance. Government agencies protect dominant capital less when popular
     resistance is high. The module multiplies the protection by 1 minus the level of
     popular resistance.
  4. Routine protection. Each year every firm loses a small part of the amount by which its
     risk is above 1. The part is a routine rate, times its own tie, times the number in part 3.
     This represents the regulation, policy and stabilisation that the firms and government
     agencies, fused together, set for themselves.
  5. Guarantees and rescues. In a crisis every firm loses a further part of the amount by
     which its risk is above 1. The part is a bailout rate, times the level of crisis, times its
     own tie, times the number in part 3. A firm with a small share of its industry and no
     lending receives almost nothing.
  5a. What the guarantee is worth. A guarantee by government agencies lowers risk: the owners of
     the firms tied to government become more confident of the earnings they expect, and their
     capitalization rises with it. The module works out the capitalization added by part 5 and
     publishes it as `bailout_worth`.
  5b. A guarantee is worth what the taxes behind it are worth. The public debt module
     publishes the part of last year's interest that the government was able to pay. The
     module multiplies both the risk cut in part 5 and the cash rescue in part 5c by that part.
     It is 1 when every taxpayer could pay, and the module takes it as 1 when the public debt
     module is off.
  5c. Paid rescues when a guarantee is called on. When a firm tied to government suffers an
     operating loss, falls short of the interest on its debt, or takes loan write-offs on its
     lending book in a crisis, the government pays out cash to cover a share of that shortfall:
     `rescue_part` (0.80) times the crisis level, times the firm's tie, times `1 - resistance`
     and the backing in part 5b. For example, if a major manufacturer or lender with a tie of
     0.5 faces a shortfall of 100 in a crisis of 0.6 with resistance at 0.3, the government
     borrows and pays it 0.80 × 0.6 × 0.5 × 0.7 × 100 = 16.8. Owners lend the government the
     exact amount (`lend_to_government`), adding to public debt, and the government transfers
     the money to the distressed tied firms (`bailout_paid`). Small untied firms receive almost
     nothing and bear their own losses.
  6. Anger at the bailout. The module works out how far part 5 alone lowered the risk of
     all firms in the year, as a fall in the logarithm of their risk, weighted as the core
     weights it. It publishes that fall times an anger rate. The resistance module adds the
     published number to the yearly rise of popular resistance. Popular resistance then weakens
     the next year's protection through part 3.
  7. Readouts. The module publishes:
       - the tie, averaged over all firms by capitalization
       - the level of crisis
       - the yearly fall in the risk of all firms from routine protection, and from bailouts
       - the anger
       - the risk of dominant capital divided by the risk of all firms
       - what the guarantee in part 5a is worth
       - what the government borrowed and paid out in cash rescues in part 5c, as a share of income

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
    bailout plan, which turned the banking stocks into government bonds". Chapter 1 of that
    book adds that "those who benefit from instability are often different from those who foot
    up the bill".
  - Capital as Power, chapter 13, "The government bond". The bond "marks the first systematic
    capitalization of power, namely, the power of government to tax". Part 5b is based on
    this: a guarantee by the government is a promise of future taxes, and it is worth what the
    taxes are worth.
  - Tim Di Muzio and Richard H. Robbins, Debt as Power (2016), chapter 1: in the contraction
    of 2007 and 2008 "the claims of capital or creditors were the first honored, even if
    that required taxpayer bailouts, or the taking of money from other public resources
    (e.g., education health and welfare) or from labor's share of the national income".
  - Empirical rescue outlays and public loss shares (part 5c):
      - Timothy Curry and Lynn Shibut, "The Cost of the Savings and Loan Crisis: Truth and
        Consequences" (FDIC Banking Review, 2000, vol. 13, no. 2, Table 4, page 31): out of
        $145.7 billion in direct resolution losses from 1986 to 1995 ($152.9 billion including
        indirect costs), the US public sector bore $116.5 billion, 0.80 of direct losses (0.81
        of total costs, $123.8 billion), financed by federal borrowing while the budget was in
        deficit. `rescue_part = 0.80` takes this public loss share at a full tie and full crisis.
      - GAO, "Guidelines for Rescuing Large Failing Firms and Municipalities" (GGD-84-34, 1984):
        direct federal assistance of $7.0 billion to Conrail, $1.2 billion in loan guarantees to
        Chrysler and $250 million to Lockheed.
      - FDIC, History of the Eighties (1997), chapter 7: $4.5 billion emergency assistance package
        for Continental Illinois in 1984 ($1.1 billion net FDIC loss), protecting all creditors of
        the seventh-largest US bank while smaller failed banks received modified payoffs.
      - Congressional Budget Office, Final Report on the Troubled Asset Relief Program (April
        2024, Table 1): $444 billion in federal cash disbursements ($313 billion to financial
        institutions including AIG, Citigroup and Bank of America, and $80 billion to automotive
        manufacturers), with $31 billion in net realized taxpayer subsidy cost ($15 billion for
        AIG, $12 billion for automotive firms, $31 billion for mortgage relief, less bank gains).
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
through fusion with government. Bailouts go to dominant capital. Power meets resistance.
  - Measuring the tie by the larger of a firm's share of its industry and its part of its industry's lending, and
    weighting the two alike, is this model's own choice; the GAO and FDIC give the grounds and no weights.
  - Working out crisis from unemployment, the intensity of stagflation and systemic fear is
    this model's own choice.
  - No passage in the literature says that bailouts raise popular resistance. Part 6 applies
    the general statements about power and resistance to bailouts.
  - Taking the public loss share from the savings and loan cleanup (`rescue_part = 0.80`, Curry
    and Shibut 2000) and multiplying it by crisis, tie and `1 - resistance` on operating,
    interest and loan write-off shortfalls is a modelling choice.

WHAT IS MISSING

  - Cash rescues are grants rather than preferred shares or loans that rescued banks later
    repay with dividends (as in the Capital Purchase Program of the TARP, CBO 2024). Instead,
    holders of the added public debt press all taxpayers, firms and wage earners alike, for
    repayment once unemployment falls in recovery (the debt module).
  - The rule lowers the risk coefficient directly. It does not lower the year-to-year
    variation of earnings, which is what Figure 13.1 measures.
"""
import numpy as np
from core import Scale, Publish, Transfer, lend_to_government, top_positions, GOVERNMENT
from modules.failure import FUNDING, INTEREST, LENDER_LOST
from modules.household_debt import LOST as HOUSEHOLD_LOSS

RESCUE = "government rescue payments"
PAID_RESCUE = "government rescue payments to distressed firms"
LENT_RESCUE = "lent to the government for firm rescues"


class RiskShaping:
    name = "risk shaping"
    reads = ("unemployment",)
    supplies = ("government_tie", "crisis_level", "risk_relief_routine", "risk_relief_bailout",
                "protection_anger", "risk_differential", "bailout_worth", "bailout_paid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        'government_tie': ('Tie to government', 'share', "Each firm's tie, averaged over all firms by capitalization."),
        "crisis_level": ("Level of crisis", "index", ""),
        'risk_relief_routine': ('Risk relief from routine protection', 'rate', "Yearly fall in all firms' risk from routine protection, on a log scale."),
        'risk_relief_bailout': ('Risk relief from bailouts', 'rate', "Yearly fall in all firms' risk from bailouts, on a log scale."),
        "protection_anger": ("Anger at bailouts", "number", "Rise in popular resistance caused by bailouts."),
        "risk_differential": ("Differential risk", "times", "Risk of the top 100 divided by the risk of all firms: a readout."),
        "bailout_worth": ("Worth of the bailout", "number", "What the year's bailout guarantee adds to all firms' capitalization, in money."),
        "bailout_paid": ("Rescue payments to firms", "share", "What the government borrowed and paid in cash to distressed firms tied to it, as a part of all income."),
    }

    def __init__(self, routine=0.05, bailout=0.5, anger=1.0, usual_unemployment=0.05,
                 crisis_span=0.05, top=100, rescue_part=0.80, bailout_in_stagflation=False):
        self.routine = routine     # yearly part of a dominant firm's risk above 1 that routine protection removes, at a complete tie and with no resistance (this model's own choice)
        self.bailout = bailout     # further yearly part removed in a complete crisis, at a complete tie and with no resistance (this model's own choice)
        self.rescue_part = rescue_part   # share of a tied firm's crisis cash shortfall covered by deficit-financed government rescue at full crisis and full tie (Curry and Shibut 2000, Table 4: 0.80; 0 switches paid rescues off)
        self.bailout_in_stagflation = bailout_in_stagflation   # False (default): stagflation tightens policy rather than triggering risk-compressing bailouts (chapter 16); True restores the older stagflation_intensity trigger
        self.anger = anger         # rise in popular resistance per unit fall in the logarithm of dominant capital's risk that bailouts bring (this model's own choice)
        self.usual_unemployment = usual_unemployment   # unemployment that counts as no crisis; the same setting as in the resistance module (this model's own choice)
        self.crisis_span = crisis_span   # points of unemployment above the usual level that count as a complete crisis; the same figure as in the version of module 15 that waits for a consensus (this model's own choice)
        self.top = top             # for the readout of differential risk only: the 100 largest firms by worth

    def start(self, L):
        L.add_component(RESCUE, self.name, kind="income", transfers=True)
        return {"government_tie": 0.0, "crisis_level": 0.0, "risk_relief_routine": 0.0,
                "risk_relief_bailout": 0.0, "protection_anger": 0.0, "risk_differential": 1.0,
                "bailout_worth": 0.0, "bailout_paid": 0.0}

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
        if self.bailout_in_stagflation:
            crisis = float(np.clip(max(slack, A.get("stagflation_intensity", 0.0),
                                       A.get("systemic_fear", 0.0)), 0.0, 1.0))
            distress_crisis = crisis
        else:
            inf_restraint = float(np.clip(1.0 - A.get("inflation_push", 0.0) / 0.05, 0.0, 1.0))
            crisis = float(np.clip(max(slack * inf_restraint, A.get("systemic_fear", 0.0)), 0.0, 1.0))
            distress_crisis = float(np.clip(max(slack, A.get("systemic_fear", 0.0)), 0.0, 1.0))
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
        # part 5a: what the guarantee is worth is the capitalization it adds
        worth = float((K * (d / after_both - d / after_routine)).sum())

        # part 5c: paid rescues when tied firms suffer operating/interest shortfalls or loan write-offs in a crisis
        payout_total = 0.0
        payout = None
        income = float(L.earnings().sum()) + L.wage_bill()
        if self.rescue_part > 0 and distress_crisis > 0 and count > 0:
            pre_transfer = L.n * (L.shared["wage"] * L.markup() + L.other_income(only_outside_wages=True))
            interest_owed = L.extra.get(INTEREST, 0.0)
            op_shortfall = np.maximum(0.0, interest_owed - pre_transfer)
            loan_losses = L.extra.get(LENDER_LOST, 0.0) + L.extra.get(HOUSEHOLD_LOSS, 0.0)
            distress = np.where(L.n > 0, op_shortfall + loan_losses, 0.0)
            rescue_share = np.minimum(1.0, self.rescue_part * distress_crisis * tie_firm * allowed * backed)
            payout = rescue_share * distress
            payout_total = float(payout.sum())

        changes = [Publish("government_tie", tie, self.name),
                   Publish("crisis_level", crisis, self.name),
                   Publish("risk_relief_routine", relief_routine, self.name),
                   Publish("risk_relief_bailout", relief_bailout, self.name),
                   # part 6: the bailout is seen, and it is resented
                   Publish("protection_anger", self.anger * relief_bailout, self.name),
                   Publish("risk_differential", float(self._risk(EH, d, top) / before), self.name),
                   Publish("bailout_worth", worth, self.name),
                   Publish("bailout_paid", payout_total / income if income > 0 else 0.0, self.name)]
        if (cut_routine + cut_bailout).max() > 0:
            changes.append(Scale("risk", after_both / d, self.name))
        if payout is not None and payout_total > 0:
            changes += lend_to_government(LENT_RESCUE, payout_total, L, GOVERNMENT, self.name)
            changes.append(Transfer(PAID_RESCUE, payer=GOVERNMENT, receiver=payout, source=self.name, amount=payout_total))
        return changes
