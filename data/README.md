# Historical data

This folder holds published series for the United States. The 1950 and present starts in `starts.py` read them, and runs can be compared with them.

Each file is a small CSV table, most with one row for each year. A blank cell means the source has no figure for that year.

## Files

| File | What it measures | Unit | Years | Source |
|---|---|---|---|---|
| `corporations.csv` | Number of active corporations that file a tax return | number | 1916 to 1980 every five years, 1981 to 2013, 2018 to 2022 | IRS Statistics of Income: SOI Bulletin, Fall 2007, Table 1; Historical Table 13; Corporation Complete Report, Table 1, for each year from 2018 |
| `firm_sizes.csv` | Employer firms and their employees, by number of employees | number | 1945 to 1949; 1978 to 2023 | Social Security Administration, Bureau of Old-Age and Survivors Insurance, commercial and industrial employers with at least one mid-March employee (*Statistical Abstract of the United States: 1956*, Table 583, page 489, and *1959*, Table 616, page 487), 1945 to 1949; US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm size, 1978 to 2023 |
| `concentration_sectors_2022.csv` | For each of 17 sectors: the number of firms, and the part of all sales made by its 4, 8, 20 and 50 largest firms | per cent | 2022 | US Census Bureau, 2022 Economic Census, concentration table |
| `concentration_industries_2022.csv` | The same for each of 899 industries (six-digit NAICS codes), with the Herfindahl-Hirschman index of the 50 largest firms | per cent | 2022 | as above |
| `unemployment.csv` | Civilian unemployment rate, mean of the months | per cent | 1948 to 2025 | Bureau of Labor Statistics, series UNRATE, through FRED |
| `labour_force.csv` | Civilian labour force, mean of the months, and its growth from the year before | thousands; per cent | 1948 to 2025 | Bureau of Labor Statistics, series CLF16OV, through FRED |
| `capitalist_share.csv` | Corporate profit plus net interest, as a part of national income | billions of dollars; per cent | 1929 to 2025 | Bureau of Economic Analysis, series A051RC (corporate profit with inventory valuation and capital consumption adjustments), W255RC (net interest and miscellaneous payments) and A032RC (national income), through FRED |
| `union_membership.csv` | Union members, and members as a part of wage and salary workers, of workers outside farming, and of all employed people | thousands; per cent | 1930 to 2003 (no 1982); BLS from 1983 to 2025 | Gerald Mayer, *Union Membership Trends in the United States*, Congressional Research Service report RL32553 (2004), Table A1; Bureau of Labor Statistics, series LUU0204899600 |
| `public_debt.csv` | Federal debt held by the public, as a part of GDP, by fiscal year | per cent | 1939 to 2025 | Office of Management and Budget and Federal Reserve Bank of St. Louis, series FYPUGDA188S, through FRED |
| `corporate_debt.csv` | Debt securities and loans owed by nonfinancial corporations at the end of the year, and the same as a part of GDP | millions of dollars; per cent | 1946 to 2025 | Federal Reserve, Financial Accounts of the United States, series BCNSDODNS; GDP from the Bureau of Economic Analysis, series GDPA; both through FRED |
| `corporate_debt_losses.csv` | Nonfinancial corporate bonds at the end of the year before, defaults and recovery prices on straight corporate bonds outside finance, bank net charge-off rates on commercial and industrial loans and commercial mortgages, and blended yearly credit loss across all nonfinancial corporate debt | millions of dollars; per cent | 1978 to 2025 (bond defaults 1978 to 2011; bank charge-offs 1985 to 2025; blended loss 1985 to 2011) | Edward I. Altman and Brenda J. Kuehne, *Defaults and Returns in the High-Yield Bond and Distressed Debt Market: The Year 2011 in Review and Outlook*, NYU Salomon Center Special Report (2012), Figures 9 and 15; Federal Reserve, Financial Accounts of the United States (Z.1, table S.5.a, series FL104122005.Q, FL103163005.Q, FL104135005.Q, FL103168005.Q and FL103165005.Q) and Call Report Charge-Off and Delinquency Rates on Loans and Leases at Commercial Banks |
| `mergers.csv` | Money spent on mergers and acquisitions, as a part of money spent on new buildings and equipment: the "buy-to-build" indicator | per cent | 1887 to 2017 | Nitzan and Bichler's series (1895 to 2007) and Joseph Francis's two series (to 2012 and to 2017), from the workbooks of Bichler and Nitzan (2013) and Francis (2018) at bnarchives.net |
| `kept_and_borrowed.csv` | Corporate profit before tax plus net interest (owners' income); the net saving of domestic business; the net lending of government at all levels; and the saving and the government's net borrowing as parts of owners' income | billions of dollars; part of 1 | 1929 to 2025 | Bureau of Economic Analysis, series A053RC, W255RC, A127RC and A922RC, through FRED |
| `federal_tax_rates.csv` | Federal taxes on corporate income as a part of corporate profits before tax; federal personal taxes and contributions for social insurance as a part of the compensation of employees (together, and split into non-payroll personal taxes `A074RC` and social-insurance contributions `FRSI`); the corporate rate less the wage rate with and without social-insurance payroll taxes; and the top rate of the federal income tax | per cent; points | 1929 to 2017 | Bureau of Economic Analysis, series A678RC (federal taxes on corporate income, which stops in 2017), A053RC, A074RC, FRSI and A033RC, through FRED; Internal Revenue Service, Statistics of Income, Historical Table 23 |
| `redistribution.csv` | Pre-tax and post-tax disposable national income shares of the top 1 per cent and bottom 50 per cent of US adults; total and non-payroll effective tax rates, cash transfers received and net cash redistribution (taxes paid less cash transfers received) as a part of pre-tax income for the top 1 per cent; non-payroll effective tax rate of the bottom 90 per cent; and the excess of the top-1 per cent non-payroll tax rate over the bottom-90 per cent rate | per cent; points | 1913 to 2019 | Thomas Piketty, Emmanuel Saez and Gabriel Zucman, "Distributional National Accounts: Methods and Estimates for the United States", *Quarterly Journal of Economics* (2018), 2022 Distributional National Accounts update (`PSZ2022AppendixTablesII(Distrib).xlsx`, tables TB1, TC1, TC1b, TG2 and TG2b) |
| `antitrust.csv` | US Department of Justice Antitrust Division investigations initiated under Sherman Act §1 (restraint of trade), Sherman Act §2 (monopoly) and Clayton Act §7 (mergers); Hart-Scott-Rodino premerger notifications; district-court merger challenges, total mergers challenged or abandoned after investigation, and challenges as a part of HSR filings; civil monopoly cases filed; criminal antitrust cases filed, corporations charged and corporate cartel fines imposed | number; per cent; thousands of dollars | 1970 to 2024 (HSR notifications from 1979; abandoned or restructured merger totals from 1998) | US Department of Justice, Antitrust Division, *Workload Statistics*, FY 1970–1979, FY 1980–1989, FY 1990–1999, FY 2000–2009, FY 2010–2019 and FY 2015–2024 |
| `private_investment.csv` | Private nonresidential fixed investment, its depreciation at current cost, the difference (net investment), the net stock at current cost, and the wages and salaries of private industries; each of the first four as a part of the wage bill, and depreciation as a part of the stock at the end of the year before | billions of dollars; part of 1 | 1929 to 2025 | Bureau of Economic Analysis, fixed assets accounts (series i3ntotl1es00, m1ntotl1es00 and k1ntotl1es00) and series A132RC, through FRED |
| `capital_goods_orders.csv` | Unfilled orders of nondefense capital goods other than aircraft, mean of the months; shipments of the same goods in the year; and the orders in years of shipments | billions of dollars; years | 1992 to 2025 | Census Bureau, Manufacturers' Shipments, Inventories, and Orders (M3), series ANXAUO and ANXAVS, through FRED |
| `capacity_utilisation.csv` | Capacity utilisation in manufacturing, mean of the months | per cent | 1948 to 2025 | Federal Reserve Board, release G.17, series CUMFNS, through FRED |
| `new_firm_sizes.csv` | Employer firms in their first year, and their employees, by number of employees in that year. A blank cell is one the Census hides | number | 1978 to 2023 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age and initial firm size (bds2023_fa_ifz.csv), firms aged 0 |
| `firm_survival.csv` | New employer firms, the same firms five years later, and the part still there | number; part of 1 | firms founded 1978 to 2018 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age: firms aged 5 in a year, divided by firms aged 0 five years before |
| `firm_deaths.csv` | Employer firms, the firms that closed all their establishments in the year, and these as a part of the firms of the year before | number; part of 1 | 1978 to 2023 (closures from 1979) | as above |
| `firm_ages.csv` | Employer firms and their employees, by firm size class and firm age | number | 1988; 2023 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age and firm size (bds2023_fa_fz.csv) |
| `ages.csv` | People at each age from 20 to 100 in 1950, 2000 and 2023, against the civilian labour force of that year, and the chance of dying within a year at each age in 2019, men and women weighted by the Census count of 2019 | part of 1 | 1950; 2000; 2023; 2019 | US Census Bureau, 1950 Census of Population, intercensal resident population estimates 2000 to 2010, Vintage 2019 estimates, and 2023 American Community Survey (Table S0101); Bureau of Labor Statistics, series CLF16OV; Social Security Administration, period life table for 2019 as used in the 2022 Trustees Report |
| `starting_balances.csv` | Nonfinancial corporate net interest share of operating surplus; federal public debt as a part of national income, its effective coupon, and the shares held by firms, households and pension funds; pension, mutual-fund and foreign shares of corporate equities; household debt (mortgages and consumer credit) against non-capitalist national income, household credit reach and effective interest rate; civilian government employment against the labour force; defence spending against national income; Social Security benefits against compensation; working-age adults outside the labour force per member of the labour force; and corporate market value against net fixed stock | per cent; part of 1; ratio | 1948 to 2025 | Bureau of Economic Analysis, NIPA tables 1.1.5, 1.12, 1.14, 2.1, 3.2 and 7.11; Federal Reserve, Financial Accounts of the United States (Z.1, tables D.3, F3.2.s, F51.1.s, S129s1.1.s and S129s2.1.s) and Survey of Consumer Finances (1950 to 2022); Bureau of Labor Statistics, Current Employment Statistics (`CES9000000001`); Bichler and Nitzan (2020) |
| `macro_history.csv` | Civilian unemployment, consumer price index and inflation, 10-year benchmark bond yield, employment growth, real GDP growth, Solow residual, S&P 500 price and earnings per share, Power Index, real kept wage index, and corporate market value against net fixed stock, for pre-start rolling windows | per cent; index; ratio | 1915 to 2025 | Stanley Lebergott, *Historical Statistics of the United States* (series Ba475, 1915 to 1947) and BLS (`UNRATE`, `CPIAUCSL`); Robert Shiller S&P 500 dataset and S&P Dow Jones Indices; Federal Reserve (`GS10`); BEA NIPA tables; Bichler and Nitzan (2016, `casp_model_2016.xlsx`) |
| `final_uses_by_industry.csv` | For each of 66 private commodities, what consumers (personal consumption and residential investment), buyers of equipment (nonresidential private fixed investment) and general government other than for defence (its intermediate inputs and its investment; defence is bought through military orders in the force module) bought, summed over 1997 to 2019. The sales module gives each industry the mix of one commodity | millions of dollars | 1997 to 2019, summed | Bureau of Economic Analysis, input-output accounts, summary use tables before redefinitions at producers' prices, 1997 to 2023 release (IOUse_Before_Redefinitions_PRO_1997-2023_Summary.xlsx) |
| `top_shares.csv` | The part of all wages and salaries that the best paid 1 per cent receive, and the part of corporate equities and mutual fund shares that the richest 1 per cent hold | per cent | pay: 1950, 2023; shares: 1953, 2021 to 2025 | Piketty and Saez (2003, updated); Economic Policy Institute from Social Security Administration wage statistics; Lampman (1962), *The Share of Top Wealth-Holders in National Wealth, 1922-56*; Federal Reserve Distributional Financial Accounts (FRED WFRBST01122) |
| `dominant_capital.csv` | The 100 and 500 largest listed firms against the average firm, and their part of all corporate profit | ratio; per cent | 1950 to 2018 | Workbooks of Nitzan and Bichler (2011) and Bichler and Nitzan (2021) at bnarchives.net |

## What the figures in `dominant_capital.csv` mean

The 100 largest firms are the 100 US-listed firms worth most on the stock market in each year.

- `diff_capitalization_top100_vs_listed`: the average market value of the 100 largest, divided by the average market value of all listed US firms. This is Figure 14.2 of *Capital as Power*.
- `diff_net_profit_top100_vs_all`: the average net profit of the 100 largest, divided by the average net profit of all US corporations, listed and unlisted. This is the other series in Figure 14.2.
- The columns ending in `_5y` are the same kind of ratio from the 2021 update, as averages over the five years to the year shown.
- `profit_share_top100_pct_5y` and `profit_share_top500_pct_5y`: the part of the net profit of all US corporations that the largest 100 or 500 earn.

The book's notes to Figure 14.2 define the first ratio as "the average market capitalization of the top 100 Compustat corporations (ranked annually by market capitalization) and the average market capitalization of all US listed corporations". They define the second as "the average net profit of the top 100 Compustat corporations ... and the average net profit of all US corporations (listed and unlisted)" (*Capital as Power*, chapter 14, "Differential measures").

## Values for 1950 and the latest five years

| Figure | 1950 | Latest five years |
|---|---|---|
| Corporations | 629,314 | 2018 to 2022: 6,442,134; 6,473,747; 6,402,130; 6,690,732; 6,845,719 |
| Employer firms | 2,589,300 in 1949, the nearest year | 2019 to 2023: 5,340,791; 5,345,576; 5,403,749; 5,555,223; 5,604,596 |
| Employees for each employer firm | 13.4 in 1949, the nearest year | 2019 to 2023: 24.7; 24.8; 23.5; 24.1; 24.5 |
| Unemployment | 5.2% | 2021 to 2025: 5.4%; 3.7%; 3.6%; 4.0%; 4.3% |
| Growth of the labour force | 1.2% | 2021 to 2025: 0.3%; 1.9%; 1.7%; 0.6%; 1.6% |
| Capitalist share of national income | 14.7% | 2021 to 2025: 17.8%; 17.2%; 17.9%; 17.6%; 18.0% |
| Union members as a part of wage and salary workers | 30.4% (Mayer) | 2021 to 2025: 10.3%; 10.1%; 10.0%; 9.9%; 10.0% (BLS) |
| Federal debt held by the public, as a part of GDP | 73.0% | 2021 to 2025: 93.8%; 93.1%; 94.3%; 96.0%; 97.8% |
| Federal tax on corporate profits less federal tax on compensation (and less non-payroll personal tax on compensation) | 24.4 points (27.7 points ex payroll) | 2013 to 2017: -8.3 points (-1.3 points ex payroll) |
| Taxes less cash transfers paid by the richest 1 per cent of adults (`redistribution.csv`) | 31.7% (29.5% 1950s mean) | 2015 to 2019: 17.6%; 16.6%; 15.8%; 12.1%; 12.0% (14.8% mean) |
| DOJ merger challenges as a part of Hart-Scott-Rodino notifications (`antitrust.csv`) | 1.28% in 1979, the first HSR year (1.21% in 1980) | 2020 to 2024: 0.71%; 0.43%; 0.54%; 0.56%; 0.54% |
| Debt of nonfinancial corporations, as a part of GDP | 23.5% | 2021 to 2025: 55.5%; 52.9%; 50.6%; 49.5%; 49.2% |
| Buy-to-build indicator | 3.0% (Nitzan and Bichler); 1.7% (Francis, 2018) | 2013 to 2017, Francis: 44.8%; 73.0%; 78.6%; 56.8%; 52.1% |
| Market value of the 100 largest against the average listed firm | 5.7 | 2006 to 2010: 30.7; 32.6; 30.7; 28.3; 25.4 |
| Net profit of the 100 largest against the average corporation | 1,639 | 2014 to 2018, five-year averages: 20,777; 21,229; 21,125; 21,842; 22,350 |
| Part of all corporate profit earned by the 100 largest | 26.4% in 1954, the first year | 2014 to 2018, five-year averages: 35.4%; 35.8%; 35.1%; 35.8%; 36.0% |
| Sales of the 4 largest firms in a typical industry | no figure | 2022: 30.6%, the median of 899 industries |

## What the model can take as a starting value

Some figures can set the state of the model in its first year. Others are results of a run: the model must produce them, and a run is compared with them. Feeding a result in as a cause would assume what the model is meant to show.

Figures that set the start. `starts.py` reads them; `modules.md` gives the values under "The starting position":

- **Unemployment.** The 1950 start uses 5.2% and the present start 4.2%, the mean of 2021 to 2025. The stated start uses the sabotage module's setting `labour_holds_at`, 5%.
- **Growth of the working population.** 1.2% a year in both historical starts, against 1.7% in the stated start.
- **Organised labour.** The labour module's setting `start`, the part of employees who are organised: 30.4% in 1950 and 10.1% for the present, against Brennan's 3% for 1900 in the stated start.
- **Firm sizes and ages.** The 1950 start draws firms with the spread of the Social Security Administration's employer size classes of the first quarter of 1949 (`firm_sizes.csv`: 2.59 million employer firms with 34.7 million employees, 13.4 employees per firm, 59.7% with 1 to 3 employees and 54.0% of employees in the largest 1% of firms; no table was published for 1950, and the 1951 table combines zero-employee returns with 1 to 3). The present start draws firms with the spread of the Census size classes of 2023 (24.5 employees per firm, 60% of employer firms under 5 employees and 60.9% of employees in the largest 1% of firms). Firm ages are drawn by size class from `firm_ages.csv`: 1988 (the first Census year in which ages up to 10 are uncensored) for 1950, and 2023 for the present.
- **The law that taxes owners for wage earners.** The redistribution module's law taxes firms' earnings for wage earners (`full_rate` 0.30, matching both the 0.295 1950s mean of taxes less cash transfers paid by the top 1% in `redistribution.csv` and the 0.305 non-payroll corporate-over-wage tax gap in `federal_tax_rates.csv` divided by the 0.905 1950s top statutory share). Leaving out federal social-insurance payroll taxes (`FRSI`), which fund benefits paid back to wage earners and retirees, federal corporate profits taxes took 27.72 points more of corporate profits in 1950 than federal personal taxes took of employee compensation (38.73% against 11.01%), so the law starts at 0.2772 ÷ 0.30 = 0.924. In 2013 to 2017, non-payroll personal taxes on compensation exceeded the corporate rate by 1.32 points (and total taxes including payroll by 8.27 points), so the present start has no such law and starts the general rate on wages at 1.97 times the rate on earnings instead. The stated start has neither.
- **Antitrust law and its enforcement stance.** The 1950 start opens with the Sherman, Clayton and December 1950 Celler-Kefauver statutes at `strength = 0.90` and active executive enforcement (`captured = False`, stance `1.0`). The present start opens with the statutes still on the books at `strength = 0.85` under the post-1981 enforcement regime (`captured = True`, merger and monopoly stance `0.12`, cartel stance `0.35`, matching the FY 1980 to FY 1981 drop in Sherman §2 investigations and merger challenges per HSR filing in `antitrust.csv`). The stated start opens with no antitrust statute (`strength = 0.0`).
- **The capitalist share of income in the first year.** 14.7% in 1950 and 17.7% for the present (`capitalist_share.csv`). It is set through the markups of firms in industry bodies, with no firm favoured by its rank. Every later year's share is a result.
- **Debts and who holds them.** The interest owed by firms outside finance, the public debt and its interest rate, household debt and its mortgage part, and the parts of the public debt and of shares held by firms, households, pension funds, mutual funds and owners abroad (`starting_balances.csv`). Household debt is all household debt: mortgages, consumer credit and other loans.
- **The government.** Public employees, military spending, Social Security benefits, and the part of the first year's spending that taxes cover (1 in 1950; 0.61 for the present, from what the government borrowed in `kept_and_borrowed.csv`).
- **People.** The ages of the population (`ages.csv`) and people outside wage work.
- **Valuation.** Price over earnings of the S&P 500, split into risk (from the ten-year cyclically adjusted ratio) and hype (`macro_history.csv`).
- **The top 1 per cent.** Their part of pay and their part of shares (`top_shares.csv`).
- **Past years.** Unemployment, prices, interest rates, growth, productivity, the power index, S&P 500 prices and earnings, the real wage kept, capitalization against equipment and the buy-to-build indicator, for the years before the start (`macro_history.csv`, `mergers.csv`). Modules that average over past years read them.

Figures that could set the start but do not yet:

- **Number of firms.** A run takes the number of firms as its first argument. The model has 300,000 firms by default, against 629,314 corporations in 1950 and 6.8 million in 2022. A run from 6.8 million firms would be very slow, so the present start keeps the count given and draws that many firms with the spread of sizes of 2023.

Figures the model cannot yet take:

- **Each firm's debt.** The total interest owed by firms comes from the data, but each firm's debt follows from the settings of the failure module.

Figures that are results, to compare a run with:

- the capitalist share of income after the first year
- unemployment
- what firms keep of owners' income, and what the government borrows
- the part of firms that close in a year, and the part of new firms still there after five years
- the debt of firms that lenders lose in a year, as a part of all debt owed by firms
- what firms spend on equipment, and the net addition to equipment, as parts of all income other than profit and interest
- equipment ordered and not yet delivered, in years of what firms spend on equipment
- the part of equipment in use
- the buy-to-build indicator
- the 100 largest firms against the average
- concentration in each sector and industry

`scorecard.py` sets the first eight lines of this list beside a run, with the count of firms kept alive by lenders from Banerjee and Hofmann (2018) and the pay gap between large and small firms. A firm in the Census tables is a whole company with employees. A firm bought by another is not counted as closed, in the data or in the model.

## Cautions

- **The model has two incomes, so equipment is measured against both.** The model divides all income between owners' earnings and the wage bill. Its capitalist share is set beside profit and interest as a part of national income. So the model's wage bill covers all the rest of national income. It does not cover only private wages, which were 0.44 of national income in 1951 to 2019. The scorecard sets the model's spending on equipment against national income less profit and interest. The net stock of buildings and equipment was 1.6 years of that income (half of the years between 1.46 and 1.74), against 3.0 years of private wages.

- **Investment includes software and research.** The fixed assets accounts count intellectual property products with buildings and equipment. Their shorter lives are one reason depreciation rose from 0.16 of private wages in 1951 to 0.30 in 2024.
- **Capacity utilisation is an estimate, and only for manufacturing.** The Federal Reserve measures output against a "sustainable maximum". The scorecard divides it by its mean, 79.8 per cent, and takes that mean as the use business treats as standard. The model counts equipment at that standard, so its figure cannot go above 1, and the data's can.

- **The model's main result is closest to the profit ratio.** The model's differential capitalization compares the 100 largest firms with all firms. The book's capitalization ratio compares them only with listed firms. The ratio of net profit compares them with all corporations, so it is the closer match: 1,639 in 1950.
- **Corporations are not employer firms.** The IRS counts every corporation that files a tax return, including many with no employees. The Census counts every firm with employees, including firms that are not corporations. In 2022 the IRS counted 6.8 million and the Census 5.6 million.
- **Two series of union membership disagree a little.** For 1983, Mayer gives 19.5% of wage and salary workers and the BLS 20.1%. Mayer's figures before 1973 count members reported by unions, and later figures come from surveys of households.
- **Two merger series disagree widely.** Nitzan and Bichler's series reaches 163% in 2007, and Francis's 75%. Compare a run with both.
- **The capitalist share matches the authors' own.** Averaged over five years, the series here gives 12.8% for 1950 and 17.0% for 1980. The update of Nitzan and Bichler (2020) gives the same. The book's Figure 12.2 measures "the income share of capitalists (profit and interest)" (*Capital as Power*, chapter 12).
- **Several series stop early.** The authors' series of the largest firms stop in 2010 and 2018. The merger series stop in 2017.

## Not found

- **Concentration by sector in 1950.** The Census published concentration in manufacturing for 1947, but no copy is here.
- **Firm ages in 1950.** The Census Business Dynamics Statistics table of firm ages starts in 1978 and leaves ages up to 10 uncensored from 1988.
- **Corporations from 2014 to 2017.** The IRS tables for those years are not here.
