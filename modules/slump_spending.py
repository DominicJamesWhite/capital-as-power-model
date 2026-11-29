"""Module 43: spending in a slump.

THE RULE IN PLAIN WORDS

Without this module the government spends more in a slump only automatically: the taxes at rates in
law bring in less, and pay to people out of work rises. Nobody decides to spend. This module adds
the decision. Popular resistance presses government agencies to buy from firms when many people are
out of work, and a deficit presses them to stop.

  1. The gap. Each year the module reads last year's unemployment. The gap is how far the firms'
     employment fell short of the employment at the usual level of unemployment, as a part of
     that employment. In the model a firm's output is its employees, so this is also how far
     output fell short. With unemployment at 12 per cent and the usual level at 5, the gap is
     7 ÷ 95, about 0.074. Below the usual level the gap is 0.
  2. The pressure for spending. Spending pressed in a slump rises, as a part of all income, by
     `respond` times the gap times last year's popular resistance. With resistance at 0.5 and a
     gap of 0.074, it rises by 0.16 × 0.074 × 0.5, about 0.6 per cent of all income.
  3. The pressure against it. Spending falls, as a part of all income, by `withdraw` times last
     year's deficit of the government's one account as a part of all income. The deficit is what
     the taxes at rates in law left the government short, before it repaid the holders of the
     debt. With a deficit of 5 per cent of income, spending falls by 0.03 × 0.05, 0.15 per cent of
     income. A surplus raises nothing here: after a surplus the debt module has owners cut the
     rates in law.
  4. Spending runs out. Each year a fifth (one over `lasts`) of the spending ends, as programmes
     passed for a few years end. A rise kept up for five years therefore adds about five times the
     yearly rise. Only the spending this module added can be withdrawn, so it cannot fall below
     zero. The pay of public employees, the pay to people out of work and the interest on the
     debt are set by their own modules and are not withdrawn here.
  5. Who pays and who receives. Government agencies buy what firms sell with all they receive, in
     the same year. The government pays them. No tax is raised for it: the spending is a gap in
     the government's one account, so owners lend the government the money (see "The record of
     transfers" in modules.md). The debt module counts it in the deficit, moves the rates in law
     after it as after any deficit, and adds it to the debt whose holders press for repayment in
     a recovery.
  6. Readouts. The module publishes the spending, the year's rise and the year's fall from the
     deficit, each as a part of all income.

Nothing in the rule comes from outside the model. Unemployment comes from the core (core.py, which keeps the list of
firms and does the bookkeeping), resistance from the resistance module and the deficit from the government's account.

WHAT IT IS BASED ON

  - Capital as Power, chapter 17, the note on the political business cycle. Kalecki "argued that
    liberal governments know how to achieve full employment and defuse the business cycle — but
    are unable to do so politically. Torn between their need to maintain their popular legitimacy
    on the one hand and to protect the capitalist class on the other, their policies often end up
    contributing to the business cycle rather than alleviating it." Parts 2 and 3 are the two
    sides of that sentence.
  - Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014), "Fiscal Policy". After 2008
    "policymakers have let budget deficits skyrocket", in an intervention "based mostly on tax
    cuts and automatic stabilizers. And as we can see, it was hastily reversed." The reversal
    "came not because their economies were finally booming or because the economists had come up
    with some new theoretical insight, but because of the public debt."
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 6, "Who Rules the Debt
    State?", after Kalecki: "government pursuit of full employment through debt financing
    encounters political opposition from big business, whose power to discipline government and
    society depends on its abilities to withdraw investment and to sack workers". Chapter 1: "the
    interests of wealthy households and large corporations are best served by an austerity program
    of social spending cuts".
  - Alan Auerbach and Danny Yagan, "Robust Fiscal Stabilization" (Brookings Papers on Economic
    Activity, 2024), the column for primary outlays of Table 2 and of Appendix Table A-1. They
    regress the change in United States federal primary outlays that Congress legislated in each
    half-year, as a part of potential output and averaged over the next five years, on the output
    gap of the quarter before and on the surplus that the Congressional Budget Office projected.
    Over the whole span, 1984 to 2024 (without the half-year of the first pandemic law):
      - for each unit of output gap, legislated outlays rose by 0.082 of potential output in a
        half-year (standard error 0.050). Two half-years give `respond`, 0.16 a year;
      - for each unit of projected surplus, legislated outlays rose by 0.016 in a half-year
        (standard error 0.034), so a deficit cut them a little. Two half-years give `withdraw`,
        0.03 a year.
    The two halves of the span differ. In 1984 to 2003 the figures are 0.081 (0.021) and 0.086
    (0.021): a deficit cut outlays as fast as a gap raised them. In 2004 to 2024 they are 0.063
    (0.057) and -0.042 (0.061): "Congressional responses to both the budget and the economy have
    statistically disappeared". So US data support `respond` from about 0.1 to 0.2 and
    `withdraw` from about 0 to 0.17. The span measured, five years, gives `lasts`. The same table
    gives the response of revenues, which this module leaves to the debt module.

  US data on slumps show withdrawal while unemployment was high. From
  1936 to 1938 the federal deficit fell from 5.1 to 0.1 per cent of output while unemployment went
  from 16.9 to 19.0 per cent, and the payroll tax on wage earners began. From 2010 to 2015 the
  deficit fell from 8.6 to 2.4 per cent of output while unemployment fell from 9.6 to 5.3 per cent
  (Office of Management and Budget and Bureau of Labor Statistics series). Neither the Employment
  Act of 1946 nor the Full Employment and Balanced Growth Act of 1978 made the government spend:
  the first sets no number, and the second set 4 per cent unemployment by 1983, when it was 9.6.
  So the rule has no level of unemployment that it spends towards.

RULES MADE FOR THIS MODEL

These are this model's own choices:
  - Multiplying the response to the gap by popular resistance. US data give the response of
    Congress, and not the pressure behind it. Reading the response in the data as the response
    at full resistance makes the rule weaker than the data whenever resistance is below 1.
  - Reading a change averaged over five years as spending of which a fifth ends each year, and
    counting two half-years as a year.
  - Using last year's deficit of the whole account in place of the surplus that was projected.
  - Letting a deficit withdraw only the spending this module added.
  - Measuring the gap from the usual level of unemployment of the resistance module, 5 per cent,
    in place of the potential output of the source.

WHAT IS MISSING

The government agencies buy from all firms through the sales account. US data show other choices in a slump
that are not here: bailouts of banks and large firms paid in money (the risk shaping module
books a bailout as a fall in risk, and no money moves), cuts in taxes on owners, military orders,
and transfers to wage earners. The rule does not say for whom the government agencies buy.
"""
from core import Transfer, Publish, lend_to_government, GOVERNMENT
from modules.debt import REPAID, PROCEEDS

