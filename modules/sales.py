"""Module 11: what can be sold.

THE RULE IN PLAIN WORDS

Without this module the model takes it that firms sell all they offer. This module keeps an account of
who buys. Once a year it adds up, for the year just ended, the money that each party had and
what that money bought. The account is kept in money: what firms offer is the wage bill, plus
the earnings they priced for, plus the costs in their prices that they lay out on what other
firms sell.

  1. Wage earners buy with all the money they have: the wage bill, plus the payments they
     received, less the taxes and interest they paid, plus what households borrowed, less what
     they paid back. Retired people (ages module) buy with all they receive, and are counted with
     wage earners.
  2. A government agency that a module names as a buyer, such as the armed forces, buys with
     all it received. Money that the government holds buys nothing: it keeps it and uses it
     before it borrows again.
  3. A tax is a rate on income set in law. Each module that taxes sets its rate once, to cover
     what it makes the government pay in its first year, and keeps it. In a slump, when
     fewer people are employed, the tax at that rate falls and what the government pays out
     does not. The core adds up what every module leaves the government short or with to
     spare, and owners lend it what it is short of after it has used what it holds; what they
     lend, they do not spend. When the taxes collect more than the government pays out, it
     repays the holders of its debt and holds what is left once it owes nothing. Owners do not
     spend what is repaid to them. Wage earners spend it, as they spend all they have. These
     are loans in the core's record of transfers, and they make up the government's debt. What
     firms pay as a price, such as for public services taken over, owners do not spend either.
  3a. People out of work. With `benefit_limit` on, `benefit_share` (0.37) of people within the
     statutory benefit window receive `benefit_replacement` (0.46) of the wage for up to
     `benefit_weeks` (26 weeks, plus 13 statutory Extended Benefits weeks at 6.5 per cent
     unemployment and 20 at 8.0 per cent), so prolonged mass unemployment exhausts benefits
     instead of paying forever. With `benefit_limit` off, every unemployed person receives
     `benefit` (0.13) of the wage indefinitely. It is funded from a tax at one rate on the wage
     bill and on earnings, set in law in the first year in the same way. Their pay is counted
     with what wage earners have.
  4. Owners save `owners_save`, 0.15, of what firms pay out to them and lay out the rest on goods,
     kept level against the wage. Firms decide two outlays: what they pay out, which moves each
     year part of the way toward a part of what owners earned (`paid_out`), and the equipment of
     the year's new jobs, which they order whatever they have kept. With the capacity module on, a
     job needs equipment only where the firm's equipment did not already hold it. Firms also order
     the equipment that goes with last year's cost cuts (cost cutting and capacity modules). With
     `money_stocks` and `credit_leads_investment` on (the defaults), firms finance equipment out of
     their retained cash, bank equipment loans (which create deposits independently of `owners_money`;
     Kalecki, Theory of Economic Dynamics, 1954, chapter 3; McLeay, Radia and Thomas, 2014 Q1) and
     non-bank debt and equity out of `owners_money` before owners lay out payouts on consumer goods,
     and financed equipment buys first out of goods so extra government or household buying does not
     crowd it out. With `money_stocks` or `credit_leads_investment` off, owners buy consumer goods
     first and firms buy equipment only with what is left (`plant_waits`). Jobs whose equipment could
     not be paid for stay on order, and the capacity module counts them again the next year. With the capacity
     module on, this is done firm by firm (`by_firm`; see FIRM BY FIRM below). What firms keep is
     not decided. It is worked out at the end of the year, as what owners earned less what was paid
     out to them, and published as a result. Owners here are the owners of the firms and every
     party that receives payments as a holder of debt.
  5. Firms buy from firms. A cost in a price that a module marks as laid out on what firms
     sell, such as the outlay on advertising, is collected from buyers and spent in the same
     year. It is on both sides of the account and is never unsold.
  5a. Firms replace worn equipment. Each firm's price carries a cost for the equipment in use that wears
     out in the year, `replaced` times `job_cost` of the wage for each employee, and firms spend
     it in the same year on what firms sell, as in part 5. Every firm prices for the equipment behind
     its jobs at standard use, so the cost is the same for every firm whatever equipment stands idle.
     Idle equipment is not replaced (capacity module). Owners' income is net of this cost, as it is
     in the national accounts, so the payout and what firms keep do not pay for it.

What is left is unsold. Unsold goods are income to nobody: the wages were paid, so the whole
shortfall falls on owners, and their money income of the year is the priced earnings less the
unsold amount. What they are paid the next year follows that lower income.

Owners then respond, and each response lowers the unsold amount:

  - Each firm's loss is what it offered less what its own buyers spent with it (see WHO BUYS FROM
    WHOM). The losses of all firms add up to the unsold amount, as a result and not by a
    rule that shares it out.
  - A firm keeps its price as far as it sets it with others, and answers the rest of its loss by
    its price. Its concert (core.concert_of: the part of its industry with which it sets its
    price, from the sabotage module's bodies) is the part of its price it keeps. A firm alone
    with a small share of its industry takes half of its loss out of its price, where it stays
    until a later rise restores it, and books the other half once, on the next year's earnings. A
    firm that acts with its whole industry keeps its price and books its whole loss once. It holds
    back production: each firm holds back the unsold part of its own goods, times its concert,
    from the employees it would otherwise have, and seeks the same number of employees by buying
    firms (`held_by_firm`). A firm that sold everything holds back nothing. With the setting off,
    the firms that act in concert hold back the unsold part of all their goods together. The
    book, chapter 12, "From price taking to price making": in concentrated industries "prices
    declined slightly, while production and payroll collapsed". No firm keeps its price
    because of its rank.
  - No firm books a loss larger than the earnings it priced for. If its buyers did not even pay
    back its wage bill and its other costs, it keeps the core's allowance for rounding of its
    markup, and its lenders lend it the rest of its loss. The
    account shows this as money that owners lend to firms (`lent_to_firms`), as they lend to
    the government, and not as income below nothing. The failure module adds the loan to the
    firm's debt, and finds the firm with nothing to pay its interest: "produce only if you
    expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12, "Is
    free competition free of power?").

With `money_stocks` on (the default), every firm and every group of buyers carries its money
from year to year, and the core checks at the end of each year that all money held changed by
the deposits that bank loans created less the deposits that loan repayments extinguished:

  - Opening deposits equal the deposit funding of banks in the first year (`opening_deposits`
    from the failure module, or `opening_deposits_share`, 0.224 of opening sales, when the
    failure module is off), plus any opening bank loans to households. From the Federal
    Reserve's Financial Accounts for the fourth quarter of 2019 (Z.1, tables F.2.2.s, F.2.3.s,
    L.102, L.108, L.204 and L.205, $15,526 billion of private depository checkable, time and
    savings deposits), firms start with `firm_deposit_share`, 0.27 ($4,158 billion, shared by
    opening sales), wage earners with `wage_deposit_share`, 0.20 (about three tenths of
    household deposits in the Distributional Financial Accounts, held as a transaction buffer
    and not spent down in the first year), and non-bank owners and debt holders (`owners_money`,
    treating equity and debt owners as one absentee pool after chapter 12, "Equity versus debt"
    and "Fractions of capital", and Hager 2016, chapter 2, Table 3) with the remaining 0.53.
  - Each bank loan by a finance firm (corporate rollovers, equipment loans, price loans,
    operating-loss loans and household bank loans) creates a matching deposit ("whenever a bank
    makes a loan, it simultaneously creates a matching deposit in the borrower's bank account":
    McLeay, Radia and Thomas, Bank of England Quarterly Bulletin, 2014 Q1; Di Muzio and
    Robbins, Debt as Power, 2016 — an account added to Capital as Power rather than given in
    the 2009 book). Each principal repayment in cash to a finance firm extinguishes deposits.
    Non-bank loans (`outside_part` in the failure module, or household debt with `finance_holds`
    off) and new equity for equipment (`put_in_for_plant`) are paid out of `owners_money` and
    create no money. When a firm's bank cuts lending after losses (failure module, `loss_cut`),
    its bank loan for new equipment is cut in the same proportion, rationing its equipment and
    jobs (Chodorow-Reich, Quarterly Journal of Economics, 2014). Cash held by a firm that
    closes passes back into `owners_money`.
  - In the flow account, what owners had, after what they lent the government, households and
    firms, is what they bought plus `owners_saved`. Across firms and non-bank owners together,
    their combined money balances plus what agencies hold for them rise each year by
    `owners_saved` plus net bank deposit creation (`deposits_created` less `deposits_repaid`).
    When owners and firms plan to lay out more than is bought, the shortfall is reported as
    `owners_short`. With `money_stocks` off (and `owners_save` at 0), no money is carried for
    firms or owners from one year to the next.

When nothing is unsold, none of these happens. The module also reports each year whether the
two conditions of accumulation hold: differential capitalization that is not falling, and a
capitalist share of income that is not falling.

WHAT IT IS BASED ON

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
job is bought on top of it; how buyers spread across industries and firms (WHO BUYS FROM WHOM); how far
small sellers cut prices; that firms, as far as they act in concert,
cuts its hiring by the unsold part of its own goods, firm by firm, and buys firms in place of the jobs; and the number of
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
    1979, 0.77 in 1980 to 2019, from a fit with no constant term, as the rule has none; with a
    constant term the halves give 0.71 and 0.62). With firms' net investment of the year before added to the
    fit, 1961 to 2019, the payout moves by 0.02 for each unit built: firms do not pay out less
    in order to build. What firms kept, 0.25 of owners' income in the same accounts (0.20 to
    0.29 in half of the years), is built into the account through `1 - paid_out` (setting
    `paid_out` to 0.60, 0.75 and 0.90 gives 0.39, 0.29 and 0.14 kept on the scorecard), modified
    only by payout smoothing, equipment-shortfall cuts and loss-making firms. In the accounts it
    is what others spent beyond what
    they received: firms' keeping less their building moved with the government's borrowing
    (correlation 0.75 from year to year). The national accounts do not separate what owners save
    out of the income paid to them from the saving of wage earners; that part is measured from
    household tax and wealth data (`owners_save` below).
  - `owners_save`, 0.15. The part of their payout that owners save into `owners_money` rather
    than spending on consumer goods, measured from micro and tax data rather than given by
    Nitzan and Bichler directly. Emmanuel Saez and Gabriel Zucman ("Wealth Inequality in the
    United States since 1913: Evidence from Capitalized Income Tax Data", Quarterly Journal of
    Economics, 2016, Figure VI) measure the average saving rate of the richest 1 per cent of
    United States households at 35 to 36 per cent of distributional national income, which
    already includes corporate retained earnings imputed to shareholders (`1 - paid_out = 0.25`
    above). Removing corporate saving avoids double-counting: `(0.36 - 0.25) / 0.75 = 0.147`
    (0.15), so capitalists retain in firms or save personally `0.25 + 0.75 x 0.15 = 0.36` of
    capitalist income; Atif Mian, Ludwig Straub and Amir Sufi ("The Saving Glut of the Rich",
    Quarterly Journal of Economics, 2021) find that this extra saving finances household and
    public debt. In terms of power: owners accumulate liquid claims rather than consuming all
    that firms pay out.
  - `job_cost`, 1.6. The net stock of private nonresidential fixed assets at current cost, as
    years of national income less corporate profit and net interest (Bureau of Economic
    Analysis, 1951 to 2019): median 1.62, half of the years between 1.46 and 1.74
    (data/private_investment.csv and data/capitalist_share.csv). The model has two incomes:
    owners' earnings and the wage bill. Its capitalist share is set beside profit and interest
    as a part of national income, so its wage bill stands for all the rest of national income.
    Equipment is measured against the same income. Against private wages alone, which were 0.45 of
    national income, the same stock was 3.0 years.
  - `replaced`, 0.08. The depreciation of private nonresidential fixed assets at current cost,
    divided by the net stock at the end of the year before (Bureau of Economic Analysis, fixed
    assets, 1951 to 2019): median 0.081. With `job_cost`, firms replace 0.13 of the wage bill a
    year. In US data depreciation was 0.13 of national income less profit and interest (0.10
    to 0.14 in half of the years), and private nonresidential investment 0.17 (0.15 to 0.19), of
    which 0.045 was net (data/private_investment.csv). Gross investment in US data did not move with hiring: a fit
    on the growth of private employment explains none of its variation, while net investment
    stayed above nothing in all 13 years in which employment fell. Chapter 12, "In sum": owners
    price "toward earning a target rate of return at some standard capacity utilization", so the
    cost is priced at standard use. Chapter 11, "Summing up": "'Material capital' is backward
    looking. It is a stock of past, ploughed-back earnings corrected for depreciation." That the
    whole of the cost is spent in the same year is this model's own reading of net
    investment in US data, which never fell below nothing. With 0, nothing is replaced and the run is the run
    without this part.
  - `benefit_share` (0.37), `benefit_replacement` (0.46), `benefit_weeks` (26.0), `extended_weeks`
    (20.0), `extended_trigger` (0.065), `extended_high_trigger` (0.080) and `job_separation` (0.20),
    with `benefit_limit` on (replacing flat `benefit` = 0.13). In the US Department of Labor's
    Unemployment Insurance Chartbook, regular recipiency averaged 49 per cent of the unemployed in
    the 1950s, 37 per cent in 1990 to 2007 and 27 per cent in 2011 to 2019 (Series A-13; 0.37 is
    the middle period), and a recipient's weekly benefit averaged 44 to 48 per cent of the average
    weekly wage from 1988 (Series A-16; 0.46 is the midpoint). Regular state benefits last up to 26
    weeks in most states, and the permanent Federal-State Extended Unemployment Compensation Act of
    1970 adds 13 weeks at 6.5 per cent unemployment and 20 weeks at 8.0 per cent (Congressional
    Research Service, RL34340, 2014). Ongoing turnover uses the 1948 to 2007 CPS monthly E-to-U
    separation rate of 1.7 per cent (`job_separation` = 0.20 a year; Shimer, Review of Economic
    Dynamics, 2012, Figure 1), plus any newly displaced surge above last year's out-of-work count.
    At 5.5 per cent unemployment this pays 0.14 of the wage per unemployed person (against the 1960
    to 2019 BEA median of 0.127, interquartile 0.10 to 0.15, with `benefit_limit` off), while
    prolonged high unemployment exhausts benefits instead of growing past the wage bill. The 2014
    paper names these "automatic stabilizers". In terms of power: what wage earners won as a claim
    on the government for those the firms do not employ, bounded by statutory eligibility and time limits.

WHAT GOES SHORT FIRST

With `money_stocks` and `credit_leads_investment` on, firms raise external capital (bank equipment
credit creating deposits, plus non-bank loans and equity out of `owners_money`) before owners spend
their payouts on consumer goods, and financed equipment buys first out of goods (Kalecki, Theory of
Economic Dynamics, 1954, chapter 3: investment is financed by liquid reserves and credit creation and
creates saving rather than waiting on prior saving). With `money_stocks` or `credit_leads_investment`
off, when owners and firms plan to lay out more than owners have, the equipment waits and the payout
does not (`plant_waits`, on).

  - Brav, Graham, Harvey and Michaely, "Payout policy in the 21st century" (NBER working paper
    9657, 2003; Journal of Financial Economics, 2005), a survey of 384 financial executives:
    "With dividends, managers would consider raising external capital or delaying investment so
    that they can maintain their (inflexible) level of dividends per share". Their summary table:
    "First maintain historic dividend level, then make incremental investment decisions". The
    survey finds repurchases of shares flexible. The payout here comes from the national
    accounts, which count dividends and interest, not repurchases.
  - The national accounts agree. The fit for `paid_out` above finds that the payout moves by
    0.02 for each unit built.
  - Without `money_stocks`, owners cannot raise money from outside: the money they lack was spent on
    goods that others bought, so the equipment waits. With `money_stocks` and `credit_leads_investment`
    on, firms keep their regular dividend rule (`pays_below`, `growing_pays`) and raise the external
    credit that Brav, Graham, Harvey and Michaely describe.

In terms of power: owners take their income first, and building for industry waits. With the
setting off, all that owners and firms buy counts as building, and equipment is counted for every new
job, paid for or not.

FIRM BY FIRM

With the capacity module on, each firm pays out, keeps and buys equipment for itself (`by_firm`, on).
The totals of the account do not change: owners pay out, then buy equipment with what is left. What
changes is which firms pay out and which firms' equipment is bought.

  - Each firm's payout moves each year half of the way toward three quarters of its own income, as
    the payout of all owners does above. A new firm starts with none. Holders of debt pay out of the
    interest they receive in the same way.
  - A firm whose order of equipment is larger than its income of last year (`pays_below`) pays only
    `growing_pays` of its usual payout. Fama and French ("Disappearing dividends", Journal of
    Financial Economics, 2001, figure 6) split listed US firms the same way, by whether investment
    is larger than earnings. Among firms with investment larger than earnings, 68.6 per cent paid a
    dividend in 1978 and 15.6 per cent in 1998; among the others, 68.4 and 32.4 per cent. Such a
    firm was as likely to pay in 1978 and half as likely in 1998. `growing_pays`, 0.74, is the mean
    of those two ratios, 1.00 and 0.48. The source counts firms that pay at all; the model reads it
    as the part of the usual payout paid, which is the same thing added up over many firms. The
    split at 1 is theirs.
  - A firm buys its equipment first with what it kept of its own income. Owners lent the government
    part of what they kept, so each firm has that part less.
  - A firm that paid a price, such as for public services taken over, pays all of it itself. The core
    records what each firm paid. The firm pays the price before it pays its owners: it pays out no more
    than its earnings less the price. It pays the price out of what it kept, and only what is left
    after the price buys equipment. For example, a firm that earned 100, would pay out 75 and paid a
    price of 40 pays out 60 and has nothing left for equipment. No other firm's money falls. The
    government repays the holders of its debt with the price for public services, and that money is
    part of what firms and holders have for equipment.
  - When a firm's price is more than all it kept even with no payout, lenders lend it the rest, and the
    failure module adds that to its debt. They lend it out of the money that firms and holders have for
    equipment, before anyone buys equipment. Lenders lend no more than that money. A price that they cannot lend would be paid by nobody; the account shows it as
    `price_unpaid`.
  - Lenders lend what firms and holders kept and did not spend to the firms whose equipment is still
    unpaid, in proportion to what each firm lacks. Of this money from others a part is lent and the
    rest is owners' money put in. The failure module adds the part lent to the firm's debt. What
    lenders lend for prices and for equipment together is no more than what firms and holders had for
    equipment. This follows from the rule.
  - A firm founded the year before, buying its first equipment, orders `startup_job_cost` (`0.66` years of the
    economy-wide wage per initial job: US Census Annual Survey of Entrepreneurs 2014 mean startup capital
    `$165,549` across `5.19` employees, `$31,898` per employee = `1.00` of young-firm pay, divided by 2014 Census
    SUSB mean employer pay `$48,465`) rather than `job_cost` (`1.6` years of the wage for mature corporate
    expansion), raises that startup capital externally (`startup_external`, on) rather than out of post-entry
    profits, and borrows `debt_part`, 0.54, with non-bank owners putting in the remaining 0.46 as equity. `debt_part` is the part of their first year's money that US
    firms founded in 2004 owed as debt of every kind (Kauffman Firm Survey: Robb and Robinson, "The capital
    structure decisions of new firms", Review of Financial Studies, 2014; working paper 2010, table 4: outside
    debt 43.9, inside debt 5.8 and owners' personal debt 4.6 per cent). The source counts the owners' own
    personal loans as debt; the model puts all of it on the firm.
  - An established firm borrows by its size (`debt_by_size`, on). Firms are ranked each year by the
    equipment each holds. A firm in the smaller half borrows `small_debt_part`, 0.47; one in the
    largest tenth `large_debt_part`, 0.86; one in between `middle_debt_part`, 0.76. The figures come
    from Covas and Den Haan, "The role of debt and equity finance over the business cycle" (Bank of
    Canada working paper 2006-45, Table 1), from listed US firms outside finance and utilities, 1971
    to 2004, ranked by assets. They find that "Smaller firms finance a much larger fraction of asset
    growth with equity, whereas larger firms finance a larger fraction with debt and retained
    earnings". Each figure is the change in liabilities against the change in liabilities and the
    change in equity other than retained earnings: the part of the money from outside the firm that
    was owed. The smaller half gives 0.417 against 0.471 of asset growth, so 0.47. The largest tenth
    and the firms in between are not in the table as groups. They are worked out from its groups,
    each weighted by its part of assets times its asset growth (0.857 and 0.757). Three limits: the
    firms are listed firms, so the smaller half of them are larger than most firms; liabilities
    include what firms owe suppliers, which bears no interest; and the model ranks firms by
    equipment, not by all assets.
  - What is left unpaid of each firm's order stays on order for that firm (capacity module).

Brav, Graham, Harvey and Michaely surveyed firms that already pay dividends, all in the top fifth of
listed firms by sales. Fama and French find that "Larger firms and more profitable firms are more
likely to pay dividends. Dividends are less likely for firms with more investments", and that firms
that have never paid have "investment outlays ... much larger than their earnings". The model does
not make size count apart from income, because the study covers listed firms only. The book says
nothing on how firms pay for equipment. With `by_firm` off, all firms are one: every firm pays out, and
the equipment of all firms shares what is left, with no loan recorded.

SALES OF FIRMS AND SHARES

A firm, a part of a firm or shares in one can be sold. The core records each sale as a price with a
payer and a receiver, paid in full in the year of the sale (core.py). This module books the money.

  - A firm that pays for a firm or shares pays from what it kept, and lenders lend it the rest, as for any
    price (FIRM BY FIRM). Unlike other prices, a sale does not cut the firm's payout. Brav, Graham, Harvey
    and Michaely (above) find that managers keep dividends and raise outside money or delay investment.
  - The owners of firms, as a class, receive the price of the firms and shares they sell. It is no income:
    they do not spend it on goods. It adds to the money that owners have for equipment and to lend. What
    they pay for firms and shares comes out of that money. A firm that sells a part of itself has the
    price as its own money.
  - What owners pay into funds (owners module) comes out of what firms pay out to them, so they lay out
    that much less on goods. What wage earners pay into funds comes out of what they have, as a tax does.
  - A fund or other party that holds money keeps what it is paid and does not spend it on goods.
  - A party that owns part of firms and is paid that part of their payout, such as the sovereign fund
    (module 38), is paid it out of what firms pay out to owners (`pay_owning_parties`). The other owners
    receive that much less, so they lay out that much less on goods, as for what owners pay into funds.
    The rise over the year in the money that a government agency holds, such as the sovereign fund,
    counts as owners' saving (`owners_saved`), held for them by the agency: the agency pays all of it
    out the next year, to owners for shares or to the government, which repays owners or spends it.

WHO BUYS FROM WHOM

Each firm's sales come from what buyers spent with it. Four buyers spend: consumers
(wage earners and owners out of what they are paid), buyers of equipment (new equipment and the equipment
replaced), the government, and firms for their other outlays, such as advertising.

  1. Each industry sells to these buyers in its own mix. The mix comes from the input-output use tables
     of the United States, 1997 to 2019 (Bureau of Economic Analysis, summary tables before
     redefinitions, at producers' prices; data/final_uses_by_industry.csv). Consumers are personal
     consumption and housebuilding. Buyers of equipment are nonresidential private fixed investment. The government is
     what general government buys from firms, which is its intermediate inputs and its investment,
     other than for defence: the armed forces buy through military orders (force module), so defence
     is not counted twice. Exports, imports, inventories and the government's own output are left out.
     Of these purchases, consumers made 0.77, buyers of equipment 0.15 and the government 0.08. The model's
     industries are given the 66 commodities in proportion to what was bought of each. So 10 per
     cent of the industries sell mostly equipment, such as machinery and computer services, and 30 per cent, such as
     housing, hospitals and food, sell only or almost only to consumers.
  2. Each buyer spends on each industry in proportion to what the industry offers, weighted by the
     industry's part of that buyer's purchases. Firms' other outlays are spread by what each industry
     offers.
  3. Within an industry, buyers move away from a firm whose price rose over the year against its
     industry's. A firm's part of its industry's buyers is what it offers times its price against the
     industry, to the power minus `switching`. The industry's price is the mean of its firms' prices
     in logarithms, weighted by what they offer, so a firm that holds much of its industry moves that
     price with its own and loses fewer buyers. A firm founded in the year keeps its industry's price.
  4. Some government agencies name the firms they buy from (`named`). The armed forces buy from the
     firms that hold military orders (force module). The agencies that buy services taken over buy from
     the firms that took them over (privatisation module). Each agency spends what it received with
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

Wage earners and owners buy by one mix of industries. Better-paid households spend in a different
mix, but the difference is too small to change which industries sell. In the Consumer Expenditure
Survey for 2023 (Bureau of Labor Statistics, "Consumer Expenditures in 2023", table 2, quintiles of
income before taxes), 9 per cent of the spending of the highest fifth of households would have to
move between 13 kinds of goods to match the mix of the other four fifths. The highest fifth spends
more on vehicles (10 against 7 per cent), education and entertainment, and less on food at home,
utilities and health care. Owners' payout buys about 12 per cent of what consumers buy in the model,
so a mix of their own would move about 1 per cent of consumers' spending between industries. The
highest fifth of households is not the same as owners, so this only gives the size of the effect.

With the first three figures, the account is the one the paper reports from Kalecki
and from Baran and Sweezy: the part of owners' income that is not paid out and not built with
buys nothing, and that much stays unsold. Setting `paid_out` and `payout_follows` to 1 gives
the other reading, in which owners as a class lay out all they receive a year late.

WHAT IS LEFT OUT

US data shows the rate of tax falling a little in a slump, through taxes on income that rise
faster than income and through cuts. Here a rate set in law does not fall. Only the holders of
the debt (the debt module) move what is collected.

Money paid for firms and shares, and money that dominant capital pays for public services,
pass from owners to owners (the government retires debt with it), so they buy no goods and
take none away (see SALES OF FIRMS AND SHARES). Two costs in prices are not payments to anybody and are left out:
the difference that cost cutting makes to a firm's costs, which is a saving or a lag against
the wage, and this module's own entry for goods left unsold. The part of the gain from burdens
off the books (another module) that falls on later years is an entry in a firm's accounts
and not money, so owners cannot spend it. The services of public employees are not sold, so
they are not among the goods offered; their pay is counted with what wage earners have.
"""
import numpy as np
from core import (ScaleComponent, SetComponent, SetAttribute, Publish, Transfer, top_positions, concert_of, lend_to_government,
                  WAGE_EARNERS, GOVERNMENT, OWNERS, RETIRED, ROUNDING, PAID_AS_PRICE, PAID_FOR_FIRMS,
                  FIRM_NET_CASH, PAID_TO_OWNERS, HELD)
