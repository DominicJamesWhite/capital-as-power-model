"""Module 2: debt and equity (Capital as Power, chapters 12 and 13).

"Equity capitalizes the firm's differential ability to restrict industry for its own benefit,
whereas debt capitalizes the average ability of all owners to limit industry at large."
Interest is the return on average sabotage and profit the return on differential sabotage.
The part of capitalist income paid as interest is not set by this module. The failure module
keeps each firm's debt, which it carries from year to year at the rate at which it was lent, and
publishes the interest that firms owe as a part of their earnings and the debt that they owe.
This module reports both. Without the failure module the interest part stays at its first
value and corporate debt is that interest capitalized at the normal rate of return. The book's
Figure 12.4, the ratio of interest to profit against unemployment, is then a result of a run to
be measured, not a rule.

The module changes nothing in the list of firms. It divides the capitalist income of the economy
into interest and profit, and reports two debts: the debt of corporations and the debt of the
government (the power to tax).

The government's debt is what its holders lent it and were not repaid. Chapter 13, "The government
bond", calls the bond "the first systematic capitalization of power, namely, the power of government
to tax", and a "'bond' of private owners and public governments". So each part of the debt has a
holder, and the module keeps a record of who holds it (`holdings`):

  1. The first year's debt is the government's interest in that year, `government_part` of all
     income, priced at the normal rate of return. Firms hold it in proportion to their
     capitalization: Sandy Brian Hager finds "the remarkable synchronicity of public debt and general
     asset concentration" ("Corporate ownership of the public debt", 2015). The public debt module
     then gives households and the holders it does not follow their parts (Hager 2015, note 1).
  2. From then on the core adds to each holder's record what it lends the government and takes off
     what the government repays it. The government repays every holder in proportion to what it
     holds. The public debt module pays each holder interest on what it holds.
  3. A bought firm's holdings pass to its buyer. A firm that closes takes its holdings with it, and
     the government owes them no more.

The debt this module reports is what all holders held at the start of the year. The core checks
this each year. The debt grows only when holders lend, and does not grow with income. For example,
when the wage doubles and nobody lends, the debt stays the same.

The module also reports the public debt that dominant capital, the 100 largest firms, holds. With
`holdings` off there is no record. The debt is then the government's interest, a fixed part of all
income, priced at the normal rate of return, plus what owners lent since less what they were repaid.
It is a price that nobody lent, and it does not match a loan. Dominant capital's part of it is then
taken to equal its part of all capitalization, and firms are repaid in proportion to their
capitalization.

Other modules change the government's debt, and the numbers they publish are 0 when they
are off. A bailout adds nothing to the debt: the risk shaping module books it as a fall in the
risk of dominant capital, and no money moves. The modules that tax at a rate set in law (public debt, privatisation, the armed
forces, sales, and this module) report what they leave the government short of or with to
spare, the module for spending in a slump reports what it spends, and the core keeps one account
for the government: owners lend it what it is short of
after it has used the money it holds, and it repays the holders with what is left over, no more
than they hold. The record of transfers shows what was lent and what was repaid. Dominant capital
pays the government for the public services it takes over (the privatisation module), and the
government repays the holders with it in the same year (`PROCEEDS`). What is left once it owes
nothing it holds, and uses before it borrows.

The firms that hold the public debt press for repayment, each by what it holds above what it held
in the first year (`press_by_holdings`). A firm that has lent more presses; a firm that has been
repaid below its first holdings presses for nothing, and does not offset the others. A new firm
held nothing in the first year, and a buyer takes on its targets' first holdings. Households and
the holders outside the list of firms do not press: they lend nothing after the first year.
Hager finds that the large corporations hold most of what corporations hold of the debt ("Corporate
ownership of the public debt", 2015, Table 1), and writes of "dominant owners" as the force that
resists cutting the debt without a recovery (2016, chapter 4). The pressure acts on the rates of
tax: each year the module charges a tax at one rate on the wage bill and on every firm's earnings,
of `holders_press` times the debt that presses. The tax goes into the government's one account, so
it first pays for what the other taxes do not cover, such as interest on the debt, and what is left
repays the holders, in proportion to what each holds. For example, when one firm holds 1,000 more
than it held in the first year and another 500 less, the tax is 50; if the other modules leave the
government 30 short, the holders are repaid 20. With `press_by_holdings` off, every holder presses
by the debt above the first year's (`added`): what holders lent since, less what they were repaid
and what ended with holders that closed.
Sandy Brian Hager writes that the interests of the large holders of the debt "are best served
by an austerity program of social spending cuts" (Public Debt, Inequality, and Power, 2016,
chapter 1), and Bichler and Nitzan that the deficits after 2008 were reversed "because of the
public debt" ("Can Capitalists Afford Recovery?", 2014). Neither gives a figure.
`holders_press`, 0.05, comes from Henning Bohn ("The Behavior of U.S. Public Debt and Deficits",
Quarterly Journal of Economics, 1998), reported directly in Bohn ("The Economic Consequences of
Rising U.S. Government Debt", 2011, page 7: "0.05 to 0.12, depending on sample period and
specification") and in Alan J. Auerbach and Danny Yagan ("Robust Fiscal Stabilization", Brookings
Papers on Economic Activity, 2024, pages 2, 13 and 24: `d = 0.05` over 1916 to 1995). In the
national accounts on disk, the primary surplus rose by 0.07 of the debt (give or take 0.035) for
1960 to 2007 and 0.061 (give or take 0.032) with federal military spending held apart, and fell
below 0 when extended to 2019 as holders accepted larger post-2008 debt. Applying `holders_press`
to debt above `FIRST_HELD` follows Hager (2016, chapter 4, pages 67-68): during the late-1990s
surpluses dominant owners resisted retiring the baseline stock of Treasuries, which serves as their
benchmark safe-haven asset. In terms of power: what the holders of added debt make the government
collect from everybody else, for them. When no firm holds more than it held in the first year, the
tax is nothing, so a run without the modules that add debt is unchanged.

The holders press only in a lasting recovery: when unemployment has fallen in each of the last
`recovery_years` years, 2. Hager writes that "Any effort to drastically reduce the debt without a
sustained recovery would likely encounter resistance from dominant owners" (chapter 4, "Fixing or
Flipping?", page 67). After the 2008 slump, federal austerity (the Budget Control Act of August 2011
and the 2013 sequester) began once unemployment had fallen for two years from its 2010 peak (9.6 per
cent in 2010, 8.9 in 2011, 8.1 in 2012). How many years of falling unemployment count as a sustained
recovery is this model's own choice. In US data, 1981 to 2017, the change of federal receipts from
changes of effective rates rose with the debt held by the public in such years (0.003 of the debt,
give or take 0.008) and fell with it in other years (0.027, give or take 0.014). In the regression
of the primary surplus on the debt over 1960 to 2007, split by whether unemployment had fallen in
each of the last 1 to 4 years, holders pressed harder the longer the recovery (by 0.04 of the debt
after one year, 0.07 after two, 0.10 after three), though less hard over 1960 to 1989 alone and over
1990 to 2019 alone. With `recovery_years` at 0 the holders press every year.

The government never refuses to pay. Hager writes of the first holders of the United States
debt that they "would provide a powerful force against repudiation" (chapter 1), and reports
the argument that a government can instead lower its debt by inflation, a "default by
stealth" (chapter 5). Here the debt is kept in money, so rising prices and wages lower it as a
part of income. When the taxes do not reach, the core pays holders only what the government
has; what it does not repay stays owed, and interest it does not pay is lost to them.

The rates of the taxes set in law move with the government's account, fitted in one unified system
to United States federal accounts from 1951 to 2017 on corporate profits earned at home (BEA NIPA
`A053RC` less rest-of-world corporate profits `B394RC`, excluding foreign profit shifting; Hager and
Baines, "The Tax Advantage of Big Business", 2020, show that after 1984 the top decile's domestic
effective tax rate rose from 30 to 34 per cent while its foreign rate fell from 47 to 25 per cent)
and on employee compensation (`A033RC`), with changes in federal defence spending (`A824RC`), the
growth of domestic profits against wages, and the year's change in unemployment held apart. To match
the model's `income` (`earnings + wage_bill`, which excludes fixed-capital depreciation `REPLACED`,
proprietors' income and indirect production taxes), the US regressions scale defence spending and
deficits by `employee compensation + domestic corporate profit + net interest` (`0.679` of US gross
domestic product over 1951 to 2017). Within that denominator, US employee compensation averaged
`0.814` (`55.27` per cent of GDP out of `67.94` per cent, with the remaining `32.06` per cent of GDP
in `14.04` per cent depreciation, `7.61` per cent proprietors' income, `7.08` per cent production
and import taxes and `3.33` per cent rental, enterprise and foreign income), matching why wages are
about `0.84` of `income` in the model while direct module taxes divide their own outlays by their
own model tax bases:

  - Surplus cuts (`cut_part`, 0.31): after a surplus, owners have statutory rates cut by 0.31 of it
    (0.305 give or take 0.155 in the unified fit), with the rate on earnings falling `owners_pace`,
    2.3, times as fast in proportion as the rate on wages (Hager 2016, chapter 4: "successful tax
    resistance waged on the part of increasingly powerful elites").
  - Peacetime deficits (`rise_deficit`, off by default): the United States government "has come to
    rely on borrowing from elites instead of taxing them" (Hager 2016, chapter 1; chapter 4, Figure
    9 and page 68). Once military spending is held apart, US federal accounts show no clear tax rise
    after a deficit: per unit of `employee compensation + domestic profit + net interest`, the part
    of domestic profits kept fell by `0.12` (give or take `0.12`, t = `0.99`; `0.18` give or take
    `0.18` per unit of GDP) and the part of pay kept by `0.041` (give or take `0.048`, t = `0.85`;
    `0.060` give or take `0.071` per unit of GDP). In legislated US tax bills, Jerry Tempalski
    ("Revenue Effects of Major Tax Bills", US Treasury OTA Working Paper 81, 2006, pages 3-5) shows
    that 1940-1967 tax hikes were wartime and all 8 major acts in 1994-2006 cut revenue, and
    Auerbach and Yagan (2024, Table 2b) find that over 2004-2024 Congress's legislated fiscal
    response to projected deficits disappeared (`+0.027` give or take `0.069`). So peacetime
    deficits are borrowed and repaid when holders press in recovery (`holders_press`); setting
    `rise_deficit` on activates `kept_earnings` (0.12, with `rise_kept` on) and `kept_wages` (0.041),
    or `rise_part` (0.034) and `rise_pace` (5.2) when `rise_kept` is off.
  - Steady elite tax resistance (`owners_resist`, 0.010; `owners_floor`, 0.45): apart from
    surpluses and wars, owners wear the rate on domestic corporate earnings down by `0.0099` of
    itself a year (give or take `0.0104` in the unified domestic-profits fit without peacetime
    deficit hikes; earlier figures of `0.039` on total profits and `0.027` with deficit hikes
    included offset those hikes over the `2.2` per cent average federal deficit). Together with
    surplus cuts, `owners_resist = 0.010` lowers the rate on earnings to about half its starting
    value over 60 peacetime years, matching the fall on US domestic corporate profits from 45 per
    cent in 1951 to 18 per cent in 2017 and Hager's 45 to 23 per cent for the 2,500 largest
    corporations. With `fiscal_stabilization` on, relative corporate statutory erosion floors at
    `owners_floor = 0.45` of the wage rate (matching the 0.464 ratio of 1984-2017 to 1950s US
    effective corporate tax rates in `data/federal_tax_rates.csv` and Hager 2016, Figure 8) so
    multi-century runs do not abolish corporate taxation completely.
  - Fiscal stabilization (`fiscal_stabilization`, on; `max_consolidation`, 0.04;
    `service_threshold`, 0.025; `austerity_share`, 0.50): following Bohn (1998; 2011, page 7),
    Hager (2016, chapter 4) and Auerbach and Yagan (2024, Table 2a and sections 3.3 and 4.1),
    corporate and institutional bondholders (including non-bank owners and funds holding debt from
    closed firms) press for primary consolidation during sustained recoveries (`recovery_years`,
    weight 1.0), and at half weight (0.5) once interest on added public debt exceeds
    `service_threshold` (2.5 per cent of income). Annual debt-repayment consolidation is bounded by
    `max_consolidation` (4 per cent of income) and split between cuts to counter-cyclical civilian
    spending (`fiscal_austerity`, baseline `austerity_share = 0.50` tilted by `in_concert -
    resistance`; Hager 2016, chapter 1) and the `PRESSED` tax; when added-debt interest exceeds
    `service_threshold`, ongoing statutory shortfalls in public-debt interest and military orders
    (`STRUCTURAL_GAPS`) raise statutory rates gradually toward symmetric 28 per cent ceilings on
    earnings and wages (`1 : 1` baseline matching `data/federal_tax_rates.csv`, tilted by
    `(0.5 + resistance) / (0.5 + in_concert)`), while statutory surpluses cut rates only beyond
    Bohn's debt-retirement target.
  - Wartime rises (`war_earnings`, 1.25; `war_wages`, 0.16): Nitzan and Bichler write that after the
    Second World War "sharp increases in corporate taxation" lowered the after-tax capitalist share,
    and "Subsequently, though, the effective tax rate drifted downwards" (chapter 13, "Owners and
    technocrats", note). In the unified fit scaled to `employee compensation + domestic profit + net
    interest`, a rise in federal defence spending of 1 per cent of that income (`0.68` per cent of
    GDP) reduced the part of domestic profits kept by `1.25` per cent (give or take `0.33`, t =
    `3.80`; `1.80` per cent per 1 per cent of GDP) and the part of pay kept by `0.16` per cent (give
    or take `0.13`; `0.28` per cent per 1 per cent of GDP). A fall in defence spending came with a
    cut smaller than twice its error and is absorbed in `owners_resist`. Module 17 publishes
    `force_orders` as a share of the same model `income`. In terms of power: in a war, owners let
    the government tax them to pay for a war that their own contractors supply.
  - Slump tax cuts tilted toward owners (`slump_cut`, 0.11; `slump_withdraw`, 0.05; `slump_lasts`,
    5.0): Bichler and Nitzan ("Can Capitalists Afford Recovery?", 2014, "Fiscal Policy") note that
    neoliberal slump policy replaced Keynesian high-tax spending with "hands-off intervention, based
    mostly on tax cuts and automatic stabilizers", reversed once public debt mounted. In Alan J.
    Auerbach and Danny Yagan ("Robust Fiscal Stabilization", Brookings Papers on Economic Activity,
    2024, Appendix Table A-1b, Column 2, 1984 to 2024), Congress enacted legislated 5-year-average
    revenue cuts of `-0.055` (SE `0.025`, t = `-2.20`) per half-year per unit of prior-quarter
    output gap, giving `slump_cut = 0.11` of `income` per year, and trimmed those cuts by `0.024`
    (SE `0.015`) per half-year per unit of deficit, giving `slump_withdraw = 0.05` per year over a
    5-year legislative horizon (`slump_lasts = 5.0`). While popular resistance presses for public
    spending (`slump_spending`), concerted owners (`in_concert * (1 - resistance)`) press for
    temporary recession tax cuts, divided between earnings and wages with firms' rates falling
    `owners_pace` (2.3) times as fast in proportion as wages; as the temporary provisions sunset or
    are withdrawn under deficits, the temporary factor returns toward 1.

The first year's corporate interest share (`start`, 0.36) comes from the Integrated Macroeconomic
Accounts of the United States (Federal Reserve Z.1 Table S.5.a, nonfinancial corporate business,
1950 to 2019): gross interest paid (`FU106130001.A`) divided by pre-interest net operating surplus
(`FU106402101.A`) averaged 0.360 (median 0.333; 0.406 over 1960 to 2019, 0.319 in 2019). The book's
Figures 12.2 and 12.4 measure aggregate net interest (`INTNETAMISC`), which subtracts interest
received by corporations and averaged 0.192 of nonfinancial corporate profit plus net interest over
1950 to 2019 (`B471RC1A027NBEA` over `A463RC1A027NBEA + B471RC1A027NBEA`), whereas the failure
module sets gross interest owed on corporate debt while public-debt interest received and financial
lending margins are booked separately.

The book's chapter 12 ("The maturity of capitalism", Figure 12.4) argues that when globalization and
the opening of boundaries loosen settled business conventions, "debt becomes relatively more
difficult to issue and the more risky equity investment again is used as the primary vehicle of
capitalization". In the Federal Reserve's Financial Accounts for nonfinancial corporate business
(`S11_1_s.csv` and `S11_1_t.csv`) and `data/corporate_debt.csv`, corporate debt as a share of gross
domestic product rose across both openings (24.5 per cent in 1950-1960, 28.6 in 1961-1969, 34.0 in
1970-1984 and 42.3 in 1985-2000), and net corporate debt borrowing as a share of capital expenditure
also held up or rose (0.214 in 1952-1960, 0.272 in 1961-1969, 0.316 in 1970-1983 and 0.305 in
1984-2000). What fell when boundaries opened was debt's share of total corporate capitalization
(0.314 to 0.272 in 1961-1969 and 0.438 to 0.291 in 1994-2000, as mergers were increasingly paid in
shares; Andrade, Mitchell and Stafford, Journal of Economic Perspectives, 2001, Table 1) and the
ratio of net interest to profit after the mid-1980s (0.73 in 1985-2000 to 0.40 in 2001-2008 and 0.23
in 2009-2019 in `data/capitalist_share.csv`, as interest rates fell and profits expanded). The model
already produces higher equity valuations in breadth and lower interest rates through the policy rate
module, so `open_lending_fall` is 0.0 by default (`boundary_lending` stays 1.0); setting
`open_lending_fall` above 0 lowers `boundary_lending` as `perm_sector` and `perm_nation` open,
trimming corporate borrowing against sales (`failure`), equipment debt shares (`sales`) and fallback
interest (`debt`).

With no source in the book: the first year's corporate interest share (taken from the Integrated
Macroeconomic Accounts as above), `open_lending_fall`, the first year's public debt as the
government's interest in that year priced at the normal rate of return, the tax pressed by the
holders of the added debt and its single rate on all income, the number of years of falling
unemployment before they press, the first year's holdings in proportion to capitalization, and the form of the rise as a part of what is kept.
"""
import numpy as np
from core import Publish, Transfer, SetAttribute, lend_to_government, concert_of, WAGE_EARNERS, GOVERNMENT, HELD

