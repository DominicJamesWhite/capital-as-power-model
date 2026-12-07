"""Module 10: firms that fail (Capital as Power, chapters 9, 11, 12 and 13).

Each firm carries a debt from year to year, and owes interest on it at the rate at which it was
lent. A firm that cannot pay its interest is lent the shortfall. When it has owed more than it is
worth for `patience` years in a row, its lenders refuse to lend more. Its lenders then restructure
it when the debt they keep by restructuring is more than restructuring costs; otherwise it is
closed: it leaves the list, and its employees are without work until another firm hires them. Owners
shut down a firm, of any size, whose return to them has fallen short of the normal rate of return
and of the return of all firms together in each of the last `owners_span` years (see "The return
to owners" below).

THE RULE IN PLAIN WORDS

  1. The first year. Lenders lend against what a firm sells, and they take more from a small
     firm than from a large one. Of each 100 of its sales, a firm in the smaller half of firms
     pays 5.92 in interest, a firm among the largest tenth pays 1.90, and a firm in between
     pays 3.48. One number scales the three so that the interest of all firms is the part of
     capitalist income that the debt module gives in the first year. The size of a firm is its
     sales counted in wages, and the two sizes that divide the three groups are those of the
     first year.
  2. The rate. The lender charges by the borrower's size. A small firm borrows at 7.8 for each
     5.1 that a firm in between pays, and a large firm at 3.9. The firm in between pays the
     normal rate of return. A firm's debt in the first year is its interest divided by its rate.
     Its debt for each unit of its sales is the amount that lenders will lend it against its
     sales in every later year.
 2a. Who lends. Every loan has a holder (see "Who holds the loans" below). A part `outside_part`
     of every loan, 0.325, is held by holders outside the list of firms: holders abroad, pension
     funds, households and the government. They are one party, which only receives. The rest is
     held by the firm's own lender, a firm in a finance industry. A firm with no lender draws one
     among the finance firms that can lend, each with a chance in proportion to its lending
     capacity: its capitalization times its part of its usual lending (part 9). A firm is never
     its own lender. It keeps its lender for all its new loans until the lender closes, can no
     longer lend or is bought by a firm outside finance.
  3. Each year a part of every debt falls due: one year in `term`. With `purpose_borrowing` on (the
     default), a firm rolls over the part falling due, at the rate of the year for a firm of its
     size, up to what lenders will lend against its sales (`lends`), and never borrows above its
     existing debt merely because its sales grew. If its sales have fallen, or its lender has cut
     back after losses (part 9), so that `lends` is below what it owes, it repays in cash what
     lenders will no longer roll over (up to the part falling due). With `purpose_borrowing` off,
     firms also borrow automatically up to `lends` when sales grow. New debt above what a firm
     already owes is taken only for an actual cash need (part 4). The rest of its debt keeps the
     rate at which it was lent.
  4. A firm whose earnings fall short of its interest and of what it has to repay is lent the
     shortfall, at the rate of the year, and its debt grows. When a firm makes an operating loss
     (`L.allow_losses` on, from lagging behind its industry's methods in the cost cutting module or
     from unsold goods beyond its markup in the sales module), owners first cover the shortfall by
     paying in new money for new shares up to `equity_for_losses`, 0.179, of the firm's assets a year
     (Banerjee and Hofmann, BIS Working Paper 882, 2020, Table A1: zombie firms raise new equity equal
     to 17.93 per cent of total assets a year). What owners do not cover, the firm's lenders lend it
     (`UNCOVERED` from the sales module, or directly here when the sales module is off). So is a firm
     that could not pay for its equipment from what it kept: the sales module reports what lenders lent
     it for equipment, and that loan too is added at the rate of the year. So is a firm that could not
     pay a price, such as for public services taken over, out of its own money: the sales module
     reports what lenders lent it for the rest of the price.
  5. Lenders refuse to lend more when a firm has owed more than it is worth for three years
     in a row (`patience`). What it is worth is the price owners put on all its expected
     earnings before the interest it pays: its capitalization, with the interest it paid on
     balance last year added back and priced as the rest of its earnings are. Because debt is
     interest divided by the borrower's rate and worth is pre-interest earnings times the
     expected-earnings multiple divided by risk and the normal rate of return, this test works out
     for a middle-sized borrower (whose rate equals the normal rate of return) to annual interest
     exceeding pre-interest earnings times the expected-earnings multiple divided by risk; the
     normal rate of return cancels apart from changes in the normal rate on older unrolled debt,
     while small and large borrowers scale interest by 5.1 / 7.8 and 5.1 / 3.9. Owners then have had nothing left in the firm for years, and
     lending more puts lenders' own money behind a claim already worth less than it promises.
     Lenders wait because closing a firm loses them its whole debt.
  6. Lenders restructure a firm they refuse when they keep more by doing so than it costs. Closing
     it returns them nothing: in a liquidation "the median Chapter 7 dissipates substantially all
     its assets" (Bris, Welch and Zhu, "The Costs of Bankruptcy", Journal of Finance 2006). A
     restructuring keeps them the debt of the average firm for what the firm is worth after its
     risk has risen, and costs a sum that does not grow with the firm: in the same study a Chapter
     11 case consumed $166,627 in fees on average ($21,403 in the median), "larger cases have lower
     debtor expense ratios", and "firm scale is strongly related to ... the choice of Chapter"
     (`reorganising`, 4.8 years of a US employee's pay, as the mean fee against private wages of
     $35,038 a year in 1998, BEA table 6.6D). So a refused firm is restructured when that debt is
     more than the cost, and closed otherwise. A restructured firm pays the cost to wage earners
     (the lawyers and accountants), its debt is written down, with the interest in the same
     proportion, and its risk rises. No firm is restructured because of its rank.
  7. Its buyers. The module publishes, for each industry, the part of its employees that
     worked for firms that closed. The next year the green-field module has the firms that
     are left in the industry take on the closed firms' buyers and hire for them, and the
     sabotage module counts the closure as capacity that left and the hiring as capacity that
     came back.
  8. Its lenders. A firm that closes takes its debt with it, and the holders of its loans lose
     it. A restructuring loses them the part written off. Neither is a payment: a claim on a
     firm's future earnings ends, and nobody receives anything. Each holder is charged what it
     held of the debt written off, and the core checks that the losses charged come to the debt
     written off. When the firm that closes is itself a lender, the loans it held pass first to
     the parties that fund it (part 11), each by its part of the funding, as far as they cover
     it: deposits come first, as under the US National Depositor Preference Amendment of 1993.
     Then they pass to the holders of its own debt, each by its part of that debt, as far as they
     cover it. Each group loses only what the loans do not cover. Loans beyond both pass to its
     owners, who hold them outside the list of firms. The module publishes what was written off, as a part of all debt owed, the
     interest that the firms left owe, as a part of their earnings before the interest they pay,
     and the debt that they owe, and the debt module reports the last two.
  9. Lenders tighten their terms when loans on their books run into trouble (`by_trouble`, on by
     default). Next year a lender cuts its usual lending by `trouble_cut`, 2.4, times the
     unserviced part of its corporate loan book (each surviving borrower's loan weighted by the
     part of its interest that it could not pay in cash this year), and by `loss_cut`, 7.5, times
     the part of its loan book written off on household loans this year (household debt module).
     It also adds a spread to the rate it charges on the bank part of its new corporate loans and
     unpaid-interest advances: `trouble_spread`, 1.3, times that troubled corporate share (plus
     `loss_cut / trouble_cut` times the household write-off share), multiplied by the normal rate
     of return. For example, a bank with 0.05 of its loan book unserviced lends 0.88 of its usual
     amount next year and adds 0.065 of the normal rate of return (about 0.33 percentage points
     when the normal rate is 5.1 per cent) to the rate on its new loans. With `by_trouble` off, a
     lender keeps its rate unchanged and cuts its new lending only after corporate debts are
     written off, by `loss_cut` times its corporate loss as a part of what it held at the start of
     the year. Either way, its borrowers roll over less of their maturing debt and must repay the
     difference in cash, and with the sales module's money stocks on they also receive smaller bank
     loans for new equipment, leaving unpaid equipment on order (Chodorow-Reich 2014). They are
     still lent what they cannot pay on shortfalls (part 4), until their lenders refuse them
     (part 5). A lender that lends less also counts for less when firms draw a new lender
     (part 2a).
 10. Interest. Each year every firm pays the interest on each of its loans, at the rates at which
     they were lent, to the holder of the loan: to its lender, as a transfer from firm to firm in
     pairs, and to the parties that hold loans: the holders outside the list of firms, and
     households, which can come to hold loans when a lender that they fund closes. The core
     settles the payments (core.py). A firm pays out of its earnings of the year. A firm asked for
     more than it has in a year pays every one of its transfers in the same part (core.py), so it
     may not pay all its interest. What it does not pay, the holder of each loan lends it at once,
     at the year's rate for its size: the interest is paid in money or lent, and never lost. The
     interest of a firm that closes is written off with its loans. The core checks each year that
     the interest paid, lent and written off comes to the interest owed. The core enters what each
     firm received less what it paid in an income component of this module, so a borrower's
     capitalization prices its earnings after interest, and a lender's prices its margin.
 11. Funding. In the first year a lender funds all but `equity_part`, 0.113, of the loans it holds
     with deposits from two parties: households, which hold `household_funding`, 0.60, of it, and
     holders outside the list of firms, which hold the rest. With `deposit_funding` on (the
     default), an open lender's deposit funding then moves one for one with the deposits its new
     bank loans create (corporate rollovers, equipment and shortfall loans from the sales module,
     and household bank loans) less the principal repaid to it in cash ("whenever a bank makes a
     loan, it simultaneously creates a matching deposit in the borrower's bank account": McLeay,
     Radia and Thomas, Bank of England Quarterly Bulletin, 2014 Q1; Di Muzio and Robbins, Debt as
     Power, 2016). A write-off on a borrower's loan does not erase depositors' claims on an open
     lender: depositors lose only when the lender itself closes and its loans fall short of its
     funding (part 8). With `deposit_funding` off, funding is reset each year to `1 - equity_part`
     of the loans held at year-end. Each lender owes its funders interest at `funding_rate` times
     the normal rate of return, and pays it out of the interest its borrowers paid it in the year.
     What it cannot pay, its funders lend it. So a lender's earnings from lending are its margin:
     the interest it is owed less the interest on its funding. The book of funding is checked by
     the core as the book of loans is.

 12. What finance sells (`margin_in_sales`). A lender's margin is part of what its finance industry
     sells, not an addition to it. Each year each finance firm's own margin takes the place of
     part of its own sales: its markup falls so that its sales and its margin together come to what
     its sales alone would earn. A finance firm with no margin keeps its markup. A firm's margin is the interest
     it is owed this year on the loans it holds, less the interest on its funding, and the interest
     households paid it last year (household debt module). The part is a level that this module
     sets each year: it is in the firms' markups but not in their prices, so buyers pay the same
     price and the firm receives less from sales. When a firm's margin is more than its sales
     could hold, its markup falls to almost nothing and the rest of its margin stays an addition
     (`margin_beyond_sales`). Interest on firms' debt is paid before the year's other
     transfers, so a lender pays its taxes and its funding out of the interest it receives (core.py,
     Transfer `first`).

With the sales module's money stocks on, new bank loans create deposits, principal repaid to banks
extinguishes deposits, and loans held outside the list of firms are paid out of and repaid into
non-bank owners' money (`owners_money`).

WHAT FINANCE SELLS

The Bureau of Economic Analysis counts most of what banks and similar lenders produce as
financial services furnished without payment: the interest they receive less the interest they
pay, measured against a reference rate (Fixler, Reinsdorf and Smith, "Measuring the services of
commercial banks in the NIPAs: changes in concepts and methods", Survey of Current Business,
September 2003). So a lender's margin is the value of what it sells. The model's finance industries
get their place among buyers' purchases from the BEA input-output use tables, 1997 to 2019
(data/final_uses_by_industry.csv, commodities beginning 52), which already count those services:
finance and insurance are 0.060 of the final purchases in the file. Part 12 keeps each lender's
whole earnings at what its sales give, as far as its sales can hold its margin. Two limits. The BEA counts the services that
borrowing firms buy as their intermediate purchases, which the final-use mix of the model does not
include. The rule takes the margin on firms' loans out of the industry's sales as well, which is
this model's own choice and takes out more than the BEA's final uses hold. And the BEA
measures the services against a reference rate, so part of a lender's margin is property income on
its owners' money; the model counts all of it as sales. In the default run the finance industries'
part of firms' earnings is set beside the BEA's financial corporations' part of domestic corporate
profits: 0.28 in 2019, between 0.11 (2008) and 0.38 (2002) from 1998 to 2025 (BEA via FRED, series
A587RC1A027NBEA against A445RC1A027NBEA).

WHO HOLDS THE LOANS

The Federal Reserve's Financial Accounts of the United States (Z.1, release of 11 September
2026; files in sources/bn_archives/papers/frb_financial_accounts_z1) give the debt of
nonfinancial corporate business by instrument (table L.103) and the holders of each instrument:
corporate and foreign bonds (L.213), municipal securities (L.212), depository institution loans
(L.215), other loans and advances (L.216, with syndicated loans by holder) and commercial
mortgages (L.220). Each instrument's debt is shared among holders by their part of that
instrument; for bonds the holders of all corporate and foreign bonds stand in for the holders of
the bonds of nonfinancial firms. Finance firms (banks, insurers, funds, finance companies, dealers,
issuers of securities backed by loans and the other financial sectors) held 0.74 of the debt in
1960, 0.72 in 1980, 0.73 in 2000, 0.69 in 2007, 0.675 in 2019 and 0.685 in 2025. In 2019 holders
abroad held 0.23, pension funds 0.06, households 0.04 and governments 0.02. `outside_part` is the
part held outside finance in 2019, the year of the rates of Baines and Hager, 1 - 0.675. Because
this part is a setting, the part of firms' debt that finance firms hold in a run
(`lenders_finance_part`) is only a partial test: it can fall below 0.675 only when a firm outside
finance buys a lender.

Which lender lends to which firm: Mitchell Petersen and Raghuram Rajan ("The benefits of lending
relationships: evidence from small business data", Journal of Finance, 1994) find that a close
tie to one lender raises the credit a small firm gets, and that borrowing from more lenders
raises its price and lowers its availability. Gabriel Chodorow-Reich ("The employment effects of
credit market disruptions", Quarterly Journal of Economics, 2014) finds a cost to borrowers that
switch lenders: firms whose lenders were less healthy after the failure of Lehman Brothers were
less likely to get a loan, paid more and cut more jobs. So each firm has its own lender and does
not leave it when the lender lends less. That a firm draws its lender by lending capacity is this
model's own choice; capital limits what a bank may lend under the Basel rules, and the model
measures it by capitalization. A firm that buys another takes on all its loans with their holders,
so a large firm that grew by buying firms owes many lenders.

How a lender is funded: FDIC, Quarterly Banking Profile, fourth quarter 2019 (FDIC Quarterly,
vol. 14 no. 1, 2020), all insured institutions in 2019. Total assets $18,645 billion, equity
capital $2,114 billion, an equity capital ratio of 11.32 per cent: `equity_part`, 0.113. Deposits
$14,535 billion, 0.88 of liabilities. Interest income $705.5 billion and interest expense $158.7
billion, so interest expense was 0.96 per cent of liabilities and 0.225 of interest income; net
interest margin 3.36 per cent. `funding_rate` is 0.96 against the 5.1 per cent of Baines and Hager's
firms in between, who pay the normal rate of return in the model: 0.188. The Financial Accounts
(Z.1, tables L.204 and L.205, fourth quarter 2019) give households 0.68 of checkable, time and
savings deposits (0.71 with their currency, less about 0.03 of currency); 0.88 x 0.68 = 0.60 is
`household_funding`. The rest of the funding is held outside the list of firms in the model, the
deposits of firms among it. The figures are for one year, and the cost of funding moves with
interest rates. US banks paid their staff and premises out of the margin; in the model a lender's
employees are paid out of its own sales, as in any firm. In terms of power: the lender's
differential earnings come from "interest rate differentials and credit volumes" (chapter 13).

When and how much a lender cuts lending and raises loan spreads: in the Federal Reserve's Senior
Loan Officer Opinion Survey and Call Reports from 1990 to 2026 (FRED series DRTSCILM, DRISCFLM and
CORBLACBS), the net share of US banks tightening standards on commercial and industrial loans and
the net share widening loan rate spreads move together (correlation 0.90) and peak four quarters
before business loan net charge-offs (correlations 0.73 and 0.75, against 0.32 one quarter after
charge-offs). In matched bank-borrower loan data, R. Glenn Hubbard, Kenneth N. Kuttner and Darius
N. Palia ("Are there bank effects in borrowers' costs of funds? Evidence from a matched sample of
borrowers and banks", Journal of Business, 2002; Federal Reserve Bank of New York Staff Report 78,
Tables 2 and 6) find that when lagged nonperforming loans and net charge-offs are entered together,
nonperforming loans raise next year's loan spread while realized charge-offs do not: across all
2,763 loans, each 1 percentage point of nonperforming assets raises the loan spread by 6.68 basis
points against a mean real loan rate of 5.15 per cent (0.0668 / 5.15 = 0.0130, so `trouble_spread`
is 1.3 of the normal rate of return per unit of troubled loans). Joe Peek and Eric Rosengren ("The
international transmission of financial shocks: the case of Japan", American Economic Review, 1997;
Federal Reserve Bank of Boston working paper 96-1, page 18) find that "a 1 percentage point
reduction in the risk-based capital ratio of the parent" cuts lending at an annual rate of 7.5 per
cent (`loss_cut`). Across 1990 to 2026 in Federal Reserve Call Reports, net business loan
charge-offs averaged 0.68 per cent while delinquent business loans (series DRBLACBS) averaged 2.16
per cent, or 0.316 points of annual loss per point of delinquent loans; 7.5 times 0.316 gives 2.37,
rounded to 2.4 (`trouble_cut`). Household debt write-offs have no multi-year grace period before
default, so they enter a lender's cut at `loss_cut` (7.5) and its spread with weight
`loss_cut / trouble_cut` (3.125, giving 4.06 of the normal rate, or 20.7 basis points per 1 per
cent of write-offs when the normal rate is 5.1 per cent; João A. C. Santos, "Bank corporate loan
pricing following the subprime crisis", Review of Financial Studies, 2011, finds 21 to 41 basis
points per 1 per cent of bank charge-offs). In terms of power: lenders tighten volume and price
together as soon as borrowers fall behind on interest, shifting the cost of incipient credit
trouble onto the firms that depend on them.

WHAT IT IS BASED ON

  - Chapter 12, "Is free competition free of power?": "The actual production of a single firm
    and the number of firms in operation therefore are bounded not by the state of industrial
    arts, but by what can be sold at a 'reasonable' profit."
  - Chapter 12, "The maturity of capitalism": "economic fluctuations affect profit more than
    interest, so when unemployment rises so should the ratio of interest to profit. However,
    this triviality holds only in the short term. In the longer haul, interest payments are
    much more flexible". Debt is "a promise of return". Parts 3 and 4 are based on this: what a firm
    owes is fixed when it borrows, and comes to follow its sales only as its debt falls due.
  - Chapter 9, "Capitalization: a brief anthropology", quoting Bernoulli: the man "pressed by
    creditors" who would demand a thousand ducats to give up his prospects is worth a thousand,
    "though in common parlance the former owns nothing and the latter less than nothing". Part
    5 measures a firm's worth by the price put on its expected earnings and sets it against
    what it owes.
  - Joseph Baines and Sandy Brian Hager, "The Great Debt Divergence and its Implications for
    the Covid-19 Crisis: Mapping Corporate Leverage as Power" (2021), a study that builds on
    Nitzan and Bichler. Its Figure 1 gives interest of 5.92, 3.48 and 1.90 per cent of revenues
    in 2019 for the smaller half of United States listed firms, the fifth to ninth tenths and
    the largest tenth, and "Large firms see their cost of borrowing fall to 3.9 per cent,
    medium-size firms to 5.1 per cent, and small firms to 7.8 per cent". The smaller half show
    "consistently negative profit margins" for decades. Parts 1, 2 and 4 use these figures.
  - Ryan Banerjee and Boris Hofmann, "The rise of zombie firms: causes and consequences" (BIS
    Quarterly Review, September 2018), a study from outside the tradition that Baines and Hager
    cite. Listed firms outside finance, at least 10 years old, whose interest cover "has been
    less than one for at least three consecutive years" were about 12 per cent of such firms in
    14 advanced economies in 2016, against about 2 per cent in the late 1980s, and the chance
    that such a firm was still one the next year rose from 60 to 85 per cent. The authors
    measure lower interest rates as one cause, and take from earlier studies that weak "banks
    have incentives to roll over loans to non-viable firms rather than writing them off". In
    terms of power: whether a firm that cannot pay goes on is the lenders' choice. Part 4 is based
    on this.
  - Chapter 12, "Equity versus debt": "As an absentee owner, the contemporary investor views both
    equity and debt as undifferentiated, self-expanding claims on the asset side of the balance
    sheet". "Fractions of capital": a financial fraction of owners apart from the rest, as Marx
    had it, "could still not be identified". So the lenders are firms like any other, whose
    capitalization prices the interest they receive, and their owners are the owners of firms.
    Chapter 13, "Government capitalized": the "differential earnings" of "financial
    'intermediaries'" "depend, among other things, on interest rate differentials and credit
    volumes". Parts 2a, 9 and 10 are based on this.
    Hager (Public Debt, Inequality, and Power, 2016, chapter 2, Table 3) finds United States
    corporate bonds held as narrowly as shares: the richest 1 per cent of households held 58 per
    cent of the corporate bonds that households held in 2013, and 46 per cent of the shares.
  - Chapter 13, "The mega-machine resurrected: capital": "large-scale capitalist organizations
    are usually able to resurrect themselves through merger, restructuring and the
    securitization of debt". Part 6 is based on this.

WHAT HAS NO SOURCE

The literature says that a firm's debt is a promise fixed when it is made, that small firms pay
more for each unit of sales and at a higher rate, that firms which cannot pay are often carried
by their lenders for years, and that large firms come back. It gives no rule for when lenders
stop. These are this model's own, with no source: that lenders lend against sales at the first year's terms for each
size; that the firm in between borrows at the normal rate of return; that a firm is refused
when it has owed more than it is worth for `patience` years, 3, which is the span over which
Banerjee and Hofmann count a firm as kept alive by its lenders, which is their definition and
not a measure of how long lenders wait; what a restructuring writes off; the proportions of
one country in one year for every year; and the sizes that divide the groups, fixed in the
first year; and `owners_span`, 5 years (see "The return to owners"); that a firm draws its lender
by capitalization; that the same part of every loan is held outside the list of firms; that a
closed lender's loans pass to its creditors; and the reading of a loss as a fall in a capital
ratio (part 9). `term`, 7.5 years, is this model's own choice, within a range from a source. When one part
in `term` of every debt falls due each year, half of what a firm owes falls due within about
0.69 x `term` years. S&P Global Ratings give the median time left to run on a debt instrument
of firms outside finance across the world as 5.9 years for investment grade (1 January 2024)
and 3.9 years for speculative grade (1 July 2023). These match a `term` of about 9 and about 6,
and 7.5 lies halfway. The figures cover rated debt only, not bank loans, and were read from the
publisher's summaries, because the reports could not be downloaded.

THE COUNT OF FIRMS KEPT ALIVE BY LENDERS

The module also counts firms the way Banerjee and Hofmann do, to compare the model with their
data: firms at least `zombie_age` years in the list (10) that have earned less than their
interest for at least `zombie_years` years in a row (3), as a part of all firms at least 10
years in the list (`zombie_share`), and the part of last year's such firms that are still so
(`zombie_stay`). The count changes nothing. The firms of the first year start at 0 years, so
nothing is counted before the tenth year.

It also counts new firms, to compare with the Census Bureau's count of how many new firms are
still there after five years: the firms in their first year in the list (`new_firms`), and the
firms that entered five years before and are still in the list at the end of the year
(`five_year_survivors`). A firm that was bought counts as gone. These counts change nothing.
The firms of the first year are not counted as new.

THE RETURN TO OWNERS, AND THE FIRMS OWNERS GIVE UP

The book makes production conditional on the normal rate of return: "have your company produce
only if you expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12,
"Is free competition free of power?"). Owners use it "by making industrial activity conditional
on earning a normal rate of return" (chapter 12, "In sum").

Each firm's return to its owners over the year is the earnings that arrived in the year, plus the
change in its worth, divided by its worth a year before. That is the price at which owners held
it. In a merger the buyer's worth a year before takes in its targets' worth, so the return is on
what the merged firm was worth. A firm that was not in the list a year before, or was worth
nothing then, is not measured.
Earnings divided by this year's worth would not do: in this model that gives the normal rate times
risk divided by hype, by the way worth is worked out.

A year counts against a firm when its return falls short of two things:
  - the normal rate of return, "a normal rate of return that all capitalists believe they deserve";
  - the return of all firms together, because owners seek "a differential rate of return ... over
    and above the normal" and "the primal drive of modern business enterprise is not to meet but to
    beat the average" (chapter 12, "Taking stock and looking ahead" and "The differential
    underpinnings of universal sabotage").
A firm short of the normal rate in a year when all firms earn less than it is not counted against,
and nor is a firm short of the average in a year when it earns more than the normal rate.

Owners shut a firm down after `owners_span` such years in a row, 5. This figure has no source. It
is this model's own choice. The book says only "in the long-run". The appendix to chapter 11 gives
a related figure, not this one. It finds that the errors of strategists' forecasts of the earnings
of the S&P 500, 1987 to 2006, follow a cycle whose "peak-to-peak duration ... is four to five
years". That figure measures how long hype in forecasts of the index takes to come round. It does
not measure how long owners keep a firm that earns less than the normal rate.

A firm that owners give up closes as a firm that lenders refuse does: it leaves the list, its
employees are without work until another firm hires them, its buyers turn to the firms left in its
industry, and its lenders lose its debt. The rule takes no account of a firm's size. A firm that
closes in a year neither buys nor is bought in it (core.py). So a firm that it planned to buy stays
in the list with its own debt, and a firm that closes as it was to be bought counts among the closed
firms, with its own debt written off.

The module publishes the return of all firms together (`owners_return`), the part of all employees
who work in firms whose return fell short of the normal rate (`short_of_normal`), the firms owners
gave up (`given_up`) and their employees as a part of all employees (`given_up_employees`). A firm
given up is counted in `failures` too. Nothing is measured in the first year. With `owners_give_up`
off, owners keep every firm and only lenders close firms.

In the default run from 30,000 firms (seed 0) the return of all firms together lies between minus
15 and plus 41 per cent a year, because the worth of nearly every firm rises and falls together.
That is why a firm is judged against the average as well as against the normal rate.

A firm whose markup has fallen to almost nothing can still return more than the normal rate, when
other income, such as interest on the public debt it holds, keeps its earnings and its worth up.
Owners keep such a firm. Its markup does not fall below what the computer can hold while the
sabotage module undercuts each firm in proportion to its own markup (setting undercut_by_margin).

WHAT IS MISSING

In the default run from 30,000 firms (six seeds, last 20 years), 13 to 27 per cent of surviving
firms make an operating loss (17.3 per cent on average; the lowest 1 per cent of firms earn -21 to
-31 per cent of sales), 7.3 to 30.5 per cent of employees outside the top 100 work in firms short
of their interest (15.6 per cent on average), and 2.6 to 7.3 per cent of firms at least 10 years in
the list have earned less than their interest for at least 3 years in a row (`zombie_share`, 3.8 per
cent on average, and 6.2 to 6.3 per cent on the basic set), inside Banerjee and Hofmann's range of
2 per cent in the late 1980s to 12 per cent in 2016 (6 per cent on their narrower Tobin's-q
definition). Fewer counted firms stay in that state from one year to the next than in their listed
data (`zombie_stay` is under 5 per cent against 60 to 85 per cent), because Syverson's productivity
draws revert rapidly (`spread = 0.3`) and lenders still close small underwater firms once debt
exceeds worth for `patience` years.


Nobody receives a failed firm's equipment: with the capacity module on, the equipment is lost
with the firm. With the sales module's money stocks on, cash held by a firm that closes passes back
into non-bank owners' money, bank loans create deposits when lent and extinguish deposits when
repaid, and a lender's cut after losses rations both maturing corporate debt and new bank loans for
equipment. With the sales module off (or `money_stocks` off), lending and repaying move no cash.

The finance industries' margins are more than their sales could hold. In the default run from
30,000 firms (six seeds, last 20 years) their markups fall to almost nothing, and the margin beyond
their sales is about 0.10 of all firms' earnings. Their part of firms' earnings is 0.10 to 0.13 (0.16 from 100,000 firms),
against 0.28 for financial corporations in US data for 2019 (0.11 to 0.38 from 1998 to 2025), and
finance firms are 0.29 to 0.37 of the top 100 (0.45 from 100,000 firms), against 23 of the world's 100 largest companies by
market value on 31 March 2018 (PwC, Global Top 100 companies by market capitalisation, 2018). Lending
is concentrated in the largest lenders, because a firm draws its lender by capitalization.
"""
import numpy as np
from core import (Dissolve, Scale, Publish, SetAttribute, SetComponent, WriteOff, Transfer, HOLDERS, LedgerError,
                  top_positions, paired_transfer, WAGE_EARNERS, OWNERS, HELD, ROUNDING as CORE_ROUNDING, _expected_epe)