from industries import buyer_mix, finance_industries
from modules.capacity import plant_held, cuts_held, cuts_ordered, startup_jobs_ordered, idle_wear_rate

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

# A cost component bought from firms: the equipment that wears out in a year and that firms replace, for each
# employee and counted in wages. Every firm prices for the equipment behind its jobs at standard use, so it is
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
LOSS_BEYOND = "unsold goods beyond markup"             # income component (negative or 0) when unsold goods exceed markup earnings
LOSS_EQUITY = "owners' equity for losses"              # new money owners pay into loss-making firms in exchange for new shares
LAST_LOSS_EQ = "equity paid in for losses last year"   # tracks `LOSS_EQUITY` received last step so `_reckon_money` does not count it twice

# Attributes for the account firm by firm (`by_firm`, with the capacity module on):
PAYOUT = "payout"                       # what the firm pays out to its owners in a year when it pays, in years of the wage
PLANT_LENT = "lent for plant"           # what lenders lent the firm last year for equipment it could not pay for itself, in money;
                                        # the failure module adds it to the firm's debt
PRICE_LENT = "lent for a price"         # what lenders lent the firm last year for the part of a price, such as for public
                                        # services taken over, that it could not pay out of its own money, in money;
                                        # the failure module adds it to the firm's debt
MONEY = "money held"                    # each firm's stock of money at the end of the last year accounted (`money_stocks`)
SALES_BANK_LENT = "bank part of sales loans"   # the bank-lent part of UNCOVERED + PLANT_LENT + PRICE_LENT (`money_stocks`)
_CORP_NET_CASH = "net cash from corporate loans"
_HAS_BANK = "bank share of new loans"
_LENDER_CUT = "lender credit cut"
_GOV_BUYERS = "government agencies that buy"
# The jobs of each firm's order, and the equipment for cuts, that nobody paid for: these stay on order (capacity module).
from modules.capacity import UNPAID, UNPAID_STARTUP, UNPAID_CUTS     # noqa: E402
# Attributes for production held back firm by firm (`held_by_firm`). Each is in jobs, so that a buyer that adds its
# targets' values holds back the average of their parts, weighted by employees.
HOLD = "jobs held back for unsold goods"       # the employees a firm holds back next year for its own unsold goods
HOLD_OF = "employees when jobs were held back"  # the firm's employees in the year it reckoned them
SEEK = "employees sought by buying"             # the employees a firm seeks by buying in place of jobs it held back
PARTS = (PAYOUT, UNPAID, UNPAID_STARTUP, UNPAID_CUTS, HOLD, HOLD_OF, SEEK)   # the attributes that a part of a firm takes with it when it is sold


