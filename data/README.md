# Historical data

This folder holds published series for the United States. The 1950 and present starts in `starts.py` read them, and runs can be compared with them.

Each file is a small CSV table, most with one row for each year. A blank cell means the source has no figure for that year.

## Files

| File | What it measures | Unit | Years | Source |
|---|---|---|---|---|
| `corporations.csv` | Number of active corporations that file a tax return | number | 1916 to 1980 every five years, 1981 to 2013, 2018 to 2022 | IRS Statistics of Income: SOI Bulletin, Fall 2007, Table 1; Historical Table 13; Corporation Complete Report, Table 1, for each year from 2018 |
| `firm_sizes.csv` | Employer firms and their employees, by number of employees | number | 1978 to 2023 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm size |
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
| `federal_tax_rates.csv` | Federal taxes on corporate income as a part of corporate profits before tax; federal personal taxes and contributions for social insurance as a part of the compensation of employees; the first less the second; and the top rate of the federal income tax | per cent; points | 1929 to 2017 | Bureau of Economic Analysis, series A678RC (federal taxes on corporate income, which stops in 2017), A053RC, A074RC, FRSI and A033RC, through FRED; Internal Revenue Service, Statistics of Income, Historical Table 23 |
| `private_investment.csv` | Private nonresidential fixed investment, its depreciation at current cost, the difference (net investment), the net stock at current cost, and the wages and salaries of private industries; each of the first four as a part of the wage bill, and depreciation as a part of the stock at the end of the year before | billions of dollars; part of 1 | 1929 to 2025 | Bureau of Economic Analysis, fixed assets accounts (series i3ntotl1es00, m1ntotl1es00 and k1ntotl1es00) and series A132RC, through FRED |
| `capital_goods_orders.csv` | Unfilled orders of nondefense capital goods other than aircraft, mean of the months; shipments of the same goods in the year; and the orders in years of shipments | billions of dollars; years | 1992 to 2025 | Census Bureau, Manufacturers' Shipments, Inventories, and Orders (M3), series ANXAUO and ANXAVS, through FRED |
| `capacity_utilisation.csv` | Capacity utilisation in manufacturing, mean of the months | per cent | 1948 to 2025 | Federal Reserve Board, release G.17, series CUMFNS, through FRED |
| `new_firm_sizes.csv` | Employer firms in their first year, and their employees, by number of employees in that year. A blank cell is one the Census hides | number | 1978 to 2023 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age and initial firm size (bds2023_fa_ifz.csv), firms aged 0 |
| `firm_survival.csv` | New employer firms, the same firms five years later, and the part still there | number; part of 1 | firms founded 1978 to 2018 | US Census Bureau, Business Dynamics Statistics, 2023 release, table by firm age: firms aged 5 in a year, divided by firms aged 0 five years before |
| `firm_deaths.csv` | Employer firms, the firms that closed all their establishments in the year, and these as a part of the firms of the year before | number; part of 1 | 1978 to 2023 (closures from 1979) | as above |
| `ages.csv` | People at each age from 20 to 100 in 2000, against the civilian labour force, and the chance of dying within a year at each age in 2019, men and women weighted by the Census count of 2019 | part of 1 | 2000; 2019 | US Census Bureau, intercensal resident population estimates 2000 to 2010 (us-est00int-alldata.csv) and Vintage 2019 estimates; Bureau of Labor Statistics, series CLF16OV; Social Security Administration, period life table for 2019 as used in the 2022 Trustees Report |
| `final_uses_by_industry.csv` | For each of 66 private commodities, what consumers (personal consumption and residential investment), buyers of equipment (nonresidential private fixed investment) and general government other than for defence (its intermediate inputs and its investment; defence is bought through military orders in the force module) bought, summed over 1997 to 2019. The sales module gives each industry the mix of one commodity | millions of dollars | 1997 to 2019, summed | Bureau of Economic Analysis, input-output accounts, summary use tables before redefinitions at producers' prices, 1997 to 2023 release (IOUse_Before_Redefinitions_PRO_1997-2023_Summary.xlsx) |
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
| Employer firms | no figure | 2019 to 2023: 5,340,791; 5,345,576; 5,403,749; 5,555,223; 5,604,596 |
| Employees for each employer firm | no figure | 2019 to 2023: 24.7; 24.8; 23.5; 24.1; 24.5 |
| Unemployment | 5.2% | 2021 to 2025: 5.4%; 3.7%; 3.6%; 4.0%; 4.3% |
| Growth of the labour force | 1.2% | 2021 to 2025: 0.3%; 1.9%; 1.7%; 0.6%; 1.6% |
| Capitalist share of national income | 14.7% | 2021 to 2025: 17.8%; 17.2%; 17.9%; 17.6%; 18.0% |
| Union members as a part of wage and salary workers | 30.4% (Mayer) | 2021 to 2025: 10.3%; 10.1%; 10.0%; 9.9%; 10.0% (BLS) |
| Federal debt held by the public, as a part of GDP | 73.0% | 2021 to 2025: 93.8%; 93.1%; 94.3%; 96.0%; 97.8% |
| Federal tax on corporate profits less federal tax on compensation | 24.4 points | 2013 to 2017: -13.7; -13.1; -13.5; -14.0; -14.0 points |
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
- **Firm sizes.** The present start draws firms with the spread of the Census size classes of 2023. In 2023, 60% of employer firms had fewer than 5 employees and 30% of employees worked in firms with 10,000 or more. Census figures start in 1978, so the 1950 start keeps the stated sizes.
- **The law that taxes owners for wage earners.** The redistribution module's law taxes firms' earnings for wage earners. A start sets it from how much more of corporate profits the federal government took in tax than of the compensation of employees. In 1950 that was 24.4 points (38.7% against 14.3%), so the law starts at 0.244 ÷ 0.26, 0.94. In 2013 to 2017, the last five years of the series, wages paid 13.6 points more than profits, so the present start has no such law. The stated start has none either.

Figures that could set the start but do not yet:

- **Number of firms.** A run takes the number of firms as its first argument. The model has 300,000 firms by default, against 629,314 corporations in 1950 and 6.8 million in 2022. A run from 6.8 million firms would be very slow, so the present start keeps the count given and draws that many firms with the spread of sizes of 2023.
- **Public debt.** The debt module values the government's debt as the interest it pays divided by the normal rate of return. The interest is its setting `government_part`, 2% of all income, so the debt starts at 40% of a year's income. The data give debt as a part of GDP, which is larger than national income: in 1950, 73% of GDP was 82% of national income. The same setting also fixes the interest paid in every later year, so it cannot set the start alone.

Figures the model cannot yet take:

- **Corporate debt.** Each firm's debt follows from the interest burden settings of the failure module, not from a total for all firms.

Figures that are results, to compare a run with:

- the capitalist share of income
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
- **Firm sizes in 1950.** The Census series of firm sizes starts in 1978.
- **Corporations from 2014 to 2017.** The IRS tables for those years are not here.