PRESSED = "tax pressed by the holders of the public debt"   # this module's income component; the core sets it
PRESSED_EARNINGS = "tax on earnings pressed by the holders of the public debt"
PRESSED_WAGES = "tax on wages pressed by the holders of the public debt"
REPAID = "repaid to the holders of the public debt"
PROCEEDS = "proceeds of privatisation, repaid to the holders of the public debt"   # the privatisation module's gap
STRUCTURAL_GAPS = (
    "lent to the government for interest on the public debt",
    "lent to the government for military orders",
)
FIRST_HELD = "public debt held in the first year"   # an added attribute: what each firm held of the public debt in the first year


class Debt:
    name = "debt"
    reads = ("transfers", "unemployment")
    supplies = ("interest_share", "corporate_debt", "government_debt", "government_debt_dominant",
                "tax_kept_earnings", "tax_kept_wages", "government_debt_pressing", "boundary_lending",
                "slump_tax_cut", "fiscal_austerity")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "interest_share": ("Interest terms", "share", "Interest that firms owe, as a part of their earnings (the failure module); without it, the part of the first year."),
        "corporate_debt": ("Corporate debt", "number", "The debt that firms owe, in money (the failure module); without it, the interest capitalized at the normal rate of return."),
        'government_debt': ('Government debt', 'number', "What firms and other holders lent the government and were not repaid, in money, at the start of the year. Without the record of holdings, the capitalized value of the government's interest payments plus what was borrowed since."),
        'government_debt_dominant': ('Government debt held by the top 100', 'number', "The public debt that the top 100 hold, in money. Without the record of holdings, the debt times their part of all capitalization."),
        "tax_kept_earnings": ("Rate on earnings kept", "share", "Each rate of tax in law on firms' earnings next year, as a part of this year's: below 1 after a surplus, above 1 after a deficit."),
        "tax_kept_wages": ("Rate on wages kept", "share", "Each rate of tax in law on wages next year, as a part of this year's: below 1 after a surplus, above 1 after a deficit."),
        "government_debt_pressing": ("Public debt pressing for repayment", "number", "What firms hold of the public debt above what each held in the first year, in money. Its holders press for repayment in a lasting recovery."),
        "boundary_lending": ("Lending kept as boundaries open", "share", "Part of usual corporate borrowing kept as sectoral and national boundaries open (1 by default; optional open_lending_fall)."),
        "slump_tax_cut": ("Slump tax cuts", "share", "Active temporary recession tax cuts on firms' earnings and wages, tilted toward owners, as a part of all income."),
        "fiscal_austerity": ("Fiscal austerity on civilian spending", "share", "Yearly cut in slump stimulus spending pressed by public-debt holders, as a part of all income."),
    }

    def __init__(self, government_part=0.02, start=0.36, holders_press=0.05, cut_surplus=True, owners_pace=2.3,
                 cut_part=0.31, rise_deficit=False, rise_part=0.034, rise_pace=5.2, owners_resist=0.010, recovery_years=2,
                 rise_kept=True, kept_earnings=0.12, kept_wages=0.041, war_earnings=1.25, war_wages=0.16,
                 holdings=True, war_by_orders=True, press_by_holdings=True, open_lending_fall=0.0,
                 slump_cut=0.11, slump_withdraw=0.05, slump_lasts=5.0, usual_unemployment=0.05,
                 owners_floor=0.45, fiscal_stabilization=True, max_consolidation=0.04,
                 service_threshold=0.025, austerity_share=0.50, opening_public_debt=None):
        self.opening_public_debt = opening_public_debt  # opening government debt as a part of all income when set; None uses government_part / nrr
        self._seed_jobless = []
        self.owners_floor = owners_floor               # asymptotic floor on corporate statutory tax rates relative to wage tax rates (0.45, matching 1984-2017 vs 1950s US corporate tax ratio 0.464 and Hager 2016 Figure 8; 0 switches floor off)
        self.fiscal_stabilization = fiscal_stabilization  # True: Bohn (2011) / Auerbach-Yagan (2024) smooth primary-balance consolidation; False: legacy binary one-year PRESSED surtax
        self.max_consolidation = max_consolidation     # maximum annual fiscal consolidation as a share of all income (0.04; Bohn 1998, 2011 post-1945 primary consolidation peaks)
        self.service_threshold = service_threshold     # added public-debt interest share of all income above which fiscal consolidation operates even before unemployment has fallen for recovery_years (0.025; Auerbach and Yagan 2024 section 4.1)
        self.austerity_share = austerity_share         # baseline share of fiscal consolidation falling on primary outlay cuts before class-power tilt (0.50; Auerbach and Yagan 2024 Table 2a)
        self.cum_resist = 1.0                          # cumulative resistance factor when evaluated without G rate records
        self.first_cap_total = None                    # opening public debt held by firms and capitalist parties
        self.slump_cut = slump_cut                     # yearly temporary recession tax cut (share of income) per unit employment gap at full concert and zero resistance (Auerbach and Yagan 2024, Table A-1b col 2: 0.11; 0 switches off)
        self.slump_withdraw = slump_withdraw           # yearly cut in active slump tax relief per unit prior-year deficit share (Auerbach and Yagan 2024, Table A-1b col 2: 0.05)
        self.slump_lasts = slump_lasts                 # years over which temporary slump tax provisions sunset (5.0; Auerbach and Yagan 2024)
        self.usual_unemployment = usual_unemployment   # baseline unemployment rate above which an employment gap opens
        self.slump_relief = 0.0                        # active temporary slump tax cut as a share of all income
        self.slump_factors = (1.0, 1.0)                # active temporary multipliers on statutory earnings and wage tax rates
        self.slump_step = (1.0, 1.0)                   # last year's ratio change in `slump_factors`
        self.open_lending_fall = open_lending_fall     # optional drop in corporate borrowing when both sectoral and national boundaries open (0.0 by default: US Z.1 corporate debt/GDP and net debt flow/capital expenditure rose across both openings)
        self.rise_deficit = rise_deficit               # False by default: peacetime deficits are borrowed rather than answered with immediate statutory rate hikes (Hager 2016, chapters 1 and 4; Tempalski 2006; Auerbach and Yagan 2024; US 1951-2017 t < 1 once war is held apart)
        self.press_by_holdings = press_by_holdings   # with the record of holdings: each firm presses by what it holds above its first holdings (True), or all holders by the debt added since the first year (False)
        self.war_by_orders = war_by_orders   # measure war by module 17's military orders as a part of all income (True), or by its military jobs as a part of the working population (False)
        self.holdings = holdings             # keep each firm's holdings of the public debt, so that firms are repaid and paid interest by what they lent
        self.government_part = government_part   # government interest payments as a part of all income
        self.share = start
        self.holders_press = holders_press   # tax pressed by the holders of the added debt, as a part of it in a year (Bohn 1998)
        self.cut_surplus = cut_surplus       # owners have the rates in law cut by what they bring in beyond what the government pays (Hager 2016, chapter 4)
        self.owners_pace = owners_pace       # how many times as fast the rate on earnings falls as the rate on wages, in proportion (Hager 2016, chapter 4: effective rates of the largest corporations and of households)
        self.cut_part = cut_part             # the part of a surplus that the cut takes away in a year (United States federal accounts, 1951 to 2017)
        self.rise_part = rise_part           # the part of a deficit that a rise of the rates brings in, in a year (the same accounts)
        self.rise_pace = rise_pace           # how many times as fast the rate on earnings rises as the rate on wages, in proportion (the same accounts)
        self.owners_resist = owners_resist   # the part of itself by which the rate on earnings falls each year whatever the balance, in proportion (the same accounts)
        self.recovery_years = recovery_years # years running of falling unemployment before the holders press (Hager 2016, chapter 4; the number is this model's own)
        self.rise_kept = rise_kept           # after a deficit, the rise takes a part of what is kept after the rates in law (True), or brings in `rise_part` of the deficit (False)
        self.kept_earnings = kept_earnings   # how far the part of earnings kept falls, in proportion, for a deficit of all income (United States federal accounts, 1951 to 2017)
        self.kept_wages = kept_wages         # the same for the part of wages kept (the same accounts)
        self.war_earnings = war_earnings     # how far the part of earnings kept falls, in proportion, when military orders rise by the whole of all income (the same accounts)
        self.war_wages = war_wages           # the same for the part of wages kept (the same accounts)
        self.military = None                 # military orders last year, as a part of all income (module 17, the armed forces); None without it
        self.jobless = []                    # unemployment of past years, as the core published it
        self.ordered = (1.0, 1.0)            # the change ordered last year: each rate on earnings and on wages next year, as a part of this year's
        self.published = (1.0, 1.0)          # the same change with the owners' wearing down, as published
        self.debt = None                  # the debt that firms owe (the failure module); None without it
        self.added = 0.0                  # the debt above the first year's: what holders lent since, less what they were repaid and what ended with holders that closed, in money
        self.first = None                 # the first year's debt, in money, with the record of holdings
        self.first_set = False            # whether each firm's first holdings have been recorded
        self.pressing = 0.0               # the debt whose holders press for repayment: what firms hold above their first holdings

    def accounts(self, L):
        capitalist = L.earnings().sum()
        income = capitalist + L.wage_bill()
        nrr = L.shared["nrr"]
        K = L.cap()
        held = L.extra.get(HELD)
        if held is not None:              # the record: the debt is what firms and other holders lent and were not repaid
            government = float(held.sum()) + sum(L.public_debt_of_parties.values())
            # the public debt held by firms as far as they act in concert (core.concert_of), and not by rank: the sway over
            # government agencies that the boundary contest reads
            dominant = float((held * concert_of(L)).sum())
        else:                             # without the record: the government's interest capitalized, and what was borrowed since
            base_gov = (self.opening_public_debt * income if self.opening_public_debt is not None
                        else self.government_part * income / nrr)
            government = base_gov + self.added
            weight = np.maximum(K, 0.0)
            dominant = float((weight * concert_of(L)).sum() / weight.sum()) * government if weight.sum() > 0 else 0.0
            if government < 0:            # repayments exceed the whole debt: there is no debt, and the rest waits in self.added
                government = dominant = 0.0
        openness = 0.5 * (float(L.shared.get("perm_sector", 0.0)) + float(L.shared.get("perm_nation", 0.0)))
        boundary_lending = float(np.clip(1.0 - self.open_lending_fall * openness, 0.0, 1.0)) if self.open_lending_fall else 1.0
        eff_share = self.share if self.debt is not None else self.share * boundary_lending
        return {"government_debt_dominant": dominant,
                "interest_share": eff_share,
                # the debt firms owe; without the failure module, a promised return at a risk of one
                "corporate_debt": self.debt if self.debt is not None else eff_share * capitalist / nrr,
                "government_debt": government,
                "boundary_lending": boundary_lending}

    def start(self, L):
        L.add_component(PRESSED, self.name, kind="income", transfers=True)
        self.cum_resist = 1.0
        self.jobless = list(self._seed_jobless)
        out = dict(self.accounts(L), tax_kept_earnings=1.0, tax_kept_wages=1.0, slump_tax_cut=0.0, fiscal_austerity=0.0)
        if self.holdings:
            # The firms hold the first year's debt in proportion to their capitalization (Hager 2015: "the
            # remarkable synchronicity of public debt and general asset concentration"). The public debt module
            # then gives households and holders outside the list of firms their parts. From then on the core
            # changes each holder's holdings by what it lends and is repaid.
            K = np.maximum(L.cap(), 0.0)
            held = out["government_debt"] * K / K.sum() if K.sum() > 0 else np.zeros(len(L))
            L.add_attribute(HELD, held, 0.0, adds=True, owner=self.name)
            # what each firm held in the first year; a buyer takes on its targets', and a new firm held nothing
            L.add_attribute(FIRST_HELD, 0.0, 0.0, adds=True, owner=self.name)
            self.first = float(held.sum())
        return out

    def propose(self, L, rng):
        A = L.accounts
        # The debt added since the first year. With the record of holdings it is the debt that holders hold now less
        # the first year's. Without it, last year's borrowing in place of tax, less last year's repayment, is added up.
        # A bailout adds nothing: it lowers risk, and nobody lends for it.
        if self.first is not None and HELD in L.extra:
            self.added = float(L.extra[HELD].sum()) + sum(L.public_debt_of_parties.values()) - self.first
        else:
            self.added += sum(row.get("lent_to_government", 0.0) for row in A.get("transfers", {}).values())
        # What firms owed last year and the debt they owed (the failure module).
        if "interest_owed" in A:
            self.share = float(A["interest_owed"])
        if "debt_owed" in A:
            self.debt = float(A["debt_owed"])
        published = self.accounts(L)
        changes = [Publish(k, v, self.name) for k, v in published.items()]
        # The holders of the added debt press for repayment in a lasting recovery: one rate on the wage bill
        # and on every firm's earnings before this tax, and the government repays them what it collects.
        if "unemployment" in A:
            self.jobless.append(float(A["unemployment"]))
        # With the record of holdings, each firm presses by what it holds above what it held in the first year, and
        # households and holders outside the list of firms do not press. Without it, all holders press by the added debt.
        if self.first is not None and HELD in L.extra and self.press_by_holdings:
            cap_parties = sum(max(float(v), 0.0) for p, v in L.public_debt_of_parties.items()
                              if p not in (WAGE_EARNERS, "holders not in the model"))
            cap_now = max(float(L.extra[HELD].sum()), 0.0) + cap_parties
            if not self.first_set:            # each firm's first holdings, after the public debt module gave out its parts
                self.first_set = True
                first_held = L.extra[HELD].copy()
                self.first_cap_total = cap_now
                changes.append(SetAttribute(FIRST_HELD, first_held, self.name))
            else:
                first_held = L.extra[FIRST_HELD]
            firm_press = float(np.maximum(L.extra[HELD] - first_held, 0.0).sum())
            bloc_press = max(cap_now - (self.first_cap_total or 0.0), 0.0)
            self.pressing = max(firm_press, bloc_press) if self.fiscal_stabilization else firm_press
        else:
            self.pressing = max(self.added, 0.0)
        changes.append(Publish("government_debt_pressing", self.pressing, self.name))
        income = float(L.earnings().sum()) + L.wage_bill()
        unemp = float(A.get("unemployment", 0.0))
        gap = max(unemp - self.usual_unemployment, 0.0) / (1.0 - self.usual_unemployment)
        res = min(1.0, max(0.0, float(A.get("resistance", 0.0))))
        inc = float(A.get("in_concert", 0.0))
        concert_press = inc * (1.0 - res)

        G = A.get("government", {})
        te_g, tw_g = float(G.get("taxed_earnings", 0.0)), float(G.get("taxed_wages", 0.0))
        austerity, rev_consol, i_added = 0.0, 0.0, 0.0
        if self.fiscal_stabilization:
            gov_debt = max(float(published["government_debt"]), 0.0)
            tr = A.get("transfers", {})
            i_tot = sum(float(tr[k].get("asked", 0.0)) for k in tr if k.startswith("interest on the public debt"))
            i_added = i_tot * min(1.0, self.pressing / gov_debt) if gov_debt > 0.0 else 0.0
            high_service = income > 0.0 and i_added > self.service_threshold * income
            if self.recovering():
                weight = 1.0
            elif high_service:
                weight = 0.5
            else:
                weight = 0.0
            raw_consol = self.holders_press * self.pressing * weight
            consol = min(raw_consol, self.max_consolidation * income) if income > 0.0 else raw_consol
            if consol > 0.0 and income > 0.0:
                outlay_share = float(np.clip(self.austerity_share + 0.25 * (inc - res), 0.0, 1.0))
                avail_outlays = max(0.0, float(A.get("slump_spending", 0.0))) * income
                outlay_cut = min(consol * outlay_share, avail_outlays)
                austerity = outlay_cut / income
                press = max(consol - outlay_cut, 0.0)
            else:
                press = consol
            if high_service and weight > 0.0:
                gaps = G.get("gaps", {})
                stat_surplus = -sum(float(gaps.get(k, 0.0)) for k in STRUCTURAL_GAPS)
                ke_prev = self.ordered[0] * self.slump_step[0]
                kw_prev = self.ordered[1] * self.slump_step[1]
                proj_stat = stat_surplus - te_g * (1.0 - ke_prev) - tw_g * (1.0 - kw_prev)
                if proj_stat < 0.0:
                    rev_consol = min(-proj_stat * weight, self.max_consolidation * income)
            if rev_consol > 0.0 and (te_g + tw_g <= 0.0 or not self.cut_surplus):
                press += rev_consol
                rev_consol = 0.0
        else:
            press = self.holders_press * self.pressing if self.recovering() else 0.0

        if press > 0.0:
            wages = L.wages_taxed()                     # the pay of firms' employees and of public employees
            base = np.maximum(L.earnings() - L.n * L.components[PRESSED], 0.0)
            rate = press / (wages + base.sum())
            changes += [Transfer(PRESSED_EARNINGS, payer=rate * base, receiver=GOVERNMENT, source=self.name,
                                 press_total=press),
                        Transfer(PRESSED_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name,
                                 amount=rate * wages)]
            changes += lend_to_government(REPAID, -press, L, GOVERNMENT, self.name)
        changes.append(Publish("fiscal_austerity", austerity, self.name))

        # The rise of military orders last year, as a part of all income (module 17, the armed forces).
        armed = 0.0
        measure = "force_orders" if self.war_by_orders else "force_jobs"
        if measure in A:
            jobs = float(A[measure])
            if self.military is not None:
                armed = max(jobs - self.military, 0.0)
            self.military = jobs
        changes += self.order_cut(G, income, armed, gap, concert_press, rev_consol=rev_consol,
                                  resistance=res, in_concert=inc)
        changes.append(Publish("slump_tax_cut", self.slump_relief, self.name))
        return changes

    def recovering(self):
        """Whether unemployment has fallen in each of the last `recovery_years` years."""
        n = int(self.recovery_years)
        if n <= 0:
            return True
        u = self.jobless[-(n + 1):]
        return len(u) == n + 1 and all(b < a for a, b in zip(u, u[1:]))

    def order_cut(self, G, income=0.0, armed=0.0, gap=0.0, concert_press=0.0, rev_consol=0.0,
                  resistance=0.0, in_concert=0.0):
        """Move the rates in law by last year's balance of the taxes at those rates, less what the change
        ordered last year will already do. With `fiscal_stabilization` on, surpluses up to Bohn's primary
        consolidation target retire added debt rather than cutting statutory rates, `rev_consol` raises
        statutory rates gradually toward covering ongoing statutory outlays, and steady corporate tax erosion
        (`owners_resist`) approaches `owners_floor` asymptotically."""
        if not self.cut_surplus:
            return []
        te, tw = float(G.get("taxed_earnings", 0.0)), float(G.get("taxed_wages", 0.0))
        # the rates in law added up, as they stand this year after the change published last year
        re = float(G.get("rate_earnings", 0.0)) * self.published[0]
        rw = float(G.get("rate_wages", 0.0)) * self.published[1]
        r_rel = (re / rw) if (re > 0.0 and rw > 0.0) else self.cum_resist

        gaps = G.get("gaps", {})
        surplus = -sum(gaps[k] for k in sorted(gaps) if k not in (REPAID, PROCEEDS))
        ke = self.ordered[0] * self.slump_step[0]
        kw = self.ordered[1] * self.slump_step[1]
        left = surplus - te * (1.0 - ke) - tw * (1.0 - kw)   # what remains after the change already ordered
        free_surplus = (left - min(self.holders_press * self.pressing, self.max_consolidation * income if income > 0.0 else np.inf)
                        if self.fiscal_stabilization else left)
        self.ordered = (1.0, 1.0)
        if free_surplus > 0.0 and te + tw > 0.0:         # surplus beyond debt-service target: owners cut statutory rates
            want, a = self.cut_part * free_surplus, self.owners_pace
            if want >= te + tw:              # the taxes brought in more than all they pay for: no rate is left
                self.ordered = (0.0, 0.0)
            else:
                k = self._solve(lambda k: te * (1.0 - np.exp(-a * k)) + tw * (1.0 - np.exp(-k)), want)
                self.ordered = (float(np.exp(-a * k)), float(np.exp(-k)))
        elif self.fiscal_stabilization and rev_consol > 0.0 and te + tw > 0.0:
            max_re, max_rw = 0.28, 0.28
            be = te / re if 0.0 < re < max_re else 0.0
            bw = tw / rw if 0.0 < rw < max_rw else 0.0
            room_e = be * max(max_re - re, 0.0)
            room_w = bw * max(max_rw - rw, 0.0)
            room = room_e + room_w
            if room > 0.0:
                tilt = (0.5 + resistance) / (0.5 + in_concert)
                want = min(rev_consol, 0.5 * room)
                if want > 0.0:
                    k = self._solve(lambda k: room_e * (1.0 - np.exp(-tilt * k)) + room_w * (1.0 - np.exp(-k)), want)
                    ke_up = (re + (max_re - re) * (1.0 - float(np.exp(-tilt * k)))) / re if 0.0 < re < max_re else 1.0
                    kw_up = (rw + (max_rw - rw) * (1.0 - float(np.exp(-k)))) / rw if 0.0 < rw < max_rw else 1.0
                    self.ordered = (ke_up, kw_up)
        elif left < 0 and self.rise_deficit and self.rise_kept and te + tw > 0 and income > 0:   # optional deficit rise: a part of what is kept is taken
            d = -left / income
            self.ordered = (self._kept(re, self.kept_earnings * d), self._kept(rw, self.kept_wages * d))
        elif left < 0 and self.rise_deficit and not self.rise_kept and self.rise_part > 0 and te + tw > 0:   # optional deficit rise: a part of it is raised
            want, b = -self.rise_part * left, self.rise_pace
            k = self._solve(lambda k: te * (np.exp(b * k) - 1.0) + tw * (np.exp(k) - 1.0), want)
            self.ordered = (float(np.exp(b * k)), float(np.exp(k)))
        if armed > 0 and te + tw > 0:        # military orders grew: a further part of what is kept is taken
            ke, kw = self.ordered
            self.ordered = (ke * self._kept(re * ke, self.war_earnings * armed),
                            kw * self._kept(rw * kw, self.war_wages * armed))
        slump_ke, slump_kw = 1.0, 1.0
        if self.slump_cut > 0 or self.slump_relief > 0:
            deficit_share = max(-surplus, 0.0) / income if income > 0 else 0.0
            pressed = self.slump_cut * gap * concert_press
            rem = self.slump_relief * (1.0 - 1.0 / self.slump_lasts) + pressed
            self.slump_relief = rem - min(self.slump_withdraw * deficit_share, rem)
            fe_old, fw_old = self.slump_factors
            te_base = te / fe_old if fe_old > 0 else te
            tw_base = tw / fw_old if fw_old > 0 else tw
            want_s = min(self.slump_relief * income, 0.5 * (te_base + tw_base))
            if want_s > 0 and te_base + tw_base > 0:
                a = self.owners_pace
                ks = self._solve(lambda k: te_base * (1.0 - np.exp(-a * k)) + tw_base * (1.0 - np.exp(-k)), want_s)
                fe_new, fw_new = float(np.exp(-a * ks)), float(np.exp(-ks))
            else:
                fe_new, fw_new = 1.0, 1.0
            slump_ke, slump_kw = fe_new / fe_old, fw_new / fw_old
            self.slump_factors = (fe_new, fw_new)
        self.slump_step = (slump_ke, slump_kw)
        if self.fiscal_stabilization and self.owners_floor > 0.0:
            resisted = min(1.0, max(self.owners_floor / max(r_rel, 1e-12), float(np.exp(-self.owners_resist))))
        else:
            resisted = float(np.exp(-self.owners_resist))   # owners wear the rate on earnings down, whatever the balance
        self.cum_resist *= resisted
        self.published = (self.ordered[0] * slump_ke * resisted, self.ordered[1] * slump_kw)
        return [Publish("tax_kept_earnings", self.published[0], self.name),
                Publish("tax_kept_wages", self.published[1], self.name)]

    @staticmethod
    def _kept(rate, fall):
        """What a rate is multiplied by when the part of the income kept after it, 1 - rate, falls by
        `fall` in proportion (in logarithms). The new rate is 1 - (1 - rate) * exp(-fall): it rises by
        about `fall` itself while the rate is small, and comes ever closer to the whole income without
        reaching it. A rate of 0 has nothing to rise from, and a rate of 1 or more leaves nothing kept."""
        if fall <= 0 or not 0.0 < rate < 1.0:
            return 1.0
        return float((1.0 - (1.0 - rate) * np.exp(-fall)) / rate)

    @staticmethod
    def _solve(taken, want):
        """The k at which `taken`, which rises with k from 0, comes to `want`: found by halving the interval."""
        lo, hi = 0.0, 1.0
        while taken(hi) < want:
            hi *= 2.0
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if taken(mid) < want else (lo, mid)
        return 0.5 * (lo + hi)