from industries import finance_industries
from modules.sales import UNCOVERED, PLANT_LENT, PRICE_LENT, SALES_BANK_LENT
from modules.household_debt import HOLDS as HOUSEHOLD_HOLDS, LOST as HOUSEHOLD_LOSS

DEBT = "debt"            # each firm's debt, in money
INTEREST = "interest"    # the interest a firm owes on it in a year, in money, at the rates at which it was lent
HELD_LOANS = "corporate loans held"               # principal of corporate loans held by each firm at year-end
LENDER_LOST = "corporate write-offs"              # corporate loan principal written off on each lender's book last year
LOSS_EQUITY = "owners' equity for losses"         # new money owners pay into loss-making firms for new shares (when sales is off)
CORP_NET_CASH = "net cash from corporate loans"   # net cash each surviving firm drew on corporate rollovers less maturing debt repaid
HAS_BANK = "bank share of new loans"              # each firm's bank share of new loans (1 - outside_part if it has a bank, else 0)
LENDER_CUT = "lender credit cut"                  # part of its usual lending that each firm's bank lends this year (Peek and Rosengren 1997)
UNDER = "years owing more than worth"   # the years in a row that a firm has owed more than it is worth
AGE = "years in the list"                # the years a firm has been in the list; the firms of the first year start at 0
BELOW = "years earning less than interest"   # the years in a row that a firm has earned less than its interest
WORTH_BEFORE = "worth a year before"     # each firm's capitalization a year before, for the return to its owners; a buyer adds its targets'
WRITTEN_OFF = "debt of firms that closed or were restructured"   # this module's write-off in the core's record
FEES = "fees of restructuring"     # what a restructured firm pays the lawyers and accountants of its case
SHORT_YEARS = "years short of the normal rate and the average"   # years in a row a firm's return to owners fell short of both
ROUNDING = 1e-9          # a return short of a bar by less than this is rounding; the core's check of the books allows the same

