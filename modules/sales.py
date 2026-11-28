"""Module 11: what can be sold.

THE RULE IN PLAIN WORDS

Without this module the model takes it that firms sell all they offer. This module keeps an account of
who buys. Once a year it adds up, for the year just ended, the money that each party had and
what that money bought. The account is kept in money: what firms offer is the wage bill, plus
the earnings they priced for, plus the costs in their prices that they lay out on what other
firms sell.

  1. Wage earners buy with all the money they have: the wage bill, plus the payments they
     received, less the taxes and interest they paid, plus what households borrowed, less what
     they paid back.
  2. An organ of government that a module names as a buyer, such as the armed forces, buys with
     all it received. Money that the government holds buys nothing: it keeps it and uses it
     before it borrows again.
  3. A tax is a rate on income set in law. Each module that taxes sets its rate once, to cover
     what it makes the government pay in its first year, and keeps it. In a slump, when
     fewer people are employed, the tax at that rate falls and what the government pays out
     does not. The core adds up what every module leaves the government short or with to
     spare, and owners lend it what it is short of after it has used what it holds; what they
     lend, they do not spend. When the taxes collect more than the government pays out, it
     repays owners, who do not spend what is repaid, and holds what is left once it owes
     nothing. These are loans in the core's record of transfers, and the debt module adds
     them to the government's debt.
  3a. People out of work. This module has the government pay each person out of work a part of
     the wage (`benefit`), from a tax at one rate on the wage bill and on earnings, set in law
     in the first year in the same way. Their pay is counted with what wage earners have.
  4. Owners lay out on goods what firms pay out to them, kept level against the wage. Firms
     decide two outlays: what they pay out, which moves each year part of the way toward a
     part of what owners earned (`paid_out`), and the equipment of the year's new jobs, which
     they order whatever they have kept. With the capacity module on, a job needs equipment only
     where the firm's plant did not already hold it. Firms also order the plant that goes with
     last year's cost cuts (cost cutting and capacity modules). Owners are paid first. Firms buy
     plant only with what is left after the payout (`plant_waits`), and the jobs whose plant they
     could not buy stay on order. The capacity module counts them again the next year, so plant is counted
     only when it is paid for. With the capacity module on, this is done firm by firm (`by_firm`; see
     FIRM BY FIRM below). What firms keep is not decided. It is worked out at the
     end of the year, as what owners earned less what was paid out to them, and published as a
     result. Owners here are the owners of the firms and every party that receives payments as
     a holder of debt.
  5. Firms buy from firms. A cost in a price that a module marks as laid out on what firms
     sell, such as the outlay on advertising, is collected from buyers and spent in the same
     year. It is on both sides of the account and is never unsold.
  5a. Firms replace worn plant. Each firm's price carries a cost for the plant in use that wears
     out in the year, `replaced` times `job_cost` of the wage for each employee, and firms spend
     it in the same year on what firms sell, as in part 5. Every firm prices for the plant behind
     its jobs at standard use, so the cost is the same for every firm whatever plant stands idle.
     Idle plant is not replaced (capacity module). Owners' income is net of this cost, as it is
     in the national accounts, so the payout and what firms keep do not pay for it.

What is left is unsold. Unsold goods are income to nobody: the wages were paid, so the whole
shortfall falls on owners, and their money income of the year is the priced earnings less the
unsold amount. What they are paid the next year follows that lower income.

Owners then respond, and each response lowers the unsold amount:

  - Each firm's loss is what it offered less what its own buyers spent with it (`by_buyer`; see WHO
    BUYS FROM WHOM). The losses of all firms add up to the unsold amount, as a result and not by a
    rule that shares it out.
  - A firm outside dominant capital takes half of its loss out of its price, where it stays
    until a later rise restores it. It books the other half once, on the next year's earnings.
  - A firm of dominant capital keeps its price and books its whole loss once. It holds back
    production: the top 100 hold back the unsold part of their own goods from the employees they
    would otherwise have. They seek the same number of employees by buying firms.
  - No firm books a loss larger than the earnings it priced for. If its buyers did not even pay
    back its wage bill and its other costs, it keeps the core's allowance for rounding of its
    markup, and its lenders lend it the rest of its loss. The
    account shows this as money that owners lend to firms (`lent_to_firms`), as they lend to
    the government, and not as income below nothing. The failure module adds the loan to the
    firm's debt, and finds the firm with nothing to pay its interest: "produce only if you
    expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12, "Is
    free competition free of power?").

Owners' money is accounted for in full. What owners had, after what they lent the government,
households and firms, is what they bought plus what they saved (`owners_saved`). Owners save
nothing unless wage earners and the government bought every good offered. The reason is that
owners' income is the priced earnings less what was unsold, plus the transfers they received.
In a year when something is unsold, that income equals what owners laid out. In a year when
nothing is unsold, it equals the goods left after wage earners and the government bought. So
owners never hold money that found no goods, and nothing is carried for them into the next
year. When owners and firms plan to lay out more than is left, the part of the plan they could
not carry out is reported (`owners_short`). It is a plan they had no money for, not money.

When nothing is unsold, none of these happens. The module also reports each year whether the
two conditions of accumulation hold: differential capitalization that is not falling, and a
capitalist share of income that is not falling.

WHAT IT RESTS ON

  - "Can Capitalists Afford Recovery?" (2014): "a crisis of accumulation is not a crisis of
    production or consumption, but a crisis of capitalist power", and "for capitalists,
    redistribution is not a means to an end, but the end itself". The two conditions: "The
    first and key condition is non-negative differential accumulation", and "The second
    condition is a steady or rising capital share of income". "A significant violation of one
    or both criteria brings the threat of a major capitalist crisis."
  - Chapter 12, "Business as usual": "When business sabotage becomes excessive, pushing output
    toward the zero mark, the result is recession and low capitalist earnings."
  - Chapter 12, "From price taking to price making": in the Depression "competitive industries
    saw massive declines in their market prices, but only moderate drops in their output and
    employment", while in concentrated industries "prices declined slightly, while production
    and payroll collapsed".
  - The same paper, "Fiscal policy", on the slump after 2008: "policymakers have let budget
    deficits skyrocket", in an intervention "based mostly on tax cuts and automatic
    stabilizers". It "was hastily reversed", and the reason given was "the public debt".
  - Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015): "the government comes
    to finance its expenditures, on interest and everything else, by borrowing from the rich,
    instead of taxing them". His book "Public Debt, Inequality, and Power" (2016), chapter 4,
    "Fiscal Conflict": "gradual increases in government spending" are "difficult to reverse".
  - Chapter 14, Proposition 3, on the threat of excess capacity: "Mergers and acquisitions
    alleviate the problem whereas greenfield aggravates it." Chapter 15: "the large
    accumulators have learned to 'manage' this stagnation for their own ends".

WHOSE ARGUMENT THE ACCOUNT IS

The argument that goods stay unsold because owners do not spend their income belongs to
Michal Kalecki and to Paul Baran and Paul Sweezy. Nitzan and Bichler report it (chapter 4,
"Realization and institutionalized waste"; the 2014 paper, "Underconsumption") and do not
adopt it. The paper says that workers "spend most if not all of that income on consumption"
and that capitalists "save most of it", and that its Figure 11 "certainly seems consistent"
with the argument. It then asks what a crisis is, and answers with the two conditions above.

WHAT IS ADDED

The book gives no account of how much can be sold. Everything here is an addition: the account
itself; that owners lay out all they are paid; that the equipment of a new
job is bought on top of it; how buyers spread across industries and firms (WHO BUYS FROM WHOM), or, with
that rule off, that the shortfall falls on firms by one measure of standing alone, whether they are of
dominant capital; how far small sellers cut prices; that dominant capital
cuts its hiring by the unsold part and buys firms in place of the jobs; and the number of
years over which the two conditions are judged; and that a payment to people out of work is a
fixed part of the wage, paid by a tax at a rate set once.

FIVE FIGURES FROM THE NATIONAL ACCOUNTS

Neither the book nor the papers give the five figures the account needs, so they are measured
from the national accounts of the United States for 1947 to 2019 (Bureau of Economic Analysis).

  - `paid_out`, 0.75, and `payout_follows`, 0.5. What firms paid out (corporate profit before
    tax plus net interest, which is the capitalist income of the book's Figure 12.2, less the
    net saving of domestic business), as a part of private wages, set against its own value a
    year before and the income of a year before, 1948 to 2019: it kept 0.49 of its earlier
    value, give or take 0.12, and in the long run paid out 0.75 of the income (0.73 in 1948 to
    1979, 0.77 in 1980 to 2019). With firms' net investment of the year before added to the
    fit, 1961 to 2019, the payout moves by 0.02 for each unit built: firms do not pay out less
    in order to build. What firms kept, 0.25 of owners' income in the same accounts (0.20 to
    0.29 in half of the years), is the result that this module publishes as `kept_part`, and
    a test of the account, not a setting. In the accounts it is what others spent beyond what
    they received: firms' keeping less their building moved with the government's borrowing
    (correlation 0.75 from year to year). The figures leave out what owners save out of the
    income paid to them, which the accounts do not separate from the saving of wage earners.
  - `job_cost`, 1.6. The net stock of private nonresidential fixed assets at current cost, as
    years of national income less corporate profit and net interest (Bureau of Economic
    Analysis, 1951 to 2019): median 1.62, half of the years between 1.46 and 1.74
    (data/private_investment.csv and data/capitalist_share.csv). The model has two incomes:
    owners' earnings and the wage bill. Its capitalist share is set beside profit and interest
    as a part of national income, so its wage bill stands for all the rest of national income.
    Plant is measured against the same income. Against private wages alone, which were 0.45 of
    national income, the same stock was 3.0 years.
  - `replaced`, 0.08. The depreciation of private nonresidential fixed assets at current cost,
    divided by the net stock at the end of the year before (Bureau of Economic Analysis, fixed
    assets, 1951 to 2019): median 0.081. With `job_cost`, firms replace 0.13 of the wage bill a
    year. In the record depreciation was 0.13 of national income less profit and interest (0.10
    to 0.14 in half of the years), and private nonresidential investment 0.17 (0.15 to 0.19), of
    which 0.045 was net (data/private_investment.csv). The record's gross investment did not move with hiring: a fit
    on the growth of private employment explains none of its variation, while net investment
    stayed above nothing in all 13 years in which employment fell. Chapter 12, "In sum": owners
    price "toward earning a target rate of return at some standard capacity utilization", so the
    cost is priced at standard use. Chapter 11, "Summing up": "'Material capital' is backward
    looking. It is a stock of past, ploughed-back earnings corrected for depreciation." That the
    whole of the cost is spent in the same year is our own reading of the record's net
    investment that never fell below nothing. With 0, nothing is replaced and the run is the run
    without this part.
  - `benefit`, 0.13. Unemployment insurance paid for each person out of work, as a part of
    the wages and salaries for each employee, 1960 to 2019 (Bureau of Economic Analysis and
    the unemployment rate): the median year 0.127, half of the years between 0.10 and 0.15,
    0.16 before 1984 and 0.11 after it. The 2014 paper names these "automatic stabilizers". In
    terms of power: what wage earners won as a claim on the government for those the firms
    do not employ, which shrank as their organisation weakened after 1980.

WHAT GOES SHORT FIRST

When owners and firms plan to lay out more than owners have, the plant waits and the payout does
not (`plant_waits`, on).

  - Brav, Graham, Harvey and Michaely, "Payout policy in the 21st century" (NBER working paper
    9657, 2003; Journal of Financial Economics, 2005), a survey of 384 financial executives:
    "With dividends, managers would consider raising external capital or delaying investment so
    that they can maintain their (inflexible) level of dividends per share". Their summary table:
    "First maintain historic dividend level, then make incremental investment decisions". The
    survey finds repurchases of shares flexible. The payout here comes from the national
    accounts, which count dividends and interest, not repurchases.
  - The national accounts agree. The fit for `paid_out` above finds that the payout moves by
    0.02 for each unit built.
  - In the model owners cannot raise money from outside. The money they lack was spent on goods
    that others bought, so the plant waits.

In terms of power: owners take their income first, and building for industry waits. With the
setting off, all that owners and firms buy counts as building, and plant is counted for every new
job, paid for or not.

FIRM BY FIRM

With the capacity module on, each firm pays out, keeps and buys plant for itself (`by_firm`, on).
The totals of the account do not change: owners pay out, then buy plant with what is left. What
changes is which firms pay out and which firms' plant is bought.

  - Each firm's payout moves each year half of the way toward three quarters of its own income, as
    the payout of all owners does above. A new firm starts with none. Holders of debt pay out of the
    interest they receive in the same way.
  - A firm whose order of plant is larger than its income of last year (`pays_below`) pays only
    `growing_pays` of its usual payout. Fama and French ("Disappearing dividends", Journal of
    Financial Economics, 2001, figure 6) split listed US firms the same way, by whether investment
    is larger than earnings. Among firms with investment larger than earnings, 68.6 per cent paid a
    dividend in 1978 and 15.6 per cent in 1998; among the others, 68.4 and 32.4 per cent. Such a
    firm was as likely to pay in 1978 and half as likely in 1998. `growing_pays`, 0.74, is the mean
    of those two ratios, 1.00 and 0.48. The source counts firms that pay at all; the model reads it
    as the part of the usual payout paid, which is the same thing added up over many firms. The
    split at 1 is theirs.
  - A firm buys its plant first with what it kept of its own income. Owners lent the government
    part of what they kept, so each firm has that part less. Lenders lend what firms and holders kept
    and did not build with to the firms whose plant is still unpaid, in proportion to what each
    lacks. Of this money from others `debt_part`, 0.54, is lent and the rest is owners' money put in.
    0.54 is the part of their first year's money that US firms founded in 2004 owed as debt of every
    kind (Kauffman Firm Survey: Robb and Robinson, "The capital structure decisions of new firms",
    Review of Financial Studies, 2014; working paper 2010, table 4: outside debt 43.9, inside debt 5.8
    and owners' personal debt 4.6 per cent). The source counts the owners' own personal loans as debt;
    the model puts all of it on the firm. The failure module adds the part lent to the firm's debt.
  - What is left unpaid of each firm's order stays on order for that firm (capacity module).

Brav, Graham, Harvey and Michaely surveyed firms that already pay dividends, all in the top fifth of
listed firms by sales. Fama and French find that "Larger firms and more profitable firms are more
likely to pay dividends. Dividends are less likely for firms with more investments", and that firms
that have never paid have "investment outlays ... much larger than their earnings". The model does
not make size count apart from income, because the study covers listed firms only. The book says
nothing on how firms pay for plant. With `by_firm` off, all firms are one: every firm pays out, and
the plant of all firms shares what is left, with no loan recorded.

WHO BUYS FROM WHOM

With `by_buyer` on, each firm's sales come from what buyers spent with it. Four buyers spend: consumers
(wage earners and owners out of what they are paid), buyers of plant (new plant and the plant
replaced), the government, and firms for their other outlays, such as advertising.

  1. Each industry sells to these buyers in its own mix. The mix comes from the input-output use tables
     of the United States, 1997 to 2019 (Bureau of Economic Analysis, summary tables before
     redefinitions, at producers' prices; data/final_uses_by_industry.csv). Consumers are personal
     consumption and housebuilding. Plant is nonresidential private fixed investment. The government is
     what general government buys from firms, which is its intermediate inputs and its investment.
     Exports, imports, inventories and the government's own output are left out. Of these purchases,
     consumers made 0.75, buyers of plant 0.15 and the government 0.10. The model's 400 industries
     are given the 66 commodities in proportion to what was bought of each. So 11 per cent of the
     industries sell mostly plant, such as machinery and computer services, and 28 per cent, such as
     housing, hospitals and food, sell only or almost only to consumers.
  2. Each buyer spends on each industry in proportion to what the industry offers, weighted by the
     industry's part of that buyer's purchases. Firms' other outlays are spread by what each industry
     offers.
  3. Within an industry, buyers move away from a firm whose price rose over the year against its
     industry's. A firm's part of its industry's buyers is what it offers times its price against the
     industry, to the power minus `switching`. The industry's price is the mean of its firms' prices
     in logarithms, weighted by what they offer, so a firm that holds much of its industry moves that
     price with its own and loses fewer buyers. A firm founded in the year keeps its industry's price.
  4. Some organs of government name the firms they buy from (`named`). The armed forces buy from the
     firms that hold military orders (force module). The organs that buy services taken over buy from
     the firms that took them over (privatisation module). Each organ spends what it received with
     those firms, in proportion to what the module recorded for each. The rest of what the government
     buys, such as spending in a slump, goes by the government's mix of industries.
  5. No firm sells more than it offers. Buyers who find a firm sold out buy from the other firms of
     its industry, in proportion to what each still has, and then from firms of other industries in
     the same way. So all firms' sales add up to what buyers spent. This step is an addition.

`switching`, 3.9, is the median elasticity of substitution between firms that Hottman, Redding and
Weinstein estimate from US scanner data on consumer goods ("Quantifying the sources of firm
heterogeneity", NBER working paper 20436, 2014; Quarterly Journal of Economics, 2016): "We estimate
substantially higher elasticities of substitution between varieties within firms than between firms
(median elasticities of 6.9 and 3.9 respectively)". The estimate comes from changes in prices and
sales over time, as the rule uses it. A 1 per cent rise of a firm's price against its rivals then
takes 2.9 per cent off its sales in money. They also find that "total firm appeal accounts for almost
all of firm size differences", so buyers stay with a firm whose price does not move: here a firm keeps
its part of its industry's buyers in proportion to what it offers. The estimate covers consumer goods
only; the model uses it in every industry.

In terms of power: a firm's hold on its buyers is its place among the buyers' purchases, and a small
firm that cuts its price takes buyers from a large firm that keeps its own. Chapter 12, "From price
taking to price making": in the Depression "competitive industries saw massive declines in their
market prices, but only moderate drops in their output and employment", while in concentrated
industries "prices declined slightly, while production and payroll collapsed".

Two figures are compared with data and not fed in. Crouzet and Mehrotra (American Economic Review,
2020), from US manufacturing 1977 to 2014: "a 1 percent drop in GDP is associated with a 2.5 percent
drop in sales at the top 1 percent of firms and a 3.1 percent drop in sales in the bottom 99 percent",
a ratio of 0.81. In the default run from 30,000 firms (seeds 0 to 5, the last 20 years), the growth
of the top 1 per cent's sales moves by 0.81 to 0.86 times as much as the rest's with the growth of all
sales (`sales_growth_top_percent`, `sales_growth_rest`). From 300,000 firms it is 0.87 and 1.10. Amaral and others ("Scaling behavior in
economics: I. Empirical results for company growth", 1997) find in all publicly traded US
manufacturing firms, 1974 to 1993, that the spread of one-year sales growth falls with size, as size
to the power minus 0.20. In the model the spread is 0.02 to 0.04 at every size
(`sales_growth_spread`): firms' sales move much less than in the data, and no less in large firms.

With `by_buyer` off, the unsold amount is shared out by the rule below.

WHO BEARS A SHORTFALL WITH `by_buyer` OFF

Within one industry the book says little. Nitzan's thesis (1992, chapter 8, "Inflationary
restructuring: why?") reports the dual-economy finding that firms in the "big economy" enjoyed
higher returns and that "their performance in terms of key financial indicators was much more
stable and far less risky". The figure is from outside the tradition: Crouzet and Mehrotra
(American Economic Review, 2020), from the Quarterly Financial Report of United States
manufacturing, 1977 to 2014. They find that "a 1 percent drop in GDP is associated with a 2.5
percent drop in sales at the top 1 percent of firms and a 3.1 percent drop in sales in the bottom
99 percent", that the difference holds with industry controls, and that it is "concentrated at the
very top of the distribution", with no measurable difference within the bottom 99 per cent.
`top_sensitivity`, 0.81, is 2.5 ÷ 3.1; one standard error of their difference gives 0.74 to 0.87. In
terms of power: the largest firms hold their buyers, and the others bear more of what goes unsold.
A top 100 of 30,000 to 300,000 firms is the top 0.03 to 0.3 per cent, at the top of their scale.

With the first three figures, the account is the one the paper reports from Kalecki
and from Baran and Sweezy: the part of owners' income that is not paid out and not built with
buys nothing, and that much stays unsold. Setting `paid_out` and `payout_follows` to 1 gives
the other reading, in which owners as a class lay out all they receive a year late.

WHAT IS LEFT OUT

The record shows the rate of tax falling a little in a slump, through taxes on income that rise
faster than income and through cuts. Here a rate set in law does not fall. Only the holders of
the debt (the debt module) move what is collected.

Money paid for firms that are bought, and money that dominant capital pays for public
services, pass from owners to owners (the government retires debt with it), so they buy no
goods and take none away. Two costs in prices are not payments to anybody and are left out:
the difference that cost cutting makes to a firm's costs, which is a saving or a lag against
the wage, and this module's own entry for goods left unsold. The part of the gain from burdens
off the books (another module) that falls on later years is an entry in a firm's accounts
and not money, so owners cannot spend it. The services of public employees are not sold, so
they are not among the goods offered; their pay is counted with what wage earners have.
"""
import csv
from pathlib import Path
import numpy as np
from core import (ScaleComponent, SetComponent, SetAttribute, Publish, Transfer, top_positions, lend_to_government,
                  WAGE_EARNERS, GOVERNMENT, ROUNDING)
