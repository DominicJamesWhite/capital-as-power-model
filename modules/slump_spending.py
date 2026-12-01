"""Module 43: counter-cyclical government spending.

HOW THE MODULE WORKS

Without this module, fiscal stabilization in a downturn is purely automatic: statutory tax
revenues fall with income while unemployment benefits rise. This module adds discretionary
counter-cyclical government purchases. High unemployment combined with popular resistance
presses the government to spend more, while budget deficits create pressure to wind that
spending back.

Each year the module updates stimulus spending (tracked as a share of total private income,
firm earnings plus the wage bill):

  1. Employment gap (`gap`). Using last year's unemployment rate `u`, the shortfall below normal
     employment (`1 - usual_unemployment`) is `max(u - usual_unemployment, 0) / (1 - usual_unemployment)`.
     Because firm output in the model is proportional to employment, this also represents the
     output gap. At 12% unemployment vs a 5% baseline, `gap = 7 / 95 ≈ 0.074`; at or below 5%,
     `gap = 0`.
  2. Pressure for stimulus (`pressed`). Discretionary spending rises by `respond * gap * resistance`
     as a share of total income. At `resistance = 0.5` and `gap = 0.074`, stimulus rises by
     `0.16 * 0.074 * 0.5 ≈ 0.6%` of total income.
  3. Deficit pushback and bondholder austerity (`withdrawn`). Discretionary spending is cut by
     `withdraw * deficit + fiscal_austerity`, where `deficit` is last year's statutory budget
     shortfall before debt repayments divided by total income and `fiscal_austerity` is the spending
     cut pressed by public-debt holders in the debt module (`0` when `fiscal_stabilization` is off).
     Budget surpluses do not increase stimulus here; instead, the debt module uses surpluses beyond
     debt retirement to lower statutory tax rates.
  4. Programme expiry. Each year `1 / lasts` (one fifth by default) of prior stimulus expires as
     multi-year spending bills sunset. Deficit pushback can only remove spending added by this
     module, so stimulus spending never turns negative; regular public payrolls, unemployment
     benefits, and debt interest are governed by their own modules.
  5. Deficit financing and purchases. No dedicated tax is levied for this spending. Owners lend
     the full amount to the government (`lend_to_government`), adding to public debt, and
     government stimulus agencies (`AGENCIES`) spend the entire transfer on firm output in the
     same year.
  6. Readouts. Publishes active stimulus (`slump_spending`), the year's addition
     (`slump_spending_pressed`), and the year's deficit-driven cut (`slump_spending_withdrawn`),
     all as shares of total income.

THEORETICAL AND EMPIRICAL BASIS

  - Capital as Power (2009), Chapter 17, note on the political business cycle (citing Kalecki):
    liberal governments "know how to achieve full employment and defuse the business cycle — but
    are unable to do so politically. Torn between their need to maintain their popular legitimacy
    on the one hand and to protect the capitalist class on the other, their policies often end up
    contributing to the business cycle rather than alleviating it." Steps 2 and 3 represent the
    two sides of that tension.
  - Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014), "Fiscal Policy": post-2008
    deficit spending was "hastily reversed ... not because their economies were finally booming
    or because the economists had come up with some new theoretical insight, but because of the
    public debt".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), Chapters 1 and 6: debt-financed
    full-employment policy faces opposition from large business and major bondholders, whose
    interests favour fiscal retrenchment.
  - Frances Fox Piven and Richard A. Cloward, Regulating the Poor: The Functions of Public Welfare
    (1971) and Poor People's Movements (1977), tested quantitatively by Larry W. Isaac and William
    R. Kelly, "Racial Insurgency, the State, and Welfare Expansion: Local and National Level
    Evidence from the Postwar United States" (American Journal of Sociology, 1981, vol. 86, no. 6,
    pages 1348-1386): unemployment alone does not force governments to expand relief and civilian
    spending; mass insurgency, strikes and civil disruption compel relief expansions to restore
    legitimacy, while spending is wound back once disruption subsides. Jacopo Ponticelli and
    Hans-Joachim Voth, "Austerity and Anarchy: Budget Cuts and Social Unrest in Europe, 1919-2008"
    (Journal of Comparative Economics, 2020, vol. 48, no. 1, pages 1-19), show the converse across
    a century of European budgets: expenditure cuts directly provoke riots, general strikes and
    demonstrations. Step 2 therefore scales discretionary civilian spending by popular `resistance`.
  - Alan Auerbach and Danny Yagan, "Robust Fiscal Stabilization" (Brookings Papers on Economic
    Activity, 2024), Table 2 and Appendix Table A-1 (primary outlays, 1984–2024 excluding the
    first pandemic half-year):
      - Legislated 5-year-average federal primary outlays rose by 0.082 of potential output per
        half-year (SE 0.050) per unit of prior-quarter output gap, giving `respond = 0.16` per
        year across two half-years.
      - Legislated outlays moved by +0.016 per half-year (SE 0.034) per unit of projected CBO
        surplus (so deficits trimmed outlays), giving `withdraw = 0.03` per year. Across
        sub-periods, `withdraw` ranged from ~0.17/year (1984–2003) to statistically zero
        (2004–2024).
      - The 5-year legislative horizon gives `lasts = 5.0`.
  - Historical US recessions (1936–1938 and 2010–2015, OMB and BLS series) show fiscal tightening
    while unemployment remained high, and neither the Employment Act of 1946 nor the Humphrey-
    Hawkins Act of 1978 enforced a binding unemployment target. Accordingly, the module does not
    target a fixed unemployment rate.

MODELLING CHOICES AND LIMITATIONS

  - Scaling the empirical congressional response by `resistance` is a modelling choice; because
    `resistance < 1` in most years, effective stimulus is smaller than the average historical
    response unless resistance is maximal.
  - Approximating 5-year legislated outlay averages via annual geometric decay (`1 / lasts`),
    using last year's realized shortfall in place of projected surpluses, and measuring the gap
    relative to `usual_unemployment` (5%) are simplifications made for this model.
  - All purchases flow through the general government industry mix in the sales module rather
    than targeted bailouts, tax cuts, or household transfers.
"""
from core import Transfer, Publish, lend_to_government, GOVERNMENT
from modules.debt import REPAID, PROCEEDS