INCOME = "interest on firms' debt"       # this module's income component: interest received less interest paid, for each employee; the core sets it
OUTSIDE = "holders of firms' debt outside the list of firms"   # a party that only receives: holders abroad, pension funds, households and government
TO_LENDERS = "interest on firms' debt, to lenders in the list of firms"
TO_OUTSIDE = "interest on firms' debt, to holders outside the list of firms"
TO_HOUSEHOLDS = "interest on firms' debt, to households"
LOANS = "firms' debt"                    # the name under which the core checks the book of loans
FUNDING = "lenders' funding"             # an added attribute: what each firm owes the parties that fund the loans it holds
FUNDING_LOANS = "lenders' funding"       # the name under which the core checks the book of funding
FUND_OUTSIDE = "interest on lenders' funding, to holders outside the list of firms"
FUND_HOUSEHOLDS = "interest on lenders' funding, to households"
PARTIES = (OUTSIDE, WAGE_EARNERS)        # the parties that hold loans and funding: holder -1 and holder -2 in the books
LOAN_INTEREST = (TO_LENDERS, TO_OUTSIDE, TO_HOUSEHOLDS)
FUNDING_INTEREST = (FUND_OUTSIDE, FUND_HOUSEHOLDS)
MARGIN_IN_SALES = "lending margin in what finance sells"   # a markup component of firms in finance industries
HOUSEHOLD_INTEREST = "household interest"   # the household debt module's income component, read here
FUNDING_WRITTEN_OFF = "funding of lenders that closed"   # this module's write-off of funding in the core's record
FLOWS = ("lent", "repaid", "written_off", "cancelled", "interest_owed", "interest_lent", "interest_written_off")