from modules.capacity import plant_held, cuts_held, cuts_ordered

# What consumers, buyers of plant and the government bought of each private commodity, in the United States,
# 1997 to 2019 (Bureau of Economic Analysis, input-output use tables). See "WHO BUYS FROM WHOM".
FINAL_USES = Path(__file__).resolve().parent.parent / "data" / "final_uses_by_industry.csv"


def buyer_mix(industries):
    """Each industry's part of what consumers, buyers of plant and the government buy, as three numbers for each
    industry that add up to 1. The model's industries are given the commodities of the use tables in proportion
    to what was bought of each: a commodity that took a tenth of all these purchases is the commodity of a tenth
    of the industries. The order of industries is the order of the file, so the mix is the same in every run."""
    with open(FINAL_USES, newline="", encoding="utf-8") as f:
        rows = [(float(r["consumption"]), float(r["plant"]), float(r["government"])) for r in csv.DictReader(f)]
    mix = np.array(rows)
    size = mix.sum(axis=1)
    ends = np.cumsum(size) / size.sum()
    which = np.minimum(np.searchsorted(ends, (np.arange(industries) + 0.5) / industries), len(rows) - 1)
    return mix[which] / size[which, None]

# The part of a firm's markup given up by cutting its price for want of sales, as far as no later
# rise has restored it. A later rise of the firm's markup, from any rule, restores this component
# first (see Model._net in core.py). It stacks.
PRICE_CUT = "unsold goods"