ORGANS = "organs buying in a slump"   # the government agencies that buy in a slump: a party that spends all it receives, in the same year, on what firms sell
BOUGHT = "purchases pressed in a slump"
LENT = "lent to the government for purchases in a slump"


class SlumpSpending:
    name = "slump_spending"
    reads = ("unemployment", "resistance", "government")
    supplies = ("slump_spending", "slump_spending_pressed", "slump_spending_withdrawn")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "slump_spending": ("Spending pressed in a slump", "share", "What government agencies buy from firms because popular resistance pressed for it in a slump, as a part of all income."),
        "slump_spending_pressed": ("Rise of spending in a slump", "share", "The year's rise of that spending, from popular resistance and unemployment, as a part of all income."),
        "slump_spending_withdrawn": ("Spending withdrawn for the deficit", "share", "The year's fall of that spending, from last year's deficit, as a part of all income."),
    }

    def __init__(self, respond=0.16, withdraw=0.03, lasts=5.0, usual_unemployment=0.05):
        self.respond = respond        # rise of spending, as a part of all income, a year, per unit of output gap at full resistance (Auerbach and Yagan 2024, Appendix Table A-1, outlays, 1984 to 2024: 0.082 a half-year); 0 switches the module off
        self.withdraw = withdraw      # fall of spending, as a part of all income, a year, per unit of last year's deficit as a part of all income (the same column: 0.016 a half-year)
        self.lasts = lasts            # years over which the spending of one year runs, on average (the five-year span of the same measure)
        self.usual_unemployment = usual_unemployment   # unemployment at which there is no gap (the resistance module's usual level)
        self.part = 0.0               # spending pressed in a slump, as a part of all income

    def start(self, L):
        L.add_party(ORGANS, buys=True)
        return {key: 0.0 for key in self.supplies}

    def propose(self, L, rng):
        A = L.accounts
        wage = L.shared["wage"]
        income = float(L.earnings().sum()) + L.wage_bill()
        # part 1: last year's gap of output below the output at the usual level of unemployment
        u = float(A.get("unemployment", 0.0))
        gap = max(u - self.usual_unemployment, 0.0) / (1.0 - self.usual_unemployment)
        # part 2: popular resistance presses for spending
        pressed = self.respond * gap * float(A.get("resistance", 0.0))
        # part 3: last year's deficit of the one account, before the holders of the debt were repaid
        gaps = A.get("government", {}).get("gaps", {})
        short = sum(gaps[k] for k in sorted(gaps) if k not in (REPAID, PROCEEDS))
        deficit = max(short, 0.0) / income if income > 0 else 0.0
        # part 4: a part of the spending runs out, and only what is left can be withdrawn
        left = self.part * (1.0 - 1.0 / self.lasts) + pressed
        withdrawn = min(self.withdraw * deficit, left)
        self.part = left - withdrawn
        spend = self.part * income
        changes = [Publish("slump_spending", self.part, self.name),
                   Publish("slump_spending_pressed", pressed, self.name),
                   Publish("slump_spending_withdrawn", withdrawn, self.name)]
        if spend > 0:                 # part 5: owners lend the government what the government agencies buy
            changes += lend_to_government(LENT, float(spend), L, GOVERNMENT, self.name)
            changes.append(Transfer(BOUGHT, payer=GOVERNMENT, receiver=ORGANS, source=self.name, amount=float(spend)))
        return changes