class Failure:
    name = "failure"
    reads = ("interest_share",)
    supplies = ("failures", "failed_employees", "failed_by_industry", "closed_employees", "restructurings", "interest_owed",
                "debt_owed", "debt_lost", "short_of_cover", "interest_cover", "zombie_share", "zombie_stay", "new_firms",
                "five_year_survivors", "owners_return", "short_of_normal", "given_up", "given_up_employees",
                "lenders_finance_part", "lenders_outside_part", "lenders_top_part", "rate_small", "rate_middle",
                "rate_large", "burden_small", "burden_middle", "burden_large", "interest_lent", "lenders_cut",
                "lenders_spread", "lenders_margin", "finance_in_top", "finance_earnings_part", "margin_beyond_sales",
                "loss_makers", "margin_small", "margin_middle", "margin_large",
                "opening_deposits", "corp_bank_lent", "corp_bank_repaid", "corp_nb_lent", "corp_nb_repaid",
                "corp_wage_repaid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "failures": ("Firms that failed", "number", "Firms that closed in the year: firms outside the top 100 that lenders refused, and firms that owners gave up."),
        "failed_employees": ("Employees of failed firms", "share", "Employees of the firms that closed in the year, as a part of all employees."),
        "restructurings": ("Firms restructured", "number", "Firms that lenders refused in the year and restructured, because the debt they kept was more than restructuring cost."),
        "interest_owed": ("Interest owed", "share", "Interest that the firms left owe, as a part of their earnings before the interest they pay."),
        "debt_owed": ("Debt owed by firms", "number", "The debt that the firms left owe, in money."),
        "debt_lost": ("Debt lost by lenders", "share", "Debt of firms that closed, and debt written off in restructurings, less what lenders recovered from the loans that closed lenders held, as a part of all debt owed before them."),
        "short_of_cover": ("Firms carried by lenders", "share", "Employees of firms outside the top 100 whose earnings fell short of their interest, as a part of all their employees."),
        "interest_cover": ("Interest cover", "times", "Earnings before the interest they pay, divided by interest owed, over the firms outside the top 100."),
        "zombie_share": ("Firms kept alive by lenders", "share", "Firms at least 10 years in the list that earned less than their interest for at least 3 years in a row, as a part of all firms at least 10 years in the list. Counted the way Banerjee and Hofmann count listed firms."),
        "zombie_stay": ("Firms kept alive that stay so", "share", "Of last year's firms kept alive by lenders, the part that are still so this year. A firm that closed or was bought counts as one that left."),
        "new_firms": ("New firms", "number", "Firms in their first year in the list. None are counted in the first year of a run."),
        "five_year_survivors": ("New firms still there after five years", "number", "Firms that entered the list five years before and are still in it at the end of this year. The firms of the first year are not counted."),
        "owners_return": ("Return to owners", "rate", "Earnings of the year plus the change in worth, divided by worth a year before, for all firms that were in the list a year before."),
        "short_of_normal": ("Employees of firms short of the normal rate", "share", "Employees of firms whose return to owners over the year was below the normal rate of return, as a part of all employees."),
        "given_up": ("Firms given up by owners", "number", "Firms that owners shut down in the year, because in each of the last 5 years their return to owners fell short of the normal rate of return and of the return of all firms together."),
        "given_up_employees": ("Employees of firms given up by owners", "share", "Employees of the firms that owners shut down in the year, as a part of all employees."),
        "lenders_finance_part": ("Firms' debt held by finance firms", "share", "The part of firms' debt held by firms in finance industries at the end of the year. US data: 0.69 to 0.74 from 1960 to 2025 (Financial Accounts, Z.1)."),
        "lenders_outside_part": ("Firms' debt held outside the list", "share", "The part of firms' debt held by holders outside the list of firms at the end of the year."),
        "lenders_top_part": ("Firms' debt held by the largest lenders", "share", "The part of firms' debt held in the list that the largest 1 per cent of the firms that hold any of it hold."),
        "rate_small": ("Rate paid by small firms", "rate", "Interest owed divided by debt, for the smaller half of firms by sales. Baines and Hager give 7.8 per cent for US listed firms in 2019."),
        "rate_middle": ("Rate paid by firms in between", "rate", "The same for the firms between the smaller half and the largest tenth by sales. Baines and Hager: 5.1 per cent."),
        "rate_large": ("Rate paid by large firms", "rate", "The same for the largest tenth of firms by sales. Baines and Hager: 3.9 per cent."),
        "burden_small": ("Interest in sales of small firms", "share", "Interest owed at the start of the year divided by sales, for the smaller half of firms by sales. Baines and Hager give 5.92 per cent for US listed firms in 2019."),
        "burden_middle": ("Interest in sales of firms in between", "share", "The same for the firms between the smaller half and the largest tenth by sales. Baines and Hager: 3.48 per cent."),
        "burden_large": ("Interest in sales of large firms", "share", "The same for the largest tenth of firms by sales. Baines and Hager: 1.90 per cent."),
        "interest_lent": ("Interest lent to borrowers", "share", "The part of last year's interest on firms' debt that borrowers could not pay out of their earnings, which the holder of each loan lent them."),
        "lenders_cut": ("Lending cut by lenders", "share", "The part of lenders' holdings held by lenders that cut their lending this year because of troubled loans or losses on their books, weighted by the cut."),
        "lenders_spread": ("Rate spread from troubled loans", "rate", "Average rise in the rate on new bank loans this year because of troubled corporate loans and household write-offs on lenders' books, weighted by lenders' holdings."),
        "lenders_margin": ("Lenders' margin", "share", "The interest that lenders are owed this year less the interest they owe on their funding, as a part of the interest they are owed. US banks in 2019: 0.78 (FDIC)."),
        "finance_in_top": ("Finance firms in the top 100", "share", "The part of the 100 largest firms by capitalization that are in finance industries."),
        "finance_earnings_part": ("Finance firms' part of earnings", "share", "The earnings of firms in finance industries last year, as a part of all firms' earnings. BEA: financial corporations earned 0.28 of domestic corporate profits in 2019, and 0.11 to 0.38 from 1998 to 2025."),
        "margin_beyond_sales": ("Lending margin beyond finance sales", "share", "The lending margin of the finance industries above what they would earn from their sales alone, as a part of all firms' earnings: the part the rule cannot fold into their sales."),
        "loss_makers": ("Firms making a loss", "share", "Surviving firms whose earnings after interest and costs are below zero, as a part of all surviving firms."),
        "margin_small": ("Profit margin of small firms", "share", "Earnings after interest divided by sales, for the smaller half of firms by sales. Baines and Hager (2023, Table 1) give -24.8 to -30.9 per cent for US listed firms in the smaller half."),
        "margin_middle": ("Profit margin of firms in between", "share", "The same for the firms between the smaller half and the largest tenth by sales."),
        "margin_large": ("Profit margin of large firms", "share", "The same for the largest tenth of firms by sales. Baines and Hager (2023, Table 1) give about 15 per cent for the largest tenth."),
    }

    def __init__(self, on=True, small_burden=5.92, medium_burden=3.48, large_burden=1.90,
                 small_rate=7.8, medium_rate=5.1, large_rate=3.9, small_part=0.5, large_part=0.1,
                 term=7.5, patience=3, restructuring_risk=0.5, reorganising=4.8, top=100, zombie_years=3, zombie_age=10,
                 owners_give_up=True, owners_span=5, outside_part=0.325, loss_cut=7.5, equity_part=0.113,
                 funding_rate=0.188, household_funding=0.60, margin_in_sales=True,
                 purpose_borrowing=True, deposit_funding=True,
                 startup_debt=True, startup_job_cost=0.66, startup_debt_part=0.54,
                 by_trouble=True, trouble_cut=2.4, trouble_spread=1.3,
                 equity_for_losses=0.179):
        self.equity_for_losses = equity_for_losses    # max new equity owners pay into a loss-making firm per year as a part of its assets when sales is off (Banerjee and Hofmann 2020, Table A1: 0.179)
        self._last_loss_eq_no_sales = None
        self.by_trouble = by_trouble                  # True: lenders cut volume and raise loan spreads after borrowers fall short of interest or household loans are written off; False: cut volume only after corporate write-offs
        self.trouble_cut = trouble_cut                # lending cut per unit of troubled corporate loans on a lender's book (Peek and Rosengren 1997 7.5 times 0.316 charge-off-to-delinquency ratio in Fed Call Reports 1990-2026)
        self.trouble_spread = trouble_spread          # rise in new bank loan rate, in multiples of `nrr`, per unit of troubled corporate loans on a lender's book (Hubbard, Kuttner and Palia 2002, Table 6 col f: 6.68 bps per 1% NPL against 5.15% loan rate)
        self.startup_debt = startup_debt              # when the sales module does not supply `PLANT_LENT`, put a newborn firm's initial debt (`startup_debt_part` of `startup_job_cost` per job) onto its book in its first year
        self.startup_job_cost = startup_job_cost
        self.startup_debt_part = startup_debt_part
        self.purpose_borrowing = purpose_borrowing    # firms roll over maturing debt up to `lends` and borrow above their existing debt only for cash needs; False: borrow automatically up to `lends` when sales grow
        self.deposit_funding = deposit_funding        # open lenders' deposit funding moves one for one with bank deposit creation and repayment; False: reset each year to 1 - `equity_part` of loans held
        self.margin_in_sales = margin_in_sales        # the lending margin is part of what finance industries sell, not an addition to it (BEA: financial services furnished without payment)
        self.equity_part = equity_part                # the part of the loans a lender holds that it funds with its owners' money (FDIC, 2019: equity capital 11.32 per cent of assets)
        self.funding_rate = funding_rate              # the rate on a lender's funding, as a part of the normal rate of return (FDIC, 2019: interest expense 0.96 per cent of liabilities, against 5.1 per cent for the firms in between)
        self.household_funding = household_funding    # the part of a lender's funding that households lend it (FDIC, 2019: deposits 0.88 of liabilities; Z.1: households 0.68 of deposits)
        self.fb = self.fh = self.fp = self.fi = None  # the book of funding: lender, holder (-1 outside, -2 households), principal, interest a year
        self.flows = dict.fromkeys(FLOWS, 0.0)        # the year's flows in the book of loans, for the core's check
        self.fund_flows = dict.fromkeys(FLOWS, 0.0)   # the same for the book of funding
        self.last_lent_part = 0.0                     # the part of last year's interest that borrowers were lent
        self.margin_over = 0.0                        # the finance industries' margin beyond what they would earn from sales
        self.on = on                                  # False switches the module off: no firm fails and nothing else changes
        self.small_burden = small_burden              # interest paid by a small firm for each 100 of its sales in the first year; only the proportions among the three count
        self.medium_burden = medium_burden            # the same for a firm that is neither small nor large
        self.large_burden = large_burden              # the same for a large firm
        self.small_rate = small_rate                  # the rate a small firm borrows at, for each medium_rate that a firm in between pays
        self.medium_rate = medium_rate                # a firm in between borrows at the normal rate of return
        self.large_rate = large_rate                  # the same for a large firm
        self.small_part = small_part                  # the part of all firms, counted from the smallest by sales, that are small
        self.large_part = large_part                  # the part of all firms, counted from the largest by sales, that are large
        self.term = term                              # years over which a debt falls due: one part in `term` each year
        self.patience = patience                      # years in a row that lenders carry a firm that owes more than it is worth
        self.restructuring_risk = restructuring_risk  # rise in the risk of a firm of dominant capital when its lenders restructure it
        self.reorganising = reorganising              # what a restructuring costs, in years of a US employee's pay (Bris, Welch and Zhu 2006: mean Chapter 11 fees)
        self.top = top                                # for the readout of finance firms among the 100 largest only
        self.zombie_years = zombie_years              # for the measure only: years in a row of earning less than interest
        self.zombie_age = zombie_age                  # for the measure only: the years a firm must have been in the list
        self.owners_give_up = owners_give_up          # False: owners keep every firm, and only lenders close firms
        self.owners_span = owners_span                # years in a row of falling short before owners shut a firm down; this model's own choice, no source
        self.outside_part = outside_part              # the part of every loan held outside the list of firms (Financial Accounts, Z.1, 2019: 0.325 of US nonfinancial corporate debt)
        self.loss_cut = loss_cut                      # a lender's lending falls by this times its loss as a part of what it held (Peek and Rosengren 1997: 7.5 per cent of loans a year for each point of capital lost)
        self.zombies = 0.0                            # last year's count of firms kept alive by lenders
        self.seen = 0                                 # years this module has run, for the counts of new firms
        self.terms = None                             # the two sizes that divide the groups, set in the first year
        # The book of loans: for each loan, the borrower, the holder (-1: holders outside the list of firms), the
        # principal and the interest a year, at the positions of the firms as they stood at the last check of the books.
        self.b = self.h = None
        self.p = self.i = None
        self.main = None                              # each firm's own lender, which makes its new loans (-1: none yet)
        self.cut = None                               # each lender's part of its usual lending this year
        self.spread = None                            # each lender's rate spread on new bank loans this year, in multiples of `nrr`
        self.spread_now = None
        self._trouble_short = None
        self._closes_now = None
        self._on_paid_ran = False
        self.finance = None
        self.last_roll = None
        self.last_adv = None
        self._opening_deposits = 0.0
        self._seed_ages = None

    def register(self, L):
        L.add_attribute(DEBT, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(INTEREST, 0.0, 0.0, adds=True, owner=self.name)
        ages0 = self._seed_ages(L) if callable(self._seed_ages) else 0.0
        under0 = 0.0
        if callable(self._seed_ages) and len(L) > 0:
            # A historical start has a past: a firm that owes more than it is worth has done so for some years before
            # the first. Each count starts at a random number of past years, no more than the firm's age, so that such
            # firms do not all reach `patience` in the same year. A count only counts while the firm owes more than it
            # is worth, so a sound firm loses it. The years in which owners' returns fell short are not given a past:
            # the first years of a run move returns too much to say which firms were already falling short.
            draw = np.random.default_rng([len(L), 4421])
            under0 = np.minimum(draw.integers(0, max(self.patience, 1), len(L)), np.asarray(ages0, float)).astype(float)
        L.add_attribute(UNDER, under0, 0.0, owner=self.name)
        L.add_attribute(AGE, ages0, 0.0, owner=self.name)
        L.add_attribute(BELOW, 0.0, 0.0, owner=self.name)
        L.add_attribute(WORTH_BEFORE, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(SHORT_YEARS, 0.0, 0.0, owner=self.name)
        L.add_attribute(FUNDING, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(CORP_NET_CASH, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(HAS_BANK, 0.0, 0.0, owner=self.name)
        L.add_attribute(LENDER_CUT, 1.0, 1.0, owner=self.name)
        L.add_attribute(HELD_LOANS, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(LENDER_LOST, 0.0, 0.0, adds=True, owner=self.name)

    def start(self, L):
        if self.on:
            L.add_component(INCOME, self.name, kind="income", transfers=True)
            # a level that this module sets each year, in a group of its own so that no other move cancels it
            L.add_component(MARGIN_IN_SALES, self.name, kind="markup", group=MARGIN_IN_SALES, unpriced=True)
            L.add_party(OUTSIDE)
            L.add_loans(LOANS, DEBT, self.name, self.book, lambda: self.flows, LOAN_INTEREST)
            L.add_loans(FUNDING_LOANS, FUNDING, self.name, self.funding_book, lambda: self.fund_flows, FUNDING_INTEREST)
        return {"failures": 0.0, "failed_employees": 0.0, "failed_by_industry": np.zeros(L.sector_of.size),
                "closed_employees": np.zeros(L.sector_of.size), "restructurings": 0.0, "debt_lost": 0.0, "short_of_cover": 0.0,
                "interest_cover": 0.0, "zombie_share": 0.0, "zombie_stay": 0.0, "new_firms": 0.0, "five_year_survivors": 0.0, "owners_return": 0.0,
                "short_of_normal": 0.0, "given_up": 0.0, "given_up_employees": 0.0, "lenders_spread": 0.0,
                "loss_makers": 0.0, "margin_small": 0.0, "margin_middle": 0.0, "margin_large": 0.0,
                "corp_bank_lent": 0.0, "corp_bank_repaid": 0.0, "corp_nb_lent": 0.0,
                "corp_nb_repaid": 0.0, "corp_wage_repaid": 0.0}

    def book(self):
        """The book of loans, for the core's check: borrower, holder, principal, interest and the parties that hold
        loans (holder -1 and -2)."""
        if self.b is None:
            empty = np.zeros(0)
            return empty.astype(int), empty.astype(int), empty, empty, PARTIES
        return self.b, self.h, self.p, self.i, PARTIES

    def funding_book(self):
        """The book of funding, for the core's check: the lender, the party that funds it, the principal and the
        interest a year."""
        if self.fb is None:
            empty = np.zeros(0)
            return empty.astype(int), empty.astype(int), empty, empty, PARTIES
        return self.fb, self.fh, self.fp, self.fi, PARTIES

    # ---- sizes and terms

    def groups(self, L):
        """Each firm's group by size: 0 small, 1 in between, 2 large."""
        size = L.n * L.p / L.shared["wage"]           # sales counted in wages, so that a rise of all wages moves nobody
        if self.terms is None:
            self.terms = tuple(np.quantile(size, [self.small_part, 1.0 - self.large_part])) if len(L) else (0.0, 0.0)
        small_below, large_from = self.terms
        return np.where(size >= large_from, 2, np.where(size < small_below, 0, 1))

    def rates(self):
        """The rate of each group, as a multiple of the normal rate of return."""
        return np.array([self.small_rate, self.medium_rate, self.large_rate]) / self.medium_rate

    def first_year(self, L):
        """Each firm's debt and interest in the first year, and the debt that lenders lend for each unit of sales."""
        g = self.groups(L)
        weight = np.array([self.small_burden, self.medium_burden, self.large_burden])
        sales = L.n * L.p
        share = max(float(L.accounts.get("interest_share", 0.0)), 0.0)
        scale = share * (L.n * np.maximum(L.e, 0.0)).sum() / max((weight[g] * sales).sum(), 1e-300)
        self.lend = scale * weight / (self.rates() * L.shared["nrr"])
        debt = self.lend[g] * sales
        return debt, debt * self.rates()[g] * L.shared["nrr"]

    @staticmethod
    def interest_paid(L):
        """What each firm paid on balance last year in interest on firms' debt: interest paid less interest received,
        and 0 for a firm that received more than it paid."""
        comp = L.components.get(INCOME)
        return np.zeros(len(L)) if comp is None else np.maximum(-L.n * comp, 0.0)

    def gross_earnings(self, L):
        """Each firm's earnings before the interest it pays on balance on firms' debt (below 0 when the firm makes an
        operating loss and `L.allow_losses` is on)."""
        ge = L.n * L.e + self.interest_paid(L)
        return ge if L.allow_losses else np.maximum(ge, 0.0)

    def staff(self, L):
        """Model employees for one US employee, as the green-field module measures new firms."""
        from modules.greenfield import us_employee
        return us_employee(L)

    def worth(self, L, K=None):
        """What each firm is worth: the price owners put on all its expected earnings, before the interest it pays on
        balance on firms' debt. When `L.allow_losses` is on, expected pre-interest earnings per employee are priced on
        the same smooth positive basis as equity (`_expected_epe`), so interest paid is never added on top of floored
        equity."""
        if L.allow_losses and L.has_income():
            ip = self.interest_paid(L)
            e_pre = L.e + np.where(L.n > 0, ip / np.maximum(L.n, 1e-300), 0.0)
            w_pre = L.n * _expected_epe(e_pre, L.shared["wage"]) * L.h / (L.d * L.shared["nrr"])
            K = L.cap() if K is None else K
            return np.maximum(w_pre, K)
        K = L.cap() if K is None else K
        return K + self.interest_paid(L) * L.h / (L.d * L.shared["nrr"])

    def year(self, L, debt=None, interest=None, credit=None):
        """This year's interest, each firm's debt and interest at the end of the year if lenders go on lending, and
        which firms earn less than their interest. `credit` is the part of its usual lending that each firm's lender
        lends this year. Also returns what each firm borrows against its sales and what it is lent to cover what it
        cannot pay."""
        if debt is None:
            if self.terms is None:
                debt, interest = self.first_year(L)
            else:
                debt, interest = L.extra[DEBT].copy(), L.extra[INTEREST].copy()
        g = self.groups(L)
        lends = self.lend[g] * L.n * L.p              # what lenders lend against the firm's sales
        boundary_lending = float(L.accounts.get("boundary_lending", 1.0))
        if boundary_lending != 1.0:
            lends = lends * boundary_lending
        if credit is None and self.main is not None and self.cut is not None:
            to = L.accounts.get("moved_to")
            if to is not None and to.size == self.main.size:
                credit = np.ones(len(L))
                bought = L.accounts.get("moved_bought", np.zeros(to.size, dtype=bool))
                src = np.flatnonzero((to >= 0) & ~bought)
                m_cur = np.where(self.main[src] >= 0, to[np.maximum(self.main[src], 0)], -1)
                c_cur = np.ones(len(L))
                c_cur[to[src]] = self.cut[src]
                credit[to[src]] = np.where(m_cur >= 0, c_cur[np.maximum(m_cur, 0)], 1.0)
            elif self.main.size == len(L):
                credit = np.where(self.main >= 0, self.cut[np.maximum(self.main, 0)], 1.0)
        if credit is not None:
            lends = lends * credit
        rate = self.rates()[g] * L.shared["nrr"]      # this year's rate for a firm of its size
        kept = debt * (1.0 - 1.0 / self.term)         # what does not fall due this year keeps its rate
        planned = np.minimum(debt, np.maximum(lends, kept)) if self.purpose_borrowing else np.maximum(lends, kept)
        borrowed = planned - kept
        repaid = np.maximum(debt - planned, 0.0)
        earnings = self.gross_earnings(L)
        # what lenders lend to cover the repayment that the firm's earnings after interest cannot pay; the interest that
        # its earnings cannot pay the holder of each loan lends it once the year's payments are settled (lend_unpaid)
        short_repay = np.maximum(repaid - np.maximum(earnings - interest, 0.0), 0.0)
        # and what they lent it last year for a loss beyond its earnings, equipment or a price (sales module)
        adv = np.zeros(len(L)) + L.extra.get(UNCOVERED, 0.0)
        self._last_loss_eq_no_sales = None
        if UNCOVERED not in L.extra and L.allow_losses and self.terms is not None:
            op_loss = np.maximum(-earnings, 0.0)
            if op_loss.any():
                held_corp = (np.bincount(self.h[self.h >= 0], self.p[self.h >= 0], len(L))
                             if self.h is not None else np.zeros(len(L)))
                firm_assets = (1.6 * L.shared["wage"] * L.n + held_corp
                               + np.maximum(L.extra.get(HELD, 0.0), 0.0)
                               + np.maximum(L.extra.get(HOUSEHOLD_HOLDS, 0.0), 0.0))
                loss_eq = (np.where(L.n > 0, np.minimum(op_loss, self.equity_for_losses * firm_assets), 0.0)
                           if self.equity_for_losses > 0.0 else np.zeros(len(L)))
                self._last_loss_eq_no_sales = loss_eq
                adv = adv + (op_loss - loss_eq)
        if PLANT_LENT in L.extra:
            adv = adv + L.extra[PLANT_LENT]
        elif self.startup_debt and self.seen > 0 and AGE in L.extra:
            split_kids = np.zeros(len(L), dtype=bool)
            for child, _, _, _ in L.accounts.get("split_from", ()):
                split_kids[child] = True
            fresh = (L.extra[AGE] == 0.0) & (L.n > 0) & ~split_kids
            if fresh.any():
                c_mult = 1.0 if credit is None else credit
                adv = adv + np.where(fresh, self.startup_debt_part * self.startup_job_cost * L.shared["wage"] * L.n * c_mult, 0.0)
        if PRICE_LENT in L.extra:
            adv = adv + L.extra[PRICE_LENT]
        short = short_repay + adv
        new_interest = interest * (1.0 - 1.0 / self.term) + rate * (borrowed + short)
        self.last_new = (borrowed, short, rate)
        self.last_roll = (borrowed, short_repay)
        self.last_adv = adv
        return interest, planned + short, new_interest, (interest > earnings) | (earnings < 0)

    # ---- the book of loans

    def _tidy(self):
        """Add up loans with the same borrower and holder, drop loans that are paid off, and cancel the debt that a
        firm has come to owe itself. Returns what was cancelled."""
        if self.b.size == 0:
            return 0.0
        own = self.b == self.h
        cancelled = float(self.p[own].sum())
        keep = ~own & ((self.p > 0) | (self.i > 0))
        b, h, p, i = self.b[keep], self.h[keep], self.p[keep], self.i[keep]
        self.b, self.h, self.p, self.i = self._combine(b, h, p, i)
        return cancelled

    @staticmethod
    def _combine(b, h, p, i):
        """Add up the loans with the same borrower and holder."""
        if b.size == 0:
            return b, h, p, i
        span = int(max(b.max(), h.max(), 0)) + len(PARTIES) + 1
        key = b.astype(np.int64) * span + (h + len(PARTIES))
        uniq, first, inverse = np.unique(key, return_index=True, return_inverse=True)
        return b[first], h[first], np.bincount(inverse, p, uniq.size), np.bincount(inverse, i, uniq.size)

    def _tidy_funding(self):
        """Add up the funding with the same lender and party, and drop what is paid off."""
        keep = (self.fp > 0) | (self.fi > 0)
        self.fb, self.fh, self.fp, self.fi = self._combine(self.fb[keep], self.fh[keep], self.fp[keep], self.fi[keep])

    def follow(self, L):
        """Move the book to where the firms are now (the core's L.accounts["moved_to"] and ["split_from"]): a bought
        firm's loans, owed and held, pass to its buyer, and a new firm made of part of a firm takes that part of the
        firm's loans. Returns what was cancelled because a firm came to hold its own debt."""
        to = L.accounts.get("moved_to")
        count = len(L)
        short_prev = None
        if to is not None and len(to) == self.main.size:
            b, h = to[self.b], np.where(self.h >= 0, to[np.maximum(self.h, 0)], -1)
            if (b < 0).any() or ((self.h >= 0) & (h < 0)).any():
                raise LedgerError("The book of firms' debt names a firm that closed last year.")
            self.b, self.h = b, h
            fb = to[self.fb]
            if (fb < 0).any():
                raise LedgerError("The book of lenders' funding names a firm that closed last year.")
            self.fb = fb
            # A firm keeps its own lender, cut and spread, and a buyer keeps its own. A lender that was bought is now its buyer.
            main = np.full(count, -1, dtype=int)
            cut = np.ones(count)
            spread = np.zeros(count)
            bought = L.accounts.get("moved_bought", np.zeros(to.size, dtype=bool))
            src = np.flatnonzero((to >= 0) & ~bought)
            main[to[src]] = np.where(self.main[src] >= 0, to[np.maximum(self.main[src], 0)], -1)
            cut[to[src]] = self.cut[src]
            if self.spread is not None:
                spread[to[src]] = self.spread[src]
            if self._trouble_short is not None and self._trouble_short.size == to.size:
                short_prev = np.zeros(count)
                surv = np.flatnonzero(to >= 0)
                np.maximum.at(short_prev, to[surv], self._trouble_short[surv])
            self.main, self.cut, self.spread = main, cut, spread
        elif self.main.size != count:
            raise LedgerError("The book of firms' debt has lost track of where the firms are.")
        for child, parent, part, split in L.accounts.get("split_from", []):
            if DEBT not in split:
                continue
            whole = np.zeros(count)
            ok = parent >= 0
            np.add.at(whole, parent[ok], part[ok])
            add_b, add_h, add_p, add_i = [], [], [], []
            for c, par, q in zip(child[ok], parent[ok], part[ok]):
                mine = self.b == par
                add_b.append(np.full(int(mine.sum()), c)); add_h.append(self.h[mine])
                add_p.append(self.p[mine] * q); add_i.append(self.i[mine] * q)
                self.main[c] = self.main[par]
            factor = 1.0 - whole[self.b]
            self.p, self.i = self.p * factor, self.i * factor
            if add_b:
                self.b = np.concatenate([self.b] + add_b); self.h = np.concatenate([self.h] + add_h)
                self.p = np.concatenate([self.p] + add_p); self.i = np.concatenate([self.i] + add_i)
        # Every unit of what firms owe is a loan in the book (the core checked the book at last year's positions).
        owed = np.bincount(self.b, self.p, count)
        debt = L.extra[DEBT]
        gap = np.abs(owed - debt)
        if (gap > 1e-9 * (np.abs(debt) + np.abs(owed) + float(np.abs(debt).sum()) / max(count, 1))).any():
            raise LedgerError("The book of firms' debt does not come to what firms owe after the year's mergers and "
                              "new firms.")
        if not np.allclose(np.bincount(self.fb, self.fp, count), L.extra[FUNDING], rtol=1e-9,
                           atol=1e-9 * max(float(L.extra[FUNDING].sum()) / max(count, 1), 1e-300)):
            raise LedgerError("The book of lenders' funding does not come to what lenders owe after the year's mergers.")
        self._tidy_funding()
        cancelled = self._tidy()
        if self.by_trouble and not self._on_paid_ran:
            if short_prev is None:
                short_prev = (self._trouble_short if self._trouble_short is not None and self._trouble_short.size == count
                              else np.zeros(count))
            self._set_trouble_terms(L, short_prev, np.zeros(count, dtype=bool))
        return cancelled

    def open_book(self, L, debt, interest, rng):
        """The book of the first year: each firm owes `outside_part` of its debt to holders outside the list of firms
        and the rest to its own lender."""
        count = len(L)
        self.main = np.full(count, -1, dtype=int)
        self.cut = np.ones(count)
        self.spread = np.zeros(count)
        self.b = np.zeros(0, dtype=int); self.h = np.zeros(0, dtype=int)
        self.p = np.zeros(0); self.i = np.zeros(0)
        self.fb = np.zeros(0, dtype=int); self.fh = np.zeros(0, dtype=int)
        self.fp = np.zeros(0); self.fi = np.zeros(0)
        self.choose(L, np.ones(count, dtype=bool), np.zeros(count, dtype=bool), rng)
        self.lend_new(debt, interest)

    def lenders(self, L, closes):
        """The firms that can lend this year: firms in finance industries with employees, worth more than nothing,
        that do not close. Each counts by its lending capacity: its capitalization times its part of its usual lending."""
        can = self.finance[L.ind] & (L.n > 0) & ~closes
        return np.where(can, np.maximum(L.cap(), 0.0) * self.cut, 0.0)

    def choose(self, L, needs, closes, rng):
        """Give each firm in `needs` its own lender, drawn among the firms that can lend, each by its part of their
        lending capacity. A firm is never its own lender. With no lender at all it has none (-1)."""
        idx = np.flatnonzero(needs)
        if idx.size == 0:
            return
        weight = self.lenders(L, closes)
        if weight.sum() <= 0:
            self.main[idx] = -1
            return
        lenders = np.flatnonzero(weight > 0)
        ends = np.cumsum(weight[lenders]) / weight[lenders].sum()
        pick = lenders[np.minimum(np.searchsorted(ends, rng.random(idx.size), side="right"), lenders.size - 1)]
        mine = pick == idx
        if mine.any():          # a lender drawn for itself takes the next lender in the list
            nxt = np.searchsorted(lenders, pick[mine], side="right") % lenders.size
            pick[mine] = lenders[nxt]
        self.main[idx] = np.where(pick == idx, -1, pick)

    def lend_new(self, amount, interest, bank_amount=None, bank_spread=None):
        """Add the year's new loans of each firm to the book: `bank_amount` from the firm's own lender and the rest from
        holders outside the list of firms (or `outside_part` from outside when `bank_amount` is not given). When
        `bank_spread` is given, each borrower's bank adds that rate spread to its part of the new loan."""
        n = amount.size
        firms = np.arange(n)
        if bank_amount is None:
            has = amount > 0
            inside = np.where(self.main >= 0, 1.0 - self.outside_part, 0.0)
            a = firms[has & (self.main >= 0)]
            bank_p = amount[a] * inside[a]
            bank_i = interest[a] * inside[a] + (bank_p * bank_spread[a] if bank_spread is not None else 0.0)
            self.b = np.concatenate([self.b, a, firms[has]])
            self.h = np.concatenate([self.h, self.main[a], np.full(int(has.sum()), -1)])
            self.p = np.concatenate([self.p, bank_p, amount[has] * (1.0 - inside[has])])
            self.i = np.concatenate([self.i, bank_i, interest[has] * (1.0 - inside[has])])
            return
        bank = np.where(self.main >= 0, np.clip(bank_amount, 0.0, amount), 0.0)
        nb = np.maximum(amount - bank, 0.0)
        with np.errstate(divide="ignore", invalid="ignore"):
            b_sh = np.where(amount > 0, bank / np.where(amount > 0, amount, 1.0), 0.0)
        a, o = firms[bank > 0], firms[nb > 0]
        bank_i = (interest * b_sh)[a] + (bank[a] * bank_spread[a] if bank_spread is not None else 0.0)
        self.b = np.concatenate([self.b, a, o])
        self.h = np.concatenate([self.h, self.main[a], np.full(o.size, -1)])
        self.p = np.concatenate([self.p, bank[a], nb[o]])
        self.i = np.concatenate([self.i, bank_i, (interest * (1.0 - b_sh))[o]])

    def successors(self, closes, held, owed, funded):
        """Where the loans held by each firm that closes go. First to the parties that fund it, each by its part of
        that funding, as far as they cover it: deposits come first (US National Depositor Preference Amendment, 1993).
        Then to the holders of its own debt, each by its part of that debt, as far as they cover it. The rest go to its
        owners, who hold them outside the list of firms. Returns the passes as arrays over the closing firm's
        successors (closing firm, new holder, part of the closing firm's holdings), and what the funders and the
        holders of its debt took back."""
        rows_j, rows_k, rows_f = [], [], []
        took_f, took_d = np.zeros(held.size), np.zeros(held.size)
        for j in np.flatnonzero(closes & (held > 0)):
            H, F, D = held[j], funded[j], owed[j]
            pf = min(H, F)
            pd = min(H - pf, D)
            took_f[j], took_d[j] = pf, pd
            if pf > 0:
                mine = self.fb == j
                share = self.fp[mine] / self.fp[mine].sum()
                rows_j.append(np.full(share.size, j)); rows_k.append(self.fh[mine]); rows_f.append(share * pf / H)
            mine = self.b == j
            if pd > 0 and self.p[mine].sum() > 0:
                share = self.p[mine] / self.p[mine].sum()
                rows_j.append(np.full(share.size, j)); rows_k.append(self.h[mine]); rows_f.append(share * pd / H)
            rows_j.append(np.array([j])); rows_k.append(np.array([-1])); rows_f.append(np.array([(H - pf - pd) / H]))
        if not rows_j:
            return (np.zeros(0, dtype=int), np.zeros(0, dtype=int), np.zeros(0)), took_f, took_d
        return (np.concatenate(rows_j), np.concatenate(rows_k), np.concatenate(rows_f)), took_f, took_d

    def settle_losses(self, count, closes, keep):
        """Write the book down for the year's restructurings and closures, and charge each holder its loss.

        `keep` is the part of its debt that each firm keeps (below 1 for a restructured firm), and `closes` marks the
        firms that close. A closing firm's loans and funding end. The loans it held pass to its successors
        (successors). The funders and the holders of its debt lose what the loans do not cover. Loans passed to a firm
        that itself closes this year go to its owners too. Returns a dictionary: the debt written off for each firm
        ("write"), the loss charged to each firm that held it ("lost_firms") and to each party ("lost_parties"), what
        the holders of the debt took back in loans ("recovered"), the same three for the funding ("fund_write",
        "fund_lost_parties", "fund_recovered"), the passes, and what ended because a firm came to hold its own debt
        ("cancelled")."""
        loss_pair = self.p * (1.0 - keep[self.b])          # what each holder loses in the restructurings
        cut_down = np.bincount(self.b, loss_pair, count)
        self.p, self.i = self.p * keep[self.b], self.i * keep[self.b]
        gone_pair = closes[self.b]
        claims = self.p * gone_pair                          # what each holder was owed by firms that close
        owed_by_closing = np.bincount(self.b, claims, count)
        live = ~gone_pair
        firm_held = live & (self.h >= 0)
        held_live = np.bincount(self.h[firm_held], self.p[firm_held], count)
        funded = np.bincount(self.fb, self.fp, count)
        passes, took_f, took_d = self.successors(closes, held_live * closes, owed_by_closing, funded)
        with np.errstate(divide="ignore", invalid="ignore"):
            recovery = np.where(owed_by_closing > 0, took_d / np.where(owed_by_closing > 0, owed_by_closing, 1.0), 0.0)
            fund_recovery = np.where(funded > 0, took_f / np.where(funded > 0, funded, 1.0), 0.0)
        loss_pair = loss_pair + claims * (1.0 - recovery[self.b])
        lost_firms = np.bincount(self.h[self.h >= 0], loss_pair[self.h >= 0], count)
        lost_parties = {p: float(loss_pair[self.h == -1 - k].sum()) for k, p in enumerate(PARTIES)}
        write = cut_down + owed_by_closing * (1.0 - recovery)
        # the funding of the lenders that close: written off as far as their loans did not cover it
        fund_gone = closes[self.fb]
        fund_loss = self.fp * fund_gone * (1.0 - fund_recovery[self.fb])
        fund_write = np.bincount(self.fb, fund_loss, count)
        fund_lost_parties = {p: float(fund_loss[self.fh == -1 - k].sum()) for k, p in enumerate(PARTIES)}
        fund_interest_gone = float(self.fi[fund_gone].sum())
        self.fb, self.fh, self.fp, self.fi = (x[~fund_gone] for x in (self.fb, self.fh, self.fp, self.fi))
        b1, h1, p1, i1 = self.b[live], self.h[live], self.p[live], self.i[live]
        self.b, self.h, self.p, self.i = self.pass_on(b1, h1, p1, i1, *passes)
        self.h = np.where((self.h >= 0) & closes[np.maximum(self.h, 0)], -1, self.h)
        return {"write": write, "lost_firms": lost_firms, "lost_parties": lost_parties, "recovered": took_d,
                "fund_write": fund_write, "fund_lost_parties": fund_lost_parties, "fund_recovered": took_f,
                "fund_interest_gone": fund_interest_gone, "passes": passes, "cancelled": self._tidy()}

    def _set_trouble_terms(self, L, miss_b, closes):
        """Set next year's lending cut and rate spread for each surviving lender from the unserviced corporate loans and
        household debt write-offs on its book."""
        count = len(L)
        firm_h = self.h >= 0
        held_corp = np.bincount(self.h[firm_h], self.p[firm_h], count)
        troubled_corp = np.bincount(self.h[firm_h], (self.p * miss_b[self.b])[firm_h], count)
        hh_held = np.maximum(L.extra[HOUSEHOLD_HOLDS], 0.0) if HOUSEHOLD_HOLDS in L.extra else np.zeros(count)
        hh_lost = np.maximum(L.extra[HOUSEHOLD_LOSS], 0.0) if HOUSEHOLD_LOSS in L.extra else np.zeros(count)
        hh_held = np.where(closes, 0.0, hh_held)
        hh_lost = np.where(closes, 0.0, hh_lost)
        total_book = held_corp + hh_held + hh_lost
        with np.errstate(divide="ignore", invalid="ignore"):
            denom = np.where(total_book > 0, total_book, 1.0)
            tr_ratio = np.where(total_book > 0, troubled_corp / denom, 0.0)
            hh_ratio = np.where(total_book > 0, hh_lost / denom, 0.0)
        self.cut = np.clip(1.0 - self.trouble_cut * tr_ratio - self.loss_cut * hh_ratio, 0.0, 1.0)
        hh_w = self.loss_cut / self.trouble_cut if self.trouble_cut > 0 else 0.0
        self.spread = self.trouble_spread * (tr_ratio + hh_w * hh_ratio)

    def unpaid_handler(self, L, payers, holders, amounts, loans):
        """A function for the core to call once a transfer of interest is settled (Transfer, `on_paid`): each payer
        paid each holder the same part of what it was asked, and the holder lends it the rest."""
        def on_paid(paid):
            ask = np.bincount(payers, amounts, len(paid))
            with np.errstate(divide="ignore", invalid="ignore"):
                part = np.clip(np.where(ask > 0, paid / np.where(ask > 0, ask, 1.0), 0.0), 0.0, 1.0)
            self.lend_unpaid(L, payers, holders, amounts * (1.0 - part[payers]), loans)
            if loans and self.by_trouble:
                self._on_paid_ran = True
                miss = np.where((ask > 0) & ~self._closes_now, np.clip(1.0 - part, 0.0, 1.0), 0.0)
                self._trouble_short = np.maximum(self._trouble_short, miss)
                self._set_trouble_terms(L, self._trouble_short, self._closes_now)
        return on_paid

    def lend_unpaid(self, L, payers, holders, unpaid, loans, attributes=True):
        """The holder of each loan lends the borrower the interest it could not pay, at this year's rate for the
        borrower's size plus any troubled-loan spread of the holder (`loans`), or the parties that fund a lender lend it
        the interest on its funding that it could not pay, at the rate on funding. With `attributes`, what each firm owes
        is brought up to date at once."""
        keep = unpaid > 0
        if not keep.any():
            return
        payers, holders, unpaid = payers[keep], holders[keep], unpaid[keep]
        count = len(L)
        if loans:
            rate = self.rate_now[payers]
            if self.by_trouble and self.spread_now is not None:
                rate = rate + np.where(holders >= 0, self.spread_now[np.maximum(holders, 0)] * L.shared["nrr"], 0.0)
            self.b, self.h = np.concatenate([self.b, payers]), np.concatenate([self.h, holders])
            self.p, self.i = np.concatenate([self.p, unpaid]), np.concatenate([self.i, rate * unpaid])
            if attributes:
                L.extra[DEBT] += np.bincount(payers, unpaid, count)
                L.extra[INTEREST] += np.bincount(payers, rate * unpaid, count)
            flows = self.flows
        else:
            rate = self.funding_rate * L.shared["nrr"]
            self.fb, self.fh = np.concatenate([self.fb, payers]), np.concatenate([self.fh, holders])
            self.fp, self.fi = np.concatenate([self.fp, unpaid]), np.concatenate([self.fi, rate * unpaid])
            if attributes:
                L.extra[FUNDING] += np.bincount(payers, unpaid, count)
            flows = self.fund_flows
        flows["lent"] += float(unpaid.sum())
        flows["interest_lent"] += float(unpaid.sum())

    @staticmethod
    def pass_on(b, h, p, i, js, ks, fs):
        """Hand the loans held by closing firms to their successors (successors). Returns the new book."""
        if js.size == 0:
            return b, h, p, i
        held_by = np.isin(h, js)
        nb, nh, np_, ni = [b[~held_by]], [h[~held_by]], [p[~held_by]], [i[~held_by]]
        for j in np.unique(js):
            mine = h == j
            if not mine.any():
                continue
            sel = js == j
            for k, f in zip(ks[sel], fs[sel]):
                if f <= 0:
                    continue
                nb.append(b[mine]); nh.append(np.full(int(mine.sum()), k)); np_.append(p[mine] * f); ni.append(i[mine] * f)
        return np.concatenate(nb), np.concatenate(nh), np.concatenate(np_), np.concatenate(ni)

    # ---- the return to owners

    def owners_return(self, L, K):
        """Each firm's return to its owners over the year just ended, on its worth a year before, the return of
        all firms together, and which firms were measured: those that were in the list a year before."""
        before = L.extra[WORTH_BEFORE]
        seen = before > 0
        gained = L.earnings() + K
        R = np.where(seen, gained / np.where(seen, before, 1.0) - 1.0, 0.0)
        whole = float(gained[seen].sum() / before[seen].sum() - 1.0) if seen.any() else 0.0
        return R, whole, seen

    def given_up(self, L, R, seen, whole):
        """The firms whose owners give them up this year, and the years in a row each firm has fallen short.

        A year counts against a firm when its return to its owners (owners_return) is below the normal rate of
        return and below the return of all firms together. Owners give the firm up after `owners_span` such years
        in a row. A year in which the firm was not measured breaks the run."""
        # A firm whose earnings, hype and risk do not change returns exactly the normal rate when its risk is 1.
        # A return counts as short only by more than rounding, so that rounding alone never closes a firm.
        bar = min(float(L.shared["nrr"]), whole)
        short = seen & (R < bar - ROUNDING * (1.0 + abs(bar)))
        years = np.where(short, L.extra[SHORT_YEARS] + 1.0, 0.0)
        gives_up = self.owners_give_up and self.owners_span > 0
        return (years >= self.owners_span) & (L.n > 0) & gives_up, years

    # ---- the year

    def propose(self, L, rng):
        if not self.on:                               # nobody fails, and firms owe the terms that lenders set
            return [Publish("interest_owed", float(L.accounts["interest_share"]), self.name)]
        k, n, count = L.sector_of.size, L.n, len(L)
        if self.finance is None:
            self.finance = finance_industries(L)
        first = self.terms is None
        cancelled = 0.0
        owed_last = self.flows["interest_owed"] - self.flows["interest_written_off"]
        self.last_lent_part = self.flows["interest_lent"] / owed_last if owed_last > 0 else 0.0
        self.flows = dict.fromkeys(FLOWS, 0.0)
        self.fund_flows = dict.fromkeys(FLOWS, 0.0)
        if first:
            debt0, interest0 = self.first_year(L)
            self.open_book(L, debt0, interest0, rng)
        else:
            cancelled = self.follow(L)
        # The book at the start of the year: what each firm owes, and the interest it pays this year.
        b0, h0, p0, i0 = self.b.copy(), self.h.copy(), self.p.copy(), self.i.copy()
        debt_start = np.bincount(b0, p0, count)
        interest_start = np.bincount(b0, i0, count)
        held_start = np.bincount(h0[h0 >= 0], p0[h0 >= 0], count)
        K = L.cap()
        # Lenders refuse or owners give up: who closes this year. The firm's own lender lends it this year's new loans,
        # at its part of its usual lending after last year's losses.
        credit = np.where(self.main >= 0, self.cut[np.maximum(self.main, 0)], 1.0)
        interest, debt, owed, short = self.year(L, debt_start, interest_start, credit)
        borrowed, lent_short, rate = self.last_new
        worth = self.worth(L, K)
        under = np.where(debt > worth, L.extra[UNDER] + 1.0, 0.0)   # the firm owes more than it is worth, this year too
        if first:
            # The first year starts from an opening state in which no firm has had a year of losses yet, so it does not
            # clear the past years a historical start gives each firm (zero in the stated start, where this changes nothing).
            under = np.where(debt > worth, under, L.extra[UNDER])
        refused = (under >= self.patience) & (n > 0)
        # The return to owners on what each firm was worth a year before, and the firms owners give up.
        R, whole, seen = self.owners_return(L, K)
        given_up, short_years = self.given_up(L, R, seen, whole)
        # Lenders restructure a refused firm when the debt they would keep is more than restructuring costs (part 6).
        good_now = ~refused & (worth > 0)
        average_now = debt[good_now].sum() / worth[good_now].sum() if worth[good_now].sum() > 0 else 0.0
        kept = np.minimum(average_now * np.maximum(worth, 0.0) / (1.0 + self.restructuring_risk), debt)
        fee = self.reorganising * self.staff(L) * L.shared["wage"]
        worth_it = kept > fee
        closes, restructured = (refused & ~worth_it) | given_up, refused & worth_it & ~given_up
        # A firm whose lender closes, cannot lend, or is not a finance firm is given a new lender for its new loans.
        can = self.finance[L.ind] & (L.n > 0) & ~closes & (K > 0)
        needs = (self.main < 0) | ~can[np.maximum(self.main, 0)]
        self.choose(L, needs & ~closes, closes, rng)
        cut_active = self.cut.copy()
        spread_active = self.spread.copy()
        bank_spread = (np.where(self.main >= 0, spread_active[np.maximum(self.main, 0)] * L.shared["nrr"], 0.0)
                       if self.by_trouble else None)
        # The year's loans: one part in `term` of every loan falls due, and the firm's own lender lends it the new loans.
        borrowed_roll, short_repay = self.last_roll
        adv = self.last_adv
        inside = np.where(self.main >= 0, 1.0 - self.outside_part, 0.0)
        self.p = self.p * (1.0 - 1.0 / self.term)
        self.i = self.i * (1.0 - 1.0 / self.term)
        if first:
            new = borrowed + lent_short
            self.lend_new(new, rate * new)
            due_surv_firm = roll_surv_bank = roll_surv_nb = adv_bank = bank_repaid_by_lender = np.zeros(count)
            corp_nb_repaid = corp_wage_repaid = 0.0
        else:
            due_pair = p0 / self.term
            surv_pair = ~closes[b0]
            due_surv_firm = np.bincount(b0[surv_pair], due_pair[surv_pair], count)
            open_bank_pair = surv_pair & (h0 >= 0) & ~closes[np.maximum(h0, 0)]
            bank_repaid_by_lender = np.bincount(h0[open_bank_pair], due_pair[open_bank_pair], count)
            nb_pair = surv_pair & ((h0 == -1) | ((h0 >= 0) & closes[np.maximum(h0, 0)]))
            corp_nb_repaid = float(due_pair[nb_pair].sum())
            corp_wage_repaid = float(due_pair[surv_pair & (h0 == -2)].sum())
            roll = borrowed_roll + short_repay
            roll_surv = np.where(closes, 0.0, roll)
            roll_surv_bank = roll_surv * inside
            roll_surv_nb = roll_surv * (1.0 - inside)
            money_on = bool(L.accounts.get("money_stocks_on", 0.0))
            if money_on:
                # Leave half of `owners_money` free in case non-bank household lending (`finance_holds` off) also draws on it.
                avail_nb = 0.5 * max(float(L.accounts["owners_money"]), 0.0) + corp_nb_repaid
                if roll_surv_nb.sum() > avail_nb:
                    scale_nb = avail_nb / roll_surv_nb.sum()
                    unrolled = roll_surv_nb * (1.0 - scale_nb)
                    roll_surv_nb = roll_surv_nb * scale_nb
                    cover_b = np.where(~closes & (self.main >= 0), np.minimum(unrolled, short_repay * (1.0 - inside)), 0.0)
                    roll_surv_bank = roll_surv_bank + cover_b
            adv_bank = (np.where(self.main >= 0, np.clip(L.extra[SALES_BANK_LENT], 0.0, adv), 0.0)
                        if SALES_BANK_LENT in L.extra else adv * inside)
            if money_on or SALES_BANK_LENT in L.extra:
                new = np.where(closes, roll + adv, roll_surv_bank + roll_surv_nb + adv)
                bank_new = np.where(closes, (roll + adv) * inside, roll_surv_bank + adv_bank)
                self.lend_new(new, rate * new, bank_amount=bank_new, bank_spread=bank_spread)
            else:
                new = borrowed + lent_short
                self.lend_new(new, rate * new, bank_spread=bank_spread)
        lent, repaid = float(new.sum()) + (float(p0.sum()) if first else 0.0), float(p0.sum() / self.term)
        cancelled += self._tidy()
        debt = np.bincount(self.b, self.p, count)
        owed = np.bincount(self.b, self.i, count)
        # A restructured firm keeps the debt of the average firm for what it is worth after its risk has risen.
        good = ~refused & (worth > 0)
        average = debt[good].sum() / worth[good].sum() if worth[good].sum() > 0 else 0.0
        written = np.where(restructured, np.minimum(average * np.maximum(worth, 0.0) / (1.0 + self.restructuring_risk), debt), debt)
        with np.errstate(divide="ignore", invalid="ignore"):
            keep = np.where(restructured & (debt > 0), written / np.where(debt > 0, debt, 1.0), 1.0)
        fund_start = (self.fb.copy(), self.fh.copy(), self.fp.copy(), self.fi.copy())
        s = self.settle_losses(count, closes, keep)
        write, lost_firms = s["write"], s["lost_firms"]
        written_total = float(write.sum())
        repaid += float(s["recovered"].sum())     # a closing firm's debt that its creditors took back in the loans it held
        cancelled += s["cancelled"]
        js, ks, fs = s["passes"]
        before = float(debt.sum())
        debt = np.bincount(self.b, self.p, count)
        owed = np.bincount(self.b, self.i, count)
        hh_open = np.maximum(L.extra[HOUSEHOLD_HOLDS], 0.0) if HOUSEHOLD_HOLDS in L.extra else np.zeros(count)
        book_w = held_start if held_start.sum() > 0 else hh_open
        book_sum = float(book_w.sum())
        cut_now = float((book_w * (1.0 - cut_active)).sum() / book_sum) if book_sum > 0 else 0.0
        spread_now = float((book_w * spread_active * float(L.shared["nrr"])).sum() / book_sum) if book_sum > 0 else 0.0
        if self.by_trouble:
            self._on_paid_ran = False
            self._closes_now = closes
            self._trouble_short = np.zeros(count)
            self._set_trouble_terms(L, self._trouble_short, closes)
        else:
            # Next year each lender lends less by its losses (Peek and Rosengren 1997).
            with np.errstate(divide="ignore", invalid="ignore"):
                ratio = np.where(held_start > 0, lost_firms / np.where(held_start > 0, held_start, 1.0), 0.0)
            self.cut = np.clip(1.0 - self.loss_cut * ratio, 0.0, 1.0)
            self.spread = np.zeros(count)

        # The interest of the year, paid by each borrower to the holder of each of its loans at the start of the year.
        # The loans of a lender that closes pass to its successors before the interest is paid.
        pb, ph, pp, pi = self.pass_on(b0, h0, p0, i0, js, ks, fs)
        ph = np.where((ph >= 0) & closes[np.maximum(ph, 0)], -1, ph)
        mine = ph == pb                                      # interest a firm came to owe itself: it ends with the loan
        pb, ph, pi = pb[~mine], ph[~mine], pi[~mine]
        gone = closes[pb]                                    # interest of firms that close is written off with their loans
        pay = ~gone & (pi > 0)
        to_firm = pay & (ph >= 0) & (L.n[np.maximum(ph, 0)] > 0)
        idle = pay & (ph >= 0) & ~to_firm                    # a holder with no employees cannot be paid this year
        self.rate_now = rate
        self.spread_now = spread_active
        self.flows["interest_owed"] = float(pi.sum())
        self.flows["interest_written_off"] = float(pi[gone].sum())
        self.lend_unpaid(L, pb[idle], ph[idle], pi[idle], loans=True, attributes=False)
        changes = []
        if to_firm.any():
            t = paired_transfer(TO_LENDERS, pb[to_firm], ph[to_firm], pi[to_firm], count, self.name)
            t.on_paid = self.unpaid_handler(L, pb[to_firm], ph[to_firm], pi[to_firm], loans=True)
            t.first = True          # interest is paid before profit, and a lender pays its other transfers out of it
            changes.append(t)
        for code, (label, party) in enumerate(((TO_OUTSIDE, OUTSIDE), (TO_HOUSEHOLDS, WAGE_EARNERS))):
            sel = pay & (ph == -1 - code)
            if sel.any():
                changes.append(Transfer(label, payer=np.bincount(pb[sel], pi[sel], count), receiver=party, source=self.name,
                                        on_paid=self.unpaid_handler(L, pb[sel], ph[sel], pi[sel], loans=True), first=True))
        asked_in = np.bincount(ph[to_firm], pi[to_firm], count)
        asked_out = np.bincount(pb[pay], pi[pay], count)
        # Each lender pays the interest on its funding, as at the start of the year, out of what it has, which takes in
        # the interest its borrowers paid it first (core.py, Transfer `first`). What it cannot pay, its funders lend it. A lender that closes pays none: it is written off.
        fb0, fh0, fp0, fi0 = fund_start
        self.fund_flows["interest_owed"] = float(fi0.sum())
        self.fund_flows["interest_written_off"] = s["fund_interest_gone"]
        for code, (label, party) in enumerate(((FUND_OUTSIDE, OUTSIDE), (FUND_HOUSEHOLDS, WAGE_EARNERS))):
            sel = ~closes[fb0] & (fh0 == -1 - code) & (fi0 > 0)
            if sel.any():
                changes.append(Transfer(label, payer=np.bincount(fb0[sel], fi0[sel], count), receiver=party,
                                        source=self.name,
                                        on_paid=self.unpaid_handler(L, fb0[sel], fh0[sel], fi0[sel], loans=False)))
        asked_in = asked_in - np.bincount(fb0[~closes[fb0]], fi0[~closes[fb0]], count)
        margin = (float(pi[to_firm].sum()) - float(fi0[~closes[fb0]].sum())) / float(pi[to_firm].sum()) if to_firm.any() else 0.0
        # The margin is part of what finance sells. Each firm's margin is the interest it is owed this year on the loans
        # it holds less the interest on its funding, and the interest households paid it last year. Each finance
        # firm's markup falls so that what it earns from its sales and its margin together is what it would earn from
        # its sales alone (see WHAT FINANCE SELLS).
        firm_margin = np.bincount(ph[to_firm], pi[to_firm], count) - np.bincount(fb0[~closes[fb0]], fi0[~closes[fb0]], count)
        if HOUSEHOLD_INTEREST in L.components:
            firm_margin = firm_margin + L.n * L.components[HOUSEHOLD_INTEREST]
        fin = self.finance[L.ind] & ~closes
        registered = MARGIN_IN_SALES in L.info
        sales_part = n * L.shared["wage"] * (L.markup_without(MARGIN_IN_SALES) if registered else L.markup())
        # Firm by firm: a finance firm's own margin takes the place of part of its own sales. A finance firm with no
        # margin keeps its markup.
        lends = fin & (firm_margin > 0) & (sales_part > 0) & self.margin_in_sales
        with np.errstate(divide="ignore", invalid="ignore"):
            part = np.clip(1.0 - firm_margin / np.where(sales_part > 0, sales_part, 1.0), CORE_ROUNDING, 1.0)
        in_sales = np.where(lends, part, 1.0)
        own = np.where(fin, np.maximum(firm_margin, 0.0), 0.0)
        self.margin_over = (float(np.maximum(own - np.where(lends, sales_part, 0.0), 0.0).sum()) if self.margin_in_sales
                            else float(own.sum()))
        # In the first year each lender's funding is 1 - `equity_part` of the loans it holds. With `deposit_funding` on,
        # an open lender's funding then moves one for one with bank deposit creation less principal repaid in cash.
        debt = np.bincount(self.b, self.p, count)
        owed = np.bincount(self.b, self.i, count)
        held_end = np.bincount(self.h[self.h >= 0], self.p[self.h >= 0], count)
        have = np.bincount(self.fb, self.fp, count)
        excess_repaid = np.zeros(count)
        if first or not self.deposit_funding:
            target = (1.0 - self.equity_part) * held_end
            if first:
                self._opening_deposits = float(target.sum())
        else:
            surv_main = (~closes) & (self.main >= 0)
            bank_lent_by_lender = np.bincount(self.main[surv_main], roll_surv_bank[surv_main], count)
            adv_bank_by_lender = np.bincount(self.main[surv_main], adv_bank[surv_main], count)
            hh_net = float(L.accounts.get("household_bank_lent", 0.0)) - float(L.accounts.get("household_bank_repaid", 0.0))
            if hh_net >= 0:
                w_fin = np.where(self.finance[L.ind] & (L.n > 0) & ~closes, np.maximum(K, 0.0) * cut_active, 0.0)
                hh_by_lender = hh_net * w_fin / w_fin.sum() if w_fin.sum() > 0 else np.zeros(count)
            else:
                have_open = np.where(closes, 0.0, have)
                hh_by_lender = hh_net * have_open / have_open.sum() if have_open.sum() > 0 else np.zeros(count)
            raw_target = np.where(closes, 0.0,
                                  have + bank_lent_by_lender + adv_bank_by_lender - bank_repaid_by_lender + hh_by_lender)
            excess_repaid = np.where(~closes, np.minimum(bank_repaid_by_lender, np.maximum(-raw_target, 0.0)), 0.0)
            target = np.maximum(raw_target, 0.0)
        corp_bank_lent = 0.0 if first else float(roll_surv_bank.sum())
        corp_bank_repaid = 0.0 if first else float(bank_repaid_by_lender.sum() - excess_repaid.sum())
        corp_nb_lent = 0.0 if first else float(roll_surv_nb.sum())
        corp_net_cash = (np.zeros(count) if first
                         else (roll_surv_bank + roll_surv_nb) - due_surv_firm + excess_repaid)
        has_bank_attr = np.where(~closes & (self.main >= 0), 1.0 - self.outside_part, 0.0)
        lender_cut_attr = np.where(~closes & (self.main >= 0), cut_active[np.maximum(self.main, 0)], 1.0)
        with np.errstate(divide="ignore", invalid="ignore"):
            factor = np.where(have > target, target / np.where(have > 0, have, 1.0), 1.0)
        fund_repaid = float((self.fp * (1.0 - factor[self.fb])).sum())
        self.fp, self.fi = self.fp * factor[self.fb], self.fi * factor[self.fb]
        up = np.maximum(target - have, 0.0)
        new_f = np.flatnonzero(up > 0)
        frate = self.funding_rate * L.shared["nrr"]
        parts = np.array([1.0 - self.household_funding, self.household_funding])     # holders -1 and -2
        for code in range(len(PARTIES)):
            amount = up[new_f] * parts[code]
            self.fb = np.concatenate([self.fb, new_f]); self.fh = np.concatenate([self.fh, np.full(new_f.size, -1 - code)])
            self.fp = np.concatenate([self.fp, amount]); self.fi = np.concatenate([self.fi, frate * amount])
        self._tidy_funding()
        ff = self.fund_flows
        ff["lent"] = float(up.sum())
        ff["repaid"] = fund_repaid + float(s["fund_recovered"].sum())
        ff["written_off"] = float(s["fund_write"].sum())
        fl = self.flows
        fl["lent"] += lent
        fl["repaid"], fl["written_off"], fl["cancelled"] = repaid, written_total, cancelled

        # Readouts.
        employed = n.sum()
        small = np.ones(count, dtype=bool)               # readouts only: the firms outside the 100 largest by worth
        small[top_positions(K, np.arange(count), self.top)] = False
        small_n = max(n[small].sum(), 1e-300)
        by_industry = np.bincount(L.ind[closes], n[closes], k) / np.maximum(np.bincount(L.ind, n, k), 1e-300)
        earnings = self.gross_earnings(L)
        left = ~closes
        under = np.where(restructured, 0.0, under)
        # The measure of Banerjee and Hofmann, counted over firms, before any firm closes. It changes nothing.
        was = (L.extra[BELOW] >= self.zombie_years) & (L.extra[AGE] >= self.zombie_age)
        below = np.where(short, L.extra[BELOW] + 1.0, 0.0)
        age = L.extra[AGE] + 1.0
        old = age >= self.zombie_age
        zombie = old & (below >= self.zombie_years)
        stay = float((was & zombie).sum() / self.zombies) if self.zombies > 0 else 0.0
        short_of_normal = seen & (R < L.shared["nrr"])
        self.seen += 1
        self.zombies = float(zombie.sum())
        # The worth a year before, for next year's return to owners. In the first year the interest has not yet been
        # paid, so the firm's worth is taken after the interest it is asked for this year.
        worth_before = K + (asked_in - asked_out) * L.h / (L.d * L.shared["nrr"]) if first else K
        # The rates that each group of firms by this year's sales pays: interest owed at the start of the year divided
        # by debt, as Baines and Hager measure the effective rate.
        size = L.n * L.p
        cuts = np.quantile(size, [self.small_part, 1.0 - self.large_part]) if count else (0.0, 0.0)
        now = np.where(size >= cuts[1], 2, np.where(size < cuts[0], 0, 1))
        group_rate = [float(interest_start[now == g].sum() / debt_start[now == g].sum()) if debt_start[now == g].sum() > 0
                      else 0.0 for g in range(3)]
        group_burden = [float(interest_start[now == g].sum() / size[now == g].sum()) if size[now == g].sum() > 0
                        else 0.0 for g in range(3)]
        realized_e = L.earnings()
        group_margin = [float(realized_e[now == g].sum() / size[now == g].sum()) if size[now == g].sum() > 0
                        else 0.0 for g in range(3)]
        loss_makers = float((L.e[left & (n > 0)] < 0).mean()) if (left & (n > 0)).any() else 0.0
        total = float(self.p.sum())
        held_in = self.h >= 0
        finance_part = float(self.p[held_in & self.finance[L.ind[np.maximum(self.h, 0)]]].sum() / total) if total > 0 else 0.0
        holders = np.bincount(self.h[held_in], self.p[held_in], count)
        holding = np.sort(holders[holders > 0])
        top_part = float(holding[-max(1, int(round(0.01 * holding.size))):].sum() / holding.sum()) if holding.size else 0.0
        E = np.maximum(L.earnings(), 0.0)
        finance_earnings = float(E[self.finance[L.ind]].sum() / E.sum()) if E.sum() > 0 else 0.0
        top100 = top_positions(L.cap(), np.arange(count), self.top)       # a readout only
        finance_in_top = float(self.finance[L.ind[top100]].mean()) if len(top100) else 0.0
        changes += [SetAttribute(DEBT, debt, self.name), SetAttribute(INTEREST, owed, self.name),
                    SetAttribute(FUNDING, np.bincount(self.fb, self.fp, count), self.name),
                    SetAttribute(HELD_LOANS, held_end, self.name),
                    SetAttribute(LENDER_LOST, lost_firms, self.name),
                    SetAttribute(CORP_NET_CASH, corp_net_cash, self.name),
                    SetAttribute(HAS_BANK, has_bank_attr, self.name),
                    SetAttribute(LENDER_CUT, lender_cut_attr, self.name),
                    Publish("opening_deposits", self._opening_deposits, self.name),
                    Publish("corp_bank_lent", corp_bank_lent, self.name),
                    Publish("corp_bank_repaid", corp_bank_repaid, self.name),
                    Publish("corp_nb_lent", corp_nb_lent, self.name),
                    Publish("corp_nb_repaid", corp_nb_repaid, self.name),
                    Publish("corp_wage_repaid", corp_wage_repaid, self.name),
                    Publish("finance_earnings_part", finance_earnings, self.name),
                    Publish("margin_beyond_sales", self.margin_over / max(float(np.maximum(L.earnings(), 0.0).sum()), 1e-300),
                            self.name),
                    Publish("loss_makers", loss_makers, self.name),
                    Publish("margin_small", group_margin[0], self.name),
                    Publish("margin_middle", group_margin[1], self.name),
                    Publish("margin_large", group_margin[2], self.name),
                    SetAttribute(UNDER, under, self.name),
                    SetAttribute(AGE, age, self.name), SetAttribute(BELOW, below, self.name),
                    SetAttribute(WORTH_BEFORE, worth_before, self.name),
                    SetAttribute(SHORT_YEARS, short_years, self.name),
                    Publish("owners_return", whole, self.name),
                    Publish("given_up", float(given_up.sum()), self.name),
                    Publish("given_up_employees", float(n[given_up].sum() / max(employed, 1e-300)), self.name),
                    Publish("short_of_normal", float(n[short_of_normal].sum() / max(employed, 1e-300)), self.name),
                    Publish("zombie_share", float(zombie.sum() / old.sum()) if old.any() else 0.0, self.name),
                    Publish("zombie_stay", stay, self.name),
                    # Counts of new firms, to compare with Census Bureau data. They change nothing.
                    Publish("new_firms", float((age == 1).sum()) if self.seen > 1 else 0.0, self.name),
                    Publish("five_year_survivors", float(((age == 6) & left).sum()) if self.seen > 6 else 0.0, self.name),
                    Publish("failures", float(closes.sum()), self.name),
                    Publish("failed_employees", float(n[closes].sum() / max(employed, 1e-300)), self.name),
                    # the sabotage module counts this next year as capacity that has left the industry
                    Publish("failed_by_industry", by_industry, self.name),
                    # the green-field module has the firms left in each industry hire this many next year
                    Publish("closed_employees", np.bincount(L.ind[closes], n[closes], k), self.name),
                    Publish("restructurings", float(restructured.sum()), self.name),
                    # the debt module reports these next year
                    Publish("interest_owed", float(interest[left].sum() / earnings[left].sum()) if earnings[left].sum() > 0 else 0.0,
                            self.name),
                    Publish("debt_owed", float(debt.sum()), self.name),
                    Publish("debt_lost", written_total / before if before > 0 else 0.0, self.name),
                    Publish("short_of_cover", float((n[small] * short[small]).sum() / small_n), self.name),
                    Publish("interest_cover", float(earnings[small].sum() / interest[small].sum())
                            if interest[small].sum() > 0 else 0.0, self.name),
                    Publish("lenders_finance_part", finance_part, self.name),
                    Publish("lenders_outside_part", float(self.p[~held_in].sum() / total) if total > 0 else 0.0, self.name),
                    Publish("lenders_top_part", top_part, self.name),
                    Publish("rate_small", group_rate[0], self.name), Publish("rate_middle", group_rate[1], self.name),
                    Publish("rate_large", group_rate[2], self.name),
                    Publish("burden_small", group_burden[0], self.name), Publish("burden_middle", group_burden[1], self.name),
                    Publish("burden_large", group_burden[2], self.name),
                    Publish("interest_lent", self.last_lent_part, self.name),
                    Publish("lenders_cut", cut_now, self.name),
                    Publish("lenders_spread", spread_now, self.name),
                    Publish("lenders_margin", margin, self.name),
                    Publish("finance_in_top", finance_in_top, self.name)]
        if written_total > 0:
            # Each holder of the debt is charged what it lost; the core checks that the losses come to the write-off.
            changes.append(WriteOff(WRITTEN_OFF, np.maximum(write, 0.0), self.name, HOLDERS, charged=lost_firms,
                                    charged_parties=s["lost_parties"]))
        if s["fund_write"].sum() > 0:
            changes.append(WriteOff(FUNDING_WRITTEN_OFF, s["fund_write"], self.name, HOLDERS,
                                    charged_parties=s["fund_lost_parties"]))
        if registered:
            changes.append(SetComponent(MARGIN_IN_SALES, in_sales, self.name))
        if not first and self._last_loss_eq_no_sales is not None:
            loss_eq_open = np.where(~closes & (n > 0), self._last_loss_eq_no_sales, 0.0)
            if loss_eq_open.sum() > 0:
                changes.append(Transfer(LOSS_EQUITY, payer=OWNERS, receiver=loss_eq_open,
                                        amount=float(loss_eq_open.sum()), source=self.name,
                                        sale=True, from_wealth=True))
        if restructured.any():
            changes.append(Scale("risk", np.where(restructured, 1.0 + self.restructuring_risk, 1.0), self.name))
            changes.append(Transfer(FEES, payer=np.where(restructured, fee, 0.0), receiver=WAGE_EARNERS, source=self.name))
        if closes.any():
            changes.append(Dissolve(np.flatnonzero(closes), self.name))
        return changes