# The part of its priced earnings that a firm receives this year, after the loss it books for the
# goods left unsold the year before. A level: the module sets it afresh every year, and it is 1 when
# everything was sold. It multiplies the markup. It is the only member of an overlap group of its
# own, so the core does not cancel it against other gains and losses. The sabotage module divides
# it out again, because its rule works on the markup that firms price for.
SHORTFALL = "sales shortfall"

# A cost component: what the firm laid out on the goods it did not sell, for each employee and
# counted in wages. It equals what the shortfall takes from the markup, so the price does not move.
CARRIED = "unsold goods carried"

# A cost component bought from firms: the plant that wears out in a year and that firms replace, for each
# employee and counted in wages. Every firm prices for the plant behind its jobs at standard use, so it is
# the same for every firm: `replaced` times `job_cost`. Firms spend it in the same year on what firms sell.
REPLACED = "replacement of plant"

BENEFIT_TAX = "tax for pay to people out of work"      # this module's income component; the core sets it
BENEFIT_EARNINGS = "tax on earnings for pay to people out of work"
BENEFIT_WAGES = "tax on wages for pay to people out of work"
BENEFIT = "pay to people out of work"
BENEFIT_LENT = "lent to the government for pay to people out of work"   # below 0 in a year, repaid by it

# An attribute: what lenders lent each firm last year to cover a loss beyond the earnings it priced
# for, in money. It is above 0 only in a year in which buyers did not even pay back the wage bill.
# The failure module adds it to the firm's debt.
UNCOVERED = "lent for a loss beyond earnings"