AGENCIES = "government stimulus agencies"   # purchasing party that spends all receipts in the same year on firm output
BOUGHT = "counter-cyclical government purchases"
LENT = "lent to the government for counter-cyclical purchases"


class SlumpSpending:
    name = "slump_spending"
    reads = ("unemployment", "resistance", "government")
    supplies = ("slump_spending", "slump_spending_pressed", "slump_spending_withdrawn")
    figures = {
        "slump_spending": ("Counter-cyclical spending", "share", "Discretionary government purchases from firms added during downturns, as a share of total income."),
        "slump_spending_pressed": ("Stimulus added", "share", "Yearly increase in counter-cyclical spending driven by unemployment and popular resistance, as a share of total income."),
        "slump_spending_withdrawn": ("Stimulus withdrawn", "share", "Yearly cut in counter-cyclical spending driven by last year's budget deficit, as a share of total income."),
    }

    def __init__(self, respond=0.16, withdraw=0.03, lasts=5.0, usual_unemployment=0.05):
        self.respond = respond                         # yearly stimulus added (share of income) per unit of employment gap at full resistance (Auerbach and Yagan 2024); 0 disables
        self.withdraw = withdraw                       # yearly stimulus cut (share of income) per unit of prior-year deficit share (Auerbach and Yagan 2024)
        self.lasts = lasts                             # average duration in years before stimulus programmes expire
        self.usual_unemployment = usual_unemployment   # baseline unemployment rate above which an employment gap opens
        self.part = 0.0                                # current counter-cyclical spending as a share of total income

    def start(self, L):
        L.add_party(AGENCIES, buys=True)
        return {key: 0.0 for key in self.supplies}

    def propose(self, L, rng):
        accounts = L.accounts
        total_income = float(L.earnings().sum()) + L.wage_bill()

        # 1. Employment shortfall below baseline employment
        unemployment = float(accounts.get("unemployment", 0.0))
        employment_gap = max(unemployment - self.usual_unemployment, 0.0) / (1.0 - self.usual_unemployment)

        # 2. Upward pressure from unemployment and popular resistance
        pressed = self.respond * employment_gap * float(accounts.get("resistance", 0.0))

        # 3. Downward pressure from last year's statutory budget shortfall (excluding debt principal repayments and privatisation proceeds)
        gaps = accounts.get("government", {}).get("gaps", {})
        shortfall = sum(gaps[k] for k in sorted(gaps) if k not in (REPAID, PROCEEDS))
        deficit_share = max(shortfall, 0.0) / total_income if total_income > 0 else 0.0

        # 4. Sunset 1/lasts of prior stimulus, add new stimulus, and apply deficit + public-debt austerity cuts ("Fix the Debt")
        remaining = self.part * (1.0 - 1.0 / self.lasts) + pressed
        austerity = max(0.0, float(accounts.get("fiscal_austerity", 0.0)))
        withdrawn = min(self.withdraw * deficit_share + austerity, remaining)
        self.part = remaining - withdrawn
        spend = self.part * total_income

        changes = [
            Publish("slump_spending", self.part, self.name),
            Publish("slump_spending_pressed", pressed, self.name),
            Publish("slump_spending_withdrawn", withdrawn, self.name),
        ]
        if spend > 0:
            # 5. Deficit-finance the stimulus via owner lending and spend it on firm output in the same year
            changes += lend_to_government(LENT, float(spend), L, GOVERNMENT, self.name)
            changes.append(Transfer(BOUGHT, payer=GOVERNMENT, receiver=AGENCIES, source=self.name, amount=float(spend)))
        return changes