def _part_of_employees(L, name):
    if name not in L.extra:
        return None
    of = L.extra[HOLD_OF]
    return np.where(of > 0, L.extra[name] / np.where(of > 0, of, 1.0), 0.0)


def held_back(L):
    """The part of its employees that each firm holds back for its own unsold goods, read by the green-field
    module. None when the sales module holds back production for the firms that act in concert as one (`held_by_firm` off)."""
    return _part_of_employees(L, HOLD)


def sought_by_buying(L):
    """The employees that each firm seeks by buying firms in place of the jobs it held back, as a part of its
    own, read by the merger rule. None when the sales module holds back production for the firms that act in concert as one."""
    return _part_of_employees(L, SEEK)

# Attributes for sales firm by firm:
LAST_PRICE = "price last year"          # the price of one employee's output a year before; 0 for a firm with no year behind it
LAST_SALES = "sales last year"          # what the firm sold the year before, in money; a buyer adds what its targets sold


class Sales:
    name = "sales"
    reads = ("jobs_created", "party_flows", "transfers", "capital_share", "unemployment")
    supplies = ("unsold", "sold_part", "sales_cut", "bought_not_built", "sales_account", "kept_part",
                "deficit_part", "benefit_paid", "benefit_recipients", "accumulation_differential", "accumulation_share", "crisis_of_capital",
                "plant_unpaid", "payers_part", "plant_lent_part", "plant_debt_part", "sales_growth_top_percent",
                "sales_growth_rest", "sales_growth_spread", "money_stocks_on", "firms_money", "owners_money",
                "wage_earners_money", "deposits_created", "deposits_repaid", "equity_for_losses_paid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "unsold": ("Unsold part", "share", "Part of the value that firms offered last year that nobody bought."),
        "sold_part": ("Priced earnings received", "share", "Part of the earnings that firms priced for last year that owners received."),
        "sales_cut": ("Hiring held back for unsold goods", "rate", "Fall in the hiring rate of firms because their own goods were unsold, as an average weighted by employees times concert."),
        "bought_not_built": ("Buying in place of building", "rate", "Employees that firms seek by buying firms in place of jobs they held back, as a part of their own, weighted by employees times concert."),
        "kept_part": ("Kept by firms", "share", "What owners earned last year less what firms paid out to them, as a part of the earnings that firms priced for."),
        "deficit_part": ("Government borrowing", "share", "What owners lent the government last year, less what it repaid them, as a part of the wages and priced earnings of the year."),
        "benefit_paid": ("Pay to people out of work", "share", "What the government pays people out of work this year, as a part of the wage bill."),
        "benefit_recipients": ("Unemployed receiving benefits", "share", "Part of people out of work receiving unemployment pay this year."),
        "accumulation_differential": ("Differential accumulation holds", "index", "1 if differential capitalization has not fallen over the years judged, 0 if it has."),
        "accumulation_share": ("Capitalist share holds", "index", "1 if the capitalist share of income has not fallen over the years judged, 0 if it has."),
        "crisis_of_capital": ("Crisis for capital", "index", "1 if either condition of accumulation fails, 0 if both hold."),
        "plant_unpaid": ("Equipment not paid for", "share", "Part of the equipment that firms ordered last year that owners had no money for. It stays on order."),
        "payers_part": ("Firms paying in full", "share", "Part of all firms that paid their usual payout in full last year. A firm whose order of equipment was larger than its income paid less."),
        "plant_lent_part": ("Equipment bought with others' money", "share", "Part of the equipment that firms bought last year with money that lenders lent them or owners put in, beyond what each firm kept."),
        "plant_debt_part": ("Others' money for equipment that is lent", "share", "Part of the money that others put into firms' equipment last year that lenders lent, and did not put in as owners."),
        "sales_growth_top_percent": ("Sales growth of the largest firms", "rate", "Growth of what the largest 1 per cent of firms by last year's sales sold, from the year before to last year."),
        "sales_growth_rest": ("Sales growth of the other firms", "rate", "Growth of what the other 99 per cent of firms sold, from the year before to last year. Firms founded in the year are left out."),
        "sales_growth_spread": ("Spread of firms' sales growth", "rate", "Standard deviation, across firms, of the logarithm of each firm's sales against its sales the year before."),
        "firms_money": ("Money held by firms", "number", "Working money balances held by firms at the end of last year."),
        "owners_money": ("Money held by non-bank owners", "number", "Money held outside firms and banks by absentee owners and debt holders at the end of last year."),
        "wage_earners_money": ("Money held by wage earners", "number", "Transaction balances and unspent money held by wage earners at the end of last year."),
        "deposits_created": ("Bank deposits created", "number", "New bank deposits created by loans to firms and households last year."),
        "deposits_repaid": ("Bank deposits repaid", "number", "Bank deposits extinguished by loan principal repayments last year."),
        "equity_for_losses_paid": ("Owners' equity paid in for losses", "share", "New money that owners paid into loss-making firms for new shares, as a part of all sales offered."),
    }

    def __init__(self, job_cost=1.6, price_give=0.5, held_back=1.0, buy_instead=1.0, paid_out=0.75,
                 payout_follows=0.5, benefit=0.13, judged_over=5, significant=0.01, top=100,
                 replaced=0.08, plant_waits=True, by_firm=True, pays_below=1.0, growing_pays=0.74, debt_part=0.54,
                 debt_by_size=True, small_debt_part=0.47, middle_debt_part=0.76, large_debt_part=0.86,
                 switching=3.9, named=True, held_by_firm=True, money_stocks=True, owners_save=0.15,
                 firm_deposit_share=0.27, wage_deposit_share=0.20, opening_deposits_share=0.224,
                 startup_job_cost=0.66, startup_external=True, equity_for_losses=0.179,
                 benefit_limit=True, benefit_share=0.37, benefit_replacement=0.46, benefit_weeks=26.0,
                 extended_weeks=20.0, extended_trigger=0.065, extended_high_trigger=0.080, job_separation=0.20,
                 credit_leads_investment=True, replace_cuts=True):
        self.replace_cuts = replace_cuts                    # True: active cost-cutting equipment is replaced in firm prices alongside job equipment (BEA fixed assets consumption of fixed capital)
        self.credit_leads_investment = credit_leads_investment  # True: firms finance equipment on credit and internal cash before payouts and buy equipment first out of goods (Kalecki 1954, ch. 3; McLeay, Radia and Thomas 2014)
        self.benefit_limit = benefit_limit          # True: unemployment pay runs out after benefit_weeks (plus statutory extended_weeks); False: pays `benefit * wage` indefinitely
        self.benefit_share = benefit_share          # share of in-window unemployed who receive regular UI (US DOL UI Chartbook, Series A-13, 1990-2007 mean: 0.37)
        self.benefit_replacement = benefit_replacement  # part of the average weekly wage replaced per recipient (US DOL UI Chartbook, Series A-16, 1988-2019: 0.44-0.48, midpoint 0.46)
        self.benefit_weeks = benefit_weeks          # regular maximum state UI duration in weeks (26 weeks; CRS RL34340, 2014)
        self.extended_weeks = extended_weeks        # permanent Extended Benefits weeks added in high unemployment (13 at 6.5%, 20 at 8.0%; CRS RL34340, 2014; 0 switches extensions off)
        self.extended_trigger = extended_trigger    # unemployment rate triggering 13 Extended Benefits weeks (0.65 * extended_weeks; EUCA 1970: 6.5% TUR)
        self.extended_high_trigger = extended_high_trigger  # unemployment rate triggering full 20 Extended Benefits weeks (EUCA 1970: 8.0% TUR)
        self.job_separation = job_separation        # yearly E-to-U worker separation rate for spell turnover (CPS 1948-2007 monthly 1.7% * 12 = 0.20; Shimer 2012)
        self.prev_out_of_work = None
        self.equity_for_losses = equity_for_losses      # max new equity owners pay into a loss-making firm per year as a part of its assets (Banerjee and Hofmann 2020, Table A1: 0.179)
        self._last_loss_eq_paid = 0.0
        self._cur_loss_eq = None
        self.startup_job_cost = startup_job_cost    # initial startup capital per job in years of the wage (Census ASE 2014: $31,898 / $48,465 SUSB mean pay = 0.66; None: use `job_cost`)
        self.startup_external = startup_external    # True: initial startup equipment is raised externally (`debt_part` debt, rest owner equity, Robb and Robinson 2010) rather than out of year-1 operating profit
        self.money_stocks = money_stocks          # keep stocks of money for firms and parties, with bank deposit creation and repayment
        self.owners_save = owners_save            # part of payouts saved into `owners_money` rather than spent on consumer goods (Saez and Zucman 2016: 0.36 total less 0.25 corporate saving, over 0.75 paid out)
        self.firm_deposit_share = firm_deposit_share      # part of opening deposits held by firms (Financial Accounts, Z.1, 2019Q4: 0.27)
        self.wage_deposit_share = wage_deposit_share      # part of opening deposits held by wage earners as a transaction buffer (Z.1 / DFA, 2019Q4: 0.20)
        self.opening_deposits_share = opening_deposits_share  # opening deposits as a part of sales when the failure module is off (FDIC / Z.1, 2019Q4: 0.224)
        self.held_by_firm = held_by_firm  # each firm holds back its own production for its own unsold goods;
                                          # False: the firms that act in concert hold back the unsold part of their goods together, and no other firm holds back
        self.named = named              # a government agency that names the firms it buys from buys from them;
                                        # False: it buys by the government's mix of industries
        self.switching = switching      # how buyers move between firms of an industry when one firm's price changes against
                                        # the others' (Hottman, Redding and Weinstein 2016: elasticity of substitution between firms)
        self.mix = None                 # each industry's part of what each buyer buys (buyer_mix)
        self.sold = None                # this year's sales firm by firm, from reckon to propose
        self.job_cost = job_cost        # money spent on equipment for each new job, in years of the wage
        self.plant_waits = plant_waits  # firms keep their payout and delay the equipment that owners have no money for (Brav, Graham, Harvey and Michaely 2005)
        self.by_firm = by_firm          # each firm pays out, keeps and buys equipment for itself (needs the capacity module); False: all firms as one
        self.pays_below = pays_below    # a firm pays its usual payout in full while its order of equipment is at most this many times its income (Fama and French 2001)
        self.growing_pays = growing_pays  # the part of its usual payout that a firm pays when its order is larger (Fama and French 2001, 1978 and 1998)
        self.debt_part = debt_part      # part of the money that others put into a new firm's equipment that is lent to it (Kauffman Firm Survey, Robb and Robinson 2010)
        self.debt_by_size = debt_by_size  # an established firm borrows by its size (Covas and Den Haan 2006); False: every firm borrows `debt_part`
        self.small_debt_part = small_debt_part    # the same part for an established firm in the smaller half by equipment held
        self.middle_debt_part = middle_debt_part  # the same for a firm between the smaller half and the largest tenth
        self.large_debt_part = large_debt_part    # the same for a firm in the largest tenth
        self.payout_holders = None      # what holders of debt are paid out of the interest they receive, in years of the wage (by_firm)
        self.firm = None                # this year's account firm by firm, from reckon to propose
        self.replaced = replaced        # part of the equipment in use that wears out in a year and is replaced (fixed assets of the United States)
        self.price_give = price_give    # part of its shortfall that a price-cutting seller takes out of its markup within a year
        self.held_back = held_back      # part of what a firm would otherwise employ that it holds back, per unit of the unsold part of its goods
        self.buy_instead = buy_instead  # employees that such a firm seeks by purchase for each job it holds back
        self.paid_out = paid_out        # part of owners' money income that firms pay out to them in the long run
        self.benefit = benefit          # pay to each person out of work, as a part of the wage (unemployment insurance, 1960 to 2019)
        self.benefit_rate = None        # the rate of tax on earnings for that pay, set in law in the first year and then moved only as the debt module orders
        self.benefit_wage_rate = None   # the rate on wages: the same when set, then moved as the debt module orders
        self.judged_over = judged_over  # years over which each condition of accumulation is judged
        self.significant = significant  # a fall smaller than this part of the level counts as steady
        self.top = top                  # for a readout only: the number of largest firms whose lead the conditions of accumulation judge
        self.payout_follows = payout_follows   # part of the gap between what owners are paid and the paid-out part of the last income that closes in a year
        self.payout = None              # what owners are paid and lay out in a year, in years of the wage
        self.carried = {WAGE_EARNERS: 0.0, GOVERNMENT: 0.0}   # money that found no goods to buy last year
        self.agencies_held = 0.0        # the money agencies held at the end of the year before the year accounted
        self.dk, self.share = [], []    # differential capitalization and the capitalist share, year by year
        self.account = {}               # the last account, in money
        self._step = 0
        self._money_ready = False
        self._opening_holds = 0.0
        self._last_holds = 0.0
        self._last_firm_total = 0.0
        self._owners_money = 0.0
        self._wages_money = 0.0
        self._wages_buffer = 0.0
        self._money_state = {"ready": False, "firm_total": 0.0,
                             "parties": {WAGE_EARNERS: 0.0, OWNERS: 0.0, _GOV_BUYERS: 0.0},
                             "holds_snapshot": 0.0, "opening_total": 0.0,
                             "deposits_created": 0.0, "deposits_repaid": 0.0}
        self._settled_money = None

    def register(self, L):
        L.add_attribute(UNCOVERED, 0.0, 0.0, adds=True, owner=self.name)
        L.add_attribute(LAST_LOSS_EQ, 0.0, 0.0, adds=True, owner=self.name)
        if self.money_stocks:
            L.add_attribute(MONEY, 0.0, 0.0, adds=True, owner=self.name)
            L.add_attribute(SALES_BANK_LENT, 0.0, 0.0, adds=True, owner=self.name)
        # A buyer keeps its own price of last year and adds the sales of the firms it buys.
        L.add_attribute(LAST_PRICE, 0.0, 0.0, owner=self.name)
        L.add_attribute(LAST_SALES, 0.0, 0.0, adds=True, owner=self.name)
        if self.held_by_firm:
            for name in (HOLD, HOLD_OF, SEEK):
                L.add_attribute(name, 0.0, 0.0, adds=True, owner=self.name)
        self.mix = buyer_mix(L)
        if self.by_firm:
            # A buyer pays out what both firms paid, owes both loans and has both orders. A new firm pays nothing
            # until its payout has grown toward the paid-out part of its income.
            for name in (PAYOUT, PLANT_LENT, PRICE_LENT, UNPAID, UNPAID_STARTUP, UNPAID_CUTS):
                L.add_attribute(name, 0.0, 0.0, adds=True, owner=self.name)
        # Registered before any module starts, so that every module's first reading of prices includes it.
        each = self.replaced * self.job_cost
        L._job_cost = float(self.job_cost)
        L._cuts_replaced = bool(self.replace_cuts and self.replaced > 0)
        L.add_component(REPLACED, self.name, kind="cost", values=each, default=each, bought_from_firms=True)

    def cash_for_sales(self, L):
        """What each firm can pay in cash this year for firms it buys without borrowing: its money balance (`MONEY`,
        when `money_stocks` is on) plus its earnings less what it pays out to its owners (`payout`, or the part
        `paid_out` of its earnings before the account firm by firm has one), less what it paid last year as other
        prices. A buyer pays the rest of a price in its own shares (core.py)."""
        earned = np.maximum(L.earnings(), 0.0)
        if PAYOUT in L.extra and self.payout_holders is not None:
            out = np.maximum(L.extra[PAYOUT], 0.0) * L.shared["wage"]
        else:
            out = self.paid_out * earned
        other = L.extra[PAID_AS_PRICE] - L.extra.get(PAID_FOR_FIRMS, 0.0) if PAID_AS_PRICE in L.extra else 0.0
        flow = np.maximum(earned - out - np.maximum(other, 0.0), 0.0)
        if self.money_stocks and self._money_ready and MONEY in L.extra:
            return np.maximum(L.extra[MONEY], 0.0) + flow
        return flow

    def money_state(self):
        return self._money_state

    def start(self, L):
        L.set_cash_rule(self.cash_for_sales)
        if self.money_stocks:
            L.add_money(MONEY, self.name, self.money_state)
        L.add_component(PRICE_CUT, self.name)
        L.add_component(SHORTFALL, self.name, group=SHORTFALL, unpriced=True)
        L.add_component(CARRIED, self.name, kind="cost", unpriced=True)
        L.add_component(LOSS_BEYOND, self.name, kind="income")
        L.add_component(BENEFIT_TAX, self.name, kind="income", transfers=True)
        self.prev_out_of_work = max(float(L.shared["workforce"] - L.n.sum()), 0.0)
        return {"unsold": 0.0, "sold_part": 1.0, "sales_cut": 0.0, "bought_not_built": 0.0, "sales_account": {}, "kept_part": 0.0,
                "deficit_part": 0.0, "benefit_paid": 0.0, "benefit_recipients": 0.0, "accumulation_differential": 1.0, "accumulation_share": 1.0, "crisis_of_capital": 0.0,
                "plant_unpaid": 0.0, "payers_part": 1.0, "plant_lent_part": 0.0, "plant_debt_part": 0.0, "sales_growth_top_percent": 0.0,
                "sales_growth_rest": 0.0, "sales_growth_spread": 0.0, "money_stocks_on": 0.0, "firms_money": 0.0,
                "owners_money": 0.0, "wage_earners_money": 0.0, "deposits_created": 0.0, "deposits_repaid": 0.0,
                "equity_for_losses_paid": 0.0}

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
        # Holders of debt that are not firms: what they received as income, and what they lent the government less
        # what it repaid them. A repayment is no income.
        # A price, such as for shares, is no income either.
        # A party that holds money, such as a fund, keeps what it receives, so it is no owners' income to pay out.
        owning = [p for p in sorted(flows) if p not in (WAGE_EARNERS, GOVERNMENT, OWNERS, RETIRED) and p not in L.buyers
                  and p not in L.holds]
        holders = sum(flows[p]["received"] - flows[p].get("loans_received", 0.0) - flows[p].get("price_received", 0.0)
                      for p in owning)
        holders_lent = sum(flows[p].get("loans_paid", 0.0) - flows[p].get("loans_received", 0.0) for p in owning)
        # What firms received less what they paid, from the core's record of transfers. A firm that closed in the
        # year took no part in them, so this is also the total of the firms' components that record them.
        record = A.get("transfers", {})
        to_firms = sum(record[label].get("to_firms", 0.0) for label in sorted(record))
        lent, repaid = float(A.get("household_debt_lent", 0.0)), float(A.get("household_debt_repaid", 0.0))

        # What owners lent the government in the year, less what it repaid them (loans in the record of transfers),
        # through firms and as holders that are not firms. It is part of what the government received, and owners
        # do not spend it. Nor do they spend what firms paid as a price, such as for public services taken over.
        borrowed = sum(row.get("lent_to_government", 0.0) for row in A.get("transfers", {}).values()) + holders_lent
        as_price = sum(row.get("paid_as_price", 0.0) - row.get("received_as_price", 0.0)
                       for row in A.get("transfers", {}).values())
        # The owners of firms as a class (see SALES OF FIRMS AND SHARES): what they received as the price of firms and
        # shares they sold, what they paid for firms and shares, and what they paid into funds out of what firms paid
        # out to them. The first two add to and take from the money they have for equipment and to lend; the third
        # comes out of what they lay out on goods.
        mine = flows.get(OWNERS, {})
        sold_for = float(mine.get("sale_received", 0.0))
        bought_for = float(mine.get("sale_paid", 0.0))
        into_funds = float(mine.get("price_paid", 0.0)) - bought_for
        # A party's part of each firm's payout, paid to it as an owner (pay_owning_parties), comes out of the payout too.
        to_owning = sum(row.get("paid_to_owners", 0.0) for row in A.get("transfers", {}).values())
        into_funds += to_owning
        # The rise over the year in the money that agencies hold: owners' saving, held for them until the agency pays it out.
        if flows:
            held_now = sum(float(flows[p].get("holds") or 0.0) for p in sorted(flows) if p in L.agencies)
            agencies_rise, self.agencies_held = held_now - self.agencies_held, held_now
        else:
            agencies_rise = 0.0
        as_price -= float(mine.get("price_received", 0.0)) - float(mine.get("price_paid", 0.0))
        sales_to_firms = sum(row.get("sales_to_firms", 0.0) for row in A.get("transfers", {}).values())

        # What each party had to spend.
        # Retired people (ages module) spend all they receive, as wage earners do, so they are counted with them.
        retired = float(flows.get(RETIRED, {}).get("received", 0.0))
        self._settled_money = None
        if self.money_stocks and self._step >= 2:
            return self._reckon_money(L, asked, wages, priced, outlays, goods, offered, flows, net, organs,
                                      holders, to_firms, lent, repaid, borrowed, as_price, sold_for, bought_for,
                                      into_funds, to_owning, agencies_rise, sales_to_firms, retired)
        has_wages = (max(wages + net.get(WAGE_EARNERS, 0.0) + lent - repaid, 0.0) + retired
                     + self.carried[WAGE_EARNERS])
        # The government buys through the agencies that a module names as buyers. What it collects and does not
        # pay out it holds, and uses before it borrows: money held buys nothing.
        has_government = organs + self.carried[GOVERNMENT]
        # The equipment of the jobs that firms added last year. With the capacity module on, only the jobs that
        # equipment did not already hold need equipment: people taken back on into idle equipment need none.
        # A job whose equipment owners had no money for last year is still on order (capacity module).
        held = plant_held(L)
        cuts = cuts_ordered(L)
        for_cuts = 0.0 if cuts is None else float(cuts.sum())
        if held is None:
            added = float(A.get("jobs_created", 0.0))
            ordered = building = self.job_cost * wage * (added + for_cuts)
            jobs = s_jobs = cut_jobs = s_order = order = None
        else:
            jobs = np.maximum(n - held, 0.0)
            s_jobs = startup_jobs_ordered(L)
            if s_jobs is None or self.startup_job_cost is None:
                s_jobs = np.zeros(len(L))
                s_order = np.zeros(len(L))
            else:
                s_order = s_jobs * (self.startup_job_cost * wage)
            cut_jobs = np.zeros(len(L)) if cuts is None else cuts
            order = s_order + self.job_cost * wage * ((jobs - s_jobs) + cut_jobs)
            ordered = building = float(order.sum())
        # The equipment replaced, which firms priced for and bought from firms. Net building, as the national accounts
        # count it, is all building less the wear of all equipment: idle equipment wears out too and is not replaced.
        replacement = float((n * wage * L.components.get(REPLACED, 0.0)).sum())
        idle = 0.0 if held is None else float(np.maximum(held - n, 0.0).sum())
        # What is paid out is below nothing after a year in which owners lost more than they earned: they
        # then pay money into the firms to meet the wages that sales did not pay back, and buy no goods.
        outlay = max(self.payout, 0.0) * wage
        self.firm = None
        if self.by_firm and held is not None:
            # Firm by firm: each firm's order, and what it pays out. A firm pays its usual payout in full while its
            # order of equipment is at most `pays_below` times its income of last year; otherwise it pays the part
            # `growing_pays` of it. Holders of debt pay out of the interest they receive as owners do. A firm that paid
            # a price pays it before it pays its owners: it pays out no more than its earnings less the price.
            usual = np.maximum(L.extra[PAYOUT], 0.0) if self.payout_holders is not None else n * asked
            if self.payout_holders is None:
                self.payout_holders = 0.0
            earned = np.maximum(L.earnings(), 0.0)
            ord_tol = ROUNDING * wage * np.maximum(n, 1.0) if L.allow_losses else 0.0
            pays = order <= self.pays_below * earned + ord_tol
            paid = np.where(pays, 1.0, self.growing_pays) * usual * wage
            # The price of firms and shares does not cut the payout (see SALES OF FIRMS AND SHARES).
            price = L.extra[PAID_AS_PRICE] if PAID_AS_PRICE in L.extra else np.zeros(len(L))
            gross = np.abs(price)
            if PAID_FOR_FIRMS in L.extra:
                price = price - L.extra[PAID_FOR_FIRMS]
            # A firm that paid only for firms and shares paid no other price. The subtraction can leave a few parts in
            # 10^16 of what it paid or earned, which is rounding and no price: it would cut the firm's payout to its earnings.
            scale_p = np.maximum(np.maximum(gross, earned), paid) if L.allow_losses else np.maximum(gross, earned)
            price = np.where(price > ROUNDING * scale_p, price, 0.0)
            paid = np.where(price > 0, np.minimum(paid, np.maximum(earned - price, 0.0)), paid)
            outlay = float(paid.sum()) + max(self.payout_holders, 0.0) * wage
            self.firm = {"jobs": jobs, "startup_jobs": s_jobs, "startup_order": s_order, "cut_jobs": cut_jobs,
                         "order": order, "usual": usual, "paid": paid, "pays": pays, "held": held}

        # What each bought. Wage earners and the government spend all they have. If that is more than
        # everything offered, each buys in proportion and keeps the rest of its money for next year.
        first = has_wages + has_government
        part = min(1.0, goods / first) if first > 0 else 1.0
        by_wages, by_government = has_wages * part, has_government * part
        self.carried = {WAGE_EARNERS: has_wages - by_wages, GOVERNMENT: has_government - by_government}
        rest = max(goods - by_wages - by_government, 0.0)
        save_rate = self.owners_save if self._step >= 2 else 0.0
        on_goods = max((1.0 - save_rate) * max(outlay - into_funds, 0.0), 0.0)   # owners lay out what they did not save or pay into funds
        by_owners = min(on_goods + building, rest)
        unsold = rest - by_owners
        if unsold < 1e-12 * offered:                      # a rounding error is not unsold goods
            by_owners, unsold = rest, 0.0
        if self.firm is not None:
            # What owners had left for equipment and to lend after the payout, with what they received for firms and
            # shares they sold, less what they paid for others, and what firms received for parts they sold.
            self.firm["money"] = max(rest - min(on_goods, rest) + sold_for - bought_for + sales_to_firms, 0.0)
        if self.plant_waits:
            # Firms keep their payout and delay building: what owners had no money for is equipment not bought,
            # and its jobs stay on order for next year.
            building = min(building, max(by_owners - min(on_goods, by_owners), 0.0))
        # Idle equipment (and unreplaced cost-cutting equipment when `replace_cuts` is off) wears out at `Capacity.wear`.
        cut_plant = cuts_held(L)
        if cut_plant is None:
            unreplaced_cuts = 0.0
        elif getattr(L, "_cuts_replaced", False) and held is not None:
            act_sh = np.where(held > 0, np.minimum(1.0, L.n / np.where(held > 0, held, 1.0)), 1.0)
            unreplaced_cuts = float((cut_plant * (1.0 - act_sh)).sum())
        else:
            unreplaced_cuts = float(cut_plant.sum())
        worn = idle + unreplaced_cuts
        net_building = building - idle_wear_rate(L, self.replaced) * self.job_cost * wage * worn
        # What each firm sold, and the part of its loss beyond the earnings it priced for: its lenders lend it that.
        plant = min(building, by_owners)
        # An agency that names the firms it buys from spends with them what it received, in the part it bought.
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
        if L.allow_losses:
            income = priced - unsold + to_firms + holders     # owners' money income of the year (with losses counted)
            had = income - borrowed + repaid - lent - as_price - to_owning
        else:
            income = priced - unsold + beyond + to_firms + holders
            had = income - borrowed + repaid - lent - beyond - as_price - to_owning
        # What is paid out to owners moves part of the way toward the paid-out part of the year's income.
        # What firms kept is the result: what owners earned less what was paid out to them.
        self.payout += self.payout_follows * (self.paid_out * income / wage - self.payout)
        return {"offered": offered, "wages": wages, "priced_earnings": priced,
                "bought_by_wage_earners": by_wages, "bought_by_government": by_government,
                "bought_by_owners": by_owners, "bought_by_firms": outlays, "unsold": unsold,
                "wage_earners_had": has_wages, "government_had": has_government,
                "owners_had": had, "owners_income": income, "holders_income": holders,
                "owners_saved": had - by_owners + agencies_rise,
                "owners_on_goods": on_goods,
                "held_for_owners_by_agencies": agencies_rise, "paid_to_owning_parties": to_owning,
                "owners_short": max(on_goods + ordered - by_owners, 0.0),
                "lent_to_firms": 0.0 if L.allow_losses else beyond,
                "loss_beyond_markup": beyond,
                "paid_into_funds": into_funds, "owners_sold_for": sold_for, "owners_bought_for": bought_for,
                "owners_outlay": outlay, "kept": income - outlay, "building": building, "building_ordered": ordered,
                "building_for_cuts": self.job_cost * wage * for_cuts,
                "replacement": replacement,
                "net_building": net_building, "lent": lent, "repaid": repaid,
                "borrowed_by_government": borrowed, "to_firms": to_firms, "paid_as_price": as_price,
                "kept_for_next_year": self.carried[WAGE_EARNERS] + self.carried[GOVERNMENT]}

    def _reckon_money(self, L, asked, wages, priced, outlays, goods, offered, flows, net, organs,
                      holders, to_firms, lent, repaid, borrowed, as_price, sold_for, bought_for,
                      into_funds, to_owning, agencies_rise, sales_to_firms, retired):
        """Reckon the year just ended with stocks of money carried by firms and parties (`money_stocks` on)."""
        A, wage, n, count = L.accounts, L.shared["wage"], L.n, len(L)
        wages_firm = n * wage * L.own_pay()
        priced_firm = n * wage * asked
        outlays_firm = n * wage * L.outlays_on_firms()
        if L.allow_losses and "cost lag beyond markup" in L.components:
            raw_cva = n * L.components["cost lag beyond markup"]
            cva_firm = raw_cva - n * (float(raw_cva.sum()) / max(float(n.sum()), 1e-300))
        else:
            cva_firm = np.zeros(count)

        # 1. Opening stocks of money at the start of the year accounted.
        if self._step == 2:
            M_0 = ((float(A["opening_deposits"]) if "opening_deposits" in A else self.opening_deposits_share * offered)
                   + float(A.get("opening_household_deposits", 0.0)))
            f_sh, w_sh = self.firm_deposit_share, self.wage_deposit_share
            o_sh = max(1.0 - f_sh - w_sh, 0.0)
            s0 = n * L.p
            m_open = (f_sh * M_0) * s0 / s0.sum() if s0.sum() > 0 else np.full(count, (f_sh * M_0) / max(count, 1))
            m_wages_open = w_sh * M_0
            self._wages_buffer = m_wages_open
            m_gov_open = 0.0
            m_owners_open = o_sh * M_0
            opening_total = M_0 + self._opening_holds
        else:
            m_open = np.maximum(L.extra[MONEY].copy(), 0.0)
            ended_m = max(self._last_firm_total - float(m_open.sum()), 0.0)
            m_owners_open = self._owners_money + ended_m
            m_wages_open = self._wages_money
            m_gov_open = self.carried[GOVERNMENT]
            opening_total = None

        holds_now = sum(float(v) for v in L.holds.values())
        last_loss_eq = L.extra[LAST_LOSS_EQ].copy() if (L.allow_losses and LAST_LOSS_EQ in L.extra) else np.zeros(count)
        trans_firms = (L.extra[FIRM_NET_CASH].copy() if FIRM_NET_CASH in L.extra else np.zeros(count)) - last_loss_eq
        to_owner_firm = L.extra[PAID_TO_OWNERS].copy() if PAID_TO_OWNERS in L.extra else np.zeros(count)
        price_paid_firm = L.extra[PAID_AS_PRICE].copy() if PAID_AS_PRICE in L.extra else np.zeros(count)
        corp_firms = L.extra[_CORP_NET_CASH].copy() if _CORP_NET_CASH in L.extra else np.zeros(count)
        corp_bank_lent = float(A.get("corp_bank_lent", 0.0))
        corp_bank_repaid = float(A.get("corp_bank_repaid", 0.0))
        corp_nb_lent = float(A.get("corp_nb_lent", 0.0))
        corp_nb_repaid = float(A.get("corp_nb_repaid", 0.0))
        corp_wage_repaid = float(A.get("corp_wage_repaid", 0.0))
        has_bank = L.extra[_HAS_BANK].copy() if _HAS_BANK in L.extra else np.full(count, 1.0 - 0.325)
        lender_cut = L.extra[_LENDER_CUT].copy() if _LENDER_CUT in L.extra else np.ones(count)

        hh_bank_lent = float(A["household_bank_lent"]) if "household_bank_lent" in A else 0.0
        hh_bank_repaid = float(A["household_bank_repaid"]) if "household_bank_repaid" in A else 0.0
        hh_nb_lent = lent - hh_bank_lent
        hh_nb_repaid = repaid - hh_bank_repaid

        wages_trans = net.get(WAGE_EARNERS, 0.0) + net.get(RETIRED, 0.0)
        owner_parties = [p for p in sorted(flows) if p not in (WAGE_EARNERS, RETIRED)
                         and p not in L.buyers and p not in L.holds]
        owners_trans_cash = sum(net[p] for p in owner_parties) + (self._last_loss_eq_paid if L.allow_losses else 0.0)

        # 2. Wage earners and government buying agencies.
        total_wages_cash = m_wages_open + wages + wages_trans + lent - repaid + corp_wage_repaid
        buf = min(self._wages_buffer, max(total_wages_cash, 0.0))
        has_wages = max(total_wages_cash - buf, 0.0)
        has_government = m_gov_open + organs
        first_sum = has_wages + has_government
        part = min(1.0, goods / first_sum) if first_sum > 0 else 1.0
        by_wages, by_government = has_wages * part, has_government * part
        self.carried = {WAGE_EARNERS: has_wages - by_wages, GOVERNMENT: has_government - by_government}
        m_wages_end = total_wages_cash - by_wages
        m_gov_end = self.carried[GOVERNMENT]
        rest = max(goods - by_wages - by_government, 0.0)

        # 3. Planned payouts and equipment orders.
        held = plant_held(L)
        cuts = cuts_ordered(L)
        for_cuts = 0.0 if cuts is None else float(cuts.sum())
        if held is None:
            added = float(A.get("jobs_created", 0.0))
            ordered = self.job_cost * wage * (added + for_cuts)
            jobs = s_jobs = cut_jobs = s_order = order = None
        else:
            jobs = np.maximum(n - held, 0.0)
            s_jobs = startup_jobs_ordered(L)
            if s_jobs is None or self.startup_job_cost is None:
                s_jobs = np.zeros(count)
                s_order = np.zeros(count)
            else:
                s_order = s_jobs * (self.startup_job_cost * wage)
            cut_jobs = np.zeros(count) if cuts is None else cuts
            order = s_order + self.job_cost * wage * ((jobs - s_jobs) + cut_jobs)
            ordered = float(order.sum())
        replacement = float((n * wage * L.components.get(REPLACED, 0.0)).sum())
        idle = 0.0 if held is None else float(np.maximum(held - n, 0.0).sum())
        outlay = max(self.payout, 0.0) * wage
        self.firm = None
        if self.by_firm and held is not None:
            usual = np.maximum(L.extra[PAYOUT], 0.0) if self.payout_holders is not None else n * asked
            if self.payout_holders is None:
                self.payout_holders = 0.0
            earned = np.maximum(L.earnings(), 0.0)
            ord_tol = ROUNDING * wage * np.maximum(n, 1.0) if L.allow_losses else 0.0
            pays = order <= self.pays_below * earned + ord_tol
            paid = np.where(pays, 1.0, self.growing_pays) * usual * wage
            price_o = L.extra[PAID_AS_PRICE] if PAID_AS_PRICE in L.extra else np.zeros(count)
            gross = np.abs(price_o)
            if PAID_FOR_FIRMS in L.extra:
                price_o = price_o - L.extra[PAID_FOR_FIRMS]
            scale_po = np.maximum(np.maximum(gross, earned), paid) if L.allow_losses else np.maximum(gross, earned)
            price_o = np.where(price_o > ROUNDING * scale_po, price_o, 0.0)
            paid = np.where(price_o > 0, np.minimum(paid, np.maximum(earned - price_o, 0.0)), paid)
            outlay = float(paid.sum()) + max(self.payout_holders, 0.0) * wage
            self.firm = {"jobs": jobs, "startup_jobs": s_jobs, "startup_order": s_order, "cut_jobs": cut_jobs,
                         "order": order, "usual": usual, "paid": paid, "pays": pays, "held": held}
            target_priv = max(float(paid.sum()) - to_owning, 0.0)
            w_priv = np.maximum(paid - to_owner_firm, 0.0)
            want_priv_div = (target_priv * w_priv / w_priv.sum() if w_priv.sum() > 0
                             else (paid * (target_priv / paid.sum()) if paid.sum() > 0 else np.zeros(count)))
            d_p = self.debt_parts(L, held)
        else:
            target_priv = max(outlay - to_owning, 0.0)
            w_priv = np.maximum(priced_firm + cva_firm, 0.0) if L.allow_losses else np.maximum(priced_firm, 0.0)
            want_priv_div = (target_priv * w_priv / w_priv.sum() if w_priv.sum() > 0
                             else np.full(count, target_priv / max(count, 1)))
            d_p = None

        named = []
        named_raw = []
        if self.named:
            for p in sorted(flows):
                attribute = L.orders.get(p) if p in L.buyers else None
                weight = np.maximum(L.extra[attribute], 0.0) if attribute in L.extra else None
                if weight is not None and weight.sum() > 0 and flows[p]["received"] > 0:
                    w_norm = weight / weight.sum()
                    named.append((flows[p]["received"] * part, w_norm))
                    named_raw.append((float(flows[p]["received"]), w_norm))
        on_named = sum(amount for amount, _ in named)

        m_owners_pre = m_owners_open + owners_trans_cash + (corp_nb_repaid - corp_nb_lent) + (hh_nb_repaid - hh_nb_lent)
        planned_on_goods = max((1.0 - self.owners_save) * max(outlay - into_funds, 0.0), 0.0)
        pos_price = np.maximum(price_paid_firm, 0.0)
        equip_jobs = held if held is not None else n
        firm_assets = (self.job_cost * wage * equip_jobs + m_open
                       + np.maximum(L.extra.get(HELD, 0.0), 0.0)
                       + np.maximum(L.extra.get("household debt held", 0.0), 0.0)
                       + np.maximum(L.extra.get("corporate loans held", 0.0), 0.0))

        def eval_pass(on_g, pl, allow_snap=True):
            if self.credit_leads_investment:
                pl_eff = min(pl, goods)
                after_plant = max(goods - pl_eff, 0.0)
                part_wg = min(1.0, after_plant / first_sum) if first_sum > 0 else 1.0
                by_w_p, by_gov_p = has_wages * part_wg, has_government * part_wg
                rest_on_g = max(after_plant - by_w_p - by_gov_p, 0.0)
                eff_on_g = min(on_g, rest_on_g)
                uns = max(rest_on_g - eff_on_g, 0.0)
                if allow_snap and uns < 1e-12 * offered:
                    if on_g > 0:
                        eff_on_g, uns = rest_on_g, 0.0
                    elif part_wg < 1.0 and first_sum > 0:
                        if has_wages >= has_government:
                            by_w_p, uns = max(after_plant - by_gov_p, 0.0), 0.0
                        else:
                            by_gov_p, uns = max(after_plant - by_w_p, 0.0), 0.0
                by_o = pl_eff + eff_on_g
                named_p = [(amt * part_wg, w) for amt, w in named_raw]
                on_named_p = sum(amt for amt, _ in named_p)
                spent_p = {"consumption": by_w_p + eff_on_g, "plant": pl_eff + replacement,
                           "government": max(by_gov_p - on_named_p, 0.0), "firms": outlays - replacement, "named": named_p}
            else:
                pl_eff = pl
                by_w_p, by_gov_p = by_wages, by_government
                by_o = min(on_g + pl, rest)
                uns = rest - by_o
                if allow_snap and uns < 1e-12 * offered:
                    by_o, uns = rest, 0.0
                eff_on_g = max(by_o - pl, 0.0)
                spent_p = {"consumption": by_wages + eff_on_g, "plant": pl + replacement,
                           "government": max(by_government - on_named, 0.0), "firms": outlays - replacement, "named": named}
            sold_res = self.sell(L, asked, spent_p, uns)
            net_sales = sold_res["sold"] - wages_firm - outlays_firm + cva_firm
            beyond_v = sold_res["beyond"]
            if L.allow_losses:
                after_b = m_open + net_sales + trans_firms + corp_firms
                deficit = np.maximum(-after_b, 0.0)
                price_lent = np.minimum(deficit, pos_price)
                op_deficit = np.maximum(deficit - price_lent, 0.0)
                cash0 = np.maximum(after_b, 0.0)
                priv_div = np.minimum(want_priv_div, cash0)
                cash1 = cash0 - priv_div
                m_own_avail0 = m_owners_pre + float(priv_div.sum())
                if self.equity_for_losses > 0.0:
                    want_eq = np.where(n > 0, np.minimum(op_deficit, self.equity_for_losses * firm_assets), 0.0)
                    eq_cap = 0.5 * max(m_own_avail0, 0.0)
                    if float(A.get("money_stocks_on", 0.0)) > 0.0:
                        eq_cap = min(eq_cap, 0.5 * max(float(A.get("owners_money", 0.0)), 0.0))
                    tot_want_eq = float(want_eq.sum())
                    loss_eq = want_eq * min(1.0, eq_cap / tot_want_eq) if tot_want_eq > 0 else np.zeros(count)
                else:
                    loss_eq = np.zeros(count)
                uncov = op_deficit - loss_eq
                m_own_avail = m_own_avail0 - float(loss_eq.sum())
            else:
                after_b = m_open + net_sales + beyond_v + trans_firms + corp_firms
                deficit = np.maximum(-after_b, 0.0)
                price_lent = np.minimum(deficit, pos_price)
                loss_eq = np.zeros(count)
                uncov = beyond_v + np.maximum(deficit - price_lent, 0.0)
                cash0 = np.maximum(after_b, 0.0)
                priv_div = np.minimum(want_priv_div, cash0)
                cash1 = cash0 - priv_div
                m_own_avail = m_owners_pre + float(priv_div.sum())
            adv_s = price_lent + uncov
            want_adv_nb = adv_s * (1.0 - has_bank)
            if want_adv_nb.sum() <= max(m_own_avail, 0.0):
                adv_nb = want_adv_nb
            else:
                # Non-bank owners lend up to what they hold; banked firms draw the rest from their banks.
                banked = has_bank > 0
                unbanked_need = float(adv_s[~banked].sum())
                room_nb = max(m_own_avail - unbanked_need, 0.0)
                banked_want = float(want_adv_nb[banked].sum())
                scale_b = min(1.0, room_nb / banked_want) if banked_want > 0 else 0.0
                if L.allow_losses:
                    unbanked_scale = min(1.0, max(m_own_avail, 0.0) / unbanked_need) if unbanked_need > 0 else 1.0
                    adv_nb = np.where(banked, want_adv_nb * scale_b, adv_s * unbanked_scale)
                else:
                    adv_nb = np.where(banked, want_adv_nb * scale_b, np.minimum(adv_s, max(m_own_avail, 0.0) / max((~banked).sum(), 1)))
                if adv_nb.sum() > max(m_own_avail, 0.0) and adv_nb.sum() > 0:
                    adv_nb = adv_nb * (max(m_own_avail, 0.0) / adv_nb.sum())
            adv_interfirm = np.zeros(count)
            if L.allow_losses:
                unbanked_rem = np.where(has_bank > 0, 0.0, np.maximum(adv_s - adv_nb, 0.0))
                rem_u = float(unbanked_rem.sum())
                if rem_u > 0.0 and cash1.sum() > 0.0:
                    take_if = min(rem_u, float(cash1.sum()))
                    adv_interfirm = unbanked_rem * (take_if / rem_u)
                    cash1 = cash1 - cash1 * (take_if / float(cash1.sum()))
            adv_bank = adv_s - adv_nb - adv_interfirm
            m_own_after_adv = max(m_own_avail - float(adv_nb.sum()), 0.0)
            if self.credit_leads_investment:
                m_own_for_plant = m_own_after_adv
                if self.firm is not None:
                    order_v = self.firm["order"]
                    if self.startup_external:
                        last_p = L.extra[LAST_PRICE]
                        new_f = (last_p <= 0) & (last_p > 0).any()
                        internal_order = np.where(new_f, np.maximum(order_v - self.firm["startup_order"], 0.0), order_v)
                    else:
                        internal_order = order_v
                    first_cap = np.minimum(internal_order, cash1)
                    lack_cap = order_v - first_cap
                    bank_cap = lack_cap * d_p * has_bank * lender_cut
                    nb_want = lack_cap * (1.0 - d_p * has_bank)
                    need_own = float(nb_want.sum())
                    s_own = min(1.0, m_own_for_plant / need_own) if need_own > 0 else 1.0
                    nb_avail = nb_want * s_own
                    ext_avail = bank_cap + nb_avail
                    fin_cap = float(first_cap.sum() + ext_avail.sum())
                    if first_cap.sum() >= pl_eff:
                        first_v = first_cap * (pl_eff / first_cap.sum()) if pl_eff > 0 and first_cap.sum() > 0 else np.zeros(count)
                        loans_v = plant_bank = plant_nb = plant_lent = put_in = np.zeros(count)
                    else:
                        first_v = first_cap
                        rem_l = max(pl_eff - float(first_v.sum()), 0.0)
                        scale_ext = min(1.0, rem_l / float(ext_avail.sum())) if ext_avail.sum() > 0 else 0.0
                        loans_v = ext_avail * scale_ext
                        plant_bank = bank_cap * scale_ext
                        nb_used = nb_avail * scale_ext
                        with np.errstate(divide="ignore", invalid="ignore"):
                            nb_debt_share = np.where(nb_want > 0, (lack_cap * d_p * (1.0 - has_bank)) / np.where(nb_want > 0, nb_want, 1.0), 0.0)
                        plant_nb = nb_debt_share * nb_used
                        plant_lent = plant_bank + plant_nb
                        put_in = np.maximum(nb_used - plant_nb, 0.0)
                    owners_plant_out = float(plant_nb.sum() + put_in.sum())
                else:
                    fin_cap = float(cash1.sum()) + m_own_for_plant
                    from_f = min(pl_eff, float(cash1.sum()))
                    first_v = cash1 * (from_f / float(cash1.sum())) if from_f > 0 and cash1.sum() > 0 else np.zeros(count)
                    loans_v = plant_bank = plant_nb = plant_lent = put_in = np.zeros(count)
                    owners_plant_out = max(pl_eff - float(first_v.sum()), 0.0)
                m_own_after_plant = max(m_own_after_adv - owners_plant_out, 0.0)
                feasible_pl = min(ordered, fin_cap, goods)
                feasible_on_g = min(planned_on_goods, rest_on_g, m_own_after_plant)
            else:
                feasible_on_g = min(planned_on_goods, rest, m_own_after_adv)
                m_own_for_plant = max(m_own_after_adv - min(eff_on_g, m_own_after_adv), 0.0)
                if self.firm is not None:
                    order_v = self.firm["order"]
                    if self.startup_external:
                        last_p = L.extra[LAST_PRICE]
                        new_f = (last_p <= 0) & (last_p > 0).any()
                        internal_order = np.where(new_f, np.maximum(order_v - self.firm["startup_order"], 0.0), order_v)
                    else:
                        internal_order = order_v
                    first_cap = np.minimum(internal_order, cash1)
                    lack_cap = order_v - first_cap
                    ext_ratio = 1.0 - d_p * has_bank * (1.0 - lender_cut)
                    max_ext = lack_cap * ext_ratio
                    with np.errstate(divide="ignore", invalid="ignore"):
                        f_bank = np.where(ext_ratio > 0, d_p * has_bank * lender_cut / np.where(ext_ratio > 0, ext_ratio, 1.0), 0.0)
                        f_nb_debt = np.where(ext_ratio > 0, d_p * (1.0 - has_bank) / np.where(ext_ratio > 0, ext_ratio, 1.0), 0.0)
                    f_own = 1.0 - f_bank
                    need_own = float((max_ext * f_own).sum())
                    s_own = min(1.0, m_own_for_plant / need_own) if need_own > 0 else 1.0
                    ext_avail = max_ext * s_own
                    fin_cap = float(first_cap.sum() + ext_avail.sum())
                    if first_cap.sum() >= pl:
                        first_v = first_cap * (pl / first_cap.sum()) if pl > 0 and first_cap.sum() > 0 else np.zeros(count)
                        loans_v = np.zeros(count)
                    else:
                        first_v = first_cap
                        rem_l = max(pl - float(first_v.sum()), 0.0)
                        loans_v = ext_avail * (rem_l / float(ext_avail.sum())) if ext_avail.sum() > 0 else np.zeros(count)
                    plant_bank = f_bank * loans_v
                    plant_nb = f_nb_debt * loans_v
                    plant_lent = plant_bank + plant_nb
                    put_in = np.maximum(loans_v - plant_lent, 0.0)
                    owners_plant_out = float(plant_nb.sum() + put_in.sum())
                else:
                    fin_cap = float(cash1.sum()) + m_own_for_plant
                    from_f = min(pl, float(cash1.sum()))
                    first_v = cash1 * (from_f / float(cash1.sum())) if from_f > 0 and cash1.sum() > 0 else np.zeros(count)
                    loans_v = plant_bank = plant_nb = plant_lent = put_in = np.zeros(count)
                    owners_plant_out = max(pl - float(first_v.sum()), 0.0)
                m_own_after_plant = m_own_after_adv
                goods_cap = max(rest - feasible_on_g, 0.0) if self.plant_waits else max(rest, 0.0)
                feasible_pl = min(ordered, fin_cap, goods_cap)
            return (by_o, uns, eff_on_g, sold_res, cash1, first_v, loans_v, price_lent, uncov, loss_eq,
                    adv_bank, plant_bank, plant_nb, plant_lent, put_in, owners_plant_out,
                    m_own_after_adv, feasible_on_g, fin_cap, feasible_pl, by_w_p, by_gov_p, m_own_after_plant)

        if self.credit_leads_investment:
            plant = min(ordered, goods)
            on_goods = min(planned_on_goods, max(goods - plant - by_wages - by_government, 0.0) if first_sum + plant <= goods else planned_on_goods)
        else:
            on_goods = min(planned_on_goods, rest)
            plant = min(ordered, max(rest - on_goods, 0.0) if self.plant_waits else rest)
        allow_snap = True
        tol_fp = 1e-12 * max(offered, 1.0)
        for it in range(500 if L.allow_losses else 80):
            res = eval_pass(on_goods, plant, allow_snap=allow_snap)
            (by_owners, unsold, eff_on_goods, sold_res, cash1, first_v, loans_v, price_lent, uncov, loss_eq,
             adv_bank, plant_bank, plant_nb, plant_lent, put_in, owners_plant_out,
             m_own_after_adv, feasible_on_g, fin_cap, feasible_pl, by_w_p, by_gov_p, m_own_after_plant) = res
            if eff_on_goods > m_own_after_plant + tol_fp:
                allow_snap = False
            ok_g = eff_on_goods <= m_own_after_plant + tol_fp and abs(feasible_on_g - on_goods) <= tol_fp
            ok_p = plant <= fin_cap + tol_fp and abs(feasible_pl - plant) <= tol_fp
            if ok_g and ok_p:
                break
            if self.credit_leads_investment:
                if it >= 30:
                    on_goods = 0.5 * (on_goods + feasible_on_g)
                    plant = 0.5 * (plant + feasible_pl)
                else:
                    on_goods = feasible_on_g
                    plant = feasible_pl
            else:
                on_goods = min(on_goods, feasible_on_g)
                plant = min(plant, feasible_pl)
        else:
            res = eval_pass(on_goods, plant, allow_snap=allow_snap)
            (by_owners, unsold, eff_on_goods, sold_res, cash1, first_v, loans_v, price_lent, uncov, loss_eq,
             adv_bank, plant_bank, plant_nb, plant_lent, put_in, owners_plant_out,
             m_own_after_adv, feasible_on_g, fin_cap, feasible_pl, by_w_p, by_gov_p, m_own_after_plant) = res

        if self.credit_leads_investment:
            by_wages, by_government = by_w_p, by_gov_p
            self.carried = {WAGE_EARNERS: max(has_wages - by_wages, 0.0), GOVERNMENT: max(has_government - by_government, 0.0)}
            m_wages_end = total_wages_cash - by_wages
            m_gov_end = self.carried[GOVERNMENT]
        building = plant
        on_goods = eff_on_goods
        self.sold = sold_res
        m_firms_end = np.maximum(cash1 - first_v, 0.0)
        m_owners_end = max(m_own_after_adv - on_goods - owners_plant_out, 0.0)
        sales_bank_lent = adv_bank + plant_bank
        deposits_created = corp_bank_lent + hh_bank_lent + float(sales_bank_lent.sum())
        deposits_repaid = corp_bank_repaid + hh_bank_repaid

        self._money_ready = True
        self._last_firm_total = float(m_firms_end.sum())
        self._owners_money = float(m_owners_end)
        self._wages_money = float(m_wages_end)
        self._last_holds = holds_now
        self._money_state = {
            "ready": True,
            "firm_total": self._last_firm_total,
            "parties": {WAGE_EARNERS: float(m_wages_end), OWNERS: float(m_owners_end), _GOV_BUYERS: float(m_gov_end)},
            "holds_snapshot": float(holds_now),
            "opening_total": opening_total,
            "deposits_created": float(deposits_created),
            "deposits_repaid": float(deposits_repaid),
        }
        m_own_for_plant_end = m_own_after_adv if self.credit_leads_investment else max(m_own_after_adv - on_goods, 0.0)
        self._settled_money = {
            "m_firms": m_firms_end, "sales_bank_lent": sales_bank_lent, "uncovered": uncov, "loss_eq": loss_eq,
            "price_lent": price_lent, "cash1": cash1, "first": first_v, "loans": loans_v,
            "plant_lent": plant_lent, "put_in": put_in, "pos_price": pos_price,
            "m_own_for_plant": m_own_for_plant_end, "plant_bank": plant_bank,
            "deposits_created": deposits_created, "deposits_repaid": deposits_repaid,
        }
        if self.firm is not None:
            self.firm["money"] = (float(cash1.sum() + pos_price.sum())
                                  + m_own_for_plant_end + float(plant_bank.sum()))

        cut_plant = cuts_held(L)
        if cut_plant is None:
            unreplaced_cuts = 0.0
        elif getattr(L, "_cuts_replaced", False) and held is not None:
            act_sh = np.where(held > 0, np.minimum(1.0, n / np.where(held > 0, held, 1.0)), 1.0)
            unreplaced_cuts = float((cut_plant * (1.0 - act_sh)).sum())
        else:
            unreplaced_cuts = float(cut_plant.sum())
        worn = idle + unreplaced_cuts
        net_building = building - idle_wear_rate(L, self.replaced) * self.job_cost * wage * worn
        beyond = float(self.sold["beyond"].sum())
        if L.allow_losses:
            income = priced - unsold + to_firms + holders
            had = income - borrowed + repaid - lent - as_price - to_owning
        else:
            income = priced - unsold + beyond + to_firms + holders
            had = income - borrowed + repaid - lent - beyond - as_price - to_owning
        self.payout += self.payout_follows * (self.paid_out * income / wage - self.payout)
        return {"offered": offered, "wages": wages, "priced_earnings": priced,
                "bought_by_wage_earners": by_wages, "bought_by_government": by_government,
                "bought_by_owners": by_owners, "bought_by_firms": outlays, "unsold": unsold,
                "wage_earners_had": has_wages, "government_had": has_government,
                "owners_had": had, "owners_income": income, "holders_income": holders,
                "owners_saved": had - by_owners + agencies_rise,
                "owners_on_goods": planned_on_goods, "owners_feasible_on_goods": feasible_on_g,
                "held_for_owners_by_agencies": agencies_rise, "paid_to_owning_parties": to_owning,
                "owners_short": max(planned_on_goods + ordered - by_owners, 0.0),
                "lent_to_firms": 0.0 if L.allow_losses else beyond,
                "loss_beyond_markup": beyond,
                "uncovered_cash_shortfall": float(uncov.sum()),
                "equity_for_losses": float(loss_eq.sum()),
                "firms_money": self._last_firm_total, "owners_money": self._owners_money,
                "wage_earners_money": self._wages_money,
                "deposits_created": deposits_created, "deposits_repaid": deposits_repaid,
                "paid_into_funds": into_funds, "owners_sold_for": sold_for, "owners_bought_for": bought_for,
                "owners_outlay": outlay, "kept": income - outlay, "building": building, "building_ordered": ordered,
                "building_for_cuts": self.job_cost * wage * for_cuts,
                "replacement": replacement,
                "net_building": net_building, "lent": lent, "repaid": repaid,
                "borrowed_by_government": borrowed, "to_firms": to_firms, "paid_as_price": as_price,
                "kept_for_next_year": self.carried[WAGE_EARNERS] + self.carried[GOVERNMENT]}

    def sell(self, L, asked, spent, unsold):
        """What each firm sold in the year just ended, from what each buyer spent (see WHO BUYS FROM WHOM).

        `spent` holds what consumers, buyers of equipment, the government and firms (for their other outlays) spent in
        all, in money. Each buyer spends on each industry in proportion to what the industry offers, weighted by
        the industry's part of that buyer's purchases (buyer_mix); firms' other outlays are spread by what each
        industry offers. Within an industry, a firm whose price rose against its industry over the year loses
        buyers to the others: its part is what it offers times its price against the industry's, to the power
        minus `switching`. No firm sells more than it offers. Buyers who find a firm sold out buy from the others of
        its industry, in proportion to what each still has, and then from firms of other industries in the same way.
        So all firms' sales add up to what buyers spent."""
        wage, n, k, ind = L.shared["wage"], L.n, L.sector_of.size, L.ind
        if self.mix is None or len(self.mix) != k:
            self.mix = buyer_mix(L)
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
            for amount, part in spent.get("named", ()):  # agencies that buy from the firms they name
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
        self._step += 1
        if self._step == 1:
            self._opening_holds = sum(float(v) for v in L.holds.values())
            self._last_loss_eq_paid = 0.0
            self._cur_loss_eq = None
            self._money_state = {"ready": False, "firm_total": 0.0,
                                 "parties": {WAGE_EARNERS: 0.0, OWNERS: 0.0, _GOV_BUYERS: 0.0},
                                 "holds_snapshot": self._opening_holds, "opening_total": 0.0,
                                 "deposits_created": 0.0, "deposits_repaid": 0.0}
        top = top_positions(L.cap(), np.arange(len(L)), self.top)     # a readout only: the conditions of accumulation
        concert = concert_of(L)       # the part of its price that each firm keeps, and of its unsold goods it holds back
        asked = L.markup_without(SHORTFALL)               # each firm's markup as priced, before any shortfall
        a = self.account = self.reckon(L, asked)
        differential, share = self.conditions(L, top)

        unsold = a["unsold"] / a["offered"] if a["offered"] > 0 else 0.0
        sold = 1.0 - a["unsold"] / a["priced_earnings"] if a["priced_earnings"] > 0 else 0.0
        # Each firm's own loss, from what its buyers spent with it (sell). A firm holds back the unsold part of its own
        # goods times its concert (hold_back). With `held_by_firm` off, the firms that act in concert together hold back
        # the part of their goods they did not sell, weighted by concert.
        s = self.sold
        lost = s["lost"]
        kept = 1.0 - lost
        total = float(lost.max()) if len(L) else 0.0
        offered_top = float((s["offered"] * concert).sum())
        held_back = self.held_back * (float((s["loss"] * concert).sum()) / offered_top if offered_top > 0 else 0.0)
        holding = []
        if self.held_by_firm:
            held_back, holding = self.hold_back(L, s, concert)
        by_firm = self.plant_by_firm(L, a, asked, kept) if self.firm is not None else []
        sm = self._settled_money
        if sm is not None:
            loss_eq = sm["loss_eq"]
            uncovered = sm["uncovered"]
        elif not self.money_stocks and L.allow_losses:
            other_ex_beyond = (L.other_income() - L.components[LOSS_BEYOND]) if L.has_income() else np.zeros(len(L))
            realized_f = L.n * (L.shared["wage"] * asked * kept + other_ex_beyond) - self.sold["beyond"]
            op_deficit = np.where(L.n > 0, np.maximum(-realized_f, 0.0), 0.0)
            held_jobs = self.firm["held"] if self.firm is not None else L.n
            firm_assets = (self.job_cost * L.shared["wage"] * held_jobs
                           + np.maximum(L.extra.get(HELD, 0.0), 0.0)
                           + np.maximum(L.extra.get("household debt held", 0.0), 0.0)
                           + np.maximum(L.extra.get("corporate loans held", 0.0), 0.0))
            loss_eq = (np.minimum(op_deficit, self.equity_for_losses * firm_assets)
                       if self.equity_for_losses > 0.0 else np.zeros(len(L)))
            uncovered = op_deficit - loss_eq
            a["equity_for_losses"] = float(loss_eq.sum())
        else:
            loss_eq = np.zeros(len(L))
            uncovered = self.sold["beyond"]
        self._cur_loss_eq = loss_eq.copy()
        self._last_loss_eq_paid = float(loss_eq.sum()) if sm is not None else 0.0
        self._cur_offered = float(a["offered"])
        changes = [Publish("unsold", float(unsold), self.name),
                   Publish("sold_part", float(sold), self.name),
                   # the green-field module takes this off the hiring rate of dominant firms next year; with
                   # `held_by_firm` on it reads each firm's own part, and this is a readout
                   Publish("sales_cut", float(held_back), self.name),
                   # the merger module adds this to the employees each buyer seeks next year; with `held_by_firm`
                   # on it reads each buyer's own part, and this is a readout
                   Publish("bought_not_built", float(self.buy_instead * held_back), self.name),
                   Publish("sales_account", dict(a), self.name),
                   # the capacity module takes this part of each firm's order off its equipment next year
                   Publish("plant_unpaid", float(1.0 - a["building"] / a["building_ordered"]) if a["building_ordered"] > 0 else 0.0,
                           self.name),
                   Publish("kept_part", float(a["kept"] / a["priced_earnings"]) if a["priced_earnings"] > 0 else 0.0, self.name),
                   Publish("deficit_part", float(a["borrowed_by_government"] / (a["wages"] + a["priced_earnings"]))
                           if (a["wages"] + a["priced_earnings"]) > 0 else 0.0, self.name),
                   Publish("accumulation_differential", differential, self.name),
                   Publish("accumulation_share", share, self.name),
                   Publish("crisis_of_capital", float(differential + share < 2.0), self.name),
                   Publish("money_stocks_on", 1.0 if sm is not None else 0.0, self.name),
                   Publish("firms_money", self._last_firm_total if sm is not None else 0.0, self.name),
                   Publish("owners_money", self._owners_money if sm is not None else 0.0, self.name),
                   Publish("wage_earners_money", self._wages_money if sm is not None else 0.0, self.name),
                   Publish("deposits_created", sm["deposits_created"] if sm is not None else 0.0, self.name),
                   Publish("deposits_repaid", sm["deposits_repaid"] if sm is not None else 0.0, self.name),
                   Publish("equity_for_losses_paid", float(loss_eq.sum() / a["offered"]) if a["offered"] > 0 else 0.0, self.name)]
        # A firm keeps the part of its price that its concert gives it, and books that part of its loss once, on this
        # year's earnings. Of the rest of its loss, it takes a part out of its price, where it stays until a later rise
        # restores it, and books the rest. When `L.allow_losses` is on, a loss beyond the firm's markup is also booked on
        # its earnings (`LOSS_BEYOND`), and owners cover up to `equity_for_losses` of the firm's assets in new shares
        # (`LOSS_EQUITY`) while lenders lend the remainder (`UNCOVERED`).
        price_cut = self.price_give * lost * (1.0 - concert)
        top_rise, rest_rise, spread = self.growth(L, self.sold["sold"])
        changes += [SetAttribute(LAST_PRICE, L.p.copy(), self.name), SetAttribute(LAST_SALES, self.sold["sold"], self.name),
                    Publish("sales_growth_top_percent", top_rise, self.name), Publish("sales_growth_rest", rest_rise, self.name),
                    Publish("sales_growth_spread", spread, self.name)]
        changes += [SetComponent(SHORTFALL, kept / (1.0 - price_cut), self.name),
                    SetComponent(CARRIED, asked * (lost - price_cut), self.name),
                    SetAttribute(UNCOVERED, uncovered, self.name),
                    SetAttribute(LAST_LOSS_EQ, loss_eq if sm is not None else np.zeros(len(L)), self.name)]
        if L.allow_losses:
            loss_b = np.where(L.n > 0, -self.sold["beyond"] / np.maximum(L.n, 1e-300), 0.0)
            changes.append(SetComponent(LOSS_BEYOND, loss_b, self.name))
        elif np.any(L.components[LOSS_BEYOND] != 0.0):
            changes.append(SetComponent(LOSS_BEYOND, 0.0, self.name))
        if loss_eq.sum() > 0:
            changes.append(Transfer(LOSS_EQUITY, payer=OWNERS, receiver=loss_eq, amount=float(loss_eq.sum()),
                                    source=self.name, sale=True, from_wealth=True))
        if self.money_stocks:
            changes += [SetAttribute(MONEY, sm["m_firms"] if sm is not None else np.zeros(len(L)), self.name),
                        SetAttribute(SALES_BANK_LENT, sm["sales_bank_lent"] if sm is not None else np.zeros(len(L)), self.name)]
        if getattr(L, "_cuts_replaced", False):
            cp = cuts_held(L)
            hp = plant_held(L)
            if cp is not None and hp is not None:
                act_sh = np.where(hp > 0, np.minimum(1.0, L.n / np.where(hp > 0, hp, 1.0)), 1.0)
                act_cuts = np.maximum(cp, 0.0) * act_sh
                cuts_per_emp = np.where(L.n > 0, act_cuts / np.where(L.n > 0, L.n, 1.0), 0.0)
                changes.append(SetComponent(REPLACED, self.replaced * self.job_cost * (1.0 + cuts_per_emp), self.name))
        if total > 0:
            changes.append(ScaleComponent(PRICE_CUT, 1.0 - price_cut, self.name))
        return changes + holding + by_firm + self.pay_out_of_work(L) + self.pay_owning_parties(L, asked)

    def drop_closing(self, L, changes, closing):
        """A firm that closes in the year takes no part in transfers, so drop its share of `LOSS_EQUITY` and `LAST_LOSS_EQ`."""
        if self._cur_loss_eq is None or not self._cur_loss_eq[closing].any():
            return changes
        loss_eq_open = np.where(~closing & (L.n > 0), self._cur_loss_eq, 0.0)
        self._cur_loss_eq = loss_eq_open
        sm_on = self._settled_money is not None
        if sm_on:
            self._last_loss_eq_paid = float(loss_eq_open.sum())
        tot_open = float(loss_eq_open.sum())
        off = getattr(self, "_cur_offered", 0.0)
        out = []
        for c in changes:
            if isinstance(c, SetAttribute) and c.name == LAST_LOSS_EQ and c.source == self.name:
                out.append(SetAttribute(LAST_LOSS_EQ, loss_eq_open if sm_on else np.zeros(len(L)), self.name))
            elif isinstance(c, Transfer) and c.label == LOSS_EQUITY and c.source == self.name:
                if tot_open > 0:
                    out.append(Transfer(LOSS_EQUITY, payer=OWNERS, receiver=loss_eq_open, amount=tot_open,
                                        source=self.name, sale=True, from_wealth=True))
            elif isinstance(c, Publish) and c.key == "equity_for_losses_paid" and c.source == self.name:
                out.append(Publish("equity_for_losses_paid", tot_open / off if off > 0 else 0.0, self.name))
            else:
                out.append(c)
        return out

    def pay_owning_parties(self, L, asked):
        """A party that owns part of firms and named its parts with Ledger.add_party (`owns`), such as the sovereign fund,
        receives that part of each firm's payout. With the payout worked out firm by firm, it is each firm's own payout.
        Otherwise it is the firm's part of all firms' payout, in proportion to the earnings it priced for. The money
        comes out of the payout, so the firms' earnings do not fall and the other owners receive that much less
        (Transfer, `to_owner`)."""
        if not L.owned_parts or not len(L):
            return []
        if self.firm is not None:
            payout = np.maximum(self.firm["paid"], 0.0)
        else:
            priced = np.maximum(L.n * asked, 0.0)
            firms = max(self.payout, 0.0) * L.shared["wage"]
            payout = firms * priced / priced.sum() if priced.sum() > 0 else np.zeros(len(L))
        out = []
        for p, attribute in sorted(L.owned_parts.items()):
            due = np.clip(L.extra[attribute], 0.0, 1.0) * payout
            if due.sum() > 0:
                out.append(Transfer(f"payout to {p}", payer=due, receiver=p, source=self.name, to_owner=True))
        return out

    def hold_back(self, L, s, concert):
        """Production held back firm by firm (`held_by_firm`). Each firm holds back the unsold part of its own goods,
        `held_back` times what it did not sell as a part of what it offered, times its concert (the part of its price
        it keeps). It seeks the same number of employees by buying firms (`buy_instead`). For the rest it answers by
        its price: it takes part of its shortfall out of its price (`price_give`), and the sabotage module has a small
        firm hire less when its markup is lower. Returns the readout, the average of the parts weighted by employees
        times concert, and the changes to each firm's record."""
        offered = s["offered"]
        own = np.where(offered > 0, s["loss"] / np.where(offered > 0, offered, 1.0), 0.0)
        weight = np.asarray(concert, dtype=float)
        part = self.held_back * own * weight
        n_top = float((L.n * weight).sum())
        readout = float((part * L.n).sum() / n_top) if n_top > 0 else 0.0
        return readout, [SetAttribute(HOLD, part * L.n, self.name), SetAttribute(HOLD_OF, L.n.copy(), self.name),
                         SetAttribute(SEEK, self.buy_instead * part * L.n, self.name)]

    def plant_by_firm(self, L, a, asked, kept):
        """Who pays for the equipment bought, firm by firm, and what each firm pays out next year.

        Each firm's income of the year is the part of its priced earnings that it received, plus its other income.
        What it keeps is that income less what it paid out. Owners lent the government part of what they kept, so each
        firm has that part less. A firm that paid a price has all of it less; its payout was already cut so that it
        could pay it. It buys its equipment first with its own money. Lenders lend what firms and holders of debt
        have: first to each firm the part of its price it could not pay, then to the firms whose equipment is still
        unpaid, in proportion to what each still lacks. What is left unpaid stays on order. The totals are those of
        the account."""
        f, wage = self.firm, L.shared["wage"]
        order, paid = f["order"], f["paid"]
        if L.allow_losses:
            other_ex_beyond = (L.other_income() - L.components[LOSS_BEYOND]) if L.has_income() else np.zeros(len(L))
            income = np.maximum(L.n * (wage * asked * kept + other_ex_beyond) - self.sold["beyond"], 0.0)
        else:
            income = np.maximum(L.n * wage * asked * kept + (L.earnings() - L.markup_earnings()), 0.0)
        bought_all = a["building"]
        sm = self._settled_money
        if sm is not None:
            first, loans, price_lent = sm["first"], sm["loans"], sm["price_lent"]
            lent_part, put_in = sm["plant_lent"], sm["put_in"]
            pos_price = sm["pos_price"]
            price_own = pos_price - price_lent
            bought = first + loans
            a["lent_for_price"] = float(price_lent.sum())
            a["lenders_had"] = sm["m_own_for_plant"] + float(sm["plant_bank"].sum())
            a["price_unpaid"] = 0.0
            a["price_lent_in_place_of_equipment"] = 0.0
            f["own_money"], f["first"], f["loans"], f["price_lent"] = sm["cash1"], first, loans, price_lent
            f["kept_own"] = sm["cash1"] + price_own
            f["price_own"] = price_own
            with np.errstate(divide="ignore", invalid="ignore"):
                unpaid = np.where(order > 0, np.clip(1.0 - bought / order, 0.0, 1.0), 0.0)
            a["lent_for_plant"], a["put_in_for_plant"] = float(lent_part.sum()), float(put_in.sum())
            self.plant_debt = float(lent_part.sum() / loans.sum()) if loans.sum() > 0 else 0.0
            usual = f["usual"] + self.payout_follows * (self.paid_out * income / wage - f["usual"])
            holders = a["holders_income"] if L.allow_losses else (a["owners_income"] - float(income.sum()))
            self.payout_holders += self.payout_follows * (self.paid_out * holders / wage - self.payout_holders)
            return [SetAttribute(PAYOUT, usual, self.name), SetAttribute(PLANT_LENT, lent_part, self.name),
                    SetAttribute(PRICE_LENT, price_lent, self.name),
                    SetAttribute(UNPAID, unpaid * f["jobs"], self.name),
                    SetAttribute(UNPAID_STARTUP, unpaid * f["startup_jobs"], self.name),
                    SetAttribute(UNPAID_CUTS, unpaid * f["cut_jobs"], self.name),
                    Publish("payers_part", float(f["pays"].mean()) if len(L) else 0.0, self.name),
                    Publish("plant_lent_part", float(loans.sum() / bought_all) if bought_all > 0 else 0.0, self.name),
                    Publish("plant_debt_part", self.plant_debt, self.name)]
        own = np.maximum(income - paid, 0.0)
        # What each firm paid as a price last year, less what it received as one (the core's record). Each firm pays
        # its price out of what it kept, and only what is left after its price is its own money for equipment.
        price = L.extra[PAID_AS_PRICE] if PAID_AS_PRICE in L.extra else np.zeros(len(L))
        after = own - price
        short = np.maximum(-after, 0.0)                 # the part of its price that it could not pay
        bought_all = a["building"]
        have = max(f["money"], bought_all)              # the money for equipment of firms and holders, from the account
        base = np.maximum(after, 0.0)
        part = min(1.0, have / base.sum()) if base.sum() > 0 else 0.0
        money = part * base                             # each firm's own money for equipment, after its own price
        if self.startup_external:
            last_p = L.extra[LAST_PRICE]
            new_f = (last_p <= 0) & (last_p > 0).any()
            internal_order = np.where(new_f, np.maximum(order - f["startup_order"], 0.0), order)
        else:
            internal_order = order
        first = np.minimum(internal_order, money)
        # Firms buy no more equipment with their own money than the account found for building. The money for
        # equipment and to lend can be more than that when owners received the price of firms and shares they sold.
        if first.sum() > bought_all > 0:
            first = first * (bought_all / first.sum())
        elif bought_all <= 0:
            first = np.zeros(len(L))
        # What a firm could not pay of its price, lenders lend it: first what firms and holders have and do not spend
        # on their own equipment. When that is too little, the firms that buy equipment with their own money buy less,
        # each in proportion to what it buys, and lend the rest. This rule is unsourced. Lenders lend no more than all
        # the money for equipment. What they cannot lend would be a price that nobody paid; the account shows it as
        # `price_unpaid`. In the default run from 30,000 firms it is 0 in every year of seeds 0 to 2.
        price_lent = short * min(1.0, have / short.sum()) if short.sum() > 0 else short
        lend = float(price_lent.sum())
        spare = have - float(first.sum())
        from_own = max(lend - spare, 0.0) if first.sum() > 0 else 0.0     # what firms lend in place of equipment
        if from_own > 0:
            first = first * ((have - lend) / float(first.sum()))
        left = have - lend                              # what is left for equipment after lenders lent for prices
        lack = order - first
        # What lenders had for equipment: what firms and holders had and did not spend on their own equipment, after
        # what they lent for prices. Lenders lend for equipment no more than that.
        lenders_had = left - float(first.sum())
        lent = max(min(bought_all, left) - float(first.sum()), 0.0)
        loans = lack * min(1.0, lent / lack.sum()) if lack.sum() > 0 else np.zeros(len(L))
        bought = first + loans
        a["lent_for_price"], a["lenders_had"] = lend, lenders_had
        a["price_unpaid"], a["price_lent_in_place_of_equipment"] = float(short.sum()) - lend, from_own
        f["own_money"], f["first"], f["loans"], f["price_lent"] = money, first, loans, price_lent
        f["kept_own"], f["price_own"] = own, np.minimum(price, own) * (price > 0)
        with np.errstate(divide="ignore", invalid="ignore"):
            unpaid = np.where(order > 0, np.clip(1.0 - bought / order, 0.0, 1.0), 0.0)
        # Of the money that others put into a firm's equipment, a part is lent and the rest is owners' money put in.
        lent_part = self.debt_parts(L, f["held"]) * loans
        a["lent_for_plant"], a["put_in_for_plant"] = float(lent_part.sum()), float(loans.sum() - lent_part.sum())
        self.plant_debt = float(lent_part.sum() / loans.sum()) if loans.sum() > 0 else 0.0
        # What each firm pays out moves part of the way toward the paid-out part of its income; holders of debt
        # pay out of the rest of owners' income in the same way.
        usual = f["usual"] + self.payout_follows * (self.paid_out * income / wage - f["usual"])
        holders = a["holders_income"] if L.allow_losses else (a["owners_income"] - float(income.sum()))
        self.payout_holders += self.payout_follows * (self.paid_out * holders / wage - self.payout_holders)
        return [SetAttribute(PAYOUT, usual, self.name), SetAttribute(PLANT_LENT, lent_part, self.name),
                SetAttribute(PRICE_LENT, price_lent, self.name),
                SetAttribute(UNPAID, unpaid * f["jobs"], self.name),
                SetAttribute(UNPAID_STARTUP, unpaid * f["startup_jobs"], self.name),
                SetAttribute(UNPAID_CUTS, unpaid * f["cut_jobs"], self.name),
                Publish("payers_part", float(f["pays"].mean()) if len(L) else 0.0, self.name),
                Publish("plant_lent_part", float(loans.sum() / bought_all) if bought_all > 0 else 0.0, self.name),
                Publish("plant_debt_part", self.plant_debt, self.name)]

    def debt_parts(self, L, held):
        """The part of the money that others put into each firm's equipment that is lent to it.

        A firm founded last year, buying its first equipment, borrows `debt_part`. An established firm borrows by its
        size: its equipment held against that of the other firms in the list this year. A firm in the smaller half
        borrows `small_debt_part`, one in the largest tenth `large_debt_part`, and one in between `middle_debt_part`.
        In the first year of a run no firm counts as new. With `debt_by_size` off, every firm borrows `debt_part`."""
        if not self.debt_by_size or not len(L):
            out = np.full(len(L), self.debt_part)
        else:
            last = L.extra[LAST_PRICE]
            new = (last <= 0) & (last > 0).any()               # founded last year: it has no price of a year before
            small_below, large_from = np.quantile(held, [0.5, 0.9])
            by_size = np.where(held >= large_from, self.large_debt_part,
                               np.where(held < small_below, self.small_debt_part, self.middle_debt_part))
            out = np.where(new, self.debt_part, by_size)
        bl = float(L.accounts.get("boundary_lending", 1.0))
        return out * bl if bl != 1.0 else out

    def pay_out_of_work(self, L):
        """Part 3a: pay to people out of work, from a tax at a rate set in law in the first year."""
        wage = L.shared["wage"]
        employed = float(L.n.sum())
        wages = L.wage_bill()
        taxed_pay = L.wages_taxed()     # the pay of firms' employees and of public employees, which the tax on wages is charged on
        workforce = float(L.shared["workforce"])
        out_of_work = max(workforce - employed, 0.0)
        if self.benefit <= 0.0:
            pay = 0.0
            recipients = 0.0
            self.prev_out_of_work = out_of_work
        elif not self.benefit_limit:
            pay = self.benefit * wage * out_of_work
            recipients = min(self.benefit / max(self.benefit_replacement, 1e-12), 1.0) if out_of_work > 0.0 else 0.0
            self.prev_out_of_work = out_of_work
        else:
            urate = out_of_work / workforce if workforce > 0.0 else 0.0
            extra_w = (self.extended_weeks if urate >= self.extended_high_trigger
                       else (0.65 * self.extended_weeks if urate >= self.extended_trigger else 0.0))
            D = max(self.benefit_weeks + extra_w, 0.0) / 52.0
            prev_out = out_of_work if self.prev_out_of_work is None else self.prev_out_of_work
            surge = max(out_of_work - prev_out, 0.0)
            continuing = max(out_of_work - surge, 0.0)
            self.prev_out_of_work = out_of_work
            if out_of_work <= 0.0 or D <= 0.0 or self.benefit_share <= 0.0 or self.benefit_replacement <= 0.0:
                pay = 0.0
                recipients = 0.0
            else:
                in_win_cont = 0.0
                if continuing > 0.0 and employed > 0.0 and self.job_separation > 0.0:
                    f = self.job_separation * employed / continuing
                    in_win_cont = continuing * float(-np.expm1(-f * D))
                covered_years = self.benefit_share * (in_win_cont + surge * min(D, 1.0))
                recipients = float(covered_years / out_of_work)
                pay = self.benefit_replacement * wage * covered_years
        base = np.maximum(L.earnings() - L.n * L.components[BENEFIT_TAX], 0.0)
        if self.benefit_rate is not None:   # once in law, the rates move as the debt module orders after a surplus or a deficit
            self.benefit_rate *= L.accounts.get("tax_kept_earnings", 1.0)
            self.benefit_wage_rate *= L.accounts.get("tax_kept_wages", 1.0)
        if self.benefit_rate is None and pay > 0:
            self.benefit_rate = self.benefit_wage_rate = float(pay / (taxed_pay + base.sum()))
        if self.benefit_rate is None:
            return [Publish("benefit_paid", 0.0, self.name),
                    Publish("benefit_recipients", float(recipients), self.name)]
        rate, wage_rate = self.benefit_rate, self.benefit_wage_rate
        taxed = (rate * base.sum(), wage_rate * taxed_pay)
        tax = rate * (taxed_pay + base.sum()) if wage_rate == rate else sum(taxed)
        out = [Transfer(BENEFIT_EARNINGS, payer=rate * base, receiver=GOVERNMENT, source=self.name,
                        tax_rate=rate),
               Transfer(BENEFIT_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=wage_rate * taxed_pay),
               Publish("benefit_paid", float(pay / wages), self.name),
               Publish("benefit_recipients", float(recipients), self.name)]
        out += lend_to_government(BENEFIT_LENT, float(pay - tax), L, GOVERNMENT, self.name, taxed, (base.sum(), taxed_pay))
        if pay > 0:
            out.append(Transfer(BENEFIT, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=pay))
        return out