# Attributes for the account firm by firm (`by_firm`, with the capacity module on):
PAYOUT = "payout"                       # what the firm pays out to its owners in a year when it pays, in years of the wage
PLANT_LENT = "lent for plant"           # what lenders lent the firm last year for plant it could not pay for itself, in money;
                                        # the failure module adds it to the firm's debt
# The jobs of each firm's order, and the plant for cuts, that nobody paid for: these stay on order (capacity module).
from modules.capacity import UNPAID, UNPAID_CUTS     # noqa: E402
PARTS = (PAYOUT, UNPAID, UNPAID_CUTS)   # the attributes that a part of a firm takes with it when it is sold

# Attributes for sales firm by firm (`by_buyer`):
LAST_PRICE = "price last year"          # the price of one employee's output a year before; 0 for a firm with no year behind it
LAST_SALES = "sales last year"          # what the firm sold the year before, in money; a buyer adds what its targets sold


class Sales:
    name = "sales"
    reads = ("jobs_created", "party_flows", "transfers", "capital_share", "unemployment")
    supplies = ("unsold", "sold_part", "sales_cut", "bought_not_built", "sales_account", "kept_part",
                "deficit_part", "benefit_paid", "accumulation_differential", "accumulation_share", "crisis_of_capital",
                "plant_unpaid", "payers_part", "plant_lent_part", "sales_growth_top_percent", "sales_growth_rest",
                "sales_growth_spread")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "unsold": ("Unsold part", "share", "Part of the value that firms offered last year that nobody bought."),
        "sold_part": ("Priced earnings received", "share", "Part of the earnings that firms priced for last year that owners received."),
        "sales_cut": ("Hiring held back for unsold goods", "rate", "Fall in the hiring rate of the top 100 firms because goods were unsold."),
        "bought_not_built": ("Buying in place of building", "rate", "Employees that a top 100 firm seeks by buying firms in place of jobs it held back, as a part of its own."),
        "kept_part": ("Kept by firms", "share", "What owners earned last year less what firms paid out to them, as a part of the earnings that firms priced for."),
        "deficit_part": ("Government borrowing", "share", "What owners lent the government last year, less what it repaid them, as a part of the wages and priced earnings of the year."),
        "benefit_paid": ("Pay to people out of work", "share", "What the government pays people out of work this year, as a part of the wage bill."),
        "accumulation_differential": ("Differential accumulation holds", "index", "1 if differential capitalization has not fallen over the years judged, 0 if it has."),
        "accumulation_share": ("Capitalist share holds", "index", "1 if the capitalist share of income has not fallen over the years judged, 0 if it has."),
        "crisis_of_capital": ("Crisis for capital", "index", "1 if either condition of accumulation fails, 0 if both hold."),
        "plant_unpaid": ("Plant not paid for", "share", "Part of the plant that firms ordered last year that owners had no money for. It stays on order."),
        "payers_part": ("Firms paying in full", "share", "Part of all firms that paid their usual payout in full last year. A firm whose order of plant was larger than its income paid less."),
        "plant_lent_part": ("Plant bought with others' money", "share", "Part of the plant that firms bought last year with money that lenders lent them or owners put in, beyond what each firm kept."),
        "sales_growth_top_percent": ("Sales growth of the largest firms", "rate", "Growth of what the largest 1 per cent of firms by last year's sales sold, from the year before to last year."),
        "sales_growth_rest": ("Sales growth of the other firms", "rate", "Growth of what the other 99 per cent of firms sold, from the year before to last year. Firms founded in the year are left out."),
        "sales_growth_spread": ("Spread of firms' sales growth", "rate", "Standard deviation, across firms, of the logarithm of each firm's sales against its sales the year before."),
    }

    def __init__(self, job_cost=1.6, price_give=0.5, held_back=1.0, buy_instead=1.0, paid_out=0.75,
                 payout_follows=0.5, benefit=0.13, judged_over=5, significant=0.01, top=100, top_sensitivity=0.81,
                 replaced=0.08, plant_waits=True, by_firm=True, pays_below=1.0, growing_pays=0.74, debt_part=0.54,
                 by_buyer=True, switching=3.9, named=True):
        self.by_buyer = by_buyer        # each firm's sales come from what each buyer spends in its industry (see WHO BUYS FROM WHOM);
                                        # False: the unsold amount is shared out by `top_sensitivity`
        self.named = named              # an organ of government that names the firms it buys from buys from them (with by_buyer);
                                        # False: it buys by the government's mix of industries
        self.switching = switching      # how buyers move between firms of an industry when one firm's price changes against
                                        # the others' (Hottman, Redding and Weinstein 2016: elasticity of substitution between firms)
        self.mix = None                 # each industry's part of what each buyer buys (buyer_mix)
        self.sold = None                # this year's sales firm by firm, from reckon to propose
        self.job_cost = job_cost        # money spent on equipment for each new job, in years of the wage
        self.plant_waits = plant_waits  # firms keep their payout and delay the plant that owners have no money for (Brav, Graham, Harvey and Michaely 2005)
        self.by_firm = by_firm          # each firm pays out, keeps and buys plant for itself (needs the capacity module); False: all firms as one
        self.pays_below = pays_below    # a firm pays its usual payout in full while its order of plant is at most this many times its income (Fama and French 2001)
        self.growing_pays = growing_pays  # the part of its usual payout that a firm pays when its order is larger (Fama and French 2001, 1978 and 1998)
        self.debt_part = debt_part      # part of the money that others put into a firm's plant that is lent to it (Kauffman Firm Survey, Robb and Robinson 2010)
        self.payout_holders = None      # what holders of debt are paid out of the interest they receive, in years of the wage (by_firm)
        self.firm = None                # this year's account firm by firm, from reckon to propose
        self.replaced = replaced        # part of the plant in use that wears out in a year and is replaced (fixed assets of the United States)
        self.price_give = price_give    # part of its shortfall that a price-cutting seller takes out of its markup within a year
        self.held_back = held_back      # fall in the hiring rate of a firm of dominant capital per unit of the unsold part
        self.buy_instead = buy_instead  # employees that such a firm seeks by purchase for each job it holds back
        self.paid_out = paid_out        # part of owners' money income that firms pay out to them in the long run
        self.benefit = benefit          # pay to each person out of work, as a part of the wage (unemployment insurance, 1960 to 2019)
        self.benefit_rate = None        # the rate of tax on earnings for that pay, set in law in the first year and then moved only as the debt module orders
        self.benefit_wage_rate = None   # the rate on wages: the same when set, then moved as the debt module orders
        self.judged_over = judged_over  # years over which each condition of accumulation is judged
        self.significant = significant  # a fall smaller than this part of the level counts as steady
        self.top = top
        self.top_sensitivity = top_sensitivity  # fall of a dominant firm's sales, in logarithms, for each unit of the fall of the others' (Crouzet and Mehrotra 2020)
        self.payout_follows = payout_follows   # part of the gap between what owners are paid and the paid-out part of the last income that closes in a year
        self.payout = None              # what owners are paid and lay out in a year, in years of the wage
        self.carried = {WAGE_EARNERS: 0.0, GOVERNMENT: 0.0}   # money that found no goods to buy last year
        self.dk, self.share = [], []    # differential capitalization and the capitalist share, year by year
        self.account = {}               # the last account, in money

    def register(self, L):
        L.add_attribute(UNCOVERED, 0.0, 0.0, adds=True, owner=self.name)
        if self.by_buyer:
            # A buyer keeps its own price of last year and adds the sales of the firms it buys.
            L.add_attribute(LAST_PRICE, 0.0, 0.0, owner=self.name)
            L.add_attribute(LAST_SALES, 0.0, 0.0, adds=True, owner=self.name)
            self.mix = buyer_mix(L.sector_of.size)
        if self.by_firm:
            # A buyer pays out what both firms paid, owes both loans and has both orders. A new firm pays nothing
            # until its payout has grown toward the paid-out part of its income.
            for name in (PAYOUT, PLANT_LENT, UNPAID, UNPAID_CUTS):
                L.add_attribute(name, 0.0, 0.0, adds=True, owner=self.name)
        # Registered before any module starts, so that every module's first reading of prices includes it.
        each = self.replaced * self.job_cost
        L.add_component(REPLACED, self.name, kind="cost", values=each, default=each, bought_from_firms=True)

    def start(self, L):
        L.add_component(PRICE_CUT, self.name)
        L.add_component(SHORTFALL, self.name, group=SHORTFALL, unpriced=True)
        L.add_component(CARRIED, self.name, kind="cost")
        L.add_component(BENEFIT_TAX, self.name, kind="income", transfers=True)
        return {"unsold": 0.0, "sold_part": 1.0, "sales_cut": 0.0, "bought_not_built": 0.0, "sales_account": {}, "kept_part": 0.0,
                "deficit_part": 0.0, "benefit_paid": 0.0, "accumulation_differential": 1.0, "accumulation_share": 1.0, "crisis_of_capital": 0.0,
                "plant_unpaid": 0.0, "payers_part": 1.0, "plant_lent_part": 0.0, "sales_growth_top_percent": 0.0,
                "sales_growth_rest": 0.0, "sales_growth_spread": 0.0}

    def reckon(self, L, asked):
        """The account of the year just ended, in money. Returns it as a dictionary."""
        A = L.accounts
        wage, n = L.shared["wage"], L.n
        wages = float(L.wage_bill())
        priced = float((n * wage * asked).sum())          # the earnings that the firms priced for
        outlays = float((n * wage * L.outlays_on_firms()).sum())      # costs in prices that firms lay out on what firms sell
        goods = wages + priced                            # what is offered to wage earners, the government and owners
        offered = goods + outlays
        if self.payout is None:                           # a run starts with everything sold: owners lay out what the opening prices ask
            self.payout = priced / wage

        flows = A.get("party_flows", {})
        net = {p: f["received"] - f["paid"] for p, f in flows.items()}
        organs = sum(flows[p]["received"] for p in sorted(flows) if p in L.buyers)     # parties that spend all they receive
        holders = sum(flows[p]["received"] for p in sorted(flows)
                      if p not in (WAGE_EARNERS, GOVERNMENT) and p not in L.buyers)
        # What firms received less what they paid, from the core's record of transfers. A firm that closed in the
        # year took no part in them, so this is also the total of the firms' components that record them.
        record = A.get("transfers", {})
        to_firms = sum(record[label].get("to_firms", 0.0) for label in sorted(record))
        lent, repaid = float(A.get("household_debt_lent", 0.0)), float(A.get("household_debt_repaid", 0.0))

        # What owners lent the government in the year, less what it repaid them (loans in the record of transfers).
        # It is part of what the government received, and owners do not spend it.
        borrowed = sum(row.get("lent_to_government", 0.0) for row in A.get("transfers", {}).values())

        # What each party had to spend.
        has_wages = (max(wages + net.get(WAGE_EARNERS, 0.0) + lent - repaid, 0.0)
                     + self.carried[WAGE_EARNERS])
        # The government buys through the organs that a module names as buyers. What it collects and does not
        # pay out it holds, and uses before it borrows: money held buys nothing.
        has_government = organs + self.carried[GOVERNMENT]
        # The equipment of the jobs that firms added last year. With the capacity module on, only the jobs that
        # plant did not already hold need equipment: people taken back on into idle plant need none.
        # A job whose plant owners had no money for last year is still on order (capacity module).
        held = plant_held(L)
        added = float(A.get("jobs_created", 0.0)) if held is None else float(np.maximum(n - held, 0.0).sum())
        # The plant for last year's cost cuts, and the part of it still on order, in jobs of standard plant.
        cuts = cuts_ordered(L)
        for_cuts = 0.0 if cuts is None else float(cuts.sum())
        ordered = building = self.job_cost * wage * (added + for_cuts)
        # The plant replaced, which firms priced for and bought from firms. Net building, as the national accounts
        # count it, is all building less the wear of all plant: idle plant wears out too and is not replaced.
        replacement = float((n * wage * L.components.get(REPLACED, 0.0)).sum())
        idle = 0.0 if held is None else float(np.maximum(held - n, 0.0).sum())
        # What is paid out is below nothing after a year in which owners lost more than they earned: they
        # then pay money into the firms to meet the wages that sales did not pay back, and buy no goods.
        outlay = max(self.payout, 0.0) * wage
        self.firm = None
        if self.by_firm and held is not None:
            # Firm by firm: each firm's order, and what it pays out. A firm pays its usual payout in full while its
            # order of plant is at most `pays_below` times its income of last year; otherwise it pays the part
            # `growing_pays` of it. Holders of debt pay out of the interest they receive as owners do.
            jobs = np.maximum(n - held, 0.0)
            cut_jobs = np.zeros(len(L)) if cuts is None else cuts
            order = self.job_cost * wage * (jobs + cut_jobs)
            usual = np.maximum(L.extra[PAYOUT], 0.0) if self.payout_holders is not None else n * asked
            if self.payout_holders is None:
                self.payout_holders = 0.0
            pays = order <= self.pays_below * np.maximum(L.earnings(), 0.0)
            paid = np.where(pays, 1.0, self.growing_pays) * usual * wage
            outlay = float(paid.sum()) + max(self.payout_holders, 0.0) * wage
            self.firm = {"jobs": jobs, "cut_jobs": cut_jobs, "order": order, "usual": usual, "paid": paid, "pays": pays}

        # What each bought. Wage earners and the government spend all they have. If that is more than
        # everything offered, each buys in proportion and keeps the rest of its money for next year.
        first = has_wages + has_government
        part = min(1.0, goods / first) if first > 0 else 1.0
        by_wages, by_government = has_wages * part, has_government * part
        self.carried = {WAGE_EARNERS: has_wages - by_wages, GOVERNMENT: has_government - by_government}
        rest = max(goods - by_wages - by_government, 0.0)
        by_owners = min(outlay + building, rest)
        unsold = rest - by_owners
        if unsold < 1e-12 * offered:                      # a rounding error is not unsold goods
            by_owners, unsold = rest, 0.0
        if self.firm is not None:                         # what owners had left for plant after the payout
            self.firm["money"] = max(rest - min(outlay, rest), 0.0)
        if self.plant_waits:
            # Firms keep their payout and delay building: what owners had no money for is plant not bought,
            # and its jobs stay on order for next year.
            building = min(building, max(by_owners - min(outlay, by_owners), 0.0))
        # Plant bought for cuts wears out too and is not replaced (capacity module).
        cut_plant = cuts_held(L)
        worn = idle + (0.0 if cut_plant is None else float(cut_plant.sum()))
        net_building = building - self.replaced * self.job_cost * wage * worn
        # The part of the unsold goods beyond what firms can book as a loss: their lenders lend it to them.
        if self.by_buyer:
            # Firm by firm: what each firm sold, and the part of its loss beyond the earnings it priced for.
            plant = min(building, by_owners)
            # An organ that names the firms it buys from spends with them what it received, in the part it bought.
            # The rest of what the government bought goes by its mix of industries.
            named = []
            if self.named:
                for p in sorted(flows):
                    attribute = L.orders.get(p) if p in L.buyers else None
                    weight = np.maximum(L.extra[attribute], 0.0) if attribute in L.extra else None
                    if weight is not None and weight.sum() > 0 and flows[p]["received"] > 0:
                        named.append((flows[p]["received"] * part, weight / weight.sum()))
            on_named = sum(amount for amount, _ in named)
            spent = {"consumption": by_wages + by_owners - plant, "plant": plant + replacement,
                     "government": max(by_government - on_named, 0.0), "firms": outlays - replacement, "named": named}
            self.sold = self.sell(L, asked, spent, unsold)
            beyond = float(self.sold["beyond"].sum())
        else:
            beyond = max(unsold - (1.0 - ROUNDING) * priced, 0.0)
        income = priced - unsold + beyond + to_firms + holders     # owners' money income of the year
        had = income - borrowed + repaid - lent - beyond  # what owners had, after what they lent and were repaid
        # What is paid out to owners moves part of the way toward the paid-out part of the year's income.
        # What firms kept is the result: what owners earned less what was paid out to them.
        self.payout += self.payout_follows * (self.paid_out * income / wage - self.payout)
        return {"offered": offered, "wages": wages, "priced_earnings": priced,
                "bought_by_wage_earners": by_wages, "bought_by_government": by_government,
                "bought_by_owners": by_owners, "bought_by_firms": outlays, "unsold": unsold,
                "wage_earners_had": has_wages, "government_had": has_government,
                "owners_had": had, "owners_income": income, "owners_saved": had - by_owners,
                "owners_short": max(outlay + ordered - by_owners, 0.0), "lent_to_firms": beyond,
                "owners_outlay": outlay, "kept": income - outlay, "building": building, "building_ordered": ordered,
                "building_for_cuts": self.job_cost * wage * for_cuts,
                "replacement": replacement,
                "net_building": net_building, "lent": lent, "repaid": repaid,
                "borrowed_by_government": borrowed, "to_firms": to_firms,
                "kept_for_next_year": self.carried[WAGE_EARNERS] + self.carried[GOVERNMENT]}

    def sell(self, L, asked, spent, unsold):
        """What each firm sold in the year just ended, from what each buyer spent (see WHO BUYS FROM WHOM).

        `spent` holds what consumers, buyers of plant, the government and firms (for their other outlays) spent in
        all, in money. Each buyer spends on each industry in proportion to what the industry offers, weighted by
        the industry's part of that buyer's purchases (buyer_mix); firms' other outlays are spread by what each
        industry offers. Within an industry, a firm whose price rose against its industry over the year loses
        buyers to the others: its part is what it offers times its price against the industry's, to the power
        minus `switching`. No firm sells more than it offers. Buyers who find a firm sold out buy from the others of
        its industry, in proportion to what each still has, and then from firms of other industries in the same way.
        So all firms' sales add up to what buyers spent."""
        wage, n, k, ind = L.shared["wage"], L.n, L.sector_of.size, L.ind
        if self.mix is None or len(self.mix) != k:
            self.mix = buyer_mix(k)
        offered = n * wage * (L.own_pay() + asked + L.outlays_on_firms())
        priced = n * wage * asked
        # Each firm's price against its industry's, as a change over the year. The industry's change is the mean of
        # its firms' changes in logarithms, weighted by what they offer. A firm with no year behind it is at 1.
        last = L.extra.get(LAST_PRICE, np.zeros(len(L)))
        seen = last > 0
        log_change = np.log(np.where(seen, L.p / np.where(seen, last, 1.0), 1.0))
        weight = offered * seen
        mean = np.bincount(ind, weight * log_change, k) / np.maximum(np.bincount(ind, weight, k), 1e-300)
        against = np.where(seen, np.exp(log_change - mean[ind]), 1.0)
        if unsold <= 0:
            sold = offered.copy()
        else:
            G = np.bincount(ind, offered, k)
            on_industry = spent["firms"] * G / G.sum()
            for col, buyer in enumerate(("consumption", "plant", "government")):
                w = self.mix[:, col] * G
                on_industry = on_industry + spent[buyer] * (w / w.sum() if w.sum() > 0 else G / G.sum())
            w = offered * against ** (-self.switching)
            W = np.bincount(ind, w, k)
            has = W[ind] > 0
            demand = np.where(has, on_industry[ind] * w / np.where(has, W[ind], 1.0), 0.0)
            for amount, part in spent.get("named", ()):  # organs that buy from the firms they name
                demand = demand + amount * part
            sold = np.minimum(demand, offered)
            excess = np.bincount(ind, demand - sold, k) + np.where(W > 0, 0.0, on_industry)
            room = offered - sold
            R = np.bincount(ind, room, k)
            inside = np.minimum(excess, R)
            filled = R[ind] > 0
            sold = sold + np.where(filled, room * inside[ind] / np.where(filled, R[ind], 1.0), 0.0)
            left, room = float((excess - inside).sum()), offered - sold
            if left > 0 and room.sum() > 0:
                sold = sold + room * min(1.0, left / room.sum())
        loss = np.maximum(offered - sold, 0.0)
        # No firm books a loss larger than the earnings it priced for: its lenders lend it the rest.
        limit = (1.0 - ROUNDING) * np.maximum(priced, 0.0)
        beyond = np.maximum(loss - limit, 0.0)
        lost = np.where(priced > 0, np.minimum(loss, limit) / np.where(priced > 0, priced, 1.0), 0.0)
        return {"offered": offered, "sold": sold, "loss": loss, "lost": lost, "beyond": beyond, "against": against}

    def growth(self, L, sold):
        """The readouts of sales growth, for firms that sold something both this year and the year before."""
        last = L.extra.get(LAST_SALES, np.zeros(len(L)))
        seen = (last > 0) & (sold > 0)
        if seen.sum() < 2:
            return 0.0, 0.0, 0.0
        positions = np.flatnonzero(seen)
        top = top_positions(last, positions, max(1, positions.size // 100))
        rest = np.setdiff1d(positions, top)
        rise = lambda p: float(sold[p].sum() / last[p].sum() - 1.0) if p.size else 0.0
        spread = float(np.log(sold[seen] / last[seen]).std())
        return rise(top), rise(rest), spread

    def conditions(self, L, top):
        """Whether each of the two conditions of accumulation holds over the last `judged_over` years."""
        K = L.cap()
        self.dk.append(float(K[top].mean() / K.mean()))
        self.share.append(float(L.accounts["capital_share"]))
        if len(self.dk) <= self.judged_over:
            return 1.0, 1.0
        dk_then, share_then = self.dk[-1 - self.judged_over], self.share[-1 - self.judged_over]
        differential = float(np.log(self.dk[-1] / dk_then) >= -self.significant)
        share = float(self.share[-1] >= share_then * (1.0 - self.significant))
        return differential, share

    def propose(self, L, rng):
        top = top_positions(L.cap(), np.arange(len(L)), self.top)
        dominant = np.zeros(len(L), dtype=bool)
        dominant[top] = True
        asked = L.markup_without(SHORTFALL)               # each firm's markup as priced, before any shortfall
        a = self.account = self.reckon(L, asked)
        differential, share = self.conditions(L, top)

        unsold = a["unsold"] / a["offered"]               # the unsold part of everything offered
        sold = 1.0 - a["unsold"] / a["priced_earnings"]   # the part of priced earnings that was received
        if self.by_buyer:
            # Each firm's own loss, from what its buyers spent with it (sell). A firm of dominant capital holds back
            # the unsold part of its own goods: the top 100 together hold back the part of their goods they did not sell.
            s = self.sold
            lost = s["lost"]
            kept = 1.0 - lost
            total = float(lost.max()) if len(L) else 0.0
            offered_top = float(s["offered"][dominant].sum())
            held_back = self.held_back * (float(s["loss"][dominant].sum()) / offered_top if offered_top > 0 else 0.0)
        else:
            total = min(1.0 - sold, 1.0 - ROUNDING)
            lost = self.split(L.n * asked, dominant, total)
            kept = 1.0 - lost
            if total >= 1.0 - ROUNDING:                       # buyers did not even pay back the wage bill: every firm
                kept = np.full(len(L), ROUNDING)              # keeps exactly the allowance for rounding
                lost = 1.0 - kept
            # A firm of dominant capital holds back the unsold part of its own goods.
            held_back = self.held_back * unsold * (float(lost[dominant][0]) / total if total > 0 and dominant.any() else 1.0)
        by_firm = self.plant_by_firm(L, a, asked, kept) if self.firm is not None else []
        changes = [Publish("unsold", float(unsold), self.name),
                   Publish("sold_part", float(sold), self.name),
                   # the green-field module takes this off the hiring rate of dominant firms next year
                   Publish("sales_cut", float(held_back), self.name),
                   # the merger module adds this to the employees each buyer seeks next year
                   Publish("bought_not_built", float(self.buy_instead * held_back), self.name),
                   Publish("sales_account", dict(a), self.name),
                   # the capacity module takes this part of each firm's order off its plant next year
                   Publish("plant_unpaid", float(1.0 - a["building"] / a["building_ordered"]) if a["building_ordered"] > 0 else 0.0,
                           self.name),
                   Publish("kept_part", float(a["kept"] / a["priced_earnings"]), self.name),
                   Publish("deficit_part", float(a["borrowed_by_government"] / (a["wages"] + a["priced_earnings"])), self.name),
                   Publish("accumulation_differential", differential, self.name),
                   Publish("accumulation_share", share, self.name),
                   Publish("crisis_of_capital", float(differential + share < 2.0), self.name)]
        # Firms of dominant capital lose a smaller part of their priced earnings than the rest: in the
        # logarithm, their fall is `top_sensitivity` times the fall of the other firms. The parts are set
        # so that the losses add up to the unsold amount. A firm of dominant capital keeps its price and
        # books the whole loss once, on this year's earnings. Any other firm takes a part of the loss out
        # of its price, where it stays until a later rise restores it, and books the rest. A firm cannot
        # book a loss larger than the earnings it priced for. When buyers did not even pay back the wage
        # bill, the rest of the loss is paid out of what owners hold, which is not part of any firm's
        # earnings, such as public debt repaid to them, and the firm keeps the core's allowance for
        # rounding. The failure module then finds it with no cover for its interest.
        price_cut = np.where(dominant, 0.0, self.price_give * lost)
        # What lenders lend each firm for a loss beyond its priced earnings, in proportion to those earnings.
        if self.by_buyer:
            uncovered = self.sold["beyond"]
            top_rise, rest_rise, spread = self.growth(L, self.sold["sold"])
            changes += [SetAttribute(LAST_PRICE, L.p.copy(), self.name), SetAttribute(LAST_SALES, self.sold["sold"], self.name),
                        Publish("sales_growth_top_percent", top_rise, self.name), Publish("sales_growth_rest", rest_rise, self.name),
                        Publish("sales_growth_spread", spread, self.name)]
        else:
            weight = L.n * asked if (L.n * asked).sum() > 0 else L.n
            uncovered = a["lent_to_firms"] * weight / weight.sum() if a["lent_to_firms"] > 0 else np.zeros(len(L))
        changes += [SetComponent(SHORTFALL, kept / (1.0 - price_cut), self.name),
                    SetComponent(CARRIED, asked * (lost - price_cut), self.name),
                    SetAttribute(UNCOVERED, uncovered, self.name)]
        if total > 0:
            changes.append(ScaleComponent(PRICE_CUT, 1.0 - price_cut, self.name))
        return changes + by_firm + self.pay_out_of_work(L)

    def plant_by_firm(self, L, a, asked, kept):
        """Who pays for the plant bought, firm by firm, and what each firm pays out next year.

        Each firm's income of the year is the part of its priced earnings that it received, plus its other income.
        What it keeps is that income less what it paid out. It buys its plant first with what it kept. Owners lent
        the government part of what they kept, so each firm has that part less. Lenders lend what firms and holders
        of debt kept and did not build with to the firms whose plant is still unpaid, in proportion to what each
        still lacks. What is left unpaid stays on order. The totals are those of the account."""
        f, wage = self.firm, L.shared["wage"]
        order, paid = f["order"], f["paid"]
        income = np.maximum(L.n * wage * asked * kept + (L.earnings() - L.markup_earnings()), 0.0)
        own = np.maximum(income - paid, 0.0)
        bought_all = a["building"]
        have = max(f["money"], bought_all)
        part = min(1.0, have / own.sum()) if own.sum() > 0 else 0.0
        first = np.minimum(order, part * own)
        lack = order - first
        lent = max(bought_all - float(first.sum()), 0.0)
        loans = lack * min(1.0, lent / lack.sum()) if lack.sum() > 0 else np.zeros(len(L))
        bought = first + loans
        with np.errstate(divide="ignore", invalid="ignore"):
            unpaid = np.where(order > 0, np.clip(1.0 - bought / order, 0.0, 1.0), 0.0)
        # Of the money that others put into a firm's plant, `debt_part` is lent and the rest is owners' money put in.
        lent_part = self.debt_part * loans
        a["lent_for_plant"], a["put_in_for_plant"] = float(lent_part.sum()), float(loans.sum() - lent_part.sum())
        # What each firm pays out moves part of the way toward the paid-out part of its income; holders of debt
        # pay out of the rest of owners' income in the same way.
        usual = f["usual"] + self.payout_follows * (self.paid_out * income / wage - f["usual"])
        holders = a["owners_income"] - float(income.sum())
        self.payout_holders += self.payout_follows * (self.paid_out * holders / wage - self.payout_holders)
        return [SetAttribute(PAYOUT, usual, self.name), SetAttribute(PLANT_LENT, lent_part, self.name),
                SetAttribute(UNPAID, unpaid * f["jobs"], self.name), SetAttribute(UNPAID_CUTS, unpaid * f["cut_jobs"], self.name),
                Publish("payers_part", float(f["pays"].mean()) if len(L) else 0.0, self.name),
                Publish("plant_lent_part", float(loans.sum() / bought_all) if bought_all > 0 else 0.0, self.name)]

    def split(self, priced, dominant, total):
        """Each firm's lost part of its priced earnings, when `total` of all priced earnings went unsold.

        A firm outside dominant capital keeps the part x of its priced earnings and a firm of dominant
        capital keeps x to the power `top_sensitivity`, with x set so that the losses, weighted by priced
        earnings, add up to `total`."""
        r = self.top_sensitivity
        if total <= 0 or r == 1.0:
            return np.full(priced.size, total)
        top, rest = float(priced[dominant].sum()), float(priced[~dominant].sum())
        target = total * (top + rest)
        lo, hi = 0.0, 1.0                   # what is lost falls as x rises: find x by halving the interval
        for _ in range(100):
            x = 0.5 * (lo + hi)
            if top * (1.0 - x ** r) + rest * (1.0 - x) > target:
                lo = x
            else:
                hi = x
        x = 0.5 * (lo + hi)
        return np.where(dominant, 1.0 - x ** r, 1.0 - x)

    def pay_out_of_work(self, L):
        """Part 3a: pay to people out of work, from a tax at a rate set in law in the first year."""
        wage = L.shared["wage"]
        employed = L.n.sum()
        wages = L.wage_bill()
        pay = self.benefit * wage * max(L.shared["workforce"] - employed, 0.0)
        base = np.maximum(L.earnings() - L.n * L.components[BENEFIT_TAX], 0.0)
        if self.benefit_rate is not None:   # once in law, the rates move as the debt module orders after a surplus or a deficit
            self.benefit_rate *= L.accounts.get("tax_kept_earnings", 1.0)
            self.benefit_wage_rate *= L.accounts.get("tax_kept_wages", 1.0)
        if self.benefit_rate is None and pay > 0:
            self.benefit_rate = self.benefit_wage_rate = float(pay / (wages + base.sum()))
        if self.benefit_rate is None:
            return [Publish("benefit_paid", 0.0, self.name)]
        rate, wage_rate = self.benefit_rate, self.benefit_wage_rate
        taxed = (rate * base.sum(), wage_rate * wages)
        tax = rate * (wages + base.sum()) if wage_rate == rate else sum(taxed)
        out = [Transfer(BENEFIT_EARNINGS, payer=rate * base, receiver=GOVERNMENT, source=self.name),
               Transfer(BENEFIT_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=wage_rate * wages),
               Publish("benefit_paid", float(pay / wages), self.name)]
        out += lend_to_government(BENEFIT_LENT, float(pay - tax), L, GOVERNMENT, self.name, taxed, (base.sum(), wages))
        if pay > 0:
            out.append(Transfer(BENEFIT, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=pay))
        return out

