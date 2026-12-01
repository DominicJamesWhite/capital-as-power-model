# How each module works

This file describes every part of the model: what it does each year, which passage of the theory it is based on, and what is known to be wrong with it. `README.md` is the place to start if you have not seen the model before.

The theory is set out in *Capital as Power: A Study of Order and Creorder* (2009) by Jonathan Nitzan and Shimshon Bichler. This file calls it "the book". Chapter and section names refer to it. It is free to read at [bnarchives.net](https://bnarchives.net).

The book describes how owners behave and what follows. It gives no formulas and no rates. Every rule in this file is this model's own way of writing down what the book describes, and almost every number is this model's own choice. Each section says which is which.

The file has four parts:

1. the words used throughout, which modules run, the starting position and what happens in one year
2. modules 1 to 10, which together make up the basic set described below
3. the rules that all modules share: how a markup is recorded, how a price is worked out, and how payments such as taxes are recorded
4. modules 11 to 42

Every section on a module has the same seven headings: what it is about, what the theory says, what the module does each year, its settings, what it reads from other modules and what it gives them, what it changes in the default run, and what is known to be wrong or untested.

## Words used in this file

**Firm.** The model holds a list of firms. For each firm it records the number of employees, the industry it is in, its earnings for each employee, and two numbers called hype and risk. A firm in the model is a legal owner of earnings and nothing more. When one firm buys another, the two become one firm, so after many mergers one firm may be a whole group of companies.

**The core.** The part of the code, in `core.py`, that keeps the list of firms and does the bookkeeping. It has no behaviour of its own: every change comes from a module.

**Wage.** There is one wage for the whole economy. It starts at 1. Everything in money is measured against it. Each firm pays its own employees more or less than the wage, by its size (module 29). The wage is then the average pay of all employees of firms.

**Markup.** What a firm adds to its wage cost when it sets a price. If the wage is 100 and the markup is 0.10, the price is 110 and the firm earns 10 for each employee.

**Capitalization.** What a firm is worth to its owners. The book's formula (chapter 11, equation 8) is:

> capitalization = employees × earnings per employee × hype ÷ (risk × normal rate of return)

A firm with 1,000 employees that earns 2 for each of them, with hype of 1, risk of 1 and a normal rate of return of 5 per cent, has a capitalization of 1,000 × 2 × 1 ÷ (1 × 0.05) = 40,000.

**Hype.** How far owners' expectations run ahead of what the firm will really earn. The book defines it as "the ratio of expected future earnings to actual future earnings" (chapter 11). Hype of 1 means owners expect exactly what will come. Hype of 1.2 means they expect a fifth too much.

**Risk.** How unsure owners are of their own forecast. The book says: "When capitalists are fully confident, δ is 1. Otherwise, δ is bigger than 1, and it increases as confidence decreases" (chapter 11, "The degree of confidence"; δ is the book's symbol for risk). The model follows this: if a rule would take a firm's risk below 1, the model sets it to 1.

**Normal rate of return.** The rate of return that owners feel sure they can get. It is one number for the whole economy, 5 per cent, and only the policy rate module (module 22) changes it.

**Dominant capital.** The book's name for the largest firms and the government agencies allied with them: "the leading corporate–government coalitions" (chapter 14, "Dominant capital"). The book measures it with "the top 100 corporations", which it uses "as a proxy for dominant capital" (chapter 14), to measure the winners after the fact: "those who beat the average rise in the ranking" (chapter 14, "Dominant capital"). The model keeps the top 100, the 100 firms with the highest capitalization in each year, for readouts only, such as differential capitalization. No rule uses the rank or the count of 100. In the rules, a firm takes part in dominant capital as far as it acts in concert: through a body of its industry that it joins and pays for, or alone with its own share (module 1, steps 7 and 8). "How firms gain power in the model" below says what replaced each rule that used the rank.

**Differential capitalization.** The main result of the model. It is the average capitalization of the 100 largest firms divided by the average capitalization of all firms. A figure of 500 means that a typical top-100 firm is worth 500 times a typical firm.

**Differential accumulation.** The book's name for growing faster than the average: "the ability of dominant capital to accumulate faster than the average" (chapter 1). In the model it is the yearly rise in differential capitalization.

**Breadth and depth.** The book's two routes to differential accumulation (chapter 14, Table 14.2). Breadth is having more employees than the average firm. Depth is earning more for each employee than the average firm. The model reports both for the top 100. A breadth of 300 and a depth of 2 mean that a typical top-100 firm has 300 times the employees of a typical firm and earns twice as much for each of them. Differential capitalization always equals breadth × depth × the top 100's hype against the average ÷ their risk against the average.

**Strategic sabotage.** The book's name, taken from Thorstein Veblen, for the way business earns by holding industry back: keeping prices up and limiting what is produced and who may produce it. Chapter 12 calls it "the strategic limitation of industry".

**Creorder.** The book's word for a society seen as an order that is always being made and remade: "a creation of order, or creorder" (chapter 1).

**Industry, sector and boundary.** Each firm is in one industry, and each industry belongs to a sector (`industries.py`). A run has as many industries as give each about the 1,189 firms of the median US industry, and at least 40 (see "The stated start"). Each industry takes the code and name of one of the 66 private commodities in the US input-output use tables (`data/final_uses_by_industry.csv`), in proportion to final uses, and its code places it in its two-digit NAICS sector, such as `21` for mining, oil and gas or `52` for finance and insurance (15 sectors at 40 industries, 18 at 400). A buyer can always buy firms in its own industry. Two boundaries limit what else it can buy: one around its sector and one around the rest of the economy, which this file calls the national boundary. Each boundary has an openness between 0 (closed) and 1 (fully open). At an openness of 0.3, a buyer can reach three tenths of the firms beyond that boundary. The book's word for a boundary around an industry, a sector or a country is "envelope" (chapter 15, "Breaking the envelope").

**Setting.** A number that a module uses, with a name in the code and a default value. You can change any setting when you run the model.

**No source.** A rule or a number that this model sets itself, because the book and the papers give none. The tables say "No source" or "this model's own choice".

**Year labels.** A run from the stated start counts its years from 0. A run from the 1950 start counts from 1950, and a run from the present start from 2025. Only the first year of those two is historical. Many results in this file give the years of a run from the stated start as labels that count from 1890. The year labelled 1930 is year 40 of such a run and has nothing to do with the real 1930.

## Which modules run

Every module in this file runs in every run, unless you leave it out or replace it. The model is all of its modules running together. Modules are kept separate so that each one can be replaced by a better version. A module run without the others can give results that mean nothing. For example, the sales module (module 11) with modules 1 to 10 alone gives about 18 per cent unemployment, because nobody in that run borrows.

Three jobs have more than one module. Only one module for each job runs.

| Job | Runs by default | Can run in its place |
|---|---|---|
| Buying other firms | `second_country` (module 35), which applies the merger rule to each of two countries | `mergers` (module 4), with one country |
| Choosing between buying firms and raising prices | `regime_consensus` (module 15) | `regime` (module 7), `regime_targets` and `regime_ahead` (both module 15) |
| Opening and closing the boundaries around a sector and a country | `boundary_contest` (module 14) | `envelope` (module 9) |

Each default is the one closer to the book. The results played no part in the choice.

- **Buying other firms.** "For amalgamation to run ahead of overall growth, dominant capital must successively break its 'envelopes', spreading from the industry, to the sector, to the national economy, and ultimately to the world as a whole" (chapter 14, Proposition 5). "Without the globalization of ownership, dominant capital cannot break its national envelope; and if it cannot go global, its differential breadth is bound to collapse" (chapter 15, "Foreign investment and differential accumulation"). Module 4 has one country, so its largest firms have no boundary beyond the national one to open.
- **Choosing between buying firms and raising prices.** Module 7 compares the mergers of the last 5 years with those of the last 20. Nothing in the book says that the largest firms compare recent years with earlier years, and the book says of the two regimes that "there is nothing automatic or equilibrating about them" (chapter 17, "A new type of cycle"). The version in module 15 that waits for a consensus among the largest firms follows chapter 16, "The stagflation norm": crises "undermine the ability of most people to resist price increases" and "enable a consensus to emerge within dominant capital that inflation can be used with relative impunity".
- **Opening and closing boundaries.** Module 9 opens a boundary automatically when the largest firms hold most of what they can reach. Module 14 (`boundary_contest`) models the political contest over merger boundaries: corporate–government coalitions push for deregulation while regulatory roadblocks hold boundaries shut or re-close them. Dominant capital is "the leading corporate–government coalitions" (chapter 14, "Dominant capital"), and it "is often half-hearted about indiscriminate deregulation, particularly when such deregulation allows competitors to undermine its differential margins" (chapter 15, "Capital flow and the creorder of global power"). Module 14 gives the details.

To run a replacement, name it with `--with`, for example `python full.py 30000 60 0 --with envelope`. To leave a module out for a test, name it with `--without`, for example `--without failure`.

**The basic set** is modules 1 to 10: sabotage, debt, green-field growth, mergers, cost cutting, stagflation, the choice between buying firms and raising prices (module 7), resistance, the opening of boundaries (module 9) and failure. It runs by itself, and most tests in `checks.py` use it. It has no government, no account of what can be sold and no household debt, so its results are not the model's results. Many figures in this file were measured with it, and they say so. Run it with `python full.py 30000 60 0 --basic`. Add modules to it with `--with`.

## What each module changes in the default run

The figures in this section, and in the part of each module's section called "What it changes in the default run", were measured from firms of similar size in 400 industries. A run now has industries of US size and starts from the Census firm sizes of 1978, and firms with about two thirds of employees belong to bodies (see "How results depend on the number of firms" and "How many firms act together, and what it does"). They are to be measured again.

Each module's section has a part called "What it changes in the default run". It lists the figures that move when that module is left out of the default run. The runs are `python full.py 30000 60 SEED --without name`, from 30,000 firms over 60 years, seeds 0 to 5, each set against the default run with the same seed.

A figure is listed only when both of these hold:

- its change, averaged over the six seeds, is more than 2.5 times the standard error of that average
- the change is larger than a least amount, such as 0.2 points of unemployment, a tenth of differential capitalization or 2 years of stagflation

The default run gives these figures, averaged over the six seeds:

| Figure | Default run |
|---|---|
| Unemployment over the last 20 years | 4.7 per cent |
| Differential capitalization in the last year | 162 |
| Firms at the end | 38,717 |
| Firms that close in a year, over the last 20 years | 1.6 per cent |
| Capitalist share of income, over the last 20 years | 12.2 per cent |
| What firms keep of owners' income, over the last 20 years | 25 per cent |
| What the government borrows of owners' income, over the last 20 years | 1 per cent |
| Years of stagflation, in which the regime module's intensity of stagflation is above 0 | 13 of 60 |
| Openness of the national boundary in the last year | 0.25 |

`full.py` prints, at the end of every run, the figures each module publishes. Each section gives a few of them, averaged over the last 20 years of the six default runs.

Seven modules cannot be left out, because another module reads a number they publish: `sabotage`, `debt`, `greenfield`, `resistance`, `boundary_contest`, `regime_consensus` and `second_country`. For the last three, the section gives the changes when the module that can take its place runs instead.

Ten modules change nothing. Without any one of them the run is the same in every year and every seed:

- `synchronisation`, `plant`, `concentration_measures` and `orthodox` are readouts.
- `sovereign_funds` receives and holds nothing by default (`surplus_part` 0).
- `owners` records who owns the firms and changes no firm's terms.
- `policy_rate` and `eruptions` act only when popular resistance reaches 0.3 and 0.4. It never passes 0.23 in these runs.
- `cross_border` and `currencies` act only across an open border. The border to the second country stays shut in every seed. For the same reason, `second_country` with `mergers` in its place moves no figure by more than the difference between seeds.

Four modules change little:

- `slump_spending` moves no figure by more than the difference between seeds.
- `energy` moves only popular resistance, from 0.18 to 0.14 without it.
- `leaders` and `force` each move two or three figures by small amounts.

Four modules change the most:

- Without `barriers` the top 100 employ 69 per cent of employees, against 22 per cent with it.
- Without `cost_cutting` differential capitalization is 66, against 162, and half as many firms are left.
- Without `failure` no firm closes, and 89,000 firms are left, against 39,000.
- Without `sales` differential capitalization is 349, against 162, and twice as many firms are left. What firms keep and what the government borrows are not measured without it, because they come from its account.

## The starting position

A run can start in one of three ways. `starts.py` holds them, and `python full.py 30000 60 0 --start 1950` picks one.

- **Stated** (the default). The model states its own conditions, set out in the table below, and draws firm sizes from the Census table of US employer firms in 1978.
- **1950.** The conditions of the United States in 1950, taken from the files in `data/`.
- **Present.** The conditions of the United States in the last five years of data, 2021 to 2025, and the firm sizes of 2023.

A start sets only states: how many people are out of work, how fast the working population grows, how many employees are organised, and how firms differ in size. It does not set results such as the capitalist share of income, differential capitalization or the pace of mergers. A run from a historical start prints those figures for its first year beside the data, so the two can be compared.

### The stated start

The stated start draws its firm sizes from the Census table of US employer firms in 1978, the first year of the table. Size is a result of power over a run, so the start takes the earliest year of data. Apart from the number of firms and their sizes, all of these figures are this model's own choices.

With `--draws`, each seed takes the unemployment, the growth of the working population and the organised part of employees of one year picked at random from the US data of 1950 to 2025. The three figures come from the same year, so they fit together. This gives the stated start a spread, so a result can be shown for several draws. The firms and every other figure stay as in the table.

| What | Value at the start |
|---|---|
| Number of firms | 300,000, about the number of corporations in the United States in the 1910s: the IRS counted 341,253 in 1916 (`data/corporations.csv`). |
| Employees of each firm | Drawn with the spread of sizes of US employer firms in 1978 (`firm_sizes.csv`, Census; see "How a start draws firm sizes"). 89.9 per cent of firms have fewer than 20 employees, and the average firm has 21.6, against 19.6 in the data. |
| Industries and sectors | As many industries as give each the firms of the median US industry, 1,189 firms (899 six-digit industries, 2022 Economic Census, `data/concentration_industries_2022.csv`), and at least 40: 40 industries from 30,000 firms, 84 from 100,000 and 252 from 300,000. `industries.py` gives each industry a BEA commodity code and name in proportion to final uses (`data/final_uses_by_industry.csv`), groups them into their two-digit NAICS sectors (15 sectors at 40 industries, 16 at 84, 18 at 252), and marks arms firms inside BEA `332`, `334` and `3364OT` at their 2022 Economic Census receipt shares. Each firm is placed in an industry at random. |
| Markup | 0.10 for every firm |
| Hype | 1 for every firm |
| Risk | 2 for every firm |
| Wage | 1 |
| Normal rate of return | 0.05 |
| Unemployment | 5 per cent |
| Growth of the working population | 1.7 per cent a year, for the whole run |
| Sector boundary and national boundary | Both closed |
| Organised employees | 3 per cent, the labour module's setting `start` (Brennan's figure for 1900) |

### The historical starts

The 1950 and present starts change five figures of the stated start. Everything else in the table above stays the same, including the markup of 0.10 and the closed boundaries.

| What | 1950 | Present | Source in `data/` |
|---|---|---|---|
| Unemployment | 5.2 per cent | 4.2 per cent, the mean of 2021 to 2025 | `unemployment.csv` (BLS) |
| Growth of the working population | 1.2 per cent a year | 1.2 per cent a year, the mean of 2021 to 2025 | `labour_force.csv` (BLS) |
| Organised employees, the labour module's `start` | 30.4 per cent | 10.1 per cent, the mean of 2021 to 2025 | `union_membership.csv`: union members as a part of wage and salary workers (Mayer 2004; BLS) |
| Employees of each firm | as the stated start: the spread of US employer firms in 1978, the first year of the table | drawn with the spread of US employer firms in 2023 | `firm_sizes.csv` (Census) |
| The law of redistribution, module 44's `strength` | 0.94: federal taxes took 38.7 per cent of corporate profits and 14.3 per cent of the compensation of employees, 24.4 points more, and the law takes 0.26 of earnings at full strength | 0: in 2013 to 2017, the last five years of the series, wages paid 13.6 points more than profits | `federal_tax_rates.csv` (Bureau of Economic Analysis) |

### How a start draws firm sizes

Every start draws its firms from the Census table of one year (`starts.census_sizes`). The US firms of that year are ranked by size and cut into as many slices as the run has firms, each with the same number of US firms. Each firm of the run is drawn at a random point inside one slice. A slice falls in one of the Census size classes. Inside a class, sizes are even on a log scale between the bounds of the class. Inside the open top class, 10,000 employees or more, they follow a Pareto curve whose mean is that class's employees for each firm (33,972 in 2023). The model's employees are then counts of Census employees, so one Census employee is one of the model's employees for the whole run (`greenfield.us_employee`).

A run has far fewer firms than the United States: 30,000 against 3.6 million in 1978. Drawing each firm's class at random, with no slices, gives a small run too much or too little of the few largest firms. The slices give every part of the ranking its share of the run's firms at any number of firms. For 1978 and 12 seeds:

| Draw | Firms | Largest 1 per cent: part of employees | Gini index of employees |
|---|---|---|---|
| Census table, 1978 | 3.6 million | 0.554 | 0.842 |
| Each class at random | 30,000 | 0.50 to 0.74 | 0.81 to 0.90 |
| Each class at random | 300,000 | 0.55 to 0.62 | 0.83 to 0.86 |
| One firm from each slice | 30,000 | 0.55 to 0.59 | 0.83 to 0.85 |
| One firm from each slice | 300,000 | 0.57 to 0.61 | 0.84 to 0.86 |

A share of the largest part of a run's firms is the same at any number of firms. A share of a count of firms is not: the 100 largest employ 0.46 of employees from 30,000 firms and 0.27 from 300,000. No rule reads a count of firms.

In a draw of 200,000 firms for 2023, 59.7 per cent have fewer than 5 employees, as in the data. The mean firm has 26.5 employees, against 24.5.


What the historical starts leave as in the stated start, and why:

- **Firm sizes in 1950.** The Census series of firm sizes starts in 1978, so the 1950 start takes the sizes of 1978, as the stated start does.
- **The markup.** The capitalist share of income is a result, so the start does not set it. At the start it is 9.1 per cent, against 14.7 per cent in 1950 and 17.7 per cent in 2021 to 2025.
- **The number of firms.** It stays the first number given to `full.py`. The data count 629,314 corporations in 1950 and 6.8 million in 2022. With fewer firms than the data, the 100 largest are a bigger part of the whole, so differential capitalization cannot be compared with the data directly.
- **Public and corporate debt.** The debt module sets the government's debt from its interest setting, which also fixes the interest of every later year. Each firm's debt follows from the failure module's settings. Neither can take a total from the data yet.
- **Boundaries, public employees and household debt.** No figure for them is in `data/`, so they start as in the stated start.

The runs from each start that this section gave before were measured from firms of similar size, and are not repeated here. What the default run gives from the Census sizes is under "How results depend on the number of firms". The 1950 and present starts have not been run again.

## What happens in one year

The list of firms does nothing by itself. Every change comes from a module. The part of the program that keeps the list and applies the changes is called the core (`core.py`).

Each year goes like this:

1. Every module looks at the same list of firms, as it stood at the end of the year before. It also reads the numbers that other modules published the year before. It then hands the core a list of the changes it wants. No module changes a firm directly.
2. The core applies all changes to employees, hype, risk, markups and the wage together. It then works out every firm's earnings and price afresh.
3. The core settles the year's payments, such as taxes and interest. "The record of transfers" below describes this.
4. The core checks that no firm holds an impossible value. "Checks the model makes on itself" below describes this.
5. The core works out how much of the year's change in differential capitalization each module caused.
6. The core applies the year's mergers, then removes any firms that a module has dissolved, then adds newly founded firms.
7. The core publishes the numbers that modules will read next year.
8. The core checks the books: what firms hold of each debt matches what they lent, less what was repaid and written off, and every party's money matches what it was paid. "Checks the model makes on itself" below describes this.

Three things follow from this order.

- **Modules talk to each other only through published numbers, one year late.** If the resistance module raises the level of resistance this year, the stagflation module sees the new level next year.
- **The order in which modules are listed makes no difference.** Every module reads the same start-of-year list, and the core applies changes in the alphabetical order of the modules' names.
- **Each module has its own supply of random numbers.** Switching one module on or off does not change the random draws of another.

### What the core publishes

The core has no behaviour, but it publishes seven things each year that any module may read:

| Name in the code | What it is |
|---|---|
| `unemployment` | The part of the working population that no firm employs |
| `capital_share` | The earnings of all firms as a part of all income. The model calls this the capitalist share of income. |
| `concentration` | The part of all employees who work for the top 100 firms |
| `transfers` | For each kind of payment, how much was asked for and how much was paid last year |
| `wage_earners_net` | What wage earners received in payments less what they paid, as a part of all wages |
| `party_flows` | For wage earners, the government and every other party that is not a firm: what it received and what it paid last year, the loans and repayments among them, and what it holds |
| `government` | The government's one account last year: for each kind of payment, how far the tax for it fell short of what the government paid or had to spare; what the government held at the start of the year and what it borrowed; and what the taxes set in law asked of firms' earnings and of wages |

### How the year's gain is divided among the modules

Each year the model reports how much of the change in differential capitalization came from each module. The change is measured as a logarithm, which for small changes is close to the percentage change divided by 100.

For example, differential capitalization rises by about 5 per cent in a year, which is a change of 0.049. The report might read: mergers +0.060, green-field growth −0.015, stagflation +0.010, turnover −0.006. The four add up to 0.049 exactly. They always do, with nothing left over.

Two entries in such a report are not modules. "Turnover" is the effect of firms entering and leaving the top 100 when the list is redrawn. When some firms are bought and others close in the same year, the core first works out the list without the firms that were bought and then without the closed firms, so each kind of change is credited with its own part. "Risk floor" is the effect of the rule that no firm's risk can go below 1.

### What the core reports about the spread of firms

Differential capitalization is the top 100's part of all capitalization times the number of firms divided by 100. So it grows with the number of firms by arithmetic alone. After 60 years of the default run with seed 0 it is 227 from 100,000 firms and 129 from 30,000. Use it to compare a run with the book's figures, and compare only runs with the same number of firms.

The book uses a count of 100 because full data on firms are rare: "The most elegant solution is to not delineate it all, and instead use an integral index such as Gini or Herfindahl-Hirschman (HH)" (chapter 14, "Dominant capital"). The model has every firm. So the core also reports, every year and for capitalization, earnings and employees:

| Name in the code | What it is |
|---|---|
| `gini_cap`, `gini_earnings`, `gini_employees` | The Gini index over all firms. It is 0 if every firm has the same and close to 1 if one firm has everything. |
| `hh_cap`, `hh_earnings`, `hh_employees` | The Herfindahl-Hirschman index over all firms: the sum of the square of each firm's part of the whole. For firms of equal size it is 1 divided by their number, so it also falls as the number of firms grows. |
| `cap_top_percent`, `earnings_top_percent`, `employees_top_percent` | The part held by the 1 per cent of firms with the most of it |
| `cap_top_tenth_percent`, `earnings_top_tenth_percent`, `employees_top_tenth_percent` | The part held by the 0.1 per cent of firms with the most of it |

The Gini index and the parts of the largest 1 and 0.1 per cent do not grow with the number of firms by arithmetic, as differential capitalization does. After 60 years of the default run from 30,000 firms, with seeds 0 to 5, the Gini index of capitalization is 0.80 to 0.83. The largest 1 per cent of firms hold 0.45 to 0.51 of all capitalization, and the largest 0.1 per cent 0.22 to 0.27. From 100,000 firms (seed 0) the first two are almost the same: 0.81 and 0.50. The largest 0.1 per cent hold 0.43. That part does change with the number of firms, because about 40 firms make up 0.1 per cent of a run from 30,000 firms and about 120 of a run from 100,000. These figures are from before the rules stopped using the rank; the next section gives the figures since.

### How firms gain power in the model

A firm gains power from what it does or holds, through processes the model runs, and its size follows. No rule uses a firm's rank by worth or the count of 100. The top 100 remain only in readouts, such as differential capitalization, breadth and depth, which measure the winners after the fact, as the book does: "those who beat the average rise in the ranking" (chapter 14, "Dominant capital"). Those readouts depend on the number of firms (see the section before).

Most rules read one measure that each firm has: its **concert**, the part of its industry's employees with which it sets its price (core.py, `concert_of`). A firm that belongs to the body of its industry acts with the part its members hold; any other firm acts with its own share. Each firm decides each year whether to belong, and a member pays for it (module 1, step 8). So concert is built by joining, hiring and buying, and lost when a firm shrinks, its industry fragments or resistance weakens the hold.

| Module | What the 100 largest got | What replaced it | Based on |
|---|---|---|---|
| Sabotage (1) | Set prices with the whole part of their industry the top 100 held, and barred entry by it | Members of a body set prices with the part the members hold; entry is barred by the part the industry's largest seller holds, a body counting as one | The book, chapters 12 and 14 ("distributional coalitions", "ever-shifting alliances"); Kerr, Lincoln and Mishra (2011) for the cost of taking part; Levenstein and Suslow (2011): cartels include "all major firms" |
| Green-field growth (3) | Hired at their own rate; only other firms founded new firms | Firms that act in concert hire at that rate; the others found new firms | As for module 1 |
| Stagflation (6) | The full price rise and a rise in risk; others 0.6 of it | Each firm passes on the wage rise and gets the part of the rest that matches its concert, and gives back the gain as wages catch up; risk rises by concert | Chapter 14: dominant capital gains "to the extent that it acts in concert"; Nitzan (1992, chapter 9) and Grigsby, Hurst and Yildirmaz (2021) for delayed wage catch-up |
| Resistance (8) | A rise in risk | Each firm's risk by its concert | Chapter 16, "The politics of inflation" |
| Sales (11) | Kept their price and held back production when goods went unsold | Each firm keeps its price and holds back as far as its concert | Means's finding on concentrated industries (chapter 12) |
| Price leaders (13) | Standing in size groups cut at the 100th firm's worth, with `lead` 4 and `hold` 1 | `lead` and `hold` are 0 by default (both are outcomes in US data); when switched on, standing is concert | Nitzan (1992, chapter 9) and Means in chapter 12 |
| Cohesion (7, 15), privatisation's door (24), redistribution (44), coalitions' spark (16), household lending (28) | The top 100's part of all employees | The employees' average concert: each industry's Herfindahl-Hirschman index with each body counted as one seller | Chapter 15, note: consolidation "makes it easier for firms to collude"; chapter 14 prefers such an index to a count |
| Coalitions (16) | The oil and arms coalition measured within the top 100 | Each firm weighted by concert | As for module 1 |
| Mergers (4), second country (35), cross-border (36) | Only the top 100 (and the second country's 5 largest) bought | Every firm seeks to buy times its concert, and only firms worth less than itself; a target is taken with the chance it acts alone | Chapter 14, Proposition 3, and chapter 12; Moeller, Schlingemann and Stulz (2004): small firms made 46 per cent of acquisitions, and target size follows buyer size |
| Failure (10) | Restructured, where others closed | Lenders restructure any refused firm whose kept debt is more than the cost of a case | Bris, Welch and Zhu (2006): Chapter 11 fees averaged $166,627 and fall with size against assets; liquidation "dissipates substantially all" assets |
| Risk shaping (20) | Routine protection and bailouts, by their part of all worth | Each firm by its tie: the larger of its share of its industry and its part of its industry's lending | GAO (1984) grounds for rescue; FDIC on Continental Illinois |
| Public debt (21) | A tax advantage by their part of all worth; no tax with 100 firms left | Each firm's rate falls by its concert | Hager and Baines (2020), on lobbying and lower effective tax rates |
| Protections (23) | A tie to government that grew with worth | The tie is the firm's own share of its industry's employees | Bombardini and Trebbi (2012); Dinlersoz and others (2018) |
| Privatisation (24) and idle equipment (12) | Took over public services | Members of bodies, by employees times concert | Chapter 17 and chapter 15 on fusing with government organs |
| Boundary contest (14), debt (2) | Sway by the top 100's public debt; markup lost to new rivals | Debt held times concert; markup lost times concert | Hager (2016) on lobbying and debt ownership |
| Organised force (17) | Arms makers in the top 100 got orders first | Every arms maker by its concert | Nitzan and Bichler (1995), the "Weapondollar" core |
| Investors' hype (19) | The push from mergers; insiders traded only their shares | The push by concert; insiders trade members' shares | As for module 4 |
| Barriers (25) | Only the top 100 had to sell holdings outside their line | Every firm that holds parts outside its line | The Brodet Report bound all banks (Bichler and Nitzan 2002) |
| Labour (27) | Unions weaker where the top 100 held the industry | Where firms acting in concert hold it | This model's own choice, as before |
| Costs shifted onto others (33) | Power by worth against the top 100's average | Power by concert | No evidence on which firms; this model's own choice |
| Owners (18) | Funds bought only the largest 1 firm in 500, at least 100 | Every first-year firm is listed; a firm that pays in its own shares comes to be listed | Dessaint, Eckbo and Golubov (2024); Moeller, Schlingemann and Stulz (2004) |
| Fear (40) | The power index of the top 100, which tempers hype | The index weighted by concert | Bichler and Nitzan's index is a readout of the largest firms |

**Rules that evidence does not settle.** Three replacements are this model's own choice, because no source on disk gives a measure: the power to shift costs onto others (module 33), the strength of unions against owners who act together (module 27) and the weighting of public debt by concert for the sway over government (module 14). None of them needs the rank to keep the books.

**Whether a lead still arises, and from what.** The figures in this part and the next were measured with 400 industries in every run (see "How results depend on the number of firms"). With industries of US size, seed 0 from 30,000 firms gives 0 firms of the random group among the 100 largest after 60 years, the group worth 1.8 times the average firm, and the 100 largest holding a median of 0.9 per cent of their industry with an average concert of 0.010. The test `python full.py 30000 60 0 --privileges random` marks 100 firms picked at random at the start; `--privileges first_year` marks the 100 largest of the first year. No rule reads the mark (check 45). Six seeds of the default run from 30,000 firms:

| | Before the rank rules were replaced | After |
|---|---|---|
| Firms of the random group among the 100 largest after 60 years | 75 to 76 (three seeds) | 0 or 1 |
| The random group's worth against the average firm after 60 years | 124 to 152 (three seeds) | 1.3 to 2.5 |
| Firms of the first year's 100 largest still among the 100 largest (seed 0) | 80 to 91 | 36 |
| Differential capitalization of the 100 largest, year 60 | 144 to 166 | 104 to 148 |
| Gini index of capitalization, year 60 | 0.81 to 0.84 | 0.83 to 0.88 |
| Part of all capitalization held by the largest 1 per cent of firms, year 60 | 0.41 to 0.47 | 0.38 to 0.49 |

So a lead still arises, as large as before by the measures over all firms, and no group is handed it. In seed 0 the 100 largest firms of year 60 hold a median of 23 per cent of their own industry's employees, against 0.1 per cent for all firms; their average concert is 0.47, against 0.009; 46 per cent of them hold a protection, against 4 per cent of all firms; 20 of them belong to a body. They grew by buying and hiring as far as they acted in concert, and won protections and tax cuts by the same measure. A firm that is large at the start keeps part of its lead, because its share of its industry gives it concert: 36 of the first year's 100 largest are still among the 100 largest.

**What moved.** Unemployment over the last 20 years fell from 5.2 to 5.6 per cent to 2.5 to 3.0 per cent, and the number of firms at the end rose from 39,000 to 43,000 to 47,000 to 60,000 (six seeds). Runs of each commit with seed 0 show where: most of the fall comes with cohesion read from concert (4.7 to 3.9 per cent) and with buying by concert (3.9 to 2.7 per cent). Firms now buy 0.37 per cent of all employees a year against 0.84 per cent, and seek less by buying in place of building, so more of the year's growth goes to green-field hiring and new firms. Cohesion averages 0.03 against 0.12, and stagflation almost never starts. The government repays debt over the last 20 years (what it borrows is −0.02 to −0.11 of owners' income, against 0.03 to 0.05; US data 0.26). Firms that close in a year rose from 0.9 to 1.3 per cent to 1.7 to 3.1 per cent (US data: 8.9 per cent). US unemployment was typically 5.7 per cent, so the run now lies further from it. These are results, not inputs, and no source says the model should match them.

### How results depend on the number of firms

A firm gains power from its share of its industry (its concert), so the number of firms in an industry must not depend on how many firms a run has. The number of industries gives each about the 1,189 firms of the median US industry, and at least 40: 899 six-digit industries in the 2022 Economic Census (`data/concentration_industries_2022.csv`, 10th and 90th percentiles 108 and 16,927 firms). So 30,000 firms have 40 industries of 750 firms, 100,000 have 84 of 1,190 and 300,000 have 252 of 1,190 (`starts.industries_for`). `industries.py` groups those industries into their real two-digit NAICS sectors rather than dealing them into numbered sectors in turn, and keeps at least 40 industries so that the main sectors hold more than one industry.

The evidence for industries of US size:

- In US data the 4 largest firms hold more of an industry with fewer firms: 0.70 of sales in industries of under 100 firms, 0.38 from 300 to 1,000 firms and 0.15 from 10,000 firms or more (2022 Economic Census). The average US industry gives its 4 largest firms 0.35 of sales (0.33 weighted by sales).
- With 400 industries whatever the number of firms, the default run gave the 4 largest firms of an industry 0.70 of its employees from 10,000 firms, 0.32 to 0.34 from 30,000 and 0.10 from 100,000 (seed 0, and seeds 0 to 2 from 30,000; last 20 of 60 years). The Herfindahl-Hirschman index of the 50 largest was 2,515, 682 to 840 and 89, against an average of 344 and a median of 164 in US industries. Firms with 4, 2 to 3.5 and 0 per cent of employees belonged to bodies.
- With industries of 750 to 1,250 firms drawn from the Census sizes, the 4 largest firms of an industry hold 0.36 to 0.41 of its employees at the start, from 30,000, 100,000 or 300,000 firms (3 seeds each). The Herfindahl-Hirschman index is 760 to 1,340 on average and 360 to 540 at the median, above the US figures, because the open top class of the Census table gives a few very large firms.

Three other rules depended on the number of firms. One Census employee is now a fixed unit for the run (module 3); it was the working population for each firm, which fell as a run gained firms. The risk shaping module (module 20) measures a lender's tie by its part of its industry's lending, not of all lending. The resource industries of module 34 are a part of all industries, not 3 named ones.

Default runs from the Census sizes of 1978, from 30,000 firms (seeds 0 to 5) and 100,000 firms (seeds 0 and 1), over the last 20 of 60 years:

| | 30,000 firms | 100,000 firms |
|---|---|---|
| Unemployment, last 20 years | 4.9 to 9.4 per cent, 6.7 on average | 5.5 and 7.1 per cent |
| Unemployment, all 60 years | 7.0 to 9.5 per cent | 8.2 and 8.8 per cent |
| Firms that close in a year | 0.5 to 4.2 per cent | 2.3 and 3.0 per cent |
| Firms at the end, against the start | 0.72 to 0.96 times | 0.87 and 0.77 times |
| The 4 largest firms' part of an industry | 0.40 to 0.52 | 0.38 and 0.39 |
| Employees of members of bodies | 0.61 to 0.76 | 0.68 and 0.69 |

The 30,000-firm runs have 750 firms in each industry and the 100,000-firm runs 1,250, so their industries are a little more concentrated. The results from 100,000 firms lie inside the spread of the six seeds from 30,000.

**What this shows.** In US data the 4 largest firms hold 0.35 of the average industry (0.33 weighted by sales, 2022 Economic Census). The Census sizes give the runs 0.39 to 0.41 in the first year, and 0.38 to 0.52 over the last 20 years. From firms of similar size they held 0.04, no firm joined a body, and unemployment was 3.9 to 4.0 per cent.

### How firm sizes spread over a run

The three measures below are results, set beside US data (`firm_sizes.csv`, 1978 to 2023; inside a class, sizes are taken as even on a log scale, and inside the top class as a Pareto curve). The runs are the default runs above, over their last 20 years.

| | Firms with fewer than 20 employees | Employees in the largest 1 per cent of firms | Gini index of employees |
|---|---|---|---|
| US data, 1978 | 0.899 | 0.554 | 0.842 |
| US data, 1978 to 2023 | 0.879 to 0.899 | 0.541 to 0.609 | 0.840 to 0.862 |
| Default run, first year | 0.899 | 0.556 to 0.576 | 0.834 to 0.841 |
| Default run, 30,000 firms | 0.77 to 0.84 | 0.46 to 0.62 | 0.80 to 0.86 |
| Default run, 100,000 firms | 0.79 | 0.48 and 0.49 | 0.81 and 0.82 |
| Basic set, seeds 0 and 1 | 0.82 and 0.83 | 0.37 | 0.76 and 0.78 |
| Default run from firms of similar size (148d629) | 0.65 | 0.10 | 0.61 |

Small firms become fewer than in US data, because few new firms are founded: 1.1 to 2.0 per cent of firms a year, against 8 to 14 per cent of US employer firms. The largest 1 per cent of firms keep about their US part of employees.

**What still depends on the number of industries.** Which commodities of the use tables share a sector depends on how many industries a sector has. With 20 industries, one in each sector, and with 100, the oil and arms sectors (the coalitions module and module 17) earn less than the average from year 2, the level of conflict rises, and military orders, given by employees times concert, let one firm come to hold most of an arms industry: from 30,000 firms in 20 industries one firm holds 0.99 of one industry by year 40. With 40 and 80 industries this does not happen. Differential capitalization still grows with the number of firms by arithmetic.

---

## 1. Business-as-usual sabotage

Name in the model: `sabotage`

### What it is about

This module sets the markup of every industry, and with it how fast firms hire. Think of two trades. In one, thousands of small builders compete, and any builder who charges too much is undercut. In the other, three cement makers supply the whole country, and they can keep the price up by not building new plants. The module gives the second kind of industry a higher markup and slower hiring. Nobody in the model aims at a level of unemployment. Unemployment is what is left when every industry has done this.

### What the theory says

Chapter 12, "Pricing for power", "The capitalist norm", "The differential underpinnings of universal sabotage" and "In sum".

- The routine methods of sabotage "operate not directly, but indirectly, through the fundamental unit of the capitalist order: price".
- Firms set a price that includes a markup aimed at a target rate of return, and "the specific level at which they set the price already embodies the power to incapacitate".
- The book reports Gardiner Means's finding for the 1930s. In competitive industries prices fell heavily and output fell little. In concentrated industries prices fell only a little, while production and payrolls collapsed.
- Even a firm in a competitive industry is told to "produce only if you expect to earn at least the normal rate of return".
- Nobody aims at the overall level of unemployment. It is what comes out when every owner limits production against the others.
- Figure 12.1 sets the capitalist share of income against how far industry is held back, and Figure 12.2 shows the same inverted-U arc for the United States from the 1930s on. The share first rises as industry is held back and then falls when it is held back too far. It also falls when industry is held back too little: "When sabotage grows too loose, industry expands toward its societal potential, but that too is not good for business, since loss of control means 'glut' and falling capitalist earnings" (chapter 12, "Business as usual").
- The authors measure both the rising postwar side and the falling Depression side for the United States. "Can Capitalists Afford Recovery?" (2014) sets the capitalist share of domestic income against unemployment three years earlier, from 1947 to 2013, and finds that "for every 1 per cent increase in unemployment, there is 0.8 per cent increase in the capitalist share of domestic income three years later". "Nonlinearities of the Sabotage-Redistribution Process" (May 2014, Figures 1 to 3) extends the series back to 1929 and finds two regimes separated around 10 per cent unemployment: in every postwar year from 1948 to 2019 annual unemployment stayed below 10 per cent (peaking at 9.7 per cent in 1982 and 9.6 per cent in 2010), giving a same-year slope of +0.30, whereas in the 1930s Great Depression unemployment ran from 14.3 to 24.9 per cent (1931 to 1940) and the domestic capitalist share fell with a same-year slope of −0.35 (R² = 0.84; −0.37 on national income in `data/capitalist_share.csv`, falling from 16.4 per cent in 1929 to 8.4 per cent in 1932 and 7.8 per cent in 1933).

The book says that target markups exist and gives no way to work them out. This model measures the two postwar slopes of step 1 in one fit, in the form the rule takes, from the United States national accounts, 1948 to 2019 (profit with its two adjustments, plus net interest, as a part of national income, and unemployment, from the Bureau of Economic Analysis and the Bureau of Labor Statistics). The fit sets the yearly change of the share against last year's share and last year's unemployment, with one slope above 5 per cent unemployment and another below it. Each point below 5 per cent lowered the share's yearly change by 0.69 points (give or take 0.15), each point above it raised the change by 0.20 (give or take 0.06), and last year's share took 0.27 off it for each point. On average the share neither rose nor fell at 5.6 per cent unemployment. The levels that go with a point of unemployment are therefore 0.20 ÷ 0.27 = 0.75 above 5 per cent and 0.69 ÷ 0.27 = 2.6 below it, and the share closes the gap in about four years. Extending the same national accounts series back to 1929 (`data/capitalist_share.csv`, with BLS and Lebergott unemployment before 1948) with a third slope above 10 per cent unemployment (`excessive_at`) gives a long-run fall of 0.63 points of the share for each point of unemployment above 10 per cent (`excessive_loss`: −0.67 in the peacetime yearly error-correction fit, −0.55 on five-year trailing averages against unemployment three years earlier, and −0.88 with Darby's 1976 emergency-workforce series).

The figure between 5 and 10 per cent is close to the authors' 0.8. The fit does not settle the figures closely. When the postwar fit also chooses where the lower break lies, it puts it at 5.5 per cent (4.5 to 6.3 per cent in nine resamplings out of ten). The slope between 5 and 10 per cent then lies between about 0.04 and 1.05, and the slope below it between about 1.7 and 5.5. The authors' own series is published only as five-year averages. In that series the low side is 1.6 against 0.7 above, measured the same way. Set as one level against unemployment three years earlier over the postwar years alone, it shows no break at all.

In terms of power: when firms compete for the few people without work, wage earners can win higher wages against prices, and owners lose part of their share. When more people are without work, up to about 10 per cent, owners gain ("strategic sabotage"). Beyond 10 per cent, holding back production cuts volume and capacity use so far that owners' share of income falls back towards the normal return ("excessive sabotage"). Apart from these three slopes, the two breaks and the delay in step 1, every rate in this module is this model's own choice.

### What the module does each year

The module works industry by industry. For each industry it first measures two things: the industry's average markup, and the part of the industry's employees who work for its largest seller. A seller is the industry's body with its members (step 8), or a firm that belongs to no body. This file calls that part "the part held".

1. **Unemployment moves the share along an inverted U.** Each level of unemployment has a level of the capitalist share that goes with it. Between 5 per cent and 10 per cent (`excessive_at`), the share stands 0.75 points higher for each point of unemployment. Below 5 per cent, it stands 2.6 points lower for each point, because when few people are without work, wage earners can press for higher wages. Above 10 per cent (or above the 5 per cent level once resistance has raised it past 10 per cent), restricting production further turns into excessive sabotage: each additional point of unemployment lowers the target share by 0.63 points (`excessive_loss`), down to the share that goes with the normal markup (about 9.1 per cent at the 0.10 normal markup). For example, with no resistance, the target share sits 3.75 points above baseline at 10 per cent unemployment, +0.60 points at 15 per cent, and −2.55 points at 20 per cent (floored so excessive sabotage does not push an industry's average markup below normal). The share does not move there at once: each year the module closes one third of what is still missing, so the share follows unemployment about three years behind. If unemployment then stays where it is, markups stop moving. Popular resistance, which the resistance module publishes as a number between 0 and 1, raises the 5 per cent level by up to 5 points.
2. **Small firms undercut each other.** In the part of an industry that is not held, the markup falls when the industry's firms set out last year to hire faster than the working population grew. Where they set out to hire more slowly, unorganised sellers' unwillingness to sell below a normal return restores a depressed markup only up to the normal markup (`undercut_to_normal`, on; chapter 12, "Is free competition free of power?"). The hiring counted is what firms sought. In a year when firms seek more people than there are, they hire fewer than they sought and bid against each other for them, and the markup falls all the same. Employees of firms that closed last year count as hiring that did not happen, and the hiring by which the firms that are left take on the closed firms' buyers counts as hiring that did. So the markup moves after a wave of failures only by the part of the buyers that nobody takes on.
3. **Firms that act together hold their markup towards a target.** In the part of an industry that is held, the markup moves each year one tenth of the way towards a target of 0.30. Popular resistance and excessive sabotage both weaken this hold: at full resistance the target is no higher than the normal markup of 0.10, and above 10 per cent unemployment (`excessive_at`) each point of excess unemployment reduces the remaining grip by `0.63 ÷ (0.30 − 0.10) = 3.15` points per point (leaving 84 per cent of the grip at 15 per cent unemployment and 68 per cent at 20 per cent).
4. **The new markup is the old one plus these three changes.** A rise is added, and a fall is subtracted in full down to `ROUNDING` (`1e-12`, or the starting markup if already smaller; `linear_squeeze` on the list of firms, on by default). Ordinary falls are not slowed: a fall of 0.01 from 0.10 leaves 0.09, and a fall of 0.05 leaves 0.05. A markup component stays positive for the bookkeeping because no seller sets an offered price below its unit cost: "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12, "Is free competition free of power?"). Unconcerted firms whose markups fall below the normal return cut back production first (step 5, `own_hiring`), and owners and lenders decide whether a firm goes on (module 10). With `linear_squeeze` off, a fall is taken out of the margin along an earlier curve, the square root of the markup squared plus the fall squared less the fall (leaving 0.0905 on a fall of 0.01 from 0.10, and 41 per cent of the markup on a fall as large as the markup); that formula has no source in the book and was chosen by comparing runs. Where a fall reaches the `ROUNDING` bound and is not all taken, the part that wage earners pressed for in step 1 is not counted as taken back: they take back only what owners still hold. With step 7 off, every firm in the industry has its markup raised or lowered in the same proportion.
5. **Each unconcerted firm hires or cuts back from its own markup against normal.** With step 7 and `own_hiring` on (the default), each unconcerted firm hires at the rate the working population grows (`hiring_growth`), plus half of the gap between its own markup and the normal markup of 0.10. Where part of an industry is held or barred by protections or resource owners, extra hiring above normal is cut in proportion, because entry and expansion into held markets are barred. When a firm's own markup is below normal, that firm cuts back production in proportion to its shortfall, whoever holds the industry, so the firms with the thinnest markups restrict output first rather than expanding at an industry average held up by advantaged rivals (chapter 12, "Is free competition free of power?"). With `own_hiring` or step 7 off, every unconcerted firm in an industry hires at the industry's average rate.
6. **Firms that act together never lead the hiring.** Members of a body hire no faster than the working population grows and no faster than small firms across the economy. They also give up some hiring when they raise their markup (limited to the net markup rise achieved when excessive sabotage is pulling markups down).
7. **Each firm moves its own markup.** This step is on by default (setting `own_markups`). Steps 1 to 3 are worked out for each firm, from the firm's own markup and from the part of its industry with which it sets its price:
   - A member of its industry's body sets its price with the body. Its part is the part the members hold. So does a firm that dominant capital across a border owns (module 36) and a firm of the second country's own group (module 35), with the part their group holds. This part is the firm's concert, which other modules read (`concert` in the list of firms).
   - Any other firm sets its price alone. Its part is its own share of the industry's employees.
   - Step 1 moves the industry's share of income by the same amount as in step 1 above, and shares that markup move across the industry's firms in proportion to each firm's own markup divided by its industry's average markup, for rises (`press_rises_by_margin`, on) as well as tight-labour falls (`press_by_margin`, on). When wage earners press at low unemployment and the share falls, they take back only what owners still hold, so a firm with almost no margin left gives up almost nothing. When unemployment rises past `excessive_at` (10 per cent) and excessive sabotage lowers the share, the downward move is shared across each firm's margin above the normal markup (`0.10 × policy_rate_markup`), capped at that excess so unconcerted sellers at or below the normal markup are not pushed below it (any clipped portion stays in `standing` so recovery does not overshoot). Scaling rises in the same proportion is not a point in *Capital as Power* ("Can Capitalists Afford Recovery?", 2014, measures only the aggregate capitalist share against unemployment). It is this model's own choice, based on micro cost-pass-through data: small firms with negligible market share pass cost changes through to prices almost in full and keep near-constant markups, while firms with high market share and markups have incomplete pass-through and absorb cost changes in their margins (Amiti, Itskhoki and Konings, *American Economic Review*, 2019; De Loecker, Eeckhout and Unger 2020, section 4). It also matches step 7 off, conserves the industry's share move, and stops unemployment cycles from ratcheting high markups down against low ones inside an industry (in US data, 1951 to 2010, the correlation between the top 100's differential profit growth and the change in unemployment three years earlier is +0.08).
   - Step 2 undercuts a firm by one minus its part, times its own markup divided by its industry's average markup (setting `undercut_by_margin`). A small firm on its own is undercut in full. A member is undercut as much as the part the members do not hold. So undercutting wears every seller's margin down by the same part, as it does with step 7 off. A firm at its industry's average markup is undercut by the whole amount of step 2, a firm at twice the average by twice that, and a firm with almost no margin left by almost nothing. Only a fall is shared in this way. Where the industry's firms set out to hire more slowly than the working population grew, step 2 restores a firm's markup only up to the normal markup (`undercut_to_normal`, on), reckoned on top of the firm's standing advantages from other modules (`respect_advantages`, on), by one minus its part, and does not pull down markups in scarce resource industries (`nature_open` below 1): refusing to produce below a normal return brings a depressed competitive markup back to normal, whereas holding or pushing markups above normal comes from acting in concert (step 3, and the stagflation module). With `undercut_to_normal` off, step 2 raises every firm's markup above normal as well, by the same amount times one minus its part (a rise in proportion to a firm's markup against an average that one large firm with almost no margin holds down would multiply the markups of small rivals many times in a year).
   - Step 3 moves a firm one tenth of the way, times its part, towards what the target (`0.30` with no popular resistance) gives on top of the firm's standing advantages from holds on buyers, cost cuts, stagflation leads and war gains (`respect_advantages`, on), and does not pull down a markup that sits above that target in a scarce resource industry (`nature_open` below 1). For example, if a member of a body has a protection premium of 1.5 and no other advantage, its target markup with that protection is 0.30 × 1.5 = 0.45, not 0.30. So winning a patent, brand lead or cost cut is not offset by the body cutting the firm's base markup, and falling behind in cost is not answered by the body raising the firm's base markup. With `respect_advantages` off, step 3 compares the firm's whole priced markup with the bare target. A firm with a tenth of an industry that nobody holds closes a hundredth of the gap each year.
   - Each unconcerted firm sets its own hiring and cutback rate from its new markup (`own_hiring`, on; step 5), and `hire_small` is the employee-weighted average over the industry's unconcerted firms, read by step 6 (`pack`). With `own_hiring` off, step 5 reads the industry's employee-weighted average markup.
   - The module proposes each firm's change as an amount. The core adds it to the amounts that the stagflation and coalitions modules propose for the same firm in the year, and takes a fall out of the margin once, from the sum (see "How markup components combine").

   An example. An industry holds one firm of 1,000 employees and nine small firms of 10, and none belongs to a body. Every markup is 0.10, and unemployment and hiring move nothing. The large firm's part is its own share, 1,000 ÷ 1,090 = 0.92, so its markup rises by 0.92 × 0.1 × (0.30 − 0.10) = 0.018, to 0.118. Each small firm's part is 10 ÷ 1,090, so its markup rises to 0.1002. With the step off, all ten firms go to 0.118, because the industry's largest seller holds 0.92 of it.
8. **Firms decide whether to belong to their industry's body, and pay for it.** Each year a firm belongs when what it gains by setting its price with the members is at least what belonging costs it. What it gains is a year of the premium the body holds over the normal markup (0.30 less 0.10, times what popular resistance leaves of the hold), on its own employees, for the part of the industry that the members hold beyond its own share, with itself counted among them. What it costs is 4.7 years of a US employee's pay (`dues`), counted in the model's employees for one US employee, as the green-field module counts new firms. A firm whose earnings do not cover that cost does not belong. Each member pays the cost to its body, which pays its staff: a payment from the firm to wage earners, "dues to industry bodies". Each year, before the first year included, every firm is first counted as a member, and firms leave until every one that stays gains enough. So the body is the largest one in which every member gains. A body grows as its members grow and loses them when its industry fragments, when resistance weakens the hold, or when a member shrinks. A body that broke up, for example when an eruption (module 30) suspended the hold, forms again once its members would gain from it: exclusion "requires relentless formation and reformation of 'distributional coalitions'" (chapter 14, "Differential accumulation and dominant capital"). If each firm decided only against last year's members, a body with no members could never form again, because a firm alone gains nothing from it. In a default run from the Census sizes (seed 0), an eruption suspended the hold in year 14, every body was empty in year 15, and none formed again in the next 45 years. Deciding against last year's members also made bodies swing from year to year: 1,614, 647 and 1,460 members in years 1 to 3. A new firm belongs to nothing until the next year's decision. In a merger the buyer keeps its own place until then. No firm acts with others because of its rank.

   An example. An industry has 10,000 employees. Its body's members employ 4,000. A firm of 1,000 employees outside it would act with 5,000, half the industry, against its own tenth. It gains 1,000 × 0.20 × (0.5 − 0.1) = 80 wages a year. In a start from the Census table one US employee is one of the model's employees, so belonging costs 4.7 wages. It joins. A firm of 100 employees would gain 100 × 0.20 × (0.41 − 0.01) = 8 wages, and joins too. A firm of 20 would gain 20 × 0.20 × (0.402 − 0.002) = 1.6 wages, and stays out.

**An example.** An industry has a markup of 0.12. Dominant capital holds 40 per cent of it. Unemployment has just risen from 5 to 7 per cent, there is no popular resistance, the industry's firms set out to hire 2.7 per cent more people last year, and the working population grows 1.7 per cent a year.

- Step 1. The share that goes with 7 per cent unemployment is 0.75 × (0.07 − 0.05) = 0.015 higher. None of it has been gained yet, so this year the share rises by a third of it, 0.005. A share is the markup divided by one plus the markup, so at a markup of 0.12 this is 0.005 × 1.12 × 1.12 = 0.0063 of markup. Next year, with unemployment still at 7 per cent, the share rises by a third of the 0.010 that is left.
- Step 2 takes off 0.6 × (0.027 − 0.017) = 0.006.
- Step 3 adds 0.4 × 0.1 × (0.30 − 0.12) = 0.0072.
- The new markup is 0.12 + 0.0063 − 0.006 + 0.0072 = 0.1275.
- Small firms hire at 0.017 + 0.5 × (0.1275 − 0.10) × 0.6 = 2.5 per cent.
- Top-100 firms hire at 0.017 − 0.5 × 0.0072 ÷ 1.1275 = 1.4 per cent, if small firms across the economy are hiring at 1.7 per cent or more.

With only markups as income, the capitalist share of income is the average markup divided by one plus the average markup. An average markup of 0.25 gives a share of 20 per cent.

### How many firms act together, and what it does

With the Census sizes, firms that employ 72 to 74 per cent of employees belong to a body in the first year: 5.4 to 5.5 per cent of firms, those of about 30 employees or more. Over the last 20 years of the default run they employ 61 to 76 per cent. The rules were checked against this evidence:

- **Where acting together was allowed, almost every firm did it.** The codes of the US National Recovery Administration covered over 500 industries with "nearly 80 percent of private, nonagricultural employment" by 1934 (Cole and Ohanian 2004, "New Deal policies and the persistence of the Great Depression", *Journal of Political Economy*). In Finnish manufacturing, where cartels were legal from 1951 to 1990, "by the end of the period, almost all industries were cartelized" (Hyytinen, Steen and Toivanen 2018, *AEJ: Microeconomics*, abstract). A summary of that paper by the American Economic Association puts more than 90 per cent of Finnish manufacturing firms in a cartel by the late 1980s.
- **Large firms act together far more than small ones.** Nearly 80 per cent of the 500 largest US listed firms lobbied Congress and federal agencies from 1999 to 2023 (Lowry and Volkova, read only in a summary). Of 3,260 listed firms, 10 per cent ever lobbied from 1998 to 2006 (Kerr, Lincoln and Mishra 2011).
- **What a body does to prices.** A member's markup moves towards 0.30 from the normal 0.10, a price 18 per cent higher. Domestic cartels raised prices by a median of 17 per cent (Boyer and Kotchoni 2015, 1,119 cartel episodes).
- **What a body does to hiring.** Members give up hiring for their price rises (step 6, `volume_cost`). A rise from 0.10 to 0.30 costs them about 9 per cent of their employees. Cole and Ohanian's model puts employment in cartelised industries at 0.91 to 0.96 of the competitive level. Members otherwise hire as fast as small firms and the working population, as the book says: "letting employment expand in tandem with the business sector as a whole" (chapter 15, "Running with the pack"). In US data the firms of 10,000 or more employees grew from 25.0 to 29.5 per cent of employment from 1978 to 2022, partly by buying firms (Business Dynamics Statistics).
- **Bodies do not stop new firms.** The book: capitalism is subject to "the inability of business enterprise to control the overall number of independent capitalists on the scene" (chapter 15, "Running with the pack"). Of 79 caught international cartels with a known end, 7 ended because firms outside them grew (Levenstein and Suslow 2011, Table 2). So the founding of new firms is not cut where a body holds an industry (module 3, `entry_by_bodies`). Bodies still bar small firms' extra hiring in the part of an industry they hold (step 5).

So the evidence supports the joining rule and the rule for members' hiring, and they are kept. The share of employees in bodies is that of the National Recovery Administration, and the US had laws against cartels throughout 1978 to 2023. The model has no such law (#82). With the law, fewer firms would belong.

What bodies do in the default run, seeds 0 and 1, unemployment over the last 20 years:

| Run | Unemployment | Firms at the end |
|---|---|---|
| Default | 5.3 and 4.9 per cent | 27,445 and 28,780 |
| No bodies (`dues` so high that no firm joins) | 2.3 and 2.9 per cent | 48,387 and 35,958 |
| Bodies bar new firms (`entry_by_bodies` on) | 6.2 and 9.0 per cent | 23,851 and 15,992 |
| Members give up no hiring for price rises (`volume_cost` 0) | 6.5 and 6.7 per cent | 29,610 and 20,879 |

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `normal_markup` | 0.10 | The markup at which small firms hire neither more nor less than the working population grows | No source |
| `target_markup` | 0.30 | The markup that dominant capital holds an industry towards | No source |
| `erosion` | 1.0 | How much the markup falls for each point by which an industry's hiring outruns the working population (step 2) | No source |
| `response` | 0.5 | Extra hiring by small firms for each point of markup above normal (step 5) | No source |
| `hold` | 0.1 | The part of the gap to the target that a fully held industry closes each year (step 3) | No source |
| `volume_cost` | 0.5 | Hiring that members of a body give up for each point by which they raise their markup (step 6) | No source |
| `share_gain` | 0.75 | The rise in the capitalist share that goes with each point of unemployment between `labour_holds_at` and `excessive_at` (step 1) | United States national accounts, 1948 to 2019, in the same fit as `labour_gain` (see "What the theory says"); the range the fit allows is about 0.04 to 1.05. The authors measure 0.8 against unemployment three years earlier, both as five-year trailing averages, 1947 to 2013 ("Can Capitalists Afford Recovery?", 2014, Figure 16). |
| `excessive_at` | 0.10 | The level of unemployment beyond which restricting production further turns from strategic to excessive sabotage (steps 1 and 3) | Bichler and Nitzan, "Nonlinearities of the Sabotage-Redistribution Process" (May 2014, Figures 1 to 3): in 1929 to 2019 US annual data, every postwar year from 1948 to 2019 stayed below 10 per cent unemployment (peak 9.7 per cent in 1982), while every Great Depression year from 1931 to 1940 stood above 10 per cent (14.3 to 24.9 per cent). |
| `excessive_loss` | 0.63 | The fall in the capitalist share's target level for each point of unemployment above `excessive_at` (step 1, down to the normal-return share, and weakening bodies' grip in step 3; `0` switches excessive sabotage off) | Chapter 12 ("Business as usual", Figures 12.1 and 12.2) and Bichler and Nitzan (2014); fitted across the 1930 to 2019 United States national accounts (`data/capitalist_share.csv` with BLS and Lebergott unemployment: −0.67 in the peacetime yearly error-correction fit, −0.55 to −0.88 on five-year trailing averages against unemployment three years earlier, and −0.37 same-year in 1929 to 1940, R² = 0.83). |
| `gain_years` | 3 | The years by which the share follows unemployment. Each year the module closes one part in `gain_years` of what is missing. | This model's own reading of a source. "Can Capitalists Afford Recovery?" (2014) sets the share against unemployment three years earlier, 1947 to 2013. There the three years are a fixed delay between two five-year averages. Here they set how fast a gap closes: after three years about 70 per cent of it is closed. This model's own fit (see "What the theory says") has the share close 0.27 of the gap a year, which is one part in about 3.7. |
| `labour_gain` | 2.6 | The fall in the capitalist share that goes with each point of unemployment below the level in the next row (step 1). It measures the strength of wage earners when few people are without work. | United States national accounts, 1948 to 2019 (see "What the theory says"). With the break at 4 or 6 per cent in place of 5, the figure is 3.2 or 2.0; the range the fit allows is about 1.7 to 5.5. Set equal to `share_gain`, the rule is the same on both sides. |
| `labour_holds_at` | 0.05 | The level of unemployment at which wages keep pace with prices. It measures the strength of labour. | This model's own choice, inside the range the same fit allows when it chooses the break itself (4.5 to 6.3 per cent, best at 5.5). In the same accounts the share neither rose nor fell on average at 5.6 per cent unemployment. |
| `dues` | 4.7 | What belonging to a body costs a firm each year, in years of a US employee's pay (step 8) | Kerr, Lincoln and Mishra, "The dynamics of firm lobbying" (NBER working paper 17577, 2011), Table 1: the median yearly lobbying spending of the US listed firms that lobby, 1998 to 2006, was $164,000 in dollars of 1998. BEA national accounts table 6.6D: wages and salaries were $35,038 for each full-time employee of private industries in 1998. They find that "lobbying status is strongly associated with firm size" and "highly persistent", and explain both by "up-front costs". Lobbying is one thing a body does; the sources give no figure for trade association dues or for the cost of keeping prices up together, and no size for the up-front cost. |
| `press_by_margin` | on | With step 7 on, whether a fall from wage earners' pressing in step 1 takes the same part of every margin, in proportion to the firm's markup against its industry's average. Off, every firm's markup falls by the same amount, and a fall larger than a firm's markup leaves about m² ÷ 2F of it each year: in a check of every module from 3,000 firms, a lender whose markup from sales was 1e-11 squared it each year to 7e-216 and then below what the computer can hold. | This model's own choice, as for `undercut_by_margin`. The book: "Wage earners take back only what owners still hold" is this model's own reading of chapter 12. |
| `press_rises_by_margin` | on | With step 7 and `press_by_margin` on, whether a rise in step 1 when unemployment weakens wages also moves each firm's markup in proportion to its own markup against its industry's average, conserving the industry's share move. Off, every firm's share rises by the same amount (`gain × (1 + m)²`), which lifts low markups by a larger fraction than high ones and ratchets high markups down over unemployment cycles. | Not a point in *Capital as Power*; this model's own choice, based on micro cost-pass-through data showing near-complete pass-through and constant markups at small market shares against incomplete pass-through and variable margins at high market shares (Amiti, Itskhoki and Konings, *American Economic Review*, 2019; De Loecker, Eeckhout and Unger 2020, section 4), and matching step 7 off and the neutral +0.08 correlation in US data (`dominant_capital.csv`, 1951 to 2010). |
| `undercut_to_normal` | on | Whether step 2, when an industry's hiring falls short of the growth of the working population, restores markups only up to the normal markup. Off, step 2 raises unorganised sellers' markups above the normal markup as well, by one minus their part, so stagflation's cut in hiring lifts unorganised small firms' base markups faster than concerted firms'. | Chapter 12, "Is free competition free of power?": competitive sellers "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down". Chapter 16, "The imperative of crisis": prices rising in slack do not come from material scarcity. |
| `undercut_by_margin` | on | With step 7 on, whether step 2 undercuts each firm in proportion to its own markup against its industry's average. A rise from step 2 is not scaled by that ratio, whether the setting is on or off. Off, every firm is undercut by the same amount, times one minus its part. Off, a fall larger than a firm's markup leaves about m² ÷ 2F of a markup m each year, so a small firm's markup can square each year until it falls below what the computer can hold. | This model's own choice. It makes step 7 undercut as step 2 does with step 7 off, where every firm of an industry falls in the same proportion |
| `respect_advantages` | on | With step 7 on, whether steps 2 and 3 reckon the normal and target levels on top of each firm's standing advantages from holds on buyers, cost cuts, stagflation leads and war gains, and refrain from pulling down markups in scarce resource industries (`nature_open` below 1). Off, both steps compare the firm's whole priced markup with the bare normal or target level, so an industry body cuts the base markup of a member that wins a patent or cost cut and raises the base markup of a member that falls behind in cost. | Chapter 12, "The markup and the target rate of return" and "Immaterial assets"; chapter 14, "Regimes of differential accumulation"; chapter 16, "Cost cutting": target-return pricing in concert sets a baseline markup on top of which patents, advertising, cost cuts, stagflation, war gains and resource scarcity add differential advantages. |
| `own_markups` | on | Whether each firm moves its own markup (step 7). Off, every firm of an industry follows the industry's markup. | Chapter 14, "Regimes of differential accumulation": "Dominant capital, to the extent that it acts in concert, can benefit from higher prices ... But small companies have little political leverage and usually are unable to collude". Chapter 12, "The markup and the target rate of return", on Kalecki: "the higher the markup and its associated rate of return, the greater the implied power of those who set it". That markups rise with a firm's share inside an industry comes from US data. De Loecker, Eeckhout and Unger (2020) write of listed firms that "within narrowly defined industries ... we confirm the positive relationship between markups and firm size". Hottman, Redding and Weinstein (2014) find for consumer goods that most firms are close to constant markups, but "the largest firms that account for most of aggregate sales depart substantially from this benchmark". Traina (2018), also on listed firms, finds the opposite: his findings are consistent with markups that "are equal within industries". Using the share itself as a firm's part is this model's own choice. |
| `own_hiring` | on | With step 7 on, whether each unconcerted firm sets its hiring and cutback rate from its own markup against normal (`planned unconcerted hires`), so firms with the thinnest markups cut back production first. Off, every unconcerted firm in an industry hires at the industry average. | Chapter 12, "Is free competition free of power?": sellers "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down" |

One more number is fixed in the code and is not yet a setting you can change: `resistance_shift`, 0.05, the rise in `labour_holds_at` at full popular resistance.

### What it reads from other modules and what it gives them

It reads:

- `unemployment`, from the core
- `industry_sought`, from the green-field module: how fast the firms of each industry set out to hire last year
- `resistance`, from the resistance module: the level of popular resistance
- `failed_by_industry`, from the failure module: the part of each industry's employees whose firms closed last year

It gives the green-field module three numbers for each industry:

- `hire_small`: the hiring rate of small firms
- `hire_dominant`: the hiring rate of members of a body
- `entry_open`: the part of the industry that is not held

It keeps two marks on each firm in the list of firms: `member of its industry's body` (1 or 0) and `concert`, the part of its industry with which the firm sets its price (step 7). Many modules read the concert in place of the rank by worth (core.py, `concert_of` and `acts_in_concert`). It also publishes `body_share`, the part of each industry that its largest seller holds; `members_part`, the part of all employees who work for members; `members`, their number; and `in_concert`, the employees' average concert. For one industry the average concert is the Herfindahl-Hirschman index with each body counted as one seller. Several modules read `in_concert` in place of the top 100's part of all employees.

It owns the part of each firm's markup that the code calls the base. "How modules share a quantity" explains what that means.

It also reads, from other modules, `second_country_held` and `foreign_held` (both add to the part held), `policy_rate_markup` (moves the normal markup), `protection_open` and `nature_open` (bar small firms' extra hiring), `labour_strength_by_industry` (takes the place of popular resistance in step 1), `second_country_labour` (raises the 5 per cent level), `currency_markup` (adds to every markup) and `eruption_frees_markups` (weakens step 3). With step 7 on, it also reads two marks on each firm in the list of firms: `owned_abroad`, from the cross-border ownership module, and `second_country_group`, from the second country module. With the sales module on, a firm may have received less than it priced for. The sabotage module works on the markup that firms price for, so it puts the part not received back before it measures an industry's markup.

### What it changes in the default run

It cannot be left out. The green-field module reads the hiring it sets (`hire_small`, `hire_dominant` and `entry_open`).

"What each module changes in the default run", near the start of this file, says how these figures were measured.

Across the default run from 30,000 firms (seeds 0 to 5, unemployment from 0.9 to 25.9 per cent), both the overall capitalist share of income (`capital_share`, which includes interest on the government's debt) and the production share of income (`(markup earnings + outside income) ÷ (markup earnings + wages + outside income)`) trace the inverted-U arc of Figures 12.1 and 12.2:

| Unemployment in a year | Years | Capitalist share the next year | Production share the next year | Capitalist share with `excessive_loss` and `excessive_damp` at 0 |
|---|---|---|---|---|
| 4.5 to 6 per cent | 38 | 19.6 per cent | 13.8 per cent | 19.2 per cent |
| 6 to 8 per cent | 74 | 22.8 per cent | 15.9 per cent | 20.0 per cent |
| 8 to 10 per cent | 66 | 27.5 per cent | 18.4 per cent | 23.5 per cent |
| 10 to 13 per cent | 80 | 31.1 per cent | 20.0 per cent | 30.3 per cent |
| 13 to 18 per cent | 59 | 23.9 per cent | 16.8 per cent | 42.4 per cent |
| 18 per cent or more | 10 | 23.1 per cent | 14.7 per cent | 23.7 per cent (7 years) |

Under 4.5 per cent unemployment (27 years, mostly late in runs when government bond interest stands higher), the production share averages 12.9 per cent the next year, below its 4.5 to 6 per cent level. From the `present` start (30,000 firms, seeds 0 to 3), `capital_share` the next year rises from 21.9 per cent at 4.5 to 6 per cent unemployment to 36.8 per cent at 10 to 13 per cent and falls to 26.4 per cent at 13 to 18 per cent and 22.8 per cent at 18 per cent or more (production share: 15.2 → 22.2 → 16.8 → 14.8 per cent). From 100,000 firms (seeds 0 and 1), the production share rises from 11.5 per cent at 4.5 to 6 per cent unemployment to 19.7 per cent at 10 to 13 per cent and falls to 16.9 per cent at 13 to 18 per cent and 16.6 per cent at 18 per cent or more (against 56.0 per cent with both settings at 0).

### What is known to be wrong or untested

- **Without government spending and public hiring, a deep slump stays deep.** Once excessive sabotage lowers markups above 10 per cent unemployment instead of lifting them endlessly, small firms no longer expand faster in a depression. In the default run, slump spending, public hiring, redistribution, lower policy rates and the rehiring of closed firms' buyers bring the economy out of slumps (unemployment averages 9.3 per cent over the last 20 years across seeds 0 to 5, and 12.5 and 10.3 per cent from 100,000 firms). In the basic set, which has no government, unemployment over the last 20 years averages 39.2 and 38.9 per cent (while the capitalist share falls from 12.3 per cent at 10 to 13 per cent unemployment to 8.4 per cent at 18 per cent or more). Across the 100-mix screen from 30,000 firms (seed 0), 0 runs are stopped by the core's guard and 2 end with fewer than 1,000 firms.
- **Unemployment still reaches the lowest level the green-field module allows in mixes without the sales module.** In the basic set `floor` (`0.5` per cent) never binds, and across the six default 30,000-firm seeds it binds in 1 of 360 years (against 2 of 360 under the earlier curve). In mixes that leave out the sales module while public hiring or military hiring runs, hiring can still reach `floor`: subtracting markup falls in full (`linear_squeeze`) and cutting back thin-markup firms first (`own_hiring`) cuts `floor`-binding years across the 11 low-unemployment mixes of the 100-mix screen from 420 of 660 years to 183 (0 of 60 in five of them) and lowers the count of mixes averaging under 1 per cent unemployment from 9 to 5. The book reports that unemployment in the United States has averaged about 7 per cent.
- **How a fall at the zero bound is bounded has no source.** A markup fall is subtracted in full down to `ROUNDING` (`1e-12`, `linear_squeeze` on; see step 4). With `linear_squeeze` off, an earlier smooth curve runs instead, chosen by comparing runs without a source in the book.
- **Step 7 raises the size slope of markups within industries, while price over unit cost stays narrower than De Loecker and others' upper tail.** In the default run from 30,000 firms, over six seeds and the last 20 years, with step 7 off and then on:
  - The 50th, 75th and 90th percentiles of price over unit cost (`price_over_cost_p50`, `price_over_cost_p75` and `price_over_cost_p90`), weighted by sales, are 1.16, 1.19 and 1.23 with step 7 off, and 1.15, 1.18 and 1.23 with step 7 on (1.16, 1.20 and 1.24 in year 60, and 1.40 at the 99th percentile). Across a 60-year default run with step 7 on, those three percentiles average 1.10 / 1.10 / 1.11 in year 1, 1.19 / 1.23 / 1.26 in year 10, 1.11 / 1.13 / 1.16 in year 20, 1.17 / 1.21 / 1.24 in year 30, 1.19 / 1.23 / 1.26 in year 40, 1.14 / 1.16 / 1.19 in year 50, and 1.16 / 1.20 / 1.24 in year 60. Traina (2018) counts selling, general and administrative outlays with the cost of goods sold and finds sales-weighted US listed-firm markups around 1.10 to 1.15. The model's unit cost (`L.unit_cost()`) also includes the outlay on wants (advertising and marketing) and equipment replacement, so its median sits on Traina's definition. De Loecker, Eeckhout and Unger (2020) divide sales by the cost of goods sold alone, leaving out selling and administrative outlays and depreciation, and give about 1.19, 1.30 and 1.46 for 1980 and 1.22, 1.52 and 2.60 for 2014. Measured without the outlay on wants and equipment replacement, price over direct production cost in the model is 1.37, 1.42 and 1.51 over the last 20 years (1.38, 1.46 and 1.54 in year 60): a higher median than 1980, and a smaller gap between the median and the 90th percentile.
  - Inside an industry, a firm with twice the share of sales has a markup 2.7 per cent higher with step 7 off, and 8.8 per cent higher with step 7 on (sales-weighted correlation between log price over unit cost and log sales within industries: +0.50 with step 7 on).
  - The largest firm of an industry with 20 firms or more has a markup 1.14 times its industry's with step 7 off, and 1.26 times with step 7 on. Hottman, Redding and Weinstein (2014) give 1.24 for US consumer goods.
  - The top 100 earn 1.13 times the average firm on each unit of sales before interest with step 7 off, and 1.21 times with step 7 on (after interest, 1.25 times over the last 20 years and 1.33 in year 60). The book gives 1.6 for the Fortune 500 (chapter 16, "Small and large firms").
  - Earnings after interest over sales rise with size: from 0.038 for the smaller half of firms by capitalization to 0.122 for the top 100 with step 7 off, and from 0.024 to 0.126 with step 7 on. US corporations other than S corporations earn below nothing in the smallest class of assets and 12.1 per cent in the largest (IRS, 2023).

  Four features of the rules, none of them fitted to markup percentiles, keep the upper tail of price over unit cost narrower than De Loecker and others' 2014 figure: the wants module adds a cost alongside its markup, industry bodies are legal in every industry and aim at one 0.30 target across sectors, no firm prices below unit cost, and every protection carries the same 1.5 multiplier with zero overlap in the group of holds on buyers.
- **With step 7, small firms gain less from a period of stagflation.** A small firm in an industry that dominant capital holds no longer takes the rise of the whole industry's markup. In one screened mix from 30,000 firms (every module but 13, seed 0), the average markup of firms outside the top 100 rose to 0.41 in a period of stagflation with step 7 off, and to 0.21 with it on. Small firms then hired at about 2 per cent a year against 6, the period did not end, and unemployment over the last 20 years was 12.6 per cent against 7.1. Over 100 screened mixes, step 7 and the adding of amounts together move that figure by a median of 0.2 points. 14 mixes move by more than 1 point, in both directions, and none stops.
- **Strong labour cuts the lead of the largest firms.** With the basic set from 30,000 firms and two seeds, differential capitalization in the last year is 628 and 614 with the steeper low side of step 1, and 754 and 749 with the same slope on both sides. In years with unemployment under 5 per cent, the markup of the top 100 stands 1.58 times the average markup, against 1.63 with one slope. In the model's own division of the gain by source, the difference comes from this module, the green-field module and the stagflation module, and mergers make up part of it. The top 100 still gain on the average throughout the run.
- **Three 5 per cent levels are separate settings.** `labour_holds_at` here and `usual_unemployment` in four other modules all default to 0.05. Changing one does not change the others.

---

## 2. Debt and equity

Name in the model: `debt`

### What it is about

This module keeps count of lending. It reports what part of owners' income is paid as interest and how much corporate debt firms owe, which the failure module works out firm by firm, and it works out how large the government's debt is. It is a set of running totals, like a page of accounts kept beside the list of firms. It makes two changes. When the government has borrowed, the holders of that debt make it tax everybody to repay them. And when the taxes set in law bring in more than the government pays for with them, owners have those taxes cut, their own more than wage earners'.

### What the theory says

Chapter 12, "Equity versus debt", "Immaterial assets", "Material assets" and "The maturity of capitalism". Chapter 13, "The government bond" and "Government capitalized".

- "Equity capitalizes the firm's differential ability to restrict industry for its own benefit, whereas debt capitalizes the average ability of all owners to limit industry at large."
- So interest on debt measures average sabotage, and profit on equity measures differential sabotage.
- The book adds that "long-term swings in the ratio of interest to profit can be interpreted as a proxy for the 'maturity' of capitalism", by which it means how strong and settled the existing institutions of power are. When these are solid, owners trust promised returns and debt grows.
- The government bond is "the first systematic capitalization of power, namely, the power of government to tax".

Sandy Brian Hager's studies of the United States find that the public debt is concentrated in the hands of large owners and paid for by taxes levied broadly ("What Happened to the Bondholding Class?", 2013). He writes that the interests of the large holders "are best served by an austerity program of social spending cuts" (*Public Debt, Inequality, and Power*, 2016). Bichler and Nitzan write that the deficits after 2008 were reversed "because of the public debt" ("Can Capitalists Afford Recovery?", 2014).

Hager's chapter 4, "Fiscal conflict", follows Wolfgang Streeck: the debt state comes from the successful resistance to tax of increasingly powerful elites, and governments come to rely on borrowing from them instead of taxing them. When the United States ran surpluses in the late 1990s, the large holders of the debt were lukewarm about paying it off. In the section "Fixing or flipping?" he writes: "Any effort to drastically reduce the debt without a sustained recovery would likely encounter resistance from dominant owners." He reports that the effective tax rate of the 2,500 largest corporations fell from 45 per cent in 1956 to 1961 to 23 per cent in 2006 to 2010, and that of households from 35 per cent in 1979 to 29 per cent in 2011.

The book gives no rule for how large the government's debt is, and no figure for what the holders of the debt can make the government collect. Its Figure 12.4 compares the ratio of interest to profit with unemployment. The model does not use that comparison as a rule. It is measured from runs (see the failure module).

### What the module does each year

1. It reports the interest part of owners' income: the interest that firms owed last year as a part of their earnings, which the failure module publishes. Each firm owes interest on its own debt, at the rate at which the debt was lent, so when profit falls interest does not fall with it, and the part rises. Without the failure module the part stays at its first value, 36 per cent.
2. It reports corporate debt: the debt that firms owed last year, which the failure module publishes. Without the failure module it is the interest part × the earnings of all firms ÷ the normal rate of return. Debt is a promised return, so it is given a risk of 1.
3. It reports the government's debt: what its holders lent it and were not repaid, at the start of the year (step 9). The first year's debt is the government's interest in that year, taken to be 2 per cent of all income, priced at the normal rate of return: 2 per cent of all income ÷ the normal rate of return. After that the debt grows only when holders lend, and does not grow with income.
4. Owners lend the government what it is short of, and it repays the holders with what it has to spare. Dominant capital pays the government for the public services it takes over (the privatisation module), and the government repays the holders with it in the same year. Cash rescues paid to distressed firms tied to government (`bailout_paid` in the risk shaping module) are also borrowed from owners and added to public debt. What owners lent and were repaid is in the core's record of transfers. The government has one account, which the core keeps: each module that taxes at a rate set in law (public debt, privatisation, the armed forces and sales), and step 5 of this module, reports how far its tax falls short of what it makes the government pay, or how much it has to spare. The counter-cyclical spending module (module 43, `slump_spending`) and paid rescues in the risk shaping module raise no dedicated tax, so all they spend is a shortfall. The redistribution module (module 44) pays out exactly what its tax asks, so it leaves no gap. The core adds these up. The government first uses the money it holds, owners lend it the rest, and anything to spare repays its debt, no more than its holders hold. What is left after that the government holds and uses before it borrows. With those modules off, all of these are zero.
5. **The firms that hold the public debt press for repayment.** Each firm presses by what it holds above what it held in the first year. A firm repaid below its first holdings presses for nothing and does not offset the others. A new firm held nothing in the first year, and a buyer takes on its targets' first holdings. Households and the holders outside the list of firms lend nothing after the first year and do not press. Hager finds that large corporations hold most of what corporations hold of the debt ("Corporate ownership of the public debt", 2015, Table 1), and names "dominant owners" as the force that resists cutting it before a recovery (2016, chapter 4). With `press_by_holdings` off, all holders press by the added debt: the debt above the first year's, what holders lent since, less what they were repaid and what ended with firms that closed. In a lasting recovery, the module has the government tax one twentieth of the debt that presses (`holders_press`), at one rate on all wages, the pay of public employees among them, and on every firm's earnings. A recovery counts as lasting when unemployment has fallen in each of the last two years (`recovery_years`). In other years the holders press for nothing, as Hager says they resist cutting the debt sharply before a sustained recovery. The tax goes into the government's one account, so it first pays for whatever the other taxes do not cover, such as interest on the debt. What is left repays the holders of the debt, each in proportion to what it holds (see step 9). Repayment is not income, so it raises no firm's earnings. With nothing added, there is no such tax.
6. **The government never refuses to pay.** Hager writes that the first holders of the United States debt were a strong force against any refusal to pay it (*Public Debt, Inequality, and Power*, chapter 1). He reports the argument that a government can instead lower its debt quietly, by inflation (chapter 5). Here the debt is kept in money, so rising prices and wages make it smaller as a part of income. When the taxes do not reach, the core pays holders only what the government has. What it does not repay stays owed, and interest it does not pay is lost to them.
7. It reports the government's debt held by dominant capital: what each firm holds times its concert, the part of its industry with which it acts (step 9). The boundary contest reads it with the whole debt. With `holdings` off, firms are taken to hold the debt in proportion to their capitalization, weighted by concert.
8. **The rates in law move with the government's account and temporary slump tax cuts.** The module reads the government's account for last year from the core. It counts what the taxes set in law (public debt, privatisation, the armed forces and the sales module's tax for people out of work) brought in, against what the government paid for with them. The tax pressed by the holders of the debt (step 5) is not counted, because it is collected to repay them. The modules that tax apply a change the next year, so the module first allows for what the change it ordered last year will already do. If what remains is a surplus, owners have the rates cut by 31 per cent of it (`cut_part`), the rate on firms' earnings falling 2.3 times as fast as the rate on wages, in proportion (`owners_pace`). If it is a peacetime deficit (`rise_deficit` off by default), statutory rates do not rise: as Hager writes, the government finances deficits by borrowing from elites instead of taxing them, and holders press for repayment once recovery arrives (step 5). With `rise_deficit` switched on, a deficit lowers the part of firms' earnings kept after all the rates in law by `kept_earnings` (0.12) times the deficit as a part of all income, in proportion, and the part of wages kept by `kept_wages` (0.041) times it, so no rate ever reaches the whole of earnings. When military orders in module 17 (war and the armed forces) rose last year, as a part of all income, the parts kept fall by 1.25 times the rise for earnings (`war_earnings`) and 0.16 times it for wages (`war_wages`). This is the rise of rates in a war. In a slump (unemployment above 5 per cent), concerted owners (`in_concert × (1 − resistance)`) also press for temporary recession tax cuts (`slump_cut`, 0.11 of all income per unit of employment gap, Auerbach and Yagan 2024, Appendix Table A-1b, Column 2), divided between earnings and wages with firms' rates falling `owners_pace` (2.3) times as fast as wages; one fifth of active slump relief sunsets each year (`slump_lasts`, 5) and deficits trim it by `slump_withdraw` (0.05), returning the temporary multiplier toward 1 as stimulus provisions expire (Bichler and Nitzan 2014). Whatever the balance, owners also wear the rate on earnings down by 1.0 per cent of itself a year (`owners_resist`). Every permanent balance figure of this step comes from one unified fit to the United States federal accounts, 1951 to 2017, on corporate profits earned at home (`A053RC` less `B394RC`) and employee compensation (`A033RC`), scaled to `employee compensation + domestic corporate profit + net interest` (`0.679` of US gross domestic product) to match the model's `income`. If a surplus is larger than all the taxes it is counted against, no rate is left.
9. **It keeps a record of who holds the government's debt** (`holdings`, on by default). Chapter 13, "The government bond", calls the bond a "'bond' of private owners and public governments", so each part of the debt has a holder. In the first year the firms hold the government's debt in proportion to their capitalization. Hager finds "the remarkable synchronicity of public debt and general asset concentration" ("Corporate ownership of the public debt", 2015). The public debt module then gives households and the holders it does not follow their parts of it (section 21). After that the core adds to each holder's record what it lends the government and takes off what the government repays it. The government repays every holder in proportion to what it holds, and never more than all of them hold. The public debt module pays each holder interest on what it holds. So a holder is repaid and paid interest only for money it lent, or for its part of the first year's debt. A firm that is bought passes its holdings to its buyer. A firm that closes takes its holdings with it, and the government owes them no more. A new firm, and a holding sold off under the barriers module, starts with none. With `holdings` off, there is no record: the debt is the price of the government's interest plus what owners lent since, less what they were repaid, and firms are repaid in proportion to their capitalization.
10. **Holdings change only by what holders lend and are repaid.** No rule scales or sets them, so nobody holds debt that nobody lent. Each year the core checks each holder's record against its loans and repayments, and checks that the debt this module reports is what all holders held at the start of the year.

**An example.** Last year firms owed 22 per cent of their earnings as interest, and their debts came to 3,300. The module reports both. All income is 10,000, so the government pays interest of 200 and its debt is 200 ÷ 0.05 = 4,000. If the top 100 firms hold 30 per cent of the debt that firms hold, they are taken to hold 1,200 of it. If owners have lent the government 1,000 in earlier years and unemployment has fallen for two years running, it taxes 50 this year; if unemployment rose last year, it taxes nothing for the holders. If no other tax falls short, it repays 50 to owners and the added debt falls to 950. If the tax for people out of work is 30 short, the 50 covers that first, owners are repaid 20, and the added debt falls to 980. If instead the taxes in law asked 100 of firms' earnings and 200 of wages and brought in 30 more than they paid for, owners have 31 per cent of the 30 cut, which is 9.3: the rate on wages falls to 0.978 of what it was and the rate on earnings to 0.951 (`100 × 0.049 + 200 × 0.022 = 9.3`). The rate on earnings then falls by the yearly 1.0 per cent as well, to 0.942. If they had fallen 40 short in an income of 400 with no rise in military orders, peacetime statutory rates stay unchanged (aside from the 1.0 per cent yearly fall on earnings) and owners lend the 40; if military orders rose by 0.04 of all income, with the rates in law adding up to 0.2 on earnings and 0.1 on wages, owners keep `0.8 × exp(−0.05) = 0.761` of their earnings (raising the rate on earnings to 0.239, less 1.0 per cent) and wage earners keep `0.9 × exp(−0.0064) = 0.894` of their wages (raising the rate on wages to 0.106).

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `government_part` | 0.02 | The government's interest payments as a part of all income | No source |
| `holdings` | on | Keep the public debt that each holder holds, report the debt as their sum, and repay and pay interest by it (step 9). Off, the debt is a price that nobody lent, and firms are repaid in proportion to their capitalization. | Hager 2015 for the first year's holdings. Off is kept for comparison: it paid interest on debt that nobody lent. |
| `start` | 0.36 | Gross corporate interest owed in the first year, as a part of pre-interest operating earnings | Integrated Macroeconomic Accounts of the United States (Federal Reserve Z.1 Table S.5.a, nonfinancial corporate business, 1950 to 2019): gross interest paid (`FU106130001.A`) divided by pre-interest net operating surplus (`FU106402101.A`), mean 0.360, median 0.333 (0.406 over 1960 to 2019, 0.319 in 2019; 0.506 of pre-tax corporate profit `A463RC1A027NBEA`). The book's Figures 12.2 and 12.4 use NIPA net interest (`INTNETAMISC`), which subtracts interest received by corporations and averaged 0.192 of nonfinancial corporate profit plus net interest over 1950 to 2019 (`0.20`), whereas the failure module sets gross interest owed on corporate loans while public-debt interest received and lending margins are booked separately |
| `holders_press` | 0.05 | The part of the added debt that its holders make the government collect each year | Henning Bohn, "The Behavior of U.S. Public Debt and Deficits" (*Quarterly Journal of Economics*, 1998), reported directly in Bohn ("The Economic Consequences of Rising U.S. Government Debt: Privileges at Risk", 2011, page 7: `0.05` to `0.12`) and in Alan J. Auerbach and Danny Yagan ("Robust Fiscal Stabilization", *Brookings Papers on Economic Activity*, 2024, pages 2, 13 and 24: `d = 0.05` over 1916 to 1995). On the national accounts on disk (`1960` to `2007`, with federal military spending and unemployment held apart) the primary surplus rose by `0.061` (give or take `0.032`) of the debt, falling below `0` when extended to `2019` as holders accepted larger post-2008 debt. Applying `holders_press` to debt above `FIRST_HELD` follows Hager (2016, chapter 4, pages 67–68): during the late-1990s surpluses dominant owners resisted retiring the baseline stock of Treasuries, which serves as their safe-haven benchmark. In terms of power: what the holders of added debt make the government collect from everybody else, for them. |
| `cut_surplus` | on | Whether the rates in law move with the government's account (step 8). Off, every rate in law stays at its first value. | Hager, *Public Debt, Inequality, and Power* (2016), chapter 4, after Streeck: tax resistance by the powerful, and borrowing in place of taxing them. US data agree that surpluses were answered by cuts: the cuts of 1921 to 1928 came in a decade of surpluses, and the cut of 2001 was argued for as the best use of the surplus. It also shows cuts in deficits (1981, 2003, 2017) and near balance (1964), which enter through `owners_resist`. In terms of power: owners keep what the government does not need for what it has been made to pay. |
| `owners_pace` | 2.3 | How many times as fast the rate on firms' earnings falls as the rate on wages, in proportion, when owners have the taxes cut | From the figures Hager gives in chapter 4: the effective rate of the largest corporations fell by 1.4 per cent of itself a year from 1956–61 to 2006–10 (45 to 23 per cent), and that of households by 0.6 per cent a year from 1979 to 2011 (35 to 29 per cent). The two spans are not the same, and the corporate rate is not all of owners' income. Using his figure for the richest 1 per cent of households (44 to 38 per cent, 1960 to 2001) in place of all households gives 3.8. In terms of power: owners' greater power to resist being taxed. |
| `cut_part` | 0.31 | The part of a surplus that owners have cut from the rates in a year | Unified fit to United States federal accounts, 1951 to 2017: the change in receipts from changes in effective federal rates on domestic corporate profits (`A678RC` over `A053RC − B394RC`, excluding rest-of-world profits; Hager and Baines 2020) and on employee compensation (`A074RC + FRSI` over `A033RC`), against last year's federal balance, with rises and falls of federal defence spending (`A824RC`), domestic profit growth against wages, and the year's change of unemployment held apart. A surplus of 1 dollar was followed by `0.305` dollars less in receipts (give or take `0.155`). In terms of power: how much of what the government does not need owners take for themselves. |
| `rise_deficit` | off | Whether statutory tax rates rise automatically after a peacetime deficit (on), or peacetime deficits are borrowed and repaid when holders press in recovery (off) | Hager (2015; 2016, chapters 1 and 4, Figure 9 and page 68): the debt state finances deficits by borrowing from elites rather than taxing them. Once military spending is held apart in the 1951–2017 federal accounts, post-deficit rate rises are smaller than their errors (`t = 0.99` on domestic profits, `t = 0.85` on pay). Jerry Tempalski ("Revenue Effects of Major Tax Bills", US Treasury OTA Working Paper 81, 2006, pages 3–5) shows 1940–1967 tax hikes were wartime and all 8 major acts in 1994–2006 cut revenue, and Auerbach and Yagan (2024, Table 2b) find Congress's legislated response to projected deficits vanished over 2004–2024 (`+0.027` give or take `0.069`). With `rise_deficit` on, postwar borrowing ratcheted corporate and wage tax rates up `1.5` to `3.2` times over 60 years in default runs. |
| `rise_kept` | on | With `rise_deficit` on: whether a rise after a deficit takes a part of what is kept after the rates in law (on), or brings in `rise_part` of the deficit with the rate on earnings rising `rise_pace` times as fast (off) | This model's own choice of form: a rate set via the part kept never reaches 100 per cent of earnings even in a deep slump |
| `kept_earnings` | 0.12 | With `rise_deficit` on: how far the part of firms' earnings kept falls, in proportion, for a deficit as large as all income | Unified 1951–2017 domestic-profits fit scaled to `employee compensation + domestic corporate profit + net interest` (`0.679` of US GDP, where employee compensation is `0.814` of that sum, matching the `0.84` wage share in the model's `income`, whereas the remaining `32.1` per cent of US GDP is `14.0` per cent depreciation, `7.6` per cent proprietors' income, `7.1` per cent production taxes and `3.3` per cent rental, enterprise and foreign income): `0.12` give or take `0.12` (`0.18` per unit of GDP) |
| `kept_wages` | 0.041 | With `rise_deficit` on: the same for the part of wages kept | The same fit scaled to `employee compensation + domestic profit + net interest`: `0.041` give or take `0.048` (`0.060` per unit of GDP) |
| `war_earnings` | 1.25 | How far the part of firms' earnings kept falls, in proportion, when military orders rise by the whole of all income | The same unified fit scaled to `employee compensation + domestic profit + net interest` (matching `force_orders` in module 17): a rise of federal defence spending (`A824RC`) of 1 per cent of that income (`0.68` per cent of GDP) reduced the part of domestic profits kept by `1.25` per cent (give or take `0.33`, `t = 3.80`; `1.80` per cent per 1 per cent of GDP). Nitzan and Bichler write that after the Second World War "sharp increases in corporate taxation" lowered the after-tax capitalist share, and "Subsequently, though, the effective tax rate drifted downwards" (chapter 13, "Owners and technocrats", note). In terms of power: in a war, owners let the government tax them to pay for a war that their own contractors supply. |
| `war_wages` | 0.16 | The same for the part of wages kept | The same unified fit: `0.16` per cent (give or take `0.13`; `0.28` per cent per 1 per cent of GDP) |
| `war_by_orders` | on | Measure a war by module 17's military orders as a part of all income. Off, by its military jobs as a part of the working population. | Matches the unified fit's denominator (`employee compensation + domestic profit + net interest`) |
| `rise_part` | 0.034 | With `rise_deficit` on and `rise_kept` off: the part of a deficit that a rise of the rates brings in, in a year | The same unified domestic-profits fit: `0.034` give or take `0.032` (`t = 1.05`) |
| `rise_pace` | 5.2 | With `rise_deficit` on and `rise_kept` off: how many times as fast the rate on earnings rises as the rate on wages, in proportion, after a deficit | Ratio of proportional rate rises in the federal accounts (`1.0` over `0.19`) |
| `owners_resist` | 0.010 | The part of itself by which the rate on earnings falls each year, whatever the balance | Unified 1951–2017 fit on domestic corporate profits (`A053RC − B394RC`) without peacetime deficit hikes: `0.0099` give or take `0.0104` (earlier figures of `0.039` on all corporate profits and `0.027` with deficit hikes included offset those hikes over the `2.2` per cent average federal deficit and included foreign profit shifting after 1984; Hager and Baines, *Politics & Society*, 2020, find the top decile's domestic ETR moved from 30 per cent in 1984–89 to 34 per cent in 2010–18 while its foreign ETR fell from 47 to 25 per cent). Over 60 peacetime years `owners_resist = 0.010` lowers corporate rates to `0.55` of start, matching the fall on US domestic profits from 45 to 18 per cent and Hager's 45 to 23 per cent for the 2,500 largest corporations. In terms of power: owners' steady power to resist being taxed. |
| `press_by_holdings` | on | Whether each firm presses by what it holds above its first holdings (step 5). Off, all holders press by the debt added since the first year. | Hager (2015, Table 1; 2016, chapter 4) |
| `recovery_years` | 2 | How many years running unemployment must have fallen before the holders of the debt press for repayment (step 5). At 0 they press every year. | Hager, chapter 4, "Fixing or flipping?", page 67: dominant owners resist sharp debt reduction before a sustained recovery. After the 2008 slump, federal austerity (the Budget Control Act of August 2011 and the 2013 sequester) began once unemployment had fallen for two years from its 2010 peak (`9.6` per cent in 2010, `8.9` in 2011, `8.1` in 2012). The integer `2` is this model's own choice: over 1960 to 2007 the primary-surplus response to debt was stronger by `0.04` after one year of falling unemployment, `0.07` after two and `0.10` after three, while weaker in 1960–1989 and 1990–2019 taken separately. |
| `open_lending_fall` | 0.0 | Optional drop in corporate borrowing (`boundary_lending`) when both sectoral and national boundaries open; 0 leaves corporate borrowing unchanged by boundary opening | Chapter 12 ("The maturity of capitalism", Figure 12.4) argues that globalization and open boundaries weaken promised returns relative to expected returns. In Federal Reserve Z.1 accounts (`S11_1_s.csv` and `S11_1_t.csv`) and `data/corporate_debt.csv`, corporate debt as a share of gross domestic product rose across both openings (24.5 per cent in 1950–1960, 28.6 in 1961–1969, 34.0 in 1970–1984 and 42.3 in 1985–2000), and net debt borrowing as a share of capital expenditure held up or rose (0.214, 0.272, 0.316 and 0.305). What fell was debt's share of corporate capitalization (0.314 to 0.272 in 1961–1969 and 0.438 to 0.291 in 1994–2000, as mergers shifted toward shares; Andrade, Mitchell and Stafford 2001) and the interest-to-profit ratio after 1985 as interest rates fell and profits rose, which the model produces without a boundary rule |
| `slump_cut` | 0.11 | Yearly temporary recession tax cut (share of all income) per unit of employment gap above `usual_unemployment` (0.05) at full concert and zero resistance; `0` switches slump tax cuts off | Bichler and Nitzan ("Can Capitalists Afford Recovery?", 2014, "Fiscal Policy") on post-1980s "hands-off intervention, based mostly on tax cuts", and Alan J. Auerbach and Danny Yagan ("Robust Fiscal Stabilization", *Brookings Papers on Economic Activity*, 2024, Appendix Table A-1b, Column 2, 1984–2024): legislated 5-year-average federal revenue cuts of `-0.055` (SE `0.025`, `t = -2.20`) per half-year per unit of prior-quarter output gap (`0.11` per year), divided between earnings and wages with firms' rates falling `owners_pace` (2.3) times as fast |
| `slump_withdraw` | 0.05 | Yearly cut in active temporary slump tax relief per unit of prior-year deficit share | Auerbach and Yagan (2024, Appendix Table A-1b, Column 2): `-0.024` (SE `0.015`) per half-year per unit of projected surplus (`0.05` per year) |
| `slump_lasts` | 5.0 | Average duration in years before temporary slump tax provisions sunset | Five-year legislative horizon of Auerbach and Yagan (2024) |

### What it reads from other modules and what it gives them

It reads the year's transfers (`transfers`), the government's account (`government`) and last year's unemployment (`unemployment`) from the core, `perm_sector` and `perm_nation` from shared values, and `interest_owed` and `debt_owed` from the failure module. When module 17 (war and the armed forces) is on, it reads `force_orders`, or `force_jobs` with `war_by_orders` off. It reads who holds the government's debt from the core. From the government's account it reads what the taxes in law asked and the rates in law added up, each as a part of the income it is charged on.

It publishes nine numbers: `interest_share`, `corporate_debt`, `government_debt`, `government_debt_dominant`, `tax_kept_earnings` and `tax_kept_wages`, each rate in law on earnings and on wages next year as a part of this year's (below 1 after a cut, above 1 after a rise), `government_debt_pressing`, the debt whose holders press for repayment (step 5), `boundary_lending`, the part of usual corporate borrowing kept as sectoral and national boundaries open (1.0 by default; read by the failure and sales modules when `open_lending_fall` is above 0), and `slump_tax_cut`, active temporary recession tax cuts as a part of all income. The failure module reads `interest_share` in the first year only, to set what firms owe. No other module of the basic set reads them unless `open_lending_fall` is above 0. The public debt module reads the government's debt and decides who is taxed for the interest and who receives it. The public debt, privatisation, armed forces and sales modules read the two tax ratios and multiply their rates by them.

### What it changes in the default run

It cannot be left out. The failure module reads its `interest_share`.

Its own figures, averaged over the last 20 years and the six seeds: interest terms 11.6 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **No interest on the public debt is paid with only the basic set.** Firms pay interest on their own debt to its holders (the failure module), but when owners lend the government and the public debt module is off, nobody pays interest on what they lent, though they are repaid.
- **The first year's debt has no lender.** It is the opening stock of the run, priced from the government's interest, and its holders are given their parts. Every later change is a loan or a repayment.
- **Only firms lend.** Households and the holders that the public debt module does not follow keep their parts of the first year's debt and are repaid from them, so their part of the debt falls as firms lend more.
- **What counts as a lasting recovery is crude.** Unemployment that falls by a tenth of a point two years running counts, and so does a fall from 40 to 39 per cent. The holders then press at the full rate, and the next year they may press for nothing.
- **What owners are repaid buys nothing.** Neither does a surplus the government holds. With `cut_surplus` off, the taxes for public employees and for interest stay at their first rates while what they pay for shrinks, because the top 100 take over public services and the debt is repaid. With the sales, privatisation, public debt, armed forces and household debt modules, the surplus then grows to about 3 per cent of all income and repays owners, goods go unsold, and many firms outside the top 100 close in the same two or three years: from 30,000 firms over 60 years, 22,305 firms closed (seed 0). With the rates moving as in step 8, the surplus is cut by about a quarter a year and so lasts a few years, and in that mix at most 34 firms close in 60 years.
- **Each part of the rule raises or lowers unemployment by several points.** In the mix above, from 30,000 firms over 60 years, unemployment over the last 20 years is 7.1 per cent averaged over six seeds (5.5 to 8.1). With seeds 0 and 1 it is 7.4 and 7.7. With the rise that brings in a part of the deficit (`rise_kept` off) it was 5.3 over six seeds, and without the rise in a war 6.5 with seed 0. The rise that takes a part of what is kept brings in more, and more of it from wages, because wages are a larger part of all income in the model than pay is of national product in US data. The government then borrows less: 0.11 of owners' income over the last 20 years with seeds 0 and 1, against 0.20 and 0.19. Cutting the whole surplus at once, with no rise, no yearly fall and holders who press every year, gives 3.0 and 5.5. Cutting a quarter of it gives 5.0 and 8.6, adding the rise gives 6.8 and 11.0, adding the yearly fall gives 6.9 and 7.1, and having the holders wait for a recovery gives 5.5 and 5.4 (all with `rise_kept` off). A tax that rises in a slump takes from wages as well as from owners, and what it brings in beyond the deficit's cause repays the holders, who do not spend it. With the sales and proletarianization modules, where unemployment stays near 30 per cent, the rate on wages for people out of work ends 2.7 times and the rate on earnings 23 times as high as they began, the latter at 14 per cent of earnings.
- **A rate in law comes close to all of earnings only in a collapse.** With `rise_kept` off, in one mix of a screen of 100 (sales, price leaders, hype, risk shaping, protections, privatisation, barriers, labour, energy, the second country, cross-border and sovereign funds), the rate for public pay rose to more than 5 times firms' earnings, and unemployment reached 85 per cent. With the rise that takes a part of what is kept, the highest rate of any one tax in that mix is 0.31 of earnings, unemployment peaks at 77 per cent and averages 17.3 over the last 20 years against 24.7. No rate of any one tax in the screen passes 0.5. The collapse itself has other causes.
- **No cut in a deficit, and no cut after a war.** Cuts in deficits (1981, 2003) come in only through the steady fall of the rate on earnings, and so does the fall of rates after a war. The rise in a war needs module 17, and comes a year after its military hiring. The fit is weak: the rise after a deficit is no larger than its error, and the cut after a surplus 1.5 times its error. The rate measured on wages includes the personal taxes of owners, and the fall of the rate on profits includes profits moved abroad or out of the corporate tax, so the data cannot say exactly who bore the changes.
- **Step 9 of the privatisation module changes these figures.** In that step government agencies buy the services that the top 100 take over. With that step on, unemployment over the last 20 years is 3.7 and 3.8 per cent (seeds 0 and 1), and with seed 0 nothing goes unsold before year 55. With every module on and that step off, a slump remains, and the government borrows for decades after it. From 30,000 firms, unemployment over the last 20 years is 7.1 and 6.9 per cent (seeds 0 and 1; 7.1 and 7.0 with `rise_kept` off), against 10.5 and 8.6 when the whole surplus is cut at once with no rise. Almost all of the difference comes from cutting a quarter of the surplus a year in place of all of it. With seed 0, unsold goods come to a quarter of owners' income by year 27, unemployment reaches 14 per cent in year 37, and from year 39 to year 60 the government borrows 3 to 8 per cent of all income each year, most of it for public pay, while the rates rise every year. The added debt ends at about one year of all income. When the whole surplus is cut at once with no rise, the slump comes near year 50 instead, and it too begins with unsold goods while the account is near balance and the holders press for nothing. From 300,000 firms (seed 0) unemployment over the last 20 years is 10.2 per cent, with a slump to 15 per cent, and 101,195 firms close (10.0 per cent and 88,499 with `rise_kept` off). Most of the borrowing pays people whom public hiring took on in the slump; the privatisation module says more.
- **From 300,000 firms the slump comes later, so more of it falls in the last 20 years.** With every module on, unemployment over the last 20 years is 10.2 and 10.7 per cent from 300,000 firms (seeds 0 and 1), against 6.6 to 7.1 from 30,000 (seeds 0 to 5). Over the whole 60 years it is 7.8 against 6.8 to 6.9. The top 100 start with a smaller part of all employees (0.5 per cent against 3 per cent), and in both runs the slump begins when they employ about 22 per cent, which from 300,000 firms comes about six years later: unsold goods pass a tenth of owners' income in year 28 or 29 against year 21 to 23, and unemployment peaks in year 41 or 42 against 35 to 37. The slump is also deeper: unsold goods reach 0.54 of owners' income against 0.34, and unemployment over the 12 years from the peak averages 11.7 per cent against 9.1. Why it is deeper has not been traced.
- **From 300,000 firms the mix of sales, public debt, privatisation, armed forces and household debt has one slump.** Unemployment rises to 16 per cent and averages 10.6 per cent over the last 20 years (seed 0; 9.3 with `rise_kept` off). 582 firms close, and the number of firms grows to 1.55 million.
- **US data do not settle the figure for the holders' pressure.** Bohn's own range across his papers of 1998 and 2008, 0.05 to 0.12, and the regression up to 2007 agree. Over 1960 to 2019 the regression gives a figure below 0.
- **The link between interest and unemployment that US data show does not come out of the model.** The failure module says how far off it is.
- **The book supports only the split between debt and equity and the bond as the price of the power to tax.** Every quotation here matches the book (chapter 12, "Material assets" and "The maturity of capitalism"; chapter 13, "The government bond" and the note to "Owners and technocrats") or the paper on disk. The size of the first year's debt, who holds it, the holders' pressure and the moves of the rates in law come from Hager's work and US data, not from the book.
- **The first year's holdings follow capitalization, and Hager measures assets.** Hager (2015) finds that the large corporations' part of the corporate holdings of public debt moved with their part of all corporate assets. The model gives each firm a part of the first year's debt by its capitalization. That translation is this model's own.
- **Dominant capital's holdings are weighted by concert.** `government_debt_dominant` adds up what each firm holds times its concert, and the boundary contest uses it as the sway of firms acting in concert over government agencies. Weighting by concert is this model's own choice.

---

## 3. Green-field growth

Name in the model: `greenfield`

### What it is about

This module does the hiring, and it founds new firms. "Green-field" is the book's word for growth by building new capacity and taking on new workers, as opposed to buying a firm that already exists. When a town's shops are doing well, the existing shops take on staff and new shops also open. The new shops are small. That is the point of the module: growth adds many small firms, so the average firm gets smaller, and the large firms look larger beside it without doing anything.

### What the theory says

Chapter 14, Table 14.2, "External Breadth". Chapter 15, "Green-field", "Running ahead of the pack" and "Running with the pack".

- Large firms respond to overall growth by adding employees. "Smaller companies, by contrast, respond by growing in number (through the birth of new firms) as well as in size (by hiring more workers)."
- New firms are small: "newborn firms, by their very nature, tend to be smaller than the average".
- "From 1926 to 2008, the number of corporations has risen nearly sixteenfold, whereas overall employment has grown only threefold."
- For a large firm, hiring faster than everyone else is "suicidal", because it lowers prices and so loses more in depth than it gains in breadth.
- The upper limit on green-field growth is "the extent of proletarianization", the book's term for how much of the population works for a wage. Growth of this kind is "a double-edged sword".

The book gives no figure for how much hiring goes to new firms, how large a new firm is, or what markup it starts with. The sizes of new firms come from US data.

### What the module does each year

1. **The working population grows** by 1.7 per cent.
2. **Each firm gets a hiring rate.** It is the rate that the sabotage module published for the firm's industry: one rate for firms that set their price with others (members of their industry's body, and firms of the groups of modules 35 and 36) and one for every other firm. To it the module adds the buyers of firms that closed the year before. The failure module publishes, for each industry, the part of its employees whose firms closed. The firms left in the industry take on those buyers and hire for them, each in proportion to its size (`taken_on`). The book says that "the number of firms in operation" is bounded "by what can be sold at a 'reasonable' profit" (chapter 12): a firm that closes takes a seller away, not what can be sold. If the stagflation module has published a cut in hiring, which this file calls the crisis, the module takes it off every firm's rate. A rate below zero means the firm lets people go. If the sales module has recorded that a firm left part of its own goods unsold and holds back for it, the firm holds back that part of the employees it would otherwise have. For example, a firm whose rate is −0.5 and that holds back 0.9 keeps 0.5 × 0.1 = 0.05 of its employees. So no firm can be left with fewer than nobody.
3. **Hiring cannot outrun the working population.** If the firms together want more people than are available, every firm's hiring is cut in the same proportion. Unemployment cannot fall below 0.5 per cent.
4. **Part of small firms' hiring founds new firms.** In each industry, 35 per cent of the hiring by firms that act alone goes to new firms. Where a protection (module 23) or an owner of nature (module 34) bars entry, less does. Credit conditions and owners' cash also limit entry (`credit_limits_entry`, on): when lenders cut their lending after losses (`lenders_cut`, failure module), the hiring that goes to new firms is multiplied by `1 - bank_entry_share × lenders_cut` (`bank_entry_share` 0.37, the Kauffman Firm Survey share of new firms that use bank credit at founding), and when the sales module tracks money stocks, the owners' equity part (`1 - debt_part`) of the startup equipment bill (`startup_job_cost` 0.66 wages for each job) cannot exceed the cash held by non-bank owners (`owners_money`). Bodies do not bar entry (`entry_by_bodies`, off): capitalism is subject to "the inability of business enterprise to control the overall number of independent capitalists on the scene" (chapter 15, "Running with the pack"), and of 79 caught international cartels with a known end, 7 ended because firms outside them grew (Levenstein and Suslow 2011, Table 2). With `entry_by_bodies` on, the 35 per cent is multiplied by the part of the industry that no body holds (`entry_open`, sabotage module). In default runs from the Census sizes (seeds 0 and 1) that gives 6.2 and 9.0 per cent unemployment over the last 20 years, against 5.3 and 4.9.
5. **New firms differ in size as new US firms do** (`census_sizes`, on by default). The Census Bureau counts the firms in their first year by size class (`data/new_firm_sizes.csv`). Summed over 1978 to 2023:
   - 75 per cent of new firms have 1 to 4 employees, with 1.8 on average
   - 14 per cent have 5 to 9, and 7 per cent have 10 to 19
   - 4 per cent have 20 to 99, and 0.4 per cent have 100 or more
   - the average new firm has 5.5 employees, 0.25 of the 22.2 of the average firm of all ages (`data/firm_sizes.csv`, same years)

   The module draws each new firm's class with these parts, and gives it the average employees of its class. One employee in the Census table is a fixed number of the model's employees for the whole run (`greenfield.us_employee`). A start drawn from the Census table sets it to 1. Otherwise it is measured once, in the first year, as the working population for each firm divided by 22.2, and kept. It is not measured again as firms are founded, bought or close: in the Census table the average firm grew from 19.6 employees in 1978 to 24.5 in 2023, while the average new firm went from 5.2 to 4.8. Measured each year, the unit fell as the number of firms grew, so new firms got smaller and more of them were founded, more so in a run that started with more firms. The dues of a body (module 1) and the fees of a restructuring (module 10) use the same unit, and so does the owners module when it counts a firm's employees against the Census size classes. In a slump a new firm keeps its size beside the emptied firms, and the same hiring founds fewer firms. The module draws firms one after another until the next one would take more people than go to new firms in the industry. It founds that last firm with the chance that the people left over are of its size, so that on average the new firms take what goes to them. With `census_sizes` off, every new firm has 15 per cent of the working population for each firm in the first year (`new_firm_size`), and the number of firms is rounded up or down by chance.
6. **Founding takes nobody from an existing firm.** An industry never founds a firm that its small firms' hiring that year cannot staff. The people who are left over stay with the firms that hired them.
7. **A new firm starts plain.** It gets the unconcerted market-wide markup of its industry (`newcomer_share` 0.0; at 1.0 it gets the whole stacking markup): the average base markup of firms in its industry that act alone, multiplied by the industry's market-wide conditions (`unsold goods` and `resource premium`), and none of the firm-specific advantages that incumbents hold (`stagflation lead`, `cost-cutting edge`, `war premium`, `rival cost`, or the three premiums that hold the same buyers; see "How modules share a quantity"). With `entry_wage` on, its markup is entered directly rather than fixed in money at the start of the year, so a wage rise during the year does not trim it. Its hype is 1 and its risk is the average risk.

**An example.** The small firms of an industry hire 700 people in a year. Nothing bars entry, so 700 × 0.35 = 245 people go to new firms. In a list of firms that does not come from the Census table, with 111 people in the working population for each firm in the first year, one Census employee counts as 111 ÷ 22.2 = 5 people for the whole run. A new firm of the smallest class has 1.8 × 5 = 9 employees, and one of the class of 20 to 99 has 36.8 × 5 = 184. The module draws, for example, firms of 9, 184, 9 and 33 employees, 235 in all. The next draw is a firm of 66, which would pass 245. The module founds it with a chance of (245 − 235) ÷ 66, about 1 in 7. If it does not, the 10 people left over stay where they were hired. With `census_sizes` off, a new firm has 0.15 × 100 = 15 employees when 100 people were in the working population for each firm in the first year. That makes 16.3 new firms. The module founds 16, or 17 with a chance of one in three.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `new_firm_share` | 0.35 | The part of small firms' hiring that goes to new firms. | No source |
| `census_sizes` | on | Each new firm's size is drawn from the Census table of new firms, as above. Off, every new firm has `new_firm_size` | Census Bureau, Business Dynamics Statistics, 2023 release, firms aged 0 by size in their first year (`data/new_firm_sizes.csv`), and firms of every age by size (`data/firm_sizes.csv`), both 1978 to 2023. Cells the Census hides, 45 of 460, are left out |
| `new_firm_size` | 0.15 | The size of a new firm with `census_sizes` off, as a part of the working population for each firm in the first year | This model's own choice. The book says only that new firms are smaller than the average |
| `entry_by_bodies` | off | Whether the part of an industry that a body holds bars that part of the founding of new firms (step 4) | The book, chapter 15, "Running with the pack", and chapter 14, "Dominant capital": the many firms outside the core "cannot help but undermine the collusive underpinnings of business 'sabotage'". Levenstein and Suslow (2011, Table 2): 7 of 79 caught international cartels with a known end ended because firms outside them grew. US employer firms are founded at 8 to 14 per cent of firms a year |
| `taken_on` | 1.0 | The part of the buyers of firms that closed whom the firms left in the industry serve and hire for, the year after | This model's own choice, from the passage in step 2: all of them. No measurement was found. At 0 the module hires for none of them |
| `taken_by_top` | on | Whether firms that act together take on their part of those buyers. Off, only the other firms of the industry do | The book, chapter 15, "Running with the pack": large firms grow with the rest, "letting employment expand in tandem with the business sector as a whole". |
| `newcomer_share` | 0.0 | How far a new firm shares in incumbents' concerted base and firm-specific stacking advantages above its industry's unconcerted market-wide markup (0 = market-wide baseline only; 1 = legacy whole stacking markup) | The book, chapters 12, 14 and 15: a new entrant begins without institutionalised exclusion or cartel standing. Foster, Haltiwanger and Syverson (2008, Table 2; 2016, section IV.A): US manufacturing entrants have slightly higher physical productivity (+2.1 per cent) yet charge lower prices and start at 0.41 of an incumbent's demand at a given price; Warusawitharana (2012, Figure 1): entrants earn about 27 per cent lower operating return on assets than incumbents aged 5 to 10; Census Bureau, Annual Survey of Entrepreneurs (2014): 27.3 per cent of employer firms under 2 years old make losses, against 18.5 per cent of firms aged 6 and older; Dinlersoz and others (2018) and Robb and Robinson (2010): only 0.4 to 2.2 per cent of startups hold patents at founding, and post-entry patent and cost-cutting draws supply that right tail |
| `entry_wage` | on | Whether a new firm enters with its dimensionless markup (`BASE`) so a same-year wage rise does not erode it | Accounting fix; off reproduces the legacy money-earnings entry |
| `credit_limits_entry` | on | Whether bank lending cuts (`lenders_cut`) and non-bank owners' cash (`owners_money`) bound how many jobs new firms can equip | Robb and Robinson (2010, Table 4) and Peek and Rosengren (1997) |
| `bank_entry_share` | 0.37 | The part of new-firm founding exposed to bank credit cuts (`1 - bank_entry_share × lenders_cut`) | Kauffman Firm Survey, 2004 cohort (Robb and Robinson 2010, Table 4): 37 per cent of startups use business or owner-backed bank credit in their first year |
| `startup_job_cost` | 0.66 | Startup capital required to equip one job in a newly founded firm, in years of the wage, used to check owners' equity cash (`(1 - debt_part) × startup_job_cost × wage`) | Census Bureau, 2014 Annual Survey of Entrepreneurs (employer firms reporting startup capital: mean $165,549 across 5.19 employees = $31,898 per employee) divided by 2014 Census SUSB mean private employer payroll per employee ($48,465) = 0.658. Kauffman Firm Survey (Robb and Robinson 2010): $109,016 across 1.9 employees gives a higher per-employee ratio in micro-entrants, whereas ASE covers all employer startups |
| `own_hiring` | on | Whether unconcerted firms hire or cut back from their own markup against normal (`sabotage.own_hiring_rate`), so firms with the thinnest markups cut back first. Off, every unconcerted firm uses `hire_small` | Chapter 12, "Is free competition free of power?" |
| `floor` | 0.005 | The lowest unemployment the module allows | A plain limit with no source |

The growth of the working population, 1.7 per cent, belongs to the starting position.

### What it reads from other modules and what it gives them

It reads:

- `hire_small`, `hire_dominant` and `entry_open`, from the sabotage module
- `crisis`, from the stagflation module: the cut in every hiring rate
- `failed_by_industry`, from the failure module

It publishes:

- `industry_growth`: how fast each industry hired. The `plant` module reads it.
- `industry_sought`: how fast the firms of each industry set out to hire, before the size of the working population limited them. The hiring for the buyers of closed firms is counted against the employees the industry had before those firms closed. The sabotage module reads it and takes off the part of the industry that closed, so capacity that only moved from one firm to another counts as no growth.
- `new_hires`: the total hired, after the cutbacks of firms that shrank are taken off. The run report uses it to compare buying with building.
- `jobs_created`: the employees added by the firms that grew. The sales module reads it to work out what new jobs cost to equip.

It also reads, from other modules, each firm's record of the jobs it held back for unsold goods (sales module; `sales_cut` when that module's `held_by_firm` is off), `lenders_cut` (failure module), `money_stocks_on`, `owners_money` and `debt_part` (sales module), `force_hires`, `privatisation_jobs`, `public_workforce_change`, `protection_open` and `nature_open`.

### What it changes in the default run

It cannot be left out. The sabotage module reads its `industry_growth` and `industry_sought`.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **An industry that hires very little founds no firms.** If the small firms of an industry hire fewer people in a year than the smallest new firm employs, no firm is founded that year, however long this lasts. It happens only in industries that dominant capital holds almost wholly, and at 300,000 firms it stops a handful of foundings out of millions.
- **The lowest unemployment of 0.5 per cent has no source.**
- **Every newcomer in an industry starts at the same unconcerted market-wide markup.** Over the last 20 years of the default run from 30,000 firms (six seeds), new firms start at 0.79 of their industry's average markup, and post-entry patent and cost-cutting draws produce the small right tail of breakouts, whereas employee spin-offs in data (17 to 33 per cent of new employer cohorts; Muendler, Rauch and Tocoian 2012) start larger and survive slightly more often than other startups without a separate draw here.

---

## 4. Mergers and acquisitions

Name in the model: `mergers`

This module runs in the basic set. In a full run module 35, the second country, takes its place and applies this module's rule to each country. To run this module in its place, add `--with mergers` to the command.

### What it is about

In this module firms buy other firms as far as they act in concert. A supermarket chain that buys a rival chain doubles its staff and its earnings in a day, and no new shop is built. That is why the book treats merger as the strongest way for a large firm to grow against the average. The module also makes buying run out: the more of what they can reach the large firms already own, the less there is left to buy.

### What the theory says

Chapter 14, Table 14.2, "Internal Breadth", and Propositions 3, 4 and 5. Chapter 15, "Mergers and acquisitions", "Differential advantage", "Three transformations" and "Breaking the envelope".

- "Merger and acquisition activity perhaps is the most potent form of differential accumulation, serving to kill three birds with one stone: it directly increases differential breadth; it indirectly helps to protect and possibly boost differential depth (relative pricing power); and it reduces differential risk."
- A footnote adds that "the act of merger itself has no direct effect on depth".
- Merger changes its own conditions. It uses up the firms that can be bought. It draws money away from green-field growth. It runs into "roadblocks, contradictions and counter-forces".
- So merger comes in waves. A new wave starts when "dominant capital has to break through its original 'envelope'" into a wider one: from the industry to the sector, to the nation, to the world.

The book gives no rate of buying and no rule for which firms are bought.

### What the module does each year

1. **Every firm may buy, as far as it acts in concert.** Firms take turns in a random order. A firm's concert is the part of its industry with which it sets its price (sabotage module, step 7). The book says that "Mergers and acquisitions alleviate the problem whereas greenfield aggravates it" (chapter 14, Proposition 3), and that too much new production "would undermine tacit agreements and open cooperation" (chapter 12). So a firm that holds its price with much of its industry grows by buying, and a small firm alone, with no hold to keep, builds. Small firms do buy: small listed acquirers made 46 per cent of the 12,023 US acquisitions that Moeller, Schlingemann and Stulz (2004, Table 2) count. No firm buys because of its rank.
2. **Each buyer counts what it can reach.** It can reach every firm in its own industry. It can reach firms in the rest of its sector as far as the sector boundary is open, and firms in the rest of the economy as far as the national boundary is open. Inside its own industry, each firm's employees count as held in proportion to its concert, and the rest as free. Outside its own industry (`fresh_envelopes`, on by default), other industries' bodies have not yet absorbed cross-industry or cross-sector combinations, so outside unconcerted targets begin unheld across the boundary and count as held as cross-boundary purchases accumulate (`worth_multiple`, 2.5 unconcerted employees per employee bought, reflecting that medium and large targets worth owning make up only part of unconcerted employment).
3. **Each buyer decides how much to buy.** It seeks employees equal to 15 per cent of its own, times its concert (plus any hiring held back for unsold goods, scaled by how far stagflation leaves room for mergers), times the free part of its reach. Roadblocks, a number between 0 and 1 from the resistance module, cut this in proportion. Capitalization confidence multiplies what it seeks by the opening customary discount rate divided by the firm's current discount rate `d × nrr` to the power `valuation` (1.0, capped at 2.0; chapter 15, Figure 15.3), and societal stagflation multiplies it by `1 − depth_crowd × stagflation_intensity` (`depth_crowd` 0.85; chapter 17, "The pattern of conflict"). A buyer that seeks less than the unconcerted firm it can expect to draw in its industry buys one firm with the chance of what it seeks against that expected target size.
4. **It buys firms picked at random within its reach** until it has what it sought. A firm is drawn with a chance in proportion to its unconcerted employees (`by_size` and `fresh_envelopes` on). A drawn firm must be worth less than the buyer. The size of a target follows the size of its buyer: buyers of private firms held assets of \$964 million on average, buyers of listed firms \$6,758 million, and the price paid was a median 0.085 and a mean 0.236 of the buyer's assets (Moeller, Schlingemann and Stulz 2004, Table 2). In default runs from the Census sizes the firm bought has a median 0.04 to 0.055 and a mean 0.14 to 0.17 of its buyer's employees. With each firm equally likely, as before, a buyer of 50,000 employees took up to 200 firms of a few employees each in a year, because 9 firms in 10 have fewer than 20 employees. Firms then bought 8 to 9 per cent of all firms a year in the first five years, against about 0.4 per cent founded, and the number of firms fell from 30,000 to about 8,000 in 15 years. A firm bought this year neither buys nor is bought again, and a firm that bought is not bought. A buyer takes at most 200 firms in a year.
5. **Buyer and bought firm become one firm.** Their employees add and their earnings add. The new firm's capitalization is the sum of the two. Then the buyer's risk is multiplied by 0.99.
6. **The buyer pays for the firm it buys, in the same year.** It pays the bought firm's owners its capitalization at the start of the year times 1.45. The 0.45 is the premium paid in acquisitions (see Settings). The core books the payment as a sale: the buyer pays from what it has, and lenders lend it the rest. The sales module books the loan, and the failure module adds it to the buyer's debt. So money spent on buying is money the buyer does not have for its own equipment. A fund that holds part of the bought firm is paid for its part (module 18).
7. **The module publishes three numbers:** the year's merger volume (employees bought as a part of all employees), the part of dominant capital's reach that is still free, and the list of which firms were bought and by whom.

**An example.** A buyer has 10,000 employees and belongs to a body whose members hold half its industry, so its concert is 0.5. Both boundaries are closed. Of its industry's 50,000 employees, 30,000 count as free. The free part of its reach is 0.6. Roadblocks stand at 0.2. It seeks 0.15 × 0.5 × 10,000 × 0.6 × 0.8 = 360 employees. It buys a firm of 700 employees worth 20,000 and pays its owners 29,000. If the buyer kept 9,000 of its income that year, lenders lend it the other 20,000.

The run report prints the ratio of employees bought to employees hired. It takes the place of the book's "buy-to-build" indicator, which is measured in money.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `base_rate` | 0.15 | The employees a buyer seeks in a year, as a part of its own, when everything in its reach is free | No source |
| `risk_cut` | 0.99 | What the buyer's risk is multiplied by after a merger | No source |
| `premium` | 0.45 | What a buyer pays above the worth of the firm it buys, as a part of that worth | The offer premium for US public targets averages 45 per cent of the target's share price 42 trading days before the offer, in 6,150 bids from 1980 to 2008 (Betton, Eckbo, Thompson and Thorburn 2014, as reported by Eckbo, Malenko and Thorburn, "Corporate Takeovers: Theory and Evidence", ECGI working paper 1030/2025, section 7.2). For firms that are not listed, Officer (2007) finds prices 15 to 30 per cent below those of comparable listed firms, and later work finds no such gap, so the evidence supports 0 to 0.45 for them. The book gives no figure. The setting is `ACQUISITION_PREMIUM` in core.py |
| `counterforce` | 1.0 | How strongly roadblocks slow buying | No source |
| `by_size` | on | Whether a firm is drawn as a target with a chance in proportion to its employees (on) or with the same chance as every other firm (off) | Moeller, Schlingemann and Stulz (2004, Table 2): the price paid was a median 0.085 and a mean 0.236 of the buyer's assets, so a target's size follows its buyer's |
| `valuation` | 1.0 | Elasticity of takeover appetite to the opening customary discount rate divided by current `d × nrr` (capped at 2.0; `0` switches off) | Chapter 15, "Tobin's Q" (Figure 15.3) and chapter 16, "Capitalization risk": over 1950 to 2015 in US data (`data/mergers.csv`, Federal Reserve Z.1 `S11_1_s.csv` and BEA fixed assets), log buy-to-build moves with log Tobin's Q (`r = +0.63`, detrended `+0.59`) and with capitalization multiples |
| `depth_crowd` | 0.85 | Share of takeover appetite crowded out at `stagflation_intensity = 1` (`0` switches off) | Chapter 17, "The pattern of conflict": "for society as a whole, the power processes that support one type of differential accumulation tend to undermine the other". Calibrated to the 84 per cent drop in US buy-to-build from 32.6 per cent in 1968 to 5.3 per cent in 1974 (`data/mergers.csv`, `75` to `85` per cent across the 1968–1981 stagflation turn) |
| `fresh_envelopes` | on | Whether opening a sector or national boundary brings in outside industries whose firms have not yet been absorbed across that boundary and draws targets directly from unconcerted weight (on), or counts domestic bodies in outside industries as already holding cross-boundary combinations (off) | Chapter 15, "Three transformations" and "Breaking the envelope" |
| `worth_multiple` | 2.5 | Unconcerted employees counted as exhausted across a newly opened boundary for each employee bought across it | Chapter 15 ("Three transformations": targets "worth owning") and Census firm-size skew (`data/firm_sizes.csv`), where medium and large unconcerted firms hold roughly two fifths of unconcerted employment |

One more number is fixed in the code and is not yet a setting you can change: `max_targets`, 200, the most firms one buyer can take in a year.

### What it reads from other modules and what it gives them

It reads `roadblocks` from the resistance module and the openness of the two boundaries, which module 9 sets.

It publishes:

- `merger_volume`, read by module 7 and the resistance module
- `pool_open`, the free part of dominant capital's reach, read by module 9
- `firms_bought`, which firms were bought in the year and by whom, read by the barriers module (module 25). It has two rows: the buyers, then the firms they bought, as positions in the list of firms at the start of the year. The core removes from it any purchase whose buyer or target closes in the year, because it does not make that purchase.

It also reads, from other modules, `merger_hype`, `merger_appetite`, `line_barrier` and `eruption_stops_buying`, and each buyer's record of the employees it seeks by buying in place of jobs it held back for unsold goods (sales module, step 7; `bought_not_built` when that module's `held_by_firm` is off). That part is added to the 15 per cent of its own employees that a buyer seeks each year. It is zero when the sales module is off or the buyer sold all its goods.

### What it changes in the default run

It does not run by default. Run in place of `second_country` (`--with mergers`), it moves no figure by more than the difference between seeds, because the border to the second country stays shut in every seed.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Mergers and stagflation alternate more loosely than in late-century US data.** Over 60 years from 30,000 firms across six seeds, the five-year smoothed correlation between `merger_volume` and `stagflation_intensity` averages `−0.52` under `regime_consensus` (`−0.34` to `−0.65`, and `−0.28` and `−0.70` from 100,000 firms, against `+0.18` before fresh-envelope accounting, valuation confidence and `depth_crowd`), `−0.65` under module 7 (`regime`), `−0.58` under `regime_targets` and `−0.49` under `regime_ahead` (`−0.35` and `−0.38` on the basic set), compared with `−0.95` on the book's detrended 30-year US amalgamation and stagflation indices in 2007 (`sync_breadth_depth` averages `−0.21` at year 60).
- **Firms to buy are picked at random.** A real buyer chooses. The rule for picking has no source.
- **A merger can leave an odd record.** The part of the buyer's markup called the base can end up lower than the base of either firm before the merger. "How modules share a quantity" explains the base. No earnings are wrong; only the record is odd.
- **Hype does not respond.** A merger leaves hype alone unless the hype module is on.
- **The premium is measured on listed firms.** Most firms that the model's buyers buy would not be listed, and for those the evidence ranges from no premium to 0.45.
- **Every purchase is paid in money.** The model has no purchases paid in the buyer's shares.
- **The module plans purchases of firms that close in the same year.** A firm that closes in a year neither buys nor is bought in it. The module does not know which firms will close, so it plans some such purchases. The core leaves them out of the mergers, out of the record `firms_bought` and out of `merger_volume`, and nobody pays for them. So the next year other modules read only the purchases the core made. In the default run from 30,000 firms (seed 0), the core left out 584 planned purchases over 60 years and made 22,290: 560 left out because the target closed, and 24 because the buyer closed.

What should happen: inside closed boundaries, buying raises differential capitalization quickly and then slows as the free firms are used up. It picks up again when a boundary opens. If no boundary ever opened, buying would end. The book describes this for South Africa under exchange controls.

---

## 5. Cost cutting

Name in the model: `cost cutting`

### What it is about

Every firm tries to cut its costs, and this module shows why that does not put large firms ahead. A haulage firm that finds a cheaper route earns more for a year or two. Then its rivals find the same route and the advantage is gone. The module gives every firm a random gain or loss each year and then lets the difference fade. A large firm is made of many parts whose luck partly cancels out, so its gains and losses are smaller.

It is one of the things that set firms of one industry apart, and the only one that changes quickly. Some firms earn much more for each employee than their neighbours, and some much less, for a few years. A firm that falls far enough behind its neighbours may come to owe more than it is worth, and then the failure module and its lenders decide whether it goes on.

The lasting differences come from other modules: patents, holds on buyers, ties to government, and who bears a fall in sales. In the default run they set the firms of an industry about 0.26 apart without this module's draws. "What is known to be wrong or untested" gives the figures.

### What the theory says

Chapter 14, Table 14.2, "Internal Depth", and Proposition 6. Chapter 16, "Cost cutting", "'Productivity' gains" and "Input prices".

- Large firms pursue cost cutting "with much zeal" but "can rarely use it to get ahead".
- Better ways of organising production "tend to proliferate easily, and this rapid spread quickly dilutes the initial advantage of whoever implemented them first".
- The net effect "commonly is to meet the average rather than to beat it" (chapter 14).
- Mergers make firms "ever larger, increasingly intertwined with other larger firms and government bodies", and so "stabilize earnings growth and therefore reduce differential risk" (chapter 15, "Differential advantage").

The book gives no size for the gains and no speed for their spread. Both come from a study outside the tradition, Chad Syverson, "What determines productivity?" (NBER working paper 15712, 2010, published in 2011):

- "the average difference in logged total factor productivity (TFP) between an industry's 90th and 10th percentile plants is 0.651", within industries of United States manufacturing, measured from what plants sell.
- "Regressing a producer's current TFP on its one-year-lagged TFP yields autoregressive coefficients on the order of 0.6 to 0.8".

In terms of power: for the same people and equipment, one firm obtains almost twice what a neighbour obtains, and about three tenths of that difference goes each year as methods spread, which is the book's "rapid spread".

The study measures a plant's sales or value added for each unit of all its inputs: "these figures are for revenue-based productivity measures". With `L.allow_losses` on, each firm's relative cost standing (`standing cost edge` divided by its industry's payroll-weighted average) acts on the wage part of value added (`wage × own_pay × (rel − 1)` in `"cost lag beyond markup"`) as well as on its markup (`"cost-cutting edge"`). The wage-side gains and losses sum to zero inside each industry, leave each firm's price unchanged (`wage × (1 + markup + costs)`), and push a firm's earnings below zero when its unit cost lag exceeds its markup. Using Syverson's plant-level TFP figure for firms remains this model's own choice, because no study gives a single within-industry spread of markups or profit margins across all US employer firms.

The book does say that the draws should exist and should not last. Large firms pursue cost cutting "with much zeal, lest it falls behind; but it can rarely use it to get ahead" (chapter 16, "Input prices").

### What the module does each year

1. **It works out the cost level of each industry.** This is the average of the industry's firms' standing cost advantages (`standing cost edge`), weighted by employees. Advantages that come from power — the degree of monopoly in the base, a price lead from stagflation, a war premium, a resource premium or a hold on buyers — are left out.
2. **Every firm draws a random gain or loss.** A firm ten times the median size draws about two thirds as much as the median firm, a firm a thousand times the median size about three tenths as much, and a firm a hundredth of the median size about 2.3 times as much. The size of the draws is set each year from the sizes of all firms, so that, once the drift back in step 3 has acted, all the firms of an industry, large and small together, lie as far apart in their cost advantages as the plants in Syverson's study: the firm at the 90th percentile has about 1.9 times the cost edge of the firm at the 10th. In a run of the basic set this gives the median firm a draw of 18 to 20 per cent of its markup: for 18 per cent, two thirds of its draws fall between a loss of 16 per cent and a gain of 20 per cent.
3. **Every firm's cost advantage drifts back towards its industry's cost level.** Each year three tenths of the gap between the firm's standing cost advantage and its industry's cost level disappears, counted in logarithms. The module works the drift out on the markup at the start of the year and proposes it as an amount added to the markup (`drift_as_amount`). The core adds it to the amounts of other modules in the same year, such as the sabotage module's. The draw of step 2 is a ratio, and multiplies the result.

   An example. A firm's markup has fallen from 0.10 to 0.000001 through a cost lag of 1e−5, while its industry's cost level is 0.50. Three tenths of the gap in logarithms multiplies the markup by about 26, so the drift back adds about 0.000025. If the sabotage module raises the same markup by 0.05 that year, the markup ends at about 0.050025. As a ratio applied after the sabotage module's rise, the drift back would multiply 0.05 by 26 and give 1.3. A difference in the base markup alone does not drift back. Check 36 of `checks.py` tests this.
4. **The draw changes the firm's cost and not its price.** A firm that gains has lower costs, earns more and charges what it charged before. A saving is taken out of the firm's cost of production, the wage and any saving or lag that still stands, as a part of it, by the same rule the core uses when a markup falls, so that cost is never cut below nothing. Other costs, such as an outlay on advertising, are not cut. A saving that is small against the cost comes to almost the whole gain. If the gain is larger than the firm's whole cost, most of it is a rise of the firm's price.

   With `saving_by_cost` on, the saving is the gain times the firm's cost of production, divided by that cost plus the gain. A firm that pays the wage and gains 0.02 takes a saving of 0.0196, against 0.02 with the setting off. A gain much larger than the cost takes out about the cost's worth, and the core's rule for a fall then leaves about 0.41 of the cost. Without this, such a gain leaves about the cost squared, divided by twice the gain, so the cost is squared each year. That happens to a firm alone in its industry, because it has no neighbours to drift back to and its markup can grow large. In a test run of every module from 3,000 firms, one such firm had a markup of 4.5. Its cost went from 0.08 of the wage to 0.002, then 0.000002, then 0.000000000002, then 0, and the run stopped.
5. **The drift back first removes the saving.** As methods spread, a firm that had lower costs loses that saving. If the drift is larger than the saving that is left, the rest of it moves the firm's price towards the prices of its industry.

**An example.** The wage is 1. A firm and its industry both have a markup of 0.10, so the firm's price is 1.10. The firm draws a gain of 20 per cent. Its markup becomes 0.12 and its cost falls by almost 0.02, so its price is still about 1.10. Next year, leaving aside the new draw, three tenths of the gap closes. The markup falls to about 0.1135, the saving shrinks to about 0.0135, and the price is still about 1.10.

6. **A cut is paid for with equipment.** A firm whose cost of production fell in the year, by its draw or by copying its industry's methods when it lagged, sells more units for each employee at the same price. Its equipment for each employee rises by 0.83 times that rise, in logarithms (`deepening`). The module records that equipment for each firm, counted in jobs' worth of standard equipment. The next year the capacity module adds it to the firm's equipment, and the sales module has owners buy it from firms, with the equipment for new jobs. A firm whose cost rose orders nothing.

**An example of step 6.** A firm of 1,000 employees cuts its cost of production from 1.00 to 0.98 of the wage. Its units per employee rise by ln(1.00 ÷ 0.98), about 2.0 per cent. Its equipment for each employee rises by 0.83 × 2.0, about 1.7 per cent: equipment for about 17 jobs. At 1.6 years of the wage for each job, owners buy equipment worth about 27 wages.

Chapter 16, "'Productivity' gains", writes "units per employee = sales per employee / unit price". A cut that leaves the price where it was therefore raises units per employee. The same chapter says firms must pursue cost cutting "with much zeal, lest it falls behind", which is why a firm that catches up with its industry pays too.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `gap` | 0.651 | How far apart the firms of one industry lie: the difference, in logarithms of their markups, between the firm at the 90th percentile and the firm at the 10th | Unsourced. Taken from Syverson (2011), the gap between the 90th and 10th percentile plants of an industry, but that gap is in sales for each unit of all inputs, not in earnings for each employee. |
| `size_scale` | 0.18 | How fast the draw shrinks with the size of a firm. A firm k times the median size draws the median firm's draw × k to the power −0.18. | Amaral and others, "Scaling behavior in economics: I. Empirical results for company growth" (1997), a study outside the tradition: among listed United States manufacturing firms, the spread of yearly growth in employees falls with size to the power 0.18, give or take 0.03 (0.20 for sales). If the parts of a firm did well or badly independently of one another, the power would be 0.5. The source measures growth in employees and sales. Using the power for yearly changes of a markup is this model's own choice. In terms of power, the parts of a large firm are held together, and mergers "stabilize earnings growth" (chapter 15, "Differential advantage"). |
| `whole_spread` | on | When it is on, the draws are sized each year so that all firms together lie `gap` apart once the drift back has acted. A firm whose draws have a spread s settles at a spread of s ÷ √(1 − 0.7²); the module finds the draw of the median firm for which 90 per cent of all firms, so settled, lie within half of `gap` above the middle. When it is off, a switch kept for comparisons, the median firm draws `gain`. | This model's own way of applying Syverson's figure to firms of different sizes. |
| `gain` | 0.18 | With `whole_spread` off, the yearly gain or loss of a firm of median size, in logarithms of its markup | Unsourced, worked out from `gap`: a gap of 0.651 is a spread of 0.254, and with `spread` at 0.3 the draws that keep it are 0.254 × √(1 − 0.7²) = 0.18. |
| `spread` | 0.3 | The part of any difference from the industry that disappears each year | Unsourced in the model's terms. Syverson (2011) gives a yearly persistence of 0.6 to 0.8 for sales for each unit of all inputs, so 0.2 to 0.4 |
| `erode_only_cost` | on | When it is on, the drift back of step 3 acts only on each firm's standing cost advantage (`standing cost edge`), leaving power advantages untouched. When it is off, a switch kept for comparisons, the drift back acts on the whole stacking markup. | The book, chapter 16 ("Cost cutting"): improvements in the social organisation of production spread easily, whereas advantages from power end for their own reasons. |
| `drift_as_amount` | on | When it is on, the drift back of step 3 is an amount, added to the year's other amounts before ratios multiply. When it is off, a switch kept for comparisons, the drift back is a ratio. On a markup near zero that another module raises in the same year, that ratio multiplies the new markup by as much as 1e27. | This model's own rule for how the drift back combines with other moves. For a firm that nothing else moves, a drift up is the same either way. A drift down is taken by the core's rule for a fall, so it is a little smaller: a markup of 0.20 in an industry at 0.10 falls to 0.166, against 0.162 as a ratio. |
| `saving_by_cost` | on | When it is on, a firm's saving in step 4 is its gain times its cost of production, divided by that cost plus the gain. When it is off, every firm takes its whole gain out of its cost. | This model's own choice, with no source. A saving never squares the cost, as the sabotage module's `undercut_by_margin` keeps a fall from squaring a markup. |
| `deepening` | 0.83 | How far a firm's equipment for each employee rises, in logarithms, for each unit of rise of its units per employee when its cost falls | US private business, 1950 to 2019: real buildings and equipment for each employee rose 0.83 per cent for each per cent that real output for each employee rose (Bureau of Economic Analysis: the real net stock of private nonresidential fixed assets, and the real value added of business; Bureau of Labor Statistics: private employment). It was 0.89 in 1950 to 1979 and 0.78 in 1979 to 2019. It is a ratio of growth over decades: from one year to the next the two do not move together. That it holds for one firm's cut in one year is this model's own reading. With 0, no equipment is bought for cuts. |

### What it reads from other modules and what it gives them

It reads nothing that other modules publish, and it publishes nothing.

It owns two parts of each firm's record: a part of the markup called the cost-cutting edge, and a cost called the cost difference. "How modules share a quantity" and "How the price is worked out" explain both.

It also keeps two numbers for each firm: `"standing cost edge"`, the firm's un-netted cost advantage from past draws and copying (merged weighted by markup earnings and inherited by spun-off divisions), and `"plant for a cost cut"`, the equipment, in jobs' worth of standard equipment, that goes with the firm's cut this year. The capacity and sales modules read the second number the next year.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 5.0 per cent against 4.7 per cent
- differential capitalization in the last year 66 against 162
- firms at the end 18,267 against 38,717
- firms that close in a year 5.2 per cent against 1.6 per cent
- capitalist share of income 13.5 per cent against 12.2 per cent
- average markup 0.163 against 0.140
- markup of the top 100 0.219 against 0.230
- top 100's share of employees 24 per cent against 22 per cent
- largest 1 per cent's share of employees 34 per cent against 27 per cent
- breadth 44 against 85
- differential risk 0.92 against 0.87
- inflation 0.25 per cent a year against 0.12 per cent a year
- employees bought each year 1.26 per cent against 1.08 per cent
- years of stagflation 8 against 13
- what firms keep of owners' income 28 per cent against 25 per cent
- openness of the national boundary 0.90 against 0.25

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The split between cost and price in steps 4 and 5 has no source.** Chapter 16 lists "lowering unit cost faster than the average" and "increasing unit price faster than the average" as separate routes, and gives no rule.
- **A firm that cuts costs keeps its price.** The book also allows it to sell more for each employee. The model has no count of goods, so it cannot show that.
- **Size alone makes a firm's draws smaller.** The book says mergers "stabilize earnings growth" by making firms "ever larger, increasingly intertwined with other larger firms and government bodies", and more involved in setting policies and regulations (chapter 15, "Differential advantage"). In the model only the number of employees counts (`size_scale`). So a large firm is less likely to fall behind its industry, and less likely to owe more than it is worth, because it is large.

Every quotation in this section matches the book (chapter 14, "Regimes of differential accumulation"; chapter 15, "Differential advantage"; chapter 16, "Depth: internal and external", "Cost cutting", "'Productivity' gains" and "Input prices") or the paper on disk.
- **The size of the draws has no source.** "What the theory says" explains why. In the default run from 30,000 firms, at the end of 60 years and over six seeds, the draws do this:

  | Measure, within industries | With the draws | Without them (`whole_spread` off, `gain` 0) | US data |
  |---|---|---|---|
  | Gap between the 90th and 10th percentile, in logarithms of earnings for each employee | 1.39 | 1.13 | No figure found |
  | The same gap in logarithms of price over unit cost | 0.090 (0.115 weighted by sales over the last 20 years) | 0.051 | No figure found |
  | How closely price over unit cost rises with a firm's sales (correlation) | −0.04 unweighted at year 60 (+0.50 weighted by sales over the last 20 years) | 0.06 unweighted at year 60 | Positive within narrow industries (De Loecker and others, 2020) |

  Without the draws, unemployment over the last 20 years averages 9.0 per cent against 7.5, and differential capitalization in the last year averages 148 against 194. Weighted by sales, as in De Loecker and others (2020), price over unit cost rises with size within industries even when the draws are on.
- **Price over unit cost sits on Traina's operating-expense definition and below De Loecker and others' upper tail.** Across all firms over the last 20 years, weighted by sales, the 50th, 75th and 90th percentiles of price over unit cost are 1.15, 1.18 and 1.23 with the draws and 1.13, 1.17 and 1.18 without them. Traina (2018), who includes selling, general and administrative outlays in cost as `L.unit_cost()` does, finds about 1.10 to 1.15 for US listed firms; De Loecker, Eeckhout and Unger (2020), who count only the cost of goods sold, give 1.30 and 1.46 at the 75th and 90th percentiles for 1980 and 1.52 and 2.60 for 2014 (without advertising and equipment replacement in unit cost, the model gives 1.37, 1.42 and 1.51 with the draws). Section 1 lists the remaining rules that keep the upper tail narrower without fitting any setting to those percentiles.
- **Large firms earn higher margins from the start.** Over the last 20 years of the default run from 30,000 firms (six seeds), the largest tenth of firms by sales earn 14.8 per cent of sales after interest, the middle four tenths earn 14.5 per cent, and the smaller half earn 11.8 per cent in aggregate while 17.3 per cent of surviving firms make an operating loss and the lowest 1 per cent earn −26.7 per cent of sales. Baines and Hager (2023) find that "in the 1950s, the difference in the profit margins of the largest and smallest firms was relatively minor", whereas by 2019 it was about 15 per cent for the top decile against −24.8 to −30.9 per cent for the smaller half of US listed firms. Small unlisted employer firms in the model earn positive margins on average unless their productivity draw falls well behind their industry.
- **The smaller draws of large firms raise unemployment a little when the sales module is on, for a reason not yet found.** With the sales module alone, from 30,000 firms over 60 years, unemployment over the last 20 years was 22.1 and 20.4 per cent with `size_scale` at 0.18 and 20.8 and 19.0 per cent at 0, with two seeds. More firms close with the slope (424 and 357 against 181 and 54), but that is too few to explain it, and the markups of firms below the median size are no higher than those of larger firms.

What should happen: the earnings per employee of the top 100, against the average, stay flat on account of this module. When every firm drew the same size of gain, the draws raised differential capitalization: with the basic set at 300,000 firms it was about 6,300 after 60 years, against about 4,500 with `size_scale` at 0.18. Even with `size_scale` at 0.18 it stays somewhat above a run with almost no draws, and the cause of what is left is not known. If you set the gains to spread slowly or to favour large firms, cost cutting becomes a way to beat the average, and the model then departs from the book.

---

## 6. Stagflation

Name in the model: `stagflation`

### What it is about

Stagflation means rising prices together with unemployment. In this module firms that act together push their prices up ahead of costs. Wages win only part of that rise in the same year, and firms acting alone pass on the wage rise without adding to their markup. In the years that follow, workers recover the rest of the gap as their pay comes up for review, and small firms pass on that delayed wage rise too. So firms in concert gain while inflation starts or speeds up, hold that gain while inflation keeps going at the same pace, and give it back when inflation slows or ends. Picture a year in which big food companies raise prices 10 per cent, pay rises 5 per cent, and corner shops raise prices 5 per cent to cover pay. The big companies gain on both the shops and the workers that year. If the big companies hold prices still the next year while workers win back two thirds of what they lost, pay and corner-shop prices rise about 3.2 per cent and the big companies fall back. The module also cuts hiring while stagflation lasts, and that cut is the crisis.

### What the theory says

Chapter 14, "Regimes of differential accumulation", Table 14.2 ("External Depth") and Proposition 7. Chapter 16, "Stagflation", "Winners and losers", "Small and large firms", "Accumulating through crisis" and "The hazards of inflation". Chapter 17, postscript. Jonathan Nitzan, *Inflation as Restructuring* (doctoral thesis, 1992), chapter 9, sections 9.3 and 9.9.

- "The crux of inflation is not that prices rise in general, but that they rise differentially."
- A single seller that raises its price alone loses volume, "but things are different for a coalition of sellers. Dominant capital, to the extent that it acts in concert, can benefit from higher prices ... But small companies have little political leverage and usually are unable to collude" (chapter 14).
- "If firms merely responded to and passed on cost increases, their differential markup position would have remained the same and there would be no redistribution" (chapter 16, "Small and large firms").
- Initial price rises from large coalitions "may be subsequently followed by smaller firms. Furthermore, workers may respond by demanding and receiving higher wages, so cost will rise as well" (Nitzan 1992, chapter 9, section 9.3).
- The gains do not last: "although differential earnings rise with inflation, the gains are always short-lived: they last only as long as the underlying bout of inflation continues. Indeed, it seems that the only way to keep such gains coming is to keep inflation going; and if the gains are to be raised, inflation needs to be accelerated" (chapter 16, "Capitalization risk"). Nitzan (1992, chapter 9, section 9.9) gives the mechanism: "Although increases in the rate of inflation may be used to boost profit margins, the rise is usually temporary, depending on the extent and speed of subsequent cost changes. ... Unless the rate of 'Inflation' continues to rise, FK is likely to drop".
- Inflation needs slack. Growth works against it "by undermining the ability to coordinate and exercise organized power". The conditions that inflation needs "have to be actively created and instituted by the key players".
- Inflation raises risk across the whole economy and even more for dominant capital. "Inflation destabilizes society. The architecture of capitalist power is denominated in prices; and inflation, by changing absolute and relative prices, constantly alters that architecture" (chapter 16, "The politics of inflation"). "In small doses it boosts accumulation; in overdoses it can easily undermine it", and "if the perceived increase in risk for dominant capital exceeds that of the business sector, the negative effect can outweigh the positive gain in differential earnings, causing differential capitalization to decline" (chapter 16, "The hazards of inflation" and "Capitalization risk"). During the 1940s and 1970s, "when the dollar value of 'real assets' expanded the fastest, capitalists saw their capitalization growth dwindle" (chapter 10, Figure 10.4). The population "is almost always hostile" to inflation, so it remains "more of a stop-gap".
- Who gains is not fixed. It depends on "the relative power of the leading firms, capital in general and labour groups". In Germany and France the effect on wages and profits "has been far less clear".
- When breadth stalls in a glut or when capitalized power nears its ceiling and concerted inflation fails to ignite, prices can fall outright. In the January 2009 postscript, "this certainty is manifested in the ability of capitalists to control and systematize the upward movement of prices. And it is this ability — along with its associated confidence in obedience — that is totally lost during deflation. When prices start falling and the architecture of power begins to disintegrate, the rulers' confidence fizzles", "dominant capital would be bound to suffer differential decumulation", and "Deflation threatened to bring down the entire chain of debt obligations" (see also Bichler and Nitzan 2004, section 9; 2006, pages 50–51 and 69–70; 2015, section 8).

Crisis in the model is therefore the routine sabotage of module 1 made more intense. Nobody enters a crisis by hand.

### What the module does each year

The regime module (module 7, or the module that runs in its place) publishes an intensity between 0 and 1, and the coalitions module can add a conflict spark. The module weighs that concerted upward push against any downward pull from an unsold glut or a fearful contraction (`deflation`, on by default). When both are 0 and no gap between past concerted rises and wages remains, this module does nothing.

1. **Upward push versus downward pull.** A firm that sets its price with the whole of its industry has an upward concerted push of 10 per cent times the intensity (after any suspension by an eruption), damped linearly above 10 per cent unemployment (`excessive_at`) by 10 points per point of excess unemployment (`excessive_damp`, reaching half strength at 15 per cent unemployment and zero at 20 per cent). Downward pull comes from two sources: unsold goods above a 1.5 per cent frictional floor (`glut_floor`), multiplied by 0.5 (`glut_fall`) and muted by `in_concert` unless `power_fear` or an eruption has loosened pricing grip, plus employment contraction multiplied by 0.5 (`slump_fall`) times `power_fear` (from the fear module, as capitalized power approaches its ceiling). When the upward push is at least as large, their difference is the year's rise in concert (`inflation_push`), so a conflict spark can avert deflation as in 2002–2003. When the downward pull exceeds the push, concerted prices fall by the difference (`deflation`), capped at 10 per cent (`max_fall`).
2. **Wages win part of a rise right away, resist nominal cuts in deflation, and catch up on earlier rises.** In inflation, wages win 50 per cent of the rise in concert at usual unemployment with no resistance; resistance (or organised labour's strength) raises that part toward 100 per cent, and unemployment above 5 per cent lowers it by 2 points per point of unemployment. In deflation, downward nominal wage stickiness limits the same-year nominal wage drop to 35 per cent (`deflation_wage_part`) of the price fall at zero resistance and usual unemployment (lowered by resistance and raised by half the unemployment slack; in Grigsby, Hurst and Yildirmaz 2021 only 2 to 6 per cent of job-stayers take nominal base-pay cuts). Each year wages also recover 65 per cent (`wage_catch_up`) of any remaining gap left by earlier inflation.
3. **Each firm sets its price from the wage change and its concert** (`by_concert`, on by default). Each firm passes on this year's wage change. In inflation it adds `concert` of the gap above same-year wages; in deflation it loses `concert` of the gap by which concerted prices fall further than wages, and it absorbs 65 per cent of how far its own past inflationary rises still stand ahead of wages (`ahead of wages`). So a firm alone keeps its markup unchanged under this rule, while a firm in concert gains when inflation starts or speeds up, gives back that gain during disinflation, and suffers differential markup loss during outright deflation. No firm moves because of its rank.
4. **Each firm's markup and nominal debt burden adjust.** Where wages outrun a firm's price change (in disinflation or deflation), `squeeze` in `core.py` takes the fall out of its margin without letting markups cross zero. Because `wage` and nominal prices fall in deflation while existing corporate, household and public debts stay fixed in money on the books of the failure, household debt and debt modules, deflation raises corporate interest shares, payment shortfalls, bank lending cuts and closures without a separate rule.
5. **Every hiring rate is cut** by 6 points times the stagflation intensity. The green-field module applies the cut next year.
6. **Capitalization risk rises across all firms and faster in concert, then subsides in disinflation.** Each year 15 per cent (`calm_risk`) of any inflation risk accumulated above 1 on a firm (`stagflation risk`) subsides, and active inflation then multiplies that mark by `1 + (general_risk + risk_rise × concert) × inflation_push` (`general_risk` 2.5, `risk_rise` 4.0). Above roughly 4 per cent concerted inflation, risk compounds faster than nominal earnings grow, lowering real capitalization, the power index and capitalization against equipment, and in prolonged bouts outweighing the bounded markup lead of firms in concert. When inflation slows or stops, the accumulated inflation risk unwinds over the following decade. In outright deflation, risk rises by 1.0 (`deflation_risk`) times the price fall times each firm's concert as rulers' confidence fizzles.

**An example.** In year 1 of a bout the intensity is 0.5, with no glut or contraction, so the rise in concert is 5 per cent. Unemployment is 7 per cent and popular resistance is 0.2. No earlier wage gap stands.

- Wages win `0.50 + 0.50 × 0.2 − 2 × 0.02 = 56` per cent of the 5 per cent rise in the same year, so the wage rises 2.8 per cent. A gap of `1.05 ÷ 1.028 − 1 = 2.14` per cent remains behind the rise in concert.
- A firm alone with a negligible share of its industry passes on the 2.8 per cent wage rise. Its markup of 0.10 stays 0.10.
- A member of a body that holds its whole industry (`concert` 1) raises its price 5 per cent. Its markup rises from 0.20 to `1.20 × 1.05 ÷ 1.028 − 1 = 0.226`. A member of a body that holds half its industry (`concert` 0.5) ends at `1.20 × (1.05 ÷ 1.028)^0.5 − 1 = 0.213`.
- In year 2, suppose the intensity drops to 0 with no glut. Wages recover 65 per cent of the remaining gap (about 1.39 per cent). The firm alone raises its price 1.39 per cent and stays at a markup of 0.10. The firm with `concert` 1 absorbs that 1.39 per cent wage catch-up out of its margin, falling to `0.209` and returning to 0.20 once catch-up finishes.
- Suppose instead that after catch-up has finished, unsold goods reach 11.5 per cent (`0.10` above `glut_floor`) with `power_fear` at 1.0, `intensity` at 0, unemployment at 5 per cent and resistance at 0. Concerted prices fall `0.5 × 0.10 = 5` per cent, nominal wages fall `0.35 × 5 = 1.75` per cent, the firm alone cuts its price 1.75 per cent and stays at 0.10, and a concerted firm at markup 0.25 drops to `1.25 × 0.95 ÷ 0.9825 − 1 = 0.209` while its risk rises 5 per cent and its nominal sales shrink against its fixed nominal debt.

The price level that the model reports is the average of all firms' prices, weighted by employees. No module sets it.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `max_rise` | 0.10 | The yearly price rise, at full intensity, of a firm that sets its price with its whole industry | No source |
| `by_concert` | on | Each firm passes on the wage change and gets the part of the remaining concerted move that matches its concert. Off: the older `small_part` rule runs instead. | Chapter 14 ("Regimes of differential accumulation") and chapter 16 ("Small and large firms"); proportional scaling by concert is this model's own choice |
| `wage_catch_up` | 0.65 | Part of the remaining gap between earlier rises in concert and wages that wages recover in each following year | Grigsby, Hurst and Yildirmaz, "Aggregate Nominal Wage Adjustments: New Evidence from Administrative Payroll Data" (*American Economic Review*, 2021): about 65 per cent of US job-stayers receive a base-pay adjustment within a year (checked against BLS `AHETPI` and CPI, 1966 to 2019: 0.47 same year, 0.54 of the remaining gap each year after) |
| `deflation` | on | Allow nominal prices and wages to fall when an unsold glut or an asymptotic-fear contraction exceeds concerted inflation | Chapter 16 ("The imperative of crisis") and chapter 17 (January 2009 postscript); Bichler and Nitzan (2004, section 9; 2006; 2015) |
| `max_fall` | 0.10 | Cap on the yearly concerted price fall in deflation | BEA NIPA GDP implicit price deflator (`A191RD`) and BLS CPI (`CPIAUCNS`): peak single-year US deflation was 10.3 to 11.7 per cent in 1921 and 1931–1932 |
| `glut_fall` | 0.5 | Downward price pull per unit of unsold share above `glut_floor` | This model's own choice; gives 0.4 to 2.3 per cent deflation in 2 to 5 per cent gluts (compare 1938, 1939, 1949 and 2009) and 8 to 10 per cent in 15 to 20 per cent depressions |
| `glut_floor` | 0.015 | Frictional unsold share absorbed in real margins before nominal deflation begins | This model's own choice |
| `slump_fall` | 0.5 | Downward price pull per unit of employment contraction multiplied by `power_fear` | This model's own choice |
| `deflation_wage_part` | 0.35 | Baseline share of a deflationary price fall passed into nominal wages in the same year at zero resistance and usual unemployment | Downward nominal wage stickiness: Grigsby, Hurst and Yildirmaz (2021) find nominal base-pay cuts for only 2 to 6 per cent of job-stayers, so average nominal wages absorb roughly a third of price drops via bonuses, turnover and new hires |
| `deflation_risk` | 1.0 | Rise in firm risk per unit of deflationary price fall, scaled by concert | This model's own choice, from the postscript ("the rulers' confidence fizzles") |
| `wage_part` | 0.5 | The part of this year's rise in concert that wages obtain in the same year with no resistance and usual unemployment | No source in the book; close to the 0.47 same-year pass-through in BLS `AHETPI` and CPI, 1966 to 2019 |
| `slack` | 2.0 | The fall in the same-year wage part (and twice the rise in the deflation wage drop) for each point of unemployment above usual | No source |
| `usual_unemployment` | 0.05 | The usual level of unemployment | No source |
| `crisis` | 0.06 | The cut in every hiring rate at full intensity | No source |
| `general_risk` | 2.5 | Economy-wide rise in firm risk per unit of `inflation_push` (`0` switches economy-wide inflation risk off) | Chapter 16 ("The politics of inflation": inflation alters the price architecture across society) and chapter 10 (Figure 10.4); together with `risk_rise` and `calm_risk`, matches the 2.1 to 2.5 times rise of the US S&P 500 earnings yield from 1965 to 1979–1981 (`sources/bn_archives/casp_model_2016.xlsx`) |
| `risk_rise` | 4.0 | Extra rise in the risk of a firm that acts with its whole industry, per unit of `inflation_push`; a firm with less concert, in proportion | Chapter 16 ("Capitalization risk"); in US data (`data/dominant_capital.csv`, 1977 to 1981), top-100 differential net profit rose 68 per cent while top-100 differential capitalization rose less than 3 per cent across 0.41 log points of consumer price inflation |
| `calm_risk` | 0.15 | Yearly share of accumulated inflation risk above 1 (`stagflation risk`) that subsides as price stability returns (`0` keeps inflation risk steps permanent) | Post-1982 US disinflation (`sources/bn_archives/casp_model_2016.xlsx`): earnings yields unwound from 12 to 13.6 per cent in 1979–1982 back to 6.5 per cent by 1990 (half-life about 4.3 years) |
| `excessive_at` | 0.10 | Unemployment beyond which excessive sabotage damps concerted price rises | Bichler and Nitzan, "Nonlinearities of the Sabotage-Redistribution Process" (2014): separates postwar strategic sabotage (below 10 per cent, where 1982's 9.7 per cent peak broke the 1970s inflation) from Depression-level slack |
| `excessive_damp` | 10.0 | Fall in concerted price push per unit of unemployment above `excessive_at` (reaches zero at 20 per cent unemployment; `0` switches damping off) | BLS consumer price index (`CPIAUCNS`, 1913 to 2025): sustained concerted inflation never persisted above 10 per cent US unemployment (1931 to 1940 had near-zero inflation or deflation); linear fade to 20 per cent is this model's own choice |
| `small_part` | 0.6 | With `by_concert` off: the part of the rise in concert that a firm alone obtains at the start of a period | No source |
| `catch_up` | 0.03 | With `by_concert` off: how much `small_part` grows for each year a period of stagflation lasts | No source |

### What it reads from other modules and what it gives them

It reads:

- `stagflation_intensity`, from the regime module
- `resistance`, from the resistance module
- `unemployment`, from the core

It publishes:

- `crisis`, the cut in hiring, read by the green-field module
- `inflation_push`, the rise in concert, read by the resistance module
- `deflation`, the price fall in concert during deflation

It sets the wage. It owns a part of each firm's markup called the stagflation lead (see "How modules share a quantity") and, with `wage_catch_up` above 0, the per-firm attribute `ahead of wages`.

It also reads, from other modules, `conflict_spark`, `eruption_stops_price_rises`, `eruption_frees_markups`, `in_concert`, `unsold`, `power_fear`, `labour_strength` and `split_from`.

### What it changes in the default run

In the default run from 30,000 firms over 60 years, seeds 0 to 5, with the price leaders module's `lead` and `hold` at 0:
- with `by_concert` off, `small_part` at 1 and `wage_catch_up` at 0 (every firm gets the same price rise, so inflation gives concerted firms no differential markup gain), differential capitalization in the last year averages 179 (95 to 210), and unemployment over the last 20 years averages 6.6 per cent (3.7 to 12.3 per cent)
- with `by_concert` on and `wage_catch_up` at 0.65, differential capitalization in the last year averages 210 (186 to 225), and unemployment over the last 20 years averages 6.2 per cent (5.3 to 7.2 per cent)

### What is known to be wrong or untested

- **Stagflation raises capitalization, where the book says it threatens it.** In the model a period of stagflation raises earnings and capitalization across the whole economy. The book says inflation is a hazard because risk rises with it. Here the rise in risk does not outweigh the rise in earnings.
- **The timing of periods of stagflation and deflation is sensitive.** A small change early in a run can move one by several years. Two runs compared in a single year can differ widely for that reason alone.
- **Deflation cannot re-found the social order.** In the postscript, earnest deflation could either weaken dominant capital to the point of losing control over its mode of power or provoke a thorough creordering as in the 1930s. Here deflation compresses concerted markups, raises risk and inflates real debt burdens within the existing rules.
- **A cost other than the wage is not allowed for.** Some modules give a firm such a cost. It rises or falls with the wage and not with the firm's price, so that firm's price moves by slightly more or less than step 3 intended.

What should happen: while inflation starts or speeds up, firms that act together gain on firms alone and owners gain on wage earners. While inflation continues at a steady rate, wages catch up to that rate and markups plateau. When inflation slows or stops, wages and small firms finish catching up, so firms in concert give back their gain and trail firms alone. Where labour is strong enough that wages match the rise in concert in the same year, no firm gains from inflation.

---

## 7. Merger slump

Name in the model: `regime`

This module runs in the basic set. In a full run Price consensus (module 15) takes its place. To run this module in its place, add `--with regime` to the command.

### What it is about

This module decides when the top-100 firms turn to raising prices. The book says large firms would rather grow by buying other firms, and fall back on price rises when buying dries up. The module watches the volume of mergers. When buying has fallen below what the large firms have become used to, it turns the intensity of stagflation up. When buying recovers, it turns the intensity down. It never switches mergers off.

The book calls the two routes regimes. In a breadth regime the largest firms grow by buying other firms. In a depth regime they grow by raising prices, which comes with unemployment. The module is named `regime` because it decides which regime the largest firms lean towards.

### What the theory says

Chapter 12, "The differential underpinnings of universal sabotage". Chapter 14, "It's all relative" and Propositions 1, 2 and 8. Chapter 15, the note to "Differential advantage" on how mergers bear on depth. Chapter 16, "The imperative of crisis", "The stagflation norm", "The politics of inflation" and "Stop-gap". Chapter 17, "Amalgamation versus stagflation", "The pattern of conflict", "A new type of cycle", "Out of bounds" and the postscript.

- "The primal drive of modern business enterprise is not to meet but to beat the average."
- For dominant capital, mergers are "the path of least resistance".
- When merger stalls, "dominant capital, seeing its differential accumulation undermined, moves reluctantly toward relying on inflationary redistribution".
- "Temporary declines in mergers and acquisitions typically were 'compensated' for by sharp increases in stagflation; and when amalgamation resumed, with dominant capital breaking through its existing envelope and into a broader universe, stagflation promptly abated" (chapter 17).
- The two exclude each other, because "the power processes that support one type of differential accumulation tend to undermine the other". In the United States their correlation went from "a positive 0.06 in 1927 (virtually no correlation) to a negative 0.95 in 2007".
- This is not a law: "there is nothing automatic or equilibrating about them". If the grip of dominant capital loosens, "so will differential accumulation and its cycles of breadth and depth".
- On acting together: "Consolidation makes it easier for firms to collude", but "that facilitation doesn't imply that collusion and fusion will actually take place" (chapter 15). Crises "enable a consensus to emerge within dominant capital that inflation can be used with relative impunity" (chapter 16).
- Growth works against it "by undermining the ability to coordinate and exercise organized power" (chapter 16).
- When people resist inflation, "the ruling class itself starts to bicker over the spoils of the process, over how to manage it and over whether or not to terminate it" (chapter 16).

The book describes this conduct and gives no rule. The whole rule below is this model's own.

### What the module does each year

1. **It works out cohesion,** a number between 0 and 1 that says how far firms can act together. It starts from the employees' average concert, which the sabotage module publishes (`in_concert`): for each industry, the Herfindahl-Hirschman index with each body that firms join and pay for counted as one seller, averaged over industries by employees. It rises as bodies form and firms merge, and falls as they break up. No count of firms enters it. Unemployment changes it by 20 per cent of itself for each point away from 5 per cent: it rises above 5 per cent and falls below, to 0 when nobody is out of work. Popular resistance lowers it in proportion: at full resistance cohesion is 0.
2. **It compares recent mergers with the longer past.** It takes the average merger volume of the last 5 years and of the last 20 years.
3. **It moves the intensity of stagflation.** If the 5-year average is below the 20-year average, the intensity rises by 0.15. Otherwise it falls by 0.10.
4. **Cohesion caps the intensity.** The intensity cannot be above 4 times cohesion, or above 1, or below 0. Without the ability to act together there are no price rises in concert.

For the first 20 years of a run the module has too little past to compare, and the intensity stays at 0.

**An example.** The employees' average concert is 0.20. Unemployment is 7 per cent and popular resistance is 0.3. Cohesion is 0.20 × (1 + 20 × 0.02) × (1 − 0.3) = 0.196. Over the last 5 years mergers took 0.4 per cent of employees a year, against 0.9 per cent over the last 20. So the intensity rises from 0.30 to 0.45. The cap is 4 × 0.196 = 0.78, so it does not bind.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `recent_years` | 5 | The years over which recent mergers are measured | No source |
| `past_years` | 20 | The years that set the level of mergers the top 100 are used to | No source |
| `rise_per_year` | 0.15 | How much the intensity rises in a year when recent mergers fall short | No source |
| `fall_per_year` | 0.10 | How much the intensity falls in a year when they do not | No source |
| `limit_per_cohesion` | 4.0 | The intensity cannot be more than this many times cohesion (step 4) | No source |
| `cohesion_from_unemployment` | 20.0 | The rise in cohesion for each unit of unemployment above usual | No source |
| `usual_unemployment` | 0.05 | The usual level of unemployment | No source |

### What it reads from other modules and what it gives them

It reads:

- `merger_volume`, from the mergers module
- `unemployment`, from the core, and `in_concert`, from the sabotage module
- `resistance`, from the resistance module

It publishes:

- `stagflation_intensity`, read by the stagflation module
- `cohesion`, read by several modules, among them the redistribution module (module 44), where it weakens the law

When the proletarianization module is on, it also reads `breadth_cohesion`.

Any module that publishes these two numbers can take this module's place. Three versions in module 15 do so, and one of them runs by default.

### What it changes in the default run

It does not run by default. These are the changes when it runs in place of `regime_consensus` (`--with regime`):

- differential capitalization in the last year 94 against 162
- firms at the end 31,338 against 38,717
- firms that close in a year 5.4 per cent against 1.6 per cent
- capitalist share of income 13.3 per cent against 12.2 per cent
- average markup 0.159 against 0.140
- markup of the top 100 0.275 against 0.230
- top 100's share of employees 14 per cent against 22 per cent
- largest 1 per cent's share of employees 18 per cent against 27 per cent
- largest 1 per cent's share of capitalization 38 per cent against 48 per cent
- breadth 42 against 85
- differential risk 0.91 against 0.87
- differential hype 1.17 against 1.09
- inflation 0.98 per cent a year against 0.12 per cent a year
- employees bought each year 0.94 per cent against 1.08 per cent
- years of stagflation 27 against 13
- what firms keep of owners' income 27 per cent against 25 per cent
- what the government borrows of owners' income -9 per cent against 1 per cent
- openness of the national boundary 0.12 against 0.25
- popular resistance 0.21 against 0.18

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Mergers and stagflation move in opposite directions across all four regime versions, though less tightly than the book's `−0.95` US figure for 2007.** Over 60 years from 30,000 firms (seeds 0 to 5), the five-year smoothed correlation between `merger_volume` and `stagflation_intensity` averages `−0.65` (`−0.33` to `−0.82`) with this module, `−0.52` with `regime_consensus`, `−0.58` with `regime_targets` and `−0.49` with `regime_ahead`, and boundary openings actively turn down ongoing stagflation bouts across all four versions.
- **The rule looks back over fixed numbers of years.** A fixed window gives an echo when an old value drops out of it. Periods of stagflation come about every 22 years in runs. A test with a version that has no fixed memory still gave them every 22 to 24 years, so that rhythm does not come from the window.
- **One intensity for all of dominant capital** leaves out the rival groups inside it. The coalitions module adds them.
- **The form of the cohesion rule has no source.** The book gives the direction of each effect: consolidation makes collusion easier, slack lets a consensus form, and resistance sets the rulers bickering. How large each effect is, and that they multiply, is this model's own. So is the 4 in step 4, a limit on the intensity that no source gives.
- **Cohesion is one number for all firms.** It comes from the bodies firms join and pay for, and not from the count of 100. But every body then shares one cohesion, and how far it raises prices together is one intensity for the whole economy. The book says consolidation only makes collusion easier, and does not make it happen; the bodies are one process that makes it happen, and #93 asks for more.
- **Every quotation in this section matches the book.** No rule here goes against the book. The comparison of the last 5 years of mergers with the last 20 is this model's own reading of "temporary declines in mergers and acquisitions".

What should happen: mergers first, then a stall, then stagflation, then mergers again when a boundary opens. The pattern should be loose while the top 100 are small and tighter as they grow. If resistance takes cohesion low enough, the module cannot raise the intensity, and dominant capital has no route left. The model must be able to show that outcome, and it does not correct it.

---

## 8. Resistance

Name in the model: `resistance`

### What it is about

People push back. This module keeps two numbers for the whole society, each between 0 and 1. The first is popular resistance: anger at rising prices, at unemployment and at the size of the largest firms. Think of strikes and protests in a year of 10 per cent inflation. The second is roadblocks: the obstacles that mergers run into, such as competition law, courts and institutions that cannot change quickly. Other modules read the two numbers and are held back by them.

### What the theory says

Chapter 11, "Risk and power" and "The degree of confidence". Chapter 14, "Creating order". Chapter 15, "Three transformations". Chapter 16, "The politics of inflation". Chapter 17, "Out of bounds" and postscript.

- "Power means the ability to impose order, and imposition presupposes resistance."
- The struggle over earnings "invites resistance; and resistance breeds volatility and uncertainty". That is why earnings and risk are tied together.
- The population is "impartial to breadth" and "almost always hostile to depth". Under inflation it "starts to resist and fight back", and the supremacy of capital can be "called into question".
- Merger meets resistance of another kind: "roadblocks, contradictions and counter-forces".
- The patterns of accumulation hold only while the rulers stay convinced that "those whom they command cannot resist". That conviction "can crumble".

The book treats resistance as something people do. It quotes Nicholas Georgescu-Roegen: "no analytical model can deal with the emergence of novelty". Two numbers for a whole society is the largest simplification in the model, and every rate below is this model's own choice.

### What the module does each year

1. **Popular resistance rises** with four things: the rise in concert that the stagflation module published (0.6 for each unit), any yearly fall in the share of wages that working households keep after net taxes, transfers and household interest (`from_income_loss`, 0.6 for each unit below the prior year's share and below 1; Nitzan and Bichler, *The Global Political Economy of Israel*, 2002; Di Muzio and Robbins, *Debt as Power*, 2016; Ponticelli and Voth, *Journal of Comparative Economics*, 2020), unemployment above 5 per cent (0.5 for each unit), and the employees' average concert that the sabotage module publishes (`in_concert`, 0.02 for each unit).
2. **Popular resistance fades** by 8 per cent of its level each year.
3. **Roadblocks rise** with the year's merger volume (3 for each unit) and fade by 8 per cent of their level each year.
4. **Both numbers are kept between 0 and 1.**
5. **If popular resistance rose, the risk of each firm rises** by half of the rise times its concert: the part of its industry with which it sets its price (sabotage module, step 7). Resistance falls on the firms that act together, as the book says the population demands "to rein in the leading corporations" (chapter 16, "The politics of inflation"), and not on firms by rank.

**An example.** Popular resistance stands at 0.20. The rise in concert is 5 per cent, unemployment is 8 per cent and the employees' average concert is a quarter. Resistance rises by 0.6 × 0.05 + 0.5 × 0.03 + 0.02 × 0.25 = 0.05 and fades by 0.08 × 0.20 = 0.016. It ends at 0.234, and the risk of a firm that acts with its whole industry rises by 1.7 per cent, of a firm that acts with half of it by 0.85 per cent. Roadblocks stand at 0.10 and the merger volume is 1 per cent. They rise by 0.03 and fade by 0.008, and end at 0.122.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `from_inflation` | 0.6 | The rise in popular resistance for each unit of the yearly rise in concert | No source |
| `from_income_loss` | 0.6 | The rise in popular resistance for each unit yearly fall in the part of wages kept after net taxes, transfers and household interest (`L.kept_wage_share()`). 0 switches it off. | Matched to `from_inflation`, as a 1-point loss of net wages cuts real purchasing power by the same amount as a 1-point rise in prices; steady tax levels add nothing (Ponticelli and Voth, "Austerity and Anarchy", *Journal of Comparative Economics*, 2020) |
| `from_unemployment` | 0.5 | The rise for each unit of unemployment above usual | No source |
| `from_power` | 0.02 | The rise for each unit of the employees' average concert | No source |
| `from_mergers` | 3.0 | The rise in roadblocks for each unit of merger volume | No source |
| `usual_unemployment` | 0.05 | The usual level of unemployment | No source |
| `fade` | 0.08 | The part of each level that fades each year | No source |
| `risk` | 0.5 | The rise in the risk of a firm that acts with its whole industry for each unit rise in popular resistance; a firm with less concert, in proportion | No source |
| `start` | 0.0 | Popular resistance in the first year | No source |

### What it reads from other modules and what it gives them

It reads:

- `inflation_push`, from the stagflation module
- `merger_volume`, from the mergers module
- `unemployment`, from the core, and `in_concert`, from the sabotage module

It publishes two numbers.

| Number | Who reads it | What it does there |
|---|---|---|
| `resistance` (popular resistance) | Sabotage | Weakens dominant capital's hold on its target markup. Without the labour module, it also raises the unemployment at which wages keep pace with prices |
| | Stagflation | Raises the part of each price rise that wages obtain, only when the labour module is off. With it on, as by default, the strength of labour takes its place |
| | Choosing between buying firms and raising prices (module 7, and module 15, which runs by default) | Lowers cohesion. In module 15 it also lowers the intensity of stagflation, and with slack sets how far people cannot resist |
| | Counter-cyclical government spending (module 43) | Presses government agencies to buy from firms when unemployment exceeds 5 per cent |
| | Redistribution (module 44) | Wins a law that taxes firms' earnings and pays wage earners, and slows owners in weakening it |
| | Policy rate (module 22) | Brings about the change of policy once it passes a level |
| | Risk shaping (20) and protections (23) | Limits what government agencies grant, and weakens enforcement |
| | Public debt (21) and privatisation (24) | Narrows the top 100's tax advantage, and slows their takeover of public services |
| | Barriers (25) | Adds to the counter-force that raises barriers |
| | Proletarianization, eruptions, energy and costs shifted onto others | Stalls the drawing in of new workers; sets when an eruption can start; raises the energy that command takes; limits the burdens firms can shift and returns some of them |
| `roadblocks` | Mergers, the second country (35) and cross-border ownership (36) | Cuts how much each buyer seeks |
| | Opening boundaries (module 9) and merger boundaries (module 14) | Keeps boundaries shut, and closes open boundaries when roadblocks outweigh the push |
| | Barriers (25) | Adds to the counter-force that raises barriers |

It also reads, from other modules, `protection_anger`, `energy_grievance` and `externalisation_grievance` (each adds to popular resistance), `repression`, `eruption_stays_force` and `household_debt_placation` (each wears it down) and `sovereign_relief` (wears roadblocks down).

Any module that publishes these two numbers can take this module's place.

### What it changes in the default run

It cannot be left out. The policy rate module (module 22) reads its `resistance`.

Its own figures, averaged over the last 20 years and the six seeds: popular resistance 0.179; roadblocks to mergers 0.347.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Two numbers describe everything people do.** The module cannot say who resists, how, or what new form the resistance takes.
- **Wage earners' losses to tax and interest do not feed resistance.** Some modules make wage earners pay tax and interest. The core publishes what they lose, and this module does not read it.
- **Popular resistance rises with how far firms act together, which the book does not support.** Step 1 adds 0.02 for each unit of the employees' average concert (`from_power`). The book says the population is "impartial to breadth", and that few find reason to resist consolidation "let alone to do so politically" (chapter 16, "The politics of inflation"). In the book the population demands "to rein in the leading corporations" when inflation hits it.
- **Unemployment raises resistance, while the book says crises also weaken it.** The population is "almost always hostile to depth", and depth comes with unemployment, so anger rises with it. But the book also says crises "undermine the ability of most people to resist price increases" (chapter 16, "The stagflation norm"). Here unemployment only adds to resistance. Module 15 takes the weakening into account in its own rule, through slack.
- **The other rules follow the book.** Resistance rises with inflation and raises dominant capital's risk (chapter 11, "Risk and power"; chapter 16, "Capitalization risk" and "The politics of inflation"). Roadblocks rise with mergers (chapter 15, "Three transformations"). Every quotation in this section matches the book. The sizes are this model's own.

The module needs two levels. With a single level, anger at inflation keeps every boundary shut, which contradicts the book's statement that the population is "impartial to breadth".

What should happen: resistance is what ends a period of stagflation and what makes each wave of mergers run into obstacles. Where labour starts strong, stagflation gives dominant capital less, as the book says of Germany and France. If resistance stays high for long enough, cohesion falls, both routes fail and differential capitalization falls. The model reports this and does not correct it.

---

## 9. Opening the boundaries around a sector or a country

Name in the model: `envelope`

This module runs in the basic set. In a full run module 14 (`boundary_contest`) takes its place. To run this module instead, add `--with envelope` to the command.

### What it is about

This module opens and closes the two boundaries that limit what a top-100 firm can buy. A brewer that has bought every brewery in its region presses for the right to buy in the next region, and then abroad. The module lets a boundary give way when the large firms already own most of what they can reach, and lets roadblocks hold it shut. Nobody tells the model when a boundary opens.

### What the theory says

Chapter 14, Proposition 5 and "Historical paths". Chapter 15, "Differential advantage" with its footnote, "Three transformations", "Breaking the envelope" and "Foreign investment and differential accumulation".

- Dominant capital opens its own boundaries: "to take advantage of this broader pool, dominant capital has to break through its original 'envelope'".
- Merger "creorders the very conditions on which it is based", and mergers "create a strong drive toward 'jurisdictional integration'".
- A footnote criticises studies that treat changes such as deregulation "as external societal 'shocks' to which business 'responds' with amalgamation".
- Barriers are also raised. The book's examples include the Glass-Steagall Act of 1933 and the break-up of the Japanese holding groups after the war.
- Without the globalization of ownership, "dominant capital cannot break its national envelope; and if it cannot go global, its differential breadth is bound to collapse".

The book says who opens the boundaries and why. It gives no rule for when. The whole rule below is this model's own.

### What the module does each year

1. **It works out the pressure on the boundaries.** Pressure is the part of dominant capital's reach that top-100 firms already hold. The mergers module publishes the part that is still free, and pressure is one minus that.
2. **It sets pressure against roadblocks.** The net pressure is the pressure, less one half, less the level of roadblocks.
3. **If the net pressure is above zero, a boundary opens.** Its openness rises by one fifth of the net pressure. The sector boundary opens first. The national boundary starts to open only when the sector boundary is fully open.
4. **If roadblocks exceed pressure by more than 0.3, a boundary closes.** Its openness falls by one fifth of the excess over 0.3. The national boundary closes first, then the sector boundary.
5. **Otherwise nothing moves.**

**An example.** Top-100 firms already hold 80 per cent of what they can reach, so pressure is 0.8. Roadblocks stand at 0.1. The net pressure is 0.8 − 0.5 − 0.1 = 0.2. The sector boundary's openness rises by 0.04, say from 0.30 to 0.34. Next year each buyer can reach 34 per cent of the free firms in the rest of its sector.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `threshold` | 0.5 | How much of its reach dominant capital must hold before a boundary starts to give | No source |
| `speed` | 0.2 | How far a boundary moves in a year for each unit of net pressure | No source |
| `close_margin` | 0.3 | How far roadblocks must exceed pressure before a boundary closes | No source |

The order of the boundaries, sector first and then nation, is fixed in the code. It follows the book: mergers break through "their successive social 'envelopes' — from the industry, to the sector, to the nation-state, to the world as a whole" (chapter 15, "Breaking the envelope").

### What it reads from other modules and what it gives them

It reads `pool_open` from the mergers module and `roadblocks` from the resistance module.

It sets the openness of the sector boundary and the national boundary, which the mergers module uses. It publishes `pressure`.

This module and the boundary contest module (module 14) do the same job. The boundary contest runs by default.

### What it changes in the default run

It does not run by default. These are the changes when it runs in place of `boundary_contest` (`--with envelope`):

- unemployment over the last 20 years 5.0 per cent against 4.7 per cent
- differential capitalization in the last year 196 against 162
- firms at the end 42,898 against 38,717
- capitalist share of income 12.9 per cent against 12.2 per cent
- average markup 0.147 against 0.140
- markup of the top 100 0.252 against 0.230
- top 100's share of employees 23 per cent against 22 per cent
- largest 1 per cent's share of employees 28 per cent against 27 per cent
- largest 1 per cent's share of capitalization 52 per cent against 48 per cent
- breadth 100 against 85
- employees bought each year 0.75 per cent against 1.08 per cent
- years of stagflation 19 against 13
- what firms keep of owners' income 24 per cent against 25 per cent
- openness of the national boundary 0.00 against 0.25

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **It cannot say what form an opening took.** The module can say that a boundary gave way and when. It cannot say whether the opening was a trust, a conglomerate or the sale of state assets.
- **There is nothing beyond the nation.** The book's widest "envelope" is the world. This module has one economy. The second country module (module 35), which runs by default, adds a second.
- **Opening a boundary has not been seen to end a period of stagflation,** as the book says it should. This was looked for in tests with the three versions of module 7 in module 15.
- **Pressure is measured on the top 100.** It is the part of their reach that the 100 largest firms hold, so the count of 100 decides when a boundary gives. The book measures dominant capital this way after the fact.
- **The book supports who opens a boundary and why, and the order.** It gives no threshold, speed or margin, and no rule that roadblocks close a boundary. Its examples of barriers raised again, such as the Glass-Steagall Act, are events, not a rule. Every quotation in this section matches the book.

What should happen: a wave of mergers ends when the firms inside the open boundaries are bought up, stagflation follows while pressure builds, and a new wave starts when the boundary gives way. Where roadblocks are strong, a boundary should stay shut for a long time or close again, as the book describes for the 1930s.

---

## 10. Firms that fail

Name in the model: `failure`

### What it is about

This module keeps each firm's debt and closes firms whose lenders stop lending to them. Think of a small printing shop that borrowed 70,500 when its sales were 100,000 a year, at 7.8 per cent. It owes 5,500 in interest a year, whatever it sells. When its earnings fall and it cannot pay, its lenders lend it the difference and wait. If the shop comes to owe more than it is worth and stays that way for three years, they refuse to lend more. The shop closes, and its employees are out of work until another firm hires them. A firm among the 100 largest is not closed: its lenders write its debt down.

Owners can also shut a firm down. If the shop's return to its owners falls short of the normal rate of return, and of the return of all firms together, in each of five years in a row, its owners close it, whatever its size or debt.

### What the theory says

Chapter 12, "Is free competition free of power?" and "The maturity of capitalism". Chapter 9, "Capitalization: a brief anthropology". Chapter 13, "The mega-machine resurrected: capital". The book says almost nothing about small firms failing, so two studies are used as well.

- "The number of firms in operation" is "bounded not by the state of industrial arts, but by what can be sold at a 'reasonable' profit."
- Debt is "a promise of return". "Economic fluctuations affect profit more than interest", though "in the longer haul, interest payments are much more flexible." So a firm owes what it promised when it borrowed, and what it owes follows its sales only as its debts fall due.
- Bernoulli, quoted in chapter 9: a man "pressed by creditors" can own "less than nothing". The module sets what a firm owes against what owners think it is worth.
- Joseph Baines and Sandy Brian Hager, "The Great Debt Divergence" (2021), measure United States listed firms in 2019. Interest was 5.92 per cent of sales for the smaller half of firms, 3.48 for the next four tenths and 1.90 for the largest tenth, and "Large firms see their cost of borrowing fall to 3.9 per cent, medium-size firms to 5.1 per cent, and small firms to 7.8 per cent." The smaller half had "consistently negative profit margins" for decades.
- Ryan Banerjee and Boris Hofmann, "The rise of zombie firms" (BIS Quarterly Review, 2018), a study from outside the theory's tradition that Baines and Hager cite. They count a listed firm outside finance as kept alive by its lenders if it is at least 10 years old and has earned less than its interest for at least three years in a row. In 14 rich countries such firms rose from about 2 per cent of these firms in the late 1980s to about 12 per cent in 2016. Of these, 60 per cent in the late 1980s and 85 per cent in 2016 were still in that state a year later. The authors give two causes: lower interest rates, which they measure, and banks in poor health, which "have incentives to roll over loans to non-viable firms rather than writing them off", which they take from earlier studies. In terms of power: whether a firm that cannot pay goes on is its lenders' choice.
- Large organizations "are usually able to resurrect themselves through merger, restructuring and the securitization of debt".
- Owners make production conditional on the normal rate of return: "in the long-run, have your company produce only if you expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12, "Is free competition free of power?"). They limit industry "by making industrial activity conditional on earning a normal rate of return" (chapter 12, "In sum").
- There are "two rates of return: (1) a normal rate of return that all capitalists believe they deserve; and (2) a differential rate of return that capitalists seek over and above the normal" (chapter 12, "Taking stock and looking ahead"). "The primal drive of modern business enterprise is not to meet but to beat the average" (chapter 12, "The differential underpinnings of universal sabotage").

The literature gives no rule for when lenders stop lending, or for how long owners wait. Those rules are this model's own.

### What the module does each year

1. **In the first year it gives every firm a debt.** A firm owes interest in proportion to its sales: 5.92 for each 100 of sales if it is in the smaller half of firms, 1.90 if it is in the largest tenth and 3.48 in between. One number scales all firms so that together they owe the part of owners' income that the debt module gives for the first year. A firm's debt is its interest divided by its rate. A firm in between borrows at the normal rate of return. A small firm borrows at 7.8 for each 5.1 that it pays, and a large firm at 3.9. The size of a firm is its sales counted in wages, and the sizes that divide the three groups are kept from the first year.
2. **Each year one part in 7.5 of every debt falls due** (`term`, 7.5 years). Half of a debt then falls due within about 5 years. With `purpose_borrowing` on, lenders roll over what falls due, at the rate of the year for a firm of that size, up to the smaller of what the firm already owes and the debt for each unit of sales that a firm of that size had in the first year (times the lender's cut, step 13). A firm does not borrow more merely because its sales grew; its debt grows only when it borrows for equipment, for a price it could not pay, for a sales loss beyond its earnings, or for interest and principal it cannot pay (step 3). A firm whose sales fell, or whose lender cut back, repays in cash the part of the maturing debt that lenders do not roll over. With `purpose_borrowing` off, a firm whose sales grew borrows up to the first-year ratio to sales. The rest of every debt keeps the rate at which it was lent.
3. **A firm that cannot pay is covered by its owners and its lenders.** If a firm makes an operating loss (from lagging behind its industry's methods in the cost cutting module or from unsold goods beyond its markup in the sales module), owners first pay in new money for new shares up to 17.9 per cent of the firm's assets a year (`equity_for_losses`, 0.179, from Banerjee and Hofmann, BIS Working Paper 882, 2020, Table A1: listed zombie firms raise new equity equal to 17.93 per cent of total assets a year; recorded as a sale transfer from `OWNERS` to the loss-making firms with a matching share `Exchange` to `OWNERS`). Lenders lend any operating loss beyond that equity cap (`UNCOVERED` from the sales module, or directly here when the sales module is off), as well as any unpaid interest, maturing principal shortfall, equipment loan (`PLANT_LENT`) or price loan (`PRICE_LENT`), at the rate of the year.
4. **Lenders refuse a firm that has owed more than it is worth for three years in a row** (`patience`). What a firm is worth is the price owners put on all its expected earnings before the interest it pays (step 12). A firm that lenders refuse, and that step 5 does not restructure, is closed. It leaves the list, its employees are without work, and its lenders lose its debt.
5. **Lenders restructure a firm they refuse when they keep more by doing so than it costs.** Closing it returns them nothing: in US liquidations "the median Chapter 7 dissipates substantially all its assets" (Bris, Welch and Zhu, "The Costs of Bankruptcy: Chapter 7 Liquidation versus Chapter 11 Reorganization", Journal of Finance, 2006). A restructuring keeps them the debt that the average firm has for what the firm is worth once its risk has risen by half. It costs a sum that does not grow with the firm: in the same study a Chapter 11 case consumed $166,627 in fees on average and $21,403 in the median, "larger cases have lower debtor expense ratios", and "firm scale is strongly related to ... the choice of Chapter". The model takes the mean, 4.8 years of a US employee's pay (`reorganising`; private wages were $35,038 a year in 1998, BEA table 6.6D), counted in the model's employees for one US employee. A restructured firm keeps all its employees, pays the fees to wage earners (its case's lawyers and accountants), its risk rises by half, and its lenders write its debt down to the debt that the average firm has for what it is worth. So a large firm whose debt still has worth is restructured and a small one is closed, by the cost of the case and not by rank. Among large US listed firms, 817 of 1,193 cases emerged (LoPucki, Bankruptcy Research Database): a result to set beside the run, not an input.
6. **It says how much of each industry closed.** The next year the green-field module has the firms left in the industry take on the closed firms' buyers and hire for them. The sabotage module counts the closure as capacity that left and that hiring as capacity that came back, so a closure whose buyers are all served again moves no markup.
7. **It tells the debt module what firms owe:** the interest that the firms left owe this year, as a part of their earnings, and their debt.
8. **It charges the losses to the holders of the loans:** the debt of the firms that closed and the part written off in restructurings. This is not a payment. A claim on a firm's future earnings ends, and nobody pays or receives anything. Each holder is charged what it held of the debt written off, and the core checks that the losses charged come to the debt written off (see "The record of transfers"). When a lender closes, the loans it held pass to the holders of its own debt, each by its part of that debt, as far as they cover it, and they lose only the rest. Loans beyond its debt pass to its owners, who hold them outside the list of firms. The module publishes what was written off as a part of all the debt owed that year.
9. **Owners give up a firm whose return falls short for five years in a row** (`owners_span`). A firm's return to its owners is the earnings of the year plus the change in its worth, divided by its worth a year before. A year counts against the firm when its return is below the normal rate of return and below the return of all firms together. After five such years in a row its owners shut it down, whatever its size. It closes as in step 4: it leaves the list, its employees are without work, and its lenders lose its debt. "The return to owners" below says more.

10. **Each loan has a holder.** The module keeps a book of loans: for each loan, the firm that owes it, the holder, the principal and the interest a year. The holder is the borrower's own lender, a firm in a finance industry, or the holders outside the list of firms, a party that only receives. 0.325 of every loan is held outside the list (`outside_part`) and the rest by the firm's own lender. The core checks the book every year: every loan has a holder, no firm holds its own debt, what each firm owes is what its loans come to, and the book changed only by what was lent, repaid, written off and cancelled.
11. **A firm draws its own lender.** A firm with no lender draws one among the finance firms that can lend, each with a chance in proportion to its lending capacity: its capitalization times its part of its usual lending. A firm is never its own lender. It keeps its lender for all its new loans until the lender closes, can no longer lend, or is bought by a firm outside finance. A firm that buys another takes on all its loans with their holders, and a lender that buys a firm that owes it cancels what the firm owed it. The lender charges the rate for the borrower's size (step 1).
12. **Each firm pays the interest on each loan to its holder.** The core settles the payments to lenders in pairs, from each borrower to each of its lenders, and the payments to the parties that hold loans as one transfer each. A firm pays out of its earnings of the year. A firm asked for more than it has pays every transfer in the same part, so it may not pay all its interest; the holder of each loan then lends it the rest at once. The interest of a firm that closes is written off with its loans. The core checks that the interest paid, lent and written off comes to the interest owed.
15. **A lender's margin is part of what finance sells** (`margin_in_sales`). The BEA counts most of what banks produce as financial services furnished without payment, the interest they receive less the interest they pay (Fixler, Reinsdorf and Smith, *Survey of Current Business*, September 2003), and the use tables that give the finance industries their place among buyers' purchases already count it. So each year each finance firm's own margin takes the place of part of its own sales: its markup falls so that its sales and its margin together come to what its sales alone would give. A finance firm with no margin keeps its markup. A firm's margin is the interest it is owed on the loans it holds less the interest on its funding, plus the interest households paid it. The cut is in the markup and not in the price. Where a firm's margin is more than its sales could hold, its markup falls to almost nothing and the rest stays an addition (`margin_beyond_sales`). Interest on firms' debt is paid before the year's other transfers (core.py, Transfer `first`), so a lender pays its taxes and its funding out of it. The BEA counts the services that firms buy as intermediate purchases, which the model's final-use mix leaves out, so taking the margin on firms' loans out of finance's sales takes out more than the BEA's final uses hold; this is the model's own choice.
14. **Lenders fund their loans.** A lender starts by funding all but 0.113 of the loans it holds (`equity_part`) by borrowing from households, which hold 0.60 of the funding as deposits (`household_funding`), and from the holders outside the list of firms. With `deposit_funding` on and the sales module keeping money stocks, open lenders' funding starts at the opening bank deposits of firms, wage earners and non-bank owners, and thereafter rises pound for pound with the bank deposits their loans create (for firms, equipment, prices and households) and falls pound for pound with principal repaid to them in cash (McLeay, Radia and Thomas, *Bank of England Quarterly Bulletin*, 2014 Q1; Di Muzio and Robbins, *Debt as Power*, 2016, an extension to the tradition rather than Nitzan and Bichler directly). Writing off a borrower's loan then lowers what the lender holds without erasing its depositors' money. With `deposit_funding` off, or without the sales module, funding stays `1 - equity_part` of what the lender holds. Each lender pays its funders interest at 0.188 times the normal rate of return (`funding_rate`) out of the interest its borrowers paid it, and what it cannot pay they lend it. So its earnings from lending are its margin. The figures are from the FDIC's Quarterly Banking Profile for 2019 (equity 11.32 per cent of assets, deposits 0.88 of liabilities, interest expense 0.96 per cent of liabilities against Baines and Hager's 5.1 per cent for firms in between) and the Financial Accounts (households held 0.68 of deposits). When a lender closes, the loans it held pass first to its funders, as far as they cover the funding (US National Depositor Preference Amendment, 1993), then to the holders of its debt. So a borrower's capitalization prices its earnings after interest, and a lender's prices the interest it receives. What a firm is worth in step 4 is its capitalization with the interest it paid on balance added back.
13. **Lenders cut credit and raise spreads when loans run into trouble** (`by_trouble`, on by default). Next year each surviving finance lender cuts its usual lending by 2.4 (`trouble_cut`) times the unserviced part of its corporate loan book (each borrower's loan weighted by the share of its interest that went unpaid in cash this year) and by 7.5 (`loss_cut`) times the part of its loan book written off on household loans this year (household debt module, step 6). It also adds a rate spread to the bank part of its new corporate loans and unpaid-interest advances: 1.3 (`trouble_spread`) times that unserviced corporate share (plus `loss_cut ÷ trouble_cut` times the household write-off share), multiplied by the normal rate of return. With `by_trouble` off, lenders leave their rates unchanged and cut lending only after corporate debts are written off, by `loss_cut` times their corporate loss against what they held at the start of the year. Either way, borrowers can roll over less against their sales (step 2), receive smaller bank loans for equipment and prices when money stocks are kept (sales module, step 4a), and count tightened lenders for less when drawing a new bank (step 11). They are still lent the interest and maturing debt they cannot pay (step 3).

With the sales module keeping money stocks, a bank loan creates money in the borrower's hands and a cash repayment to a bank extinguishes it, while the part of a loan held outside finance moves money between non-bank owners and the borrower. Without the sales module, lending and repaying change only what borrowers owe and what holders hold.

**Who holds firms' debt.** The Federal Reserve's Financial Accounts of the United States (Z.1, September 2026) give the debt of firms outside finance by instrument and the holders of each instrument. Sharing each instrument by its holders, finance firms (banks, insurers, funds, finance companies, dealers and issuers of securities backed by loans) held 0.74 of it in 1960, 0.72 in 1980, 0.73 in 2000, 0.69 in 2007, 0.675 in 2019 and 0.685 in 2025. In 2019 holders abroad held 0.23, pension funds 0.06, households 0.04 and governments 0.02. For bonds the holders of all corporate and foreign bonds stand in for the holders of the bonds of firms outside finance. `outside_part` is 1 - 0.675, for 2019, the year of Baines and Hager's rates. The book treats debt and shares as two claims of the same absentee owners (chapter 12, "Equity versus debt"), so lenders are firms like any other, and their owners are the owners of firms. Bonds are held as narrowly as shares: the richest 1 per cent of households held 58 per cent of the corporate bonds that households held in 2013, and 46 per cent of the shares (Hager, *Public Debt, Inequality, and Power*, 2016, chapter 2, Table 3).

**Which lender lends to which firm.** Petersen and Rajan ("The benefits of lending relationships", *Journal of Finance*, 1994) find that a close tie to one lender raises the credit a small firm gets, and that borrowing from more lenders raises its price and lowers its availability. Chodorow-Reich ("The employment effects of credit market disruptions", *Quarterly Journal of Economics*, 2014) finds that borrowers pay a cost to switch lenders: firms whose lenders were less healthy after the failure of Lehman Brothers were less likely to get a loan, paid more and cut more jobs. So each firm has its own lender and stays with it. Drawing the lender by capitalization is this model's own choice.

**When and how much a lender cuts credit and raises spreads.** In the Federal Reserve's Senior Loan Officer Opinion Survey and Call Reports from 1990 to 2026 (FRED series `DRTSCILM`, `DRISCFLM` and `CORBLACBS`), the net shares of US banks tightening standards on commercial and industrial loans and widening loan rate spreads move together (correlation 0.90) and peak four quarters before business loan net charge-offs (correlations 0.73 and 0.75, against 0.32 one quarter after charge-offs). In matched bank-borrower loan data, R. Glenn Hubbard, Kenneth N. Kuttner and Darius N. Palia ("Are there bank effects in borrowers' costs of funds?", *Journal of Business*, 2002; NY Fed Staff Report 78, Tables 2 and 6) find that lagged nonperforming loans raise next year's loan spread while realized charge-offs do not: across 2,763 loans, each 1 point of nonperforming assets raises the loan spread by 6.68 basis points against a mean real loan rate of 5.15 per cent (0.0130 of the loan rate, giving `trouble_spread` 1.3 of the normal rate per unit of unserviced loans). Peek and Rosengren ("The international transmission of financial shocks: the case of Japan", *American Economic Review*, 1997; Boston Fed working paper 96-1, page 18) find that a 1-point fall in a parent bank's risk-based capital ratio cuts US branch lending by 7.5 per cent a year (`loss_cut`). Across 1990 to 2026 in Call Reports, net business loan charge-offs averaged 0.68 per cent against 2.16 per cent of delinquent business loans (`DRBLACBS`), or 0.316 points of annual loss per point of delinquent loans; 7.5 × 0.316 gives 2.37, rounded to 2.4 (`trouble_cut`). Household write-offs enter at `loss_cut` (7.5) and carry weight `loss_cut ÷ trouble_cut` (3.125) in the spread (20.7 basis points per 1 per cent of write-offs when the normal rate is 5.1 per cent; João A. C. Santos, "Bank corporate loan pricing following the subprime crisis", *Review of Financial Studies*, 2011, finds 21 to 41 basis points per 1 per cent of charge-offs).

**An example.** A small firm sells 100,000 a year and earns 8,000 from its markup. In the first year it owes 5,500 in interest at 7.8 per cent, so its debt is 70,500. It is worth 160,000 (8,000 ÷ 0.05). Its markup halves: it earns 4,000 and sells 96,000. It still owes 5,500 in interest. Against its lower sales lenders lend only 67,700, so it has to repay 2,800. It is 4,300 short, and lenders lend it that at 7.8 per cent. It now owes 72,000 and is worth 80,000, so lenders go on. If its markup halves again, it is worth 40,000 and owes more than that. If it is still in that state in the third year, its lenders refuse it and it closes.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `on` | on | Switches the module off. With it off no firm fails. | No source |
| `small_burden` | 5.92 | Interest paid by a small firm for each 100 of its sales in the first year. Only the proportions among the three figures count. | Baines and Hager (2021), Figure 1, panel B, for 2019: interest as a part of revenues of listed US firms outside finance, ranked by revenues, as five-year trailing averages |
| `medium_burden` | 3.48 | The same for a firm that is neither small nor large | The same |
| `large_burden` | 1.90 | The same for a large firm | The same |
| `small_rate` | 7.8 | The rate a small firm borrows at, for each 5.1 that a firm in between pays | The same, Figure 1, panel C, for 2019 |
| `medium_rate` | 5.1 | The rate of a firm in between. It pays the normal rate of return. | The same; that it pays the normal rate is this model's own choice |
| `large_rate` | 3.9 | The rate of a large firm, for each 5.1 that a firm in between pays | The same |
| `small_part` | 0.5 | The part of all firms in the first year, counted from the smallest by sales, that are small | The same: their small firms are the bottom 50 per cent by revenues |
| `large_part` | 0.1 | The part of all firms in the first year, counted from the largest by sales, that are large | The same: their large firms are the top 10 per cent by revenues, and the firms in between are the fifth to ninth tenths |
| `term` | 7.5 | The years over which a debt falls due: one part in 7.5 of it each year | This model's own choice, within a range from a source. When one part in `term` falls due each year, half of a debt falls due within about 0.69 × `term` years. S&P Global Ratings give the median time left to run on a debt instrument of firms outside finance across the world as 5.9 years for the safest debt (1 January 2024) and 3.9 years for the rest (1 July 2023). These match a `term` of about 9 and about 6, and 7.5 lies halfway. The figures are for rated debt only, not bank loans or United States firms alone, and were read from the publisher's summaries, because the reports could not be downloaded |
| `patience` | 3 | The years in a row that lenders carry a firm that owes more than it is worth | This model's own choice. Banerjee and Hofmann count a firm as kept alive by its lenders after three years in a row of earning less than its interest. That is their definition, not a measure of how long lenders wait |
| `restructuring_risk` | 0.5 | The rise in the risk of a firm when its lenders restructure it | No source |
| `reorganising` | 4.8 | What a restructuring costs, in years of a US employee's pay | Bris, Welch and Zhu (2006), Table X: Chapter 11 cases consumed $166,627 in identifiable fees on average ($21,403 in the median), in 1995 to 2001, against wages and salaries of $35,038 for each full-time employee of private industries in 1998 (BEA table 6.6D). The sample is every corporate bankruptcy in two courts, Arizona and southern New York. |
| `top` | 100 | For the readouts only: the firms outside the 100 largest by worth that `short_of_cover` and `interest_cover` measure, and `finance_in_top` | The book, chapter 14 |
| `zombie_age` | 10 | For the count only: the years a firm must have been in the list to be counted as kept alive by its lenders | Banerjee and Hofmann (2018), after Adalet McGowan and others (2017): a firm whose earnings fell short of its interest for at least three years in a row and that is at least 10 years old |
| `zombie_years` | 3 | For the count only: the years in a row a firm must have earned less than its interest | The same definition |
| `owners_give_up` | on | Whether owners shut down a firm whose return falls short (step 9). Off, only lenders close firms. | Chapter 12, "Is free competition free of power?" and "In sum" |
| `outside_part` | 0.325 | The part of every loan held by holders outside the list of firms | Federal Reserve, Financial Accounts of the United States (Z.1), 2019: the part of the debt of US firms outside finance held outside finance |
| `equity_part` | 0.113 | The part of the loans a lender holds that it funds with its owners' money | FDIC, Quarterly Banking Profile, fourth quarter 2019: equity capital 11.32 per cent of assets |
| `funding_rate` | 0.188 | The rate on a lender's funding, as a part of the normal rate of return | The same: interest expense 0.96 per cent of liabilities in 2019, against 5.1 per cent paid by Baines and Hager's firms in between, which pay the normal rate in the model |
| `household_funding` | 0.60 | The part of a lender's funding that households lend it | The same: deposits 0.88 of liabilities; Financial Accounts, tables L.204 and L.205: households held 0.68 of deposits in 2019 |
| `margin_in_sales` | on | Whether a lender's margin is part of what its finance industry sells (step 15). Off, it is an addition to its sales. | BEA: financial services furnished without payment (Fixler, Reinsdorf and Smith 2003); the use tables of data/final_uses_by_industry.csv |
| `loss_cut` | 7.5 | How much a lender's new loans fall, in proportion, for each unit of household debt written off on its book (or, with `by_trouble` off, for each unit of corporate loss against what it held) | Peek and Rosengren (1997): 7.5 per cent of loans a year for each point of capital lost. Reading a loss of 1 per cent of loans as a point of capital is this model's own |
| `by_trouble` | on | In step 13, lenders tighten credit and raise new-loan rate spreads after borrowers fall behind on interest or household loans are written off, four quarters before corporate defaults peak. Off, lenders keep their rates unchanged and cut credit only after corporate write-offs. | Federal Reserve, Senior Loan Officer Opinion Survey (`DRTSCILM`, `DRISCFLM`) and Call Reports (`CORBLACBS`), 1990 to 2026: bank tightening and spread widening move together (0.90) and peak four quarters before loan charge-offs (0.73 and 0.75) |
| `trouble_cut` | 2.4 | Lending cut per unit of unserviced corporate loans on a lender's book | Peek and Rosengren's 7.5 multiplied by the 0.316 ratio of net business loan charge-offs (0.68 per cent) to delinquent business loans (2.16 per cent, series `DRBLACBS`) in Federal Reserve Call Reports, 1990 to 2026 |
| `trouble_spread` | 1.3 | Rise in a bank's rate on new corporate loans and unpaid-interest advances, in multiples of the normal rate of return, per unit of unserviced corporate loans on its book (household write-offs enter at `loss_cut ÷ trouble_cut` times this) | Hubbard, Kuttner and Palia (*Journal of Business*, 2002; NY Fed Staff Report 78, Table 6 col f): 6.68 basis points higher spread per point of bank nonperforming assets against a 5.15 per cent mean real loan rate; Santos (*Review of Financial Studies*, 2011) finds 21 to 41 basis points per point of bank charge-offs |
| `owners_span` | 5 | The years in a row that a firm's return must fall short of the normal rate and of all firms together before its owners shut it down | None. This model's own choice. The appendix to chapter 11 gives only a related figure: the errors of strategists' forecasts of S&P 500 earnings, 1987 to 2006, follow a cycle whose "peak-to-peak duration ... is four to five years". That measures how long hype in forecasts of the index takes to come round, not how long owners keep a firm that earns less than the normal rate |
| `purpose_borrowing` | on | In step 2, lenders roll over maturing debt up to the smaller of what the firm already owes and the debt-to-sales cap, so firms borrow new money only for equipment, prices, sales losses or unpaid bills, not merely because sales grew | Grounded in empirical corporate finance rather than a formula in the book: Covas and Den Haan (2006) and Federal Reserve Z.1 table F.103, where debt rises for spending or financial acquisitions rather than automatically tracking revenues. Off, a firm whose sales grew borrows up to the first-year ratio to sales |
| `deposit_funding` | on | With the sales module keeping money stocks, open lenders' deposit funding moves pound for pound with bank deposits created less principal repaid in cash (step 14), so borrower write-offs do not erase depositors' claims | McLeay, Radia and Thomas (*Bank of England Quarterly Bulletin*, 2014 Q1) and Di Muzio and Robbins (*Debt as Power*, 2016, chapter 3), a CasP extension outside Nitzan and Bichler's 2009 book. Off, funding stays `1 - equity_part` of loans held |
| `startup_debt` | on | When the sales or capacity module is off (`"plant lent"` absent), newly founded firms (`AGE == 0`, not spun off) enter with startup debt equal to `startup_debt_part × startup_job_cost × wage × employees`, rationed by their assigned lender | Robb and Robinson (2010, Table 4) and Census Bureau, 2014 Annual Survey of Entrepreneurs |
| `startup_job_cost` | 0.66 | Startup capital per job in years of the wage used when `startup_debt` books first-year debt without `sales` | Census Bureau, 2014 Annual Survey of Entrepreneurs ($31,898 startup capital per employee) divided by 2014 Census SUSB mean payroll per employee ($48,465) |
| `startup_debt_part` | 0.54 | Debt share of first-year startup capital used when `startup_debt` books first-year debt without `sales` | Kauffman Firm Survey (Robb and Robinson 2010, Table 4): 54 per cent debt in first-year capital |
| `equity_for_losses` | 0.179 | Maximum new equity that owners pay in each year to cover a firm's operating loss when the sales module is off, as a part of the firm's assets (equipment plus financial holdings) | Banerjee and Hofmann (BIS Working Paper 882, 2020, Table A1, column 3): listed firms short of interest cover for three years raise new equity equal to 17.93 per cent of total assets a year |

You can leave the module out of a run with `--without failure`.

### What it reads from other modules and what it gives them

It reads `interest_share` from the debt module, in the first year only.

It keeps seven numbers for each firm in the list: its debt, the interest it owes in a year, the years in a row it has owed more than it is worth, the years it has been in the list, the years in a row it has earned less than its interest, what it was worth a year before, and the years in a row its return to owners has fallen short (step 9). In a merger the buyer takes on its targets' debt, interest and worth a year before, and keeps its own other numbers. The firms of the first year start at 0 years in the list. It also keeps the book of loans (step 10) and, for each firm, its own lender and the part of its usual lending it lends this year.

It publishes thirty-eight numbers.

- `failed_by_industry`: for each industry, the part of its employees whose firms closed. The sabotage and green-field modules read it.
- `closed_employees`: for each industry, the employees of the firms that closed. The green-field module reads it.
- `interest_owed` and `debt_owed`: the interest that the firms left owe this year, as a part of their earnings, and the debt they owe. The debt module reads both.
- `failures`, `failed_employees`, `restructurings`, `debt_lost`, `short_of_cover` and `interest_cover`: the number of firms closed, by lenders or by owners, the part of all employees in them, the number of firms restructured, the part of all debt that lenders lost (compared in `scorecard.py` with blended US corporate bond and bank loan credit losses, 0.71 per cent on average from 1985 to 2011 in `data/corporate_debt_losses.csv`), the part of employees outside the top 100 in firms that earned less than their interest, and the earnings of the firms outside the top 100 divided by their interest. No module reads these.
- `zombie_share` and `zombie_stay`: the count of firms kept alive by their lenders, made as Banerjee and Hofmann make it. The first is the part of firms at least 10 years in the list that have earned less than their interest for at least 3 years in a row. The second is the part of last year's such firms that are still so this year; a firm that closed or was bought counts as one that left. The study counts listed firms, which are larger than most firms in the model. No module reads these.
- `new_firms` and `five_year_survivors`: the firms in their first year in the list, and the firms that entered five years before and are still in the list at the end of the year. A firm that was bought counts as gone. The firms of the first year are not counted as new. The scorecard (`scorecard.py`) divides the second by the first of five years before, to compare with the Census Bureau's count of how many new firms are still there after five years. No module reads these.
- `owners_return` and `short_of_normal`: the return to owners of all firms together over the year, and the part of all employees in firms whose own return fell short of the normal rate of return. A firm's return is the earnings that arrived in the year, plus the change in its worth, divided by its worth a year before. A firm that was not in the list a year before is not measured, and nothing is measured in the first year. No module reads these. See "The return to owners" below.
- `given_up` and `given_up_employees`: the firms that owners shut down in the year (step 9), and their employees as a part of all employees. These firms are counted in `failures` too. No module reads these.
- `lenders_finance_part`, `lenders_outside_part` and `lenders_top_part`: the parts of firms' debt held by finance firms and by the holders outside the list, and the part of the debt held in the list that the largest 1 per cent of lenders hold. No module reads these.
- `rate_small`, `rate_middle` and `rate_large`, and `burden_small`, `burden_middle` and `burden_large`: the interest owed at the start of the year divided by the debt, and divided by this year's sales, for the smaller half of firms by this year's sales, the firms in between and the largest tenth. They are set beside Baines and Hager's 7.8, 5.1 and 3.9 per cent and 5.92, 3.48 and 1.90 per cent as tests. No module reads these.
- `interest_lent`, `lenders_cut`, `lenders_spread`, `lenders_margin` and `finance_in_top`: the part of last year's interest that borrowers could not pay and were lent, the part of lenders' holdings held by lenders that cut their lending this year, weighted by the cut (read by `greenfield`), the average rise in new bank loan rates from troubled loans and household write-offs on lenders' books, the interest lenders are owed less the interest on their funding as a part of the interest they are owed, and the part of the top 100 that are finance firms.
- `finance_earnings_part` and `margin_beyond_sales`: the finance industries' part of all firms' earnings last year, set beside the BEA's financial corporations' part of domestic corporate profits (0.28 in 2019), and the finance industries' margin beyond what their sales could hold, as a part of all firms' earnings. No module reads these.
- `loss_makers`, `margin_small`, `margin_middle` and `margin_large`: the share of surviving firms with negative earnings after interest and costs, and earnings after interest divided by sales for the smaller half of firms, the next four tenths and the largest tenth (set beside Baines and Hager 2023, Table 1). No module reads these.

It owns one part of a firm's earnings, the interest received less the interest paid on firms' debt, which the core sets from its transfers. It owns no part of a firm's markup.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 4.2 per cent against 4.7 per cent
- differential capitalization in the last year 408 against 162
- firms at the end 88,769 against 38,717
- firms that close in a year 0.0 per cent against 1.6 per cent
- capitalist share of income 11.2 per cent against 12.2 per cent
- average markup 0.129 against 0.140
- top 100's share of employees 19 per cent against 22 per cent
- largest 1 per cent's share of capitalization 56 per cent against 48 per cent
- depth 2.03 against 1.52
- breadth 165 against 85
- inflation 0.36 per cent a year against 0.12 per cent a year
- employees bought each year 1.01 per cent against 1.08 per cent
- years of stagflation 19 against 13
- what firms keep of owners' income 23 per cent against 25 per cent
- what the government borrows of owners' income -7 per cent against 1 per cent
- openness of the national boundary 0.37 against 0.25
- popular resistance 0.15 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: employees of failed firms 0.4 per cent; firms kept alive by lenders 0.4 per cent; return to owners 5.7 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Far too few firms fail.** Firms of one industry lie as far apart as plants do in US data (see the cost cutting module), and some fall behind their debts. In runs of 60 years from 30,000 firms with the basic set, 441 and 680 firms closed (two seeds), about 3 in every 100,000 employees a year, and unemployment over the last 20 years was 2.1 per cent in both. From 300,000 firms 6,030 closed and unemployment was 3.4 per cent. Firms that earned less than their interest held about 0.02 per cent of employees outside the top 100. In Banerjee and Hofmann's count about one listed firm in eight is kept alive by its lenders. Interest is a small part of what nearly every firm earns, so a firm has to fall a long way behind its neighbours before it owes more than it is worth.
- **Too many new firms last five years, though operating losses narrow the gap.** In the default run from 30,000 firms, 51.9 to 76.9 per cent of new firms were still in the list five years later (six seeds, 69.2 on average; 62.6 and 61.1 with the basic set), against 47.3 per cent of new US employer firms founded from 1978 to 2018 (Census Bureau, Business Dynamics Statistics). Over the whole 60 years of the default runs 6.1 per cent of firms closed in a year (4.1 to 10.5 over the last 20, 5.6 on average), against 8.9 per cent of US employer firms from 1979 to 2023. Debt lost by lenders averages 0.8 to 2.9 per cent over the last 20 years at 30,000 firms, above the 0.71 per cent mean of US corporate debt losses from 1985 to 2011 (`data/corporate_debt_losses.csv`), because owners shutting down low-return firms (`owners_give_up`) write off their whole debt with zero liquidation recovery.
- **Firms short of interest for three years (`zombie_share`) sit inside the historical range, while year-to-year persistence is lower.** Counted as Banerjee and Hofmann count listed firms (`zombie_share`), 2.6 to 7.3 per cent of firms at least 10 years old in the default run (3.8 per cent on average across six seeds; 2.1 and 2.7 per cent at 100,000 firms; 6.3 and 6.2 per cent on the basic set) have earned less than their interest for at least three years in a row, compared with Banerjee and Hofmann's 2 per cent in the late 1980s and 12 per cent in 2016 (6 per cent on their narrower Tobin's-q count). Over the last 20 years, 13.0 to 26.8 per cent of surviving firms make an operating loss (17.3 per cent on average), the weakest 1 per cent of firms earn −21.3 to −30.9 per cent of sales (−26.7 per cent on average), 7.3 to 30.5 per cent of employees outside the top 100 work in firms short of their interest (`short_of_cover`, 15.6 per cent on average), and owners pay in new shares equal to 0.28 per cent of aggregate sales a year (up to 17.9 per cent of each loss-maker's assets; without owner equity infusions `zombie_share` is 3.1 per cent). Year-to-year persistence (`zombie_stay`) is below 5 per cent against 60 to 85 per cent in listed data, because plant-level productivity draws in `cost cutting` mean-revert rapidly (`spread = 0.3`) and lenders refuse underwater small firms after three years.
- **Corporate interest starts at US gross levels (`debt.start = 0.36`), then drifts lower as initial cohorts turn over.** In the first year, interest is 7.5, 4.4 and 2.4 per cent of sales for the smaller half of firms, the next four tenths and the largest tenth (against 5.92, 3.48 and 1.90 in Baines and Hager for 2019, when `start` was 0.32 in US data). Over the 60 years of the default run (six seeds), interest averages 2.4, 1.8 and 1.2 per cent of sales, and 1.6, 1.5 and 1.0 over the last 20 years (debt 0.25, 0.36 and 0.31 of sales), because heavily indebted first-year small firms close in the early decades while post-entry cohorts (`98` per cent of small firms by year 60) borrow only for startup and equipment cash shortfalls (`purpose_borrowing` on), never suffer operating losses, and do not borrow for share buybacks or routine capital replacement. Raising `debt.start` from the legacy 0.20 net-interest share to 0.36 doubles `zombie_share` over the last 20 years (0.42 to 0.82 per cent) and lifts 60-year closures from 2.5 to 4.2 per cent a year (and in the basic set lifts `short_of_cover` from 0.7–0.9 to 1.6–2.1 per cent and lowers 5-year survival from 91.9 and 77.4 to 69.6 and 68.7 per cent).
- **The link between interest and unemployment that US data show does not come out of the model.** The book's Figure 12.4 sets the ratio of interest to profit against unemployment, both averaged over five years. In the United States from 1952 to 2019 the ratio was 7.95 times unemployment, fitted through zero. Measured the same way from year 11 of runs of 60 years from 30,000 firms, it was 2.4 and 2.5 with the basic set, 2.9 from 300,000 firms, about 0.8 with the sales module and 1.8 to 2.0 with every module on. Within most runs the ratio falls when unemployment rises, because markups rise in a period of stagflation while interest does not.
- **Owners keep a firm whose markup is near nothing if other income holds up its return.** Such a firm earns from burdens it shifts off its books and from interest on the public debt it holds. Its worth then grows with that income, and its return to owners is above the normal rate. With `undercut_by_margin` off, a fall larger than a firm's markup can square it each year until it falls below what the computer can hold.

- **Lenders lose less than banks write off, except in a slump.** In the default run from 30,000 firms (six seeds), lenders lost 0.08 to 0.14 per cent of all debt a year, averaged over 60 years, and 0.02 to 0.07 per cent over the last 20. In the worst year of each run they lost 0.8 to 3.5 per cent. From 300,000 firms (two seeds) they lost 0.11 and 0.12 per cent a year over 60 years, and at most 1.0 and 1.2 per cent. United States commercial banks wrote off 0.75 per cent of their business loans a year from 1985 to 2025, and 2.3 per cent at most, in 2009 (Federal Reserve, "Charge-Off and Delinquency Rates on Loans and Leases at Commercial Banks", net of what they recovered). Lenders in the model recover nothing, so in years without a slump the model closes still fewer indebted firms than the comparison suggests. Bank loans are only 9 per cent of what firms owe.
- **A closure loses lenders less than the debt.** Over the last 20 years of the same runs, firms that closed were worth 0.82 to 0.84 of what they owed at the start of their last year. That part left total capitalization when they closed. The rest was never counted as anybody's worth.
- **The finance industries' margins are more than their sales could hold.** In the default run from 30,000 firms (six seeds, last 20 years) their markups fall to almost nothing, and the margin beyond their sales is about 0.10 of all firms' earnings. Their part of firms' earnings is 0.10 to 0.13 (0.16 from 100,000 firms), against 0.28 for US financial corporations in 2019 (0.11 to 0.38 from 1998 to 2025; BEA). Finance firms are 0.29 to 0.37 of the top 100 (0.45 from 100,000 firms), against 23 of the world's 100 largest companies by market value on 31 March 2018 (PwC, Global Top 100 companies by market capitalisation, 2018). Lending is concentrated in the largest lenders, because a firm draws its lender by capitalization. Before the margin was folded into finance's sales, finance firms were 0.56 to 0.67 of the top 100, and the basic set's seed 1 gave 6.2 per cent unemployment over the last 20 years; it now gives 3.0.
- **From 100,000 firms the slumps deepen.** In seed 0, 2,986 firms close a year (1,525 before lenders were firms), and unemployment reaches 16 per cent in a late slump, against at most 7.6 per cent from 30,000 firms. The closures are lenders refusing firms: with lenders that never refuse, 432 close a year and unemployment never passes 5.9 per cent. Giving the restructuring of dominant capital to the 333 largest firms, the same part of all firms as 100 of 30,000, changes nothing (2,870). With all of firms' debt held outside the list, 2,183 close and unemployment peaks at 8.3 per cent; with the margin kept apart from finance's sales, 2,494 and 10.1. So the size dependence comes with lender firms and with paying interest out of earnings, and the rule that depends on the count of firms is not yet found.
- **Nobody receives a closed firm's equipment.** With the capacity module on, the equipment goes with the firm.
- **The buyers of a closed firm go to every firm left in its industry, in proportion to size.** No study was found of where they go.
- **The figures are those of one country in one year.** Baines and Hager find that United States firms of all sizes paid alike in the 1950s and drew apart after 1980.
- **The sizes that divide the groups are those of the first year.** As firms grow, more of them count as large.

### The return to owners

The book makes production conditional on the normal rate of return. Chapter 12, "Is free competition free of power?": owners are told to "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down." Chapter 12, "In sum": owners limit industry "by making industrial activity conditional on earning a normal rate of return". Step 9 is this rule.

- **How the return is measured.** A firm's return over a year is the earnings that arrived in the year, plus the change in its worth, divided by its worth a year before, the price at which owners held it. In a merger the buyer's worth a year before takes in its targets' worth. Earnings divided by this year's worth would not do: by the way worth is worked out, that is the normal rate times risk divided by hype.
- **What it is compared with.** A year counts against a firm when its return is below the normal rate, which all owners "believe they deserve", and below the return of all firms together, the average that owners seek to beat. The worth of nearly every firm rises and falls together: in the default run from 30,000 firms (seed 0), the return of all firms together (`owners_return`) lies between minus 15 and plus 41 per cent a year. Judged against the normal rate alone, for 3 years in a row, owners closed 86,000 firms in 60 years and left 1,106, against 40,014 without the rule.
- **How long owners wait.** Owners wait 5 years (`owners_span`). This figure has no source. The book says only "in the long-run". The appendix to chapter 11 measures a cycle of four to five years in the errors of forecasts of S&P 500 earnings, which is a related figure and not a measure of how long owners wait. Compounding the return over 5 years, in place of counting years in a row, closed 276,000 firms in 60 years and raised unemployment over the last 20 years to 16 per cent, because one bad year then decides.
- **What it does in the default run.** From 30,000 firms (seed 0), owners gave up 1,222 firms in 60 years, in 49 of the 60 years and at most 225 in one year. Lenders closed the other 36,614. Over the last 20 years 1.4 to 2.0 per cent of firms closed in a year (six seeds). With `owners_give_up`, `undercut_by_margin` and `saving_by_cost` off, 1.8 per cent closed in seed 0, against 1.4 with them on.
- **Large firms can be given up.** In the same run owners gave up 9 firms that were among the 100 largest by worth when they were given up. A top-100 firm that closes in a year makes none of the purchases it planned for that year, so its targets stay in the list with their own debt.

What should happen: few firms close in ordinary years, many after a long fall of markups or sales, small firms far more often than large ones, and few large firms leave the list because their lenders refuse them.

---

## What the basic set leaves out

The basic set leaves several things fixed that the theory treats as moving. Another module covers each one.

| What is fixed in the basic set | What the theory says | Module |
|---|---|---|
| Hype stays at 1 for every firm. | Forecasters "act as a herd", and "active insiders" can shape hype (chapter 11). The book says it refers "to hype and risk only in passing" (chapter 14). | `hype` |
| Risk has no rule of its own. Mergers lower it, and stagflation, resistance and a restructuring raise it. | Chapter 11 defines risk as the inverse of owners' confidence. The paper "A CasP Model of the Stock Market" (2016) found "no discernable decline in earnings volatility" and draws no conclusion about risk. | `risk_shaping` |
| Owners never fear for the system as a whole. | The 2016 paper builds a "power index", share prices divided by the wage rate, and says that "sabotage elicits resistance". | `fear` |
| The normal rate of return stays at 5 per cent. | The 2016 paper reports that from the early 1960s employment growth was "a nearly perfect five-year leading predictor for interest rates". It says that the earlier period needs "more research than we can offer here". | `policy_rate` |
| The working population grows at a fixed 1.7 per cent. | The limit on green-field growth is "the extent of proletarianization" (chapter 14), which is itself a process of power. | `proletarianization` |
| Dominant capital acts as one group. | Chapter 17 sets oil and arms firms against technology and merger firms, and says their analysis is "beyond the scope of this volume". | `coalitions` |
| There is no war and there are no armed forces. | Chapter 12 lists "the use of force, including military, for differential business ends" among the means of sabotage. Chapter 17 says the 1930s were "marked by the massive use of military force". | `force` |
| Energy is not counted. | The paper "Growing Through Sabotage" (2020) divides the energy a society captures between livelihood and hierarchy. Its authors call the framework "too rudimentary" for further analysis. | `energy` |

Other modules add what can be sold, organised labour, household debt, the public debt, patents and other protections, the shaping of wants, a second country and currencies. Their sections follow the rules that all modules share.

## Two rules the whole model keeps

**Every rule can be replaced.** Each module is a separate part with a stated job. It says which numbers it reads and which it publishes. A replacement has to publish the same numbers and may work them out in any way. Modules 7, 8 and 9 (`regime`, `resistance` and `envelope`) have almost no source in the book, so they are the first that a better idea should replace.

**Nothing comes from outside.** The model treats nothing as a shock from outside. A crisis is sabotage made more intense (module 6). Boundaries are opened and closed by the pressure of dominant capital against roadblocks (module 9). Government is part of the same order of power as the firms and is never set against them. The only things the model is given are the starting position and the settings. These too are the results of earlier power, and they are given only because a run has to start somewhere.

---

## How modules share a quantity

Several modules act on the same number: a firm's markup. This section describes how the core keeps their work apart, so that each module changes only its own part and the model can say afterwards who did what. It also covers three related things: what the record of a markup means, how a price is worked out, and how payments such as taxes are recorded.

The book gives no rule for any of this. Everything in this section is this model's own. The last part lists it.

### Earnings are worked out from named parts

No module changes a firm's earnings directly. The core works them out for every firm, after every change, from one formula:

> earnings per employee = wage × markup + other income per employee

The markup and the other income are each built from named parts. The code calls a part a component. There are three kinds.

| Kind | What it is | Value that changes nothing | Example |
|---|---|---|---|
| Markup component | A number that multiplies into the firm's markup | 1 | A stagflation lead of 1.3 makes the markup three tenths higher |
| Income component | Money for each employee that is not from a markup | 0 | Interest received from households |
| Cost component | A cost other than the wage, for each employee, counted in wages | 0 | 0.03 is a cost of 3 per cent of the wage |

A cost component enters the firm's price and never its earnings. "How the price is worked out" below explains why it exists. A cost component can be marked as pay: it is what the firm pays its own employees above the wage, or below it if negative. Wage earners receive it, so the wage bill is the wage times each firm's employees and its own pay.

**Each component belongs to one module.** A module registers its components when the run starts. Only the owner may change a component. Any module may read any of them. The core stops the run with a message if a module tries to change a component it does not own, or tries to change earnings or a price directly.

### The components that exist

| Component | Kind | Owner | What it holds |
|---|---|---|---|
| base | markup | sabotage | The markup the firm would have if no gain or loss stood on top of it. For a new firm this is the whole markup, for example 0.10. |
| stagflation lead | markup | stagflation | What is left of the firm's gain over wages from its price rises. A lead of 1.3 says the markup is three tenths higher than it would be without that gain. |
| cost-cutting edge | markup | cost cutting | What is left of the firm's edge over its industry from its yearly draws, or of its lag behind it |
| unsold goods | markup | sales | The part of the markup that a firm outside the top 100 gave up by cutting its price when goods were unsold, and has not recovered. A value of 0.8 says a fifth is still given up. |
| war premium | markup | coalitions | What is left of the markup that a group of firms gained from violence |
| rival cost | markup | boundary contest | What is left of the markup that dominant capital lost to new rivals when a boundary opened |
| resource premium | markup | nature | What is left of the rise in a resource industry's markup towards the aim of its owners |
| size premium | markup, hold on buyers | leaders | The difference in markup between large and small firms of one industry while prices rise or fall |
| protection premium | markup, hold on buyers | protections | The premium of a firm that holds a protection, such as a patent or a licence |
| wants premium | markup, hold on buyers | wants | The premium of a firm that holds more of its industry's buyers than of its capacity |
| public debt income | income | public_debt | Interest received on the public debt less the tax paid towards it. The core fills it in from the module's payments. |
| household interest | income | household_debt | Interest received from households. The core fills it in from the module's payment. |
| burdens off the books | income | externalisation | What the firm gains from burdens it has shifted onto later years. Nobody pays it yet. |
| burdens paid by wage earners | income | externalisation | What the firm gains from burdens it has shifted onto its employees and onto communities. The core fills it in from the module's payment. |
| tax for military orders | income | force | The tax the firm pays for the year's military orders, as an amount below zero. The core fills it in from the module's payments. |
| tax for public employment | income | privatisation | The tax the firm pays for the pay of public employees, as an amount below zero. The core fills it in from the module's payments. |
| sales shortfall | markup, a group of its own | sales | The part of its priced earnings that the firm receives this year, after the loss it books for goods left unsold the year before. A value of 0.9 says a tenth is lost. It is set afresh every year and is 1 when everything was sold. |
| cost difference | cost | cost cutting | How far the firm's cost for each employee stands below the wage (a saving, below 0) or above it (a lag, above 0) as a result of its yearly draws |
| unsold goods carried | cost | sales | What the firm laid out on goods it did not sell. It equals what the sales shortfall takes from the markup, so the price does not move. |
| outlay on wants | cost | wants | The outlay of the firm's industry on shaping what buyers want, for each employee. The module marks it as laid out on what other firms sell. |
| own pay | cost, marked as pay | hierarchy | What the firm pays each employee above the wage, or below it if negative. Larger firms pay more. |

The base, the stagflation lead, the cost-cutting edge and the cost difference belong to modules of the basic set. The rest belong to other modules, and each is present only when its module runs. Three markup components are marked "hold on buyers". The next part explains why they are treated differently. The sales shortfall is alone in a group of its own: it multiplies the markup like any other part, but it is a level that its module sets each year, so the core does not cancel it against the gains and losses of other modules. It is also marked as a part that firms did not receive while their price stayed as it was. A rule that sets a price, such as those of the stagflation, coalitions and nature modules, works on the markup without it, which the core gives as the priced markup. Otherwise a firm that received a millionth of its earnings in a slump would have its markup multiplied a million times by a price rise, and the gain would show in full once its goods sold again.

### How markup components combine

**Most multiply together.** The code calls these components "stacking". A base of 0.10, a stagflation lead of 1.2 and a cost-cutting edge of 1.05 give a markup of 0.10 × 1.2 × 1.05 = 0.126. This is right for gains that do not depend on each other. Three of the stacking parts describe market-wide conditions (`base` among firms that act alone, `unsold goods` and `resource premium`), while the other four (`stagflation lead`, `cost-cutting edge`, `war premium` and `rival cost`) are marked `market_wide=False` because they belong to the incumbents that won or suffered them, so a newly founded firm inherits only the market-wide baseline (`Ledger.market_markup`).

**Three do not, because they are holds on the same buyers.** A dominant position, a patent and a hold on what buyers want are three ways of holding the same customers. Two holds on the same customers do not strengthen each other without limit. The code puts the size premium, the protection premium and the wants premium in one group, named "hold on buyers". This file calls them the three premiums that hold the same buyers. The rule for them is:

1. The largest premium counts in full.
2. Each smaller premium counts for a set part of the amount by which it stands above 1. The part is a setting. Its default is 0, so by default only the largest premium counts.
3. A value below 1 is a discount and not a hold. Every discount counts in full.

**An example.** A firm has premiums of 1.5 and 1.2 and a discount of 0.9.

- With the part at 0, the group gives 1.5 × 0.9 = 1.35.
- With the part at one half, the smaller premium counts for half of its 0.2, and the group gives 1.5 × 1.1 × 0.9 = 1.485.
- With the part at 1, all three multiply, and the group gives 1.62. A part of 1 is the same as plain multiplying.

The result of the group then multiplies with the part of the markup that any firm can have. To set the part for a run, add `--overlap 0.5` or `--overlap 1` to the command.

**Keeping each industry's earnings unchanged across the group.** *Capital as Power* (chapter 12, "Immaterial assets") distinguishes legally sanctioned intellectual property rights, such as patents, copyrights and exclusive licences enforced by government agencies (`protections`), from unsanctioned "goodwill", such as shaping consumer wants (`wants`) and collusive price leadership (`leaders`), while Nitzan (*Inflation as Restructuring*, 1992, chapter 9) notes that direct firm-to-firm redistribution does not alter the labour share of income. In the group, `protections` sets each firm's baseline. `leaders` and `wants` mark their parts `zero_sum`: they move earnings between the open firms of an industry and add nothing to the industry's total priced markup. When a winner's brand or size premium is partly or wholly covered by a protection (or by the other premium), its net gain above the baseline is smaller than the discounts proposed for its rivals, and without an adjustment earnings would vanish with nobody receiving them. After the year's scalings and component changes, the core trims the `zero_sum` discounts on the losing firms of each industry (or, under higher `--overlap` settings where gains exceed losses, trims the `zero_sum` premiums) so that the open firms of each industry earn the exact same total from their priced markups as they would from `protections` alone.

**An example.** Three open firms in one industry employ 100 people each and have a stacking markup of 0.20. The first firm holds a protection of 1.20 and a wants premium of 1.50 (a net gain of 0.30 above its protection when only the largest premium counts). The second firm stands at 1.00 in all three parts. The third firm has a wants discount of 0.50 and a size discount of 0.80, which multiply to 0.40 (a raw loss of 0.60). Left unadjusted, 0.30 of markup would disappear. The core softens the third firm's combined discount from 0.40 to 0.70 (a loss of 0.30) and leaves the second firm at 1.00. The industry earns 100 × 0.20 × (1.50 + 1.00 + 0.70) = 64 from its priced markups, matching what `protections` alone gives: 100 × 0.20 × (1.20 + 1.00 + 1.00) = 64. Check 61 of `checks.py` tests this. The book gives no rule for combining holds on buyers or for a small firm squeezed in two ways, so this balancing rule is this model's own choice. The switch `balance_zero_sum` on `Ledger` (on by default) turns it off for comparisons.

**Moves by an amount are added before ratios multiply.** A module moves its part of the markup in one of two ways:

- by an amount added to the markup that the firm's price asks. The sabotage module (step 7), the stagflation module, the coalitions module and the cost cutting module's drift back do this, because each of their rules works out a number of points of markup, or a change that must add to those points.
- by a ratio. The sabotage module with its step 7 off, the sales module's cut for unsold goods, the cost cutting draws, the boundary contest module's rival cost and the nature module do this, because each of their rules works out a proportion of the markup.

Each year the core adds every amount proposed for a firm and moves its markup once by the sum. A fall is taken out of the margin as in the sabotage module's step 4. The ratios then multiply the result. With a markup of 0.10, a rise of 0.06 and a fall of 0.05 give 0.11. Two rises of 0.05 on a markup of 0.001 give 0.101. Multiplied as ratios, they would give 0.001 × 51 × 51 = 2.6. Each module's part of the markup takes a part of the move. The rises share a rise from the old markup by all of them. The falls share the move from there to the new markup. Each side is shared in proportion to the amounts, and the year's gain is credited to each module by its part. Check 34 of `checks.py` tests this. Adding the amounts is a rule made for this model.

Each of the three modules works out its premium against the part of the firm's markup that any firm can have. A premium therefore does not depend on the other two, and no module chases a level that another module sets.

The book lists such forms of power side by side and gives no sum for them. Goodwill is "a catch-all term for the unsanctioned power to strategically limit industry for differential business gains" (chapter 12, "Immaterial assets"). "The relative effectiveness of these multiple forms of indirect power gets crystallized in the magnitude of differential profit per employee" (chapter 14, "Regimes of differential accumulation"). "Monopoly power, like every other form of power, can be known only by its consequences" (chapter 12, "The markup and the target rate of return"). The book also says that merger serves "to kill three birds with one stone", which suggests that sources of power overlap as much as they add up. It says neither that two holds multiply nor that the larger covers the smaller.

### What each component that multiplies the markup holds

A markup is a small number, so a change of a few points is a large proportion of it. If each module piled up its own changes, one module's record could grow without limit while another's shrank, and the markup itself stayed ordinary. No reader could say what a stagflation lead of 100 million meant. The core therefore keeps the record tidy.

**The rule.** The base is a level. Every other component that multiplies with the base holds only the part of its owner's changes that still stands. A value above 1 is a gain, and a value below 1 is a loss.

1. A gain stands until a later fall of the firm's markup takes it away.
2. A loss stands until a later rise of the firm's markup restores it.
3. The base holds the rest. It is the markup the firm would have if no gain and no loss stood.

**An example.** A firm has a base of 0.10 and a stagflation lead of 1.50, so its markup is 0.15. Next year the sabotage module lowers the firm's markup by 0.03, to 0.12. The fall is taken out of the lead. The record now reads: base 0.10, lead 1.20. It says what a person would say: the firm's markup without its gain from price rises is where it was, and three fifths of the firm's gain from price rises has been worn away.

**How the core does it.** At the end of each year, firm by firm, the core sets what pushes up against what pushes down. Three kinds of thing are set against each other: the gains that stand, the losses that stand, and the change that the sabotage module made to the base that year. The smaller side is cancelled in full. The larger side keeps the difference, and each of its members keeps the same proportion of what it had. The core does this once more after the year's mergers, because a merger can leave a gain beside a loss in one firm.

**What it does not change.** It changes no firm's markup, earnings, price or capitalization. It credits no gain to any module. The division of each year's gain among the modules is worked out first and is not affected. So the gain credited to a module over a run still records everything that module did, and its component records only what is left.

**What the record looks like.** In a run of the basic set over 119 years from 300,000 firms, the base of every firm stayed between 0.032 and 0.59, the stagflation lead between 1 and 2.3, and the cost-cutting edge between 0.23 and 4.7. The lead of the middle firm rose to at most 1.5 in a period of stagflation. This is what the book says of the gains from inflation: "they last only as long as the underlying bout of inflation continues" (chapter 16, "Capitalization risk").

**What has no source here.** The book supports the direction, since it calls the gains of inflation "short-lived". It gives no rule. This model makes three choices. A fall of the markup is taken out of standing gains before it lowers the base, and a rise restores standing losses before it raises the base. When several gains or several losses stand in one firm, each gives up the same proportion. Every component that multiplies with the base takes part, including those of optional modules. None of the three affects any figure of the model except the values of the components themselves.

The core has a switch, `netting`, which is on by default. With it off, the core keeps the full piled-up record. The switch is kept only for comparisons.

**What is doubtful.** Nobody has tested the order in which gains are worn away when a markup falls. And the tidy record hides a doubt about the rules themselves: two rules that push one markup in opposite directions for decades should be questioned, however readable the record.

### Tests of the rules for the three premiums that hold the same buyers

The rules for the three premiums make six choices. Each was tried against an alternative in runs of 60 years from 300,000 firms. Two runs that differ only in their random numbers differ by about 2 per cent, so smaller differences show nothing. Each alternative is a switch that is off by default. None has a source, and none is meant for use outside comparisons.

| Choice | The rule as it stands | The alternative and its switch | What the comparison showed |
|---|---|---|---|
| How much of a smaller premium counts | Nothing | Half of its excess over 1, or all of it: `--overlap 0.5` or `--overlap 1` | It matters only where the protections and wants modules run together. There, counting everything gave 11 to 13 per cent more differential capitalization after 30 years, 4 per cent more after 40, and no clear difference after 60. |
| Discounts | Every discount counts in full | The deepest discount counts in full and the others in part: `--discounts-overlap` | No measurable difference in differential capitalization |
| Differences that other modules left | The price leaders module sets its own difference by size and leaves others alone | Its premium also cancels differences by size left by other modules: `levels_others` in the price leaders module | No measurable difference |
| What a protection premium multiplies | The firm's own markup | The premium is set so that the protected firm stands at one and a half times its unprotected neighbours: `against="neighbours"` in the protections module | No difference before the first period of stagflation. About 3 to 5 per cent more after it, from one run only. |
| The end of a wants premium | It ends in the year the hold is lost | It fades over years: `fade` in the wants module | 2 to 3 per cent less after 30 years and no difference later |
| The three premiums form one group | Yes | Each multiplies separately, which is the same as `--overlap 1` | See the first row |

In every run, with every switch, the year's gain divided among the modules with nothing left over.

Three things are still doubtful.

- **The part of a smaller premium that counts has no source.** The book gives no ground for 0, for 1 or for anything between. It is a choice for whoever uses the model.
- **A protected firm pays for a hold on wants that adds nothing to its markup.** The wants module does not know whether its premium counts.
- **Most comparisons used one set of random numbers.** The differences found after the first period of stagflation need several before they can be relied on.

### Mergers, new firms and dissolved firms

**In a merger,** the employees and the earnings of the two firms add, and the capitalization of the new firm is the sum of the two. The buyer pays for what it buys: see "Sales of firms and shares" below.

- Each income component and each cost component becomes the sum of the two firms' amounts, spread over the employees of both. The value of what the two firms sell is therefore the same before and after.
- Each markup component other than the base becomes the average of the two firms' values, weighted by what each firm earns from its markup. A buyer that earns 300 from its markup with a lead of 1.5, and a bought firm that earns 100 with a lead of 1.0, give a lead of (300 × 1.5 + 100 × 1.0) ÷ 400 = 1.375.
- The base is then set so that the new firm's earnings from its markup are exactly the sum of the two.

**A new firm** takes the average base of its industry and the no-change value of every other component, unless the module that founds it says otherwise. The green-field module does say otherwise: it gives a new firm the average of the part of its industry's markup that any firm can have, and that goes into the new firm's base. A new firm has no cost component unless the module that founds it gives one.

**A firm that closes in a year neither buys nor is bought in it.** Modules propose purchases and closures at the same time, from the list of firms at the start of the year. The core leaves out of the year's mergers every purchase whose buyer or target closes. It also leaves them out of the published record of purchases, `firms_bought`. It takes the employees of the firms left out off the published merger volume, `merger_volume`, which counts employees bought as a part of all employees at the start of the year. Nobody pays for a purchase left out. A firm that a closing firm planned to buy stays in the list with its own employees and its own debt. A firm that closes as another firm planned to buy it ends with its own debt, which the module that closed it writes off, and its employees count among those of the closed firms. So no debt is both kept by a buyer and written off, and no debt leaves the list without a record.

**A dissolved firm** takes its components with it. A holding that the barriers module forces a firm to sell keeps every component of the seller, and so it keeps the seller's price. The exception is the components that record transfers: the seller received and paid the year's transfers, so the holding starts with none. The holding takes the part of the seller's debt that goes with its employees, as the seller's debt stands after the year's other changes, and the seller keeps the rest.

### How the gain from the three premiums is divided among modules

"What happens in one year" says that the model divides each year's gain among the modules exactly. For most changes this involves no choice. The change in a firm's earnings is split between its markup and each income component in proportion to the money each added. The change in the markup is split among the wage, each component that multiplies with the base, and the group of three premiums, in proportion to how far each moved. The module that changed the wage is credited with the wage's part.

A choice is needed only inside the group of three premiums, because its result depends on which premium is the largest. Each module is credited with the average of what its own change adds, taken over every order in which the year's changes to the group could have been applied. With two modules this is the average of two cases: the module's change applied first, and applied second. This way of sharing is known as the Shapley value. It treats every module alike, so the order in which modules are listed cannot matter.

### How the capitalist share counts income

The capitalist share is the earnings of all firms as a part of all income. The core counts each income once. A payment such as household interest has a payer whose income is already counted, so it adds nothing to all income. In the externalisation module, the gain from burdens that fall on later years is paid by nobody in the model, so it is added to all income. The gain from burdens on employees and communities is paid by wage earners, so it is not.

### How the price is worked out

**A firm's price is its cost plus its markup.** No module changes a price. The core works out every price, after every change, from one formula:

> cost per employee = wage × (1 + the sum of the cost components)
>
> price = cost per employee + wage × markup

If the wage is 100 and the markup is 0.10, the price is 110. If the firm also has a cost component of 0.03, the price is 113.

The price is the price of what one employee makes in a year. The model does not count goods.

**What the theory says.** Chapter 16, "Depth: internal and external", says that "earnings per employee can be decomposed into three elements": "(1) unit price, (2) unit cost and (3) units per employee". Its equation 1 reads: earnings per employee = (unit price − unit cost) × units per employee. The chapter then treats "lowering unit cost faster than the average" and "increasing unit price faster than the average" as two different routes.

Chapter 12, "The markup and the target rate of return", reports how firms say they set prices: "they started by calculating what they considered to be 'normal' unit cost (namely the cost at 'normal' levels of output); they tacked onto this cost a 'conventional' markup; and they kept the resulting price stable in the face of cyclical variations in demand". A footnote gives an example: "If the 'normal' volume is 100 million units and the 'normal' unit cost is $20, the firm needs to add a 10 per cent markup and set its unit price at $22." The next section, "Pricing and incapacitating", says that "the profit target and markup built into the price reflect the firm's power".

So the book gives the relation: a price is a cost with a markup added, and earnings are the price less the cost. It gives no list of costs. It also warns that it uses "the concepts of 'productivity' and 'inputs' here from the what-you-see-is-what-you-get perspective of capitalist executives".

The model holds the book's "units per employee" at one for every firm, because it has no account of productivity. The book says the productivity gains of dominant capital "were more or less the same as the social average" (chapter 16, "'Productivity' gains"). With that, the formula above is the book's equation 1 read backwards.

**The rules that follow.**

1. A module that raises a markup raises the price by exactly what the rise adds to earnings. It proposes no price.
2. A premium that does not count in the group of three premiums is not in the markup, and so it is not in the price.
3. A module that wants to move a markup without moving the price must say what happened to cost. It does so by moving a cost component of its own the other way.
4. A cost component is counted in wages, so the cost rises when the wage rises.
4a. A firm's own pay is part of its cost. The markup is tacked onto it, as the book's passage says, so higher pay raises the price and leaves earnings as they were.
5. Other income, such as interest, is not a receipt from sales and is no part of the price.
6. A component that starts a run at a value other than its no-change value alters the opening prices. A module registers such a component in a step of its own, which the core runs for every module, in the alphabetical order of their names, before any module starts. Every module therefore reads the same opening prices. Only the wants module needs this.

**Which changes move the price and which move the cost.**

| Module | What it changes | Price or cost |
|---|---|---|
| sabotage | The markup of an industry | Price. Each firm's price moves with its own markup. |
| stagflation | The wage, and the markup of each firm | Price. The new markup is the one at which the wage and the markup together have risen by the firm's price rise. |
| cost cutting | The edge of each firm | Cost for the yearly draw. Cost for the part of the drift back that removes a saving or a lag that stands. Price for the rest of the drift back. |
| sales | The markup of every firm | Price for the cut that a firm outside the top 100 makes. Cost, named "unsold goods carried", for the earnings that a firm priced for and did not receive. |
| leaders, protections | One of the three premiums that hold the same buyers | Price, and only as far as the markup counts the premium |
| wants | One of the three premiums that hold the same buyers, and the outlay | Price for the premium. Cost, named "outlay on wants", for the outlay. |
| coalitions, nature, boundary contest | A premium or loss that multiplies with the base | Price |
| public debt, household debt, externalisation | An income | Neither |

**The three cost components.**

- **The cost difference** belongs to the cost cutting module. Module 5 describes it.
- **The unsold goods carried** belong to the sales module. A firm whose goods were partly unsold paid the wages for all of them and was paid for some. Its earnings fall and its price stays. The module says so by entering, as a cost, exactly what the shortfall takes from the markup. The cost is set afresh each year and is zero when everything was sold.
- **The outlay on wants** belongs to the wants module. Chapter 9 says that estimates of advertising leave out "sales promoting expenditures buried in the 'cost of production'". Each year the module sets this cost, for every firm of an industry, to the industry's average outlay as a part of earnings, times the industry's markup.

**What the price level shows.** With the basic set, the average price stays within 0.1 per cent of the wage times one plus the average markup. With the wants module on, it stands up to 11.6 per cent above, which is the outlay on wants.

**What has no source here.** The price is worked out for what one employee makes in a year, with no count of goods. A cost component is counted in wages. Each module decides whether its change to a markup is a change of price or of cost. The cost cutting module's drift back is split between cost and price. A merger adds the costs of the two firms. Nothing keeps a cost inside a range.

**What is doubtful.**

1. The cost of unsold goods is set at the start of a year. If another module moves the same firm's markup during that year, the firm's price moves by slightly more or less than that module intended. The model does not say what happened to the goods.
2. The cost cutting rule wears away gains that have nothing to do with cost, and that wearing away is recorded as a fall of price.
3. A cost component rises with the wage. For a firm that carries one, the price therefore rises by slightly less or more than the stagflation module intended. The book does not say what a cost other than the wage should follow.
4. The outlay on wants is worked out on the whole markup of an industry, premiums included. A firm founded during a year carries no outlay until the next year.
5. The model has no count of goods. A firm that cuts its costs keeps its price here, where the book also allows it to sell more for each employee.
6. A new firm's markup is still lower than its industry's by the year's rise in the wage (see module 3). Its price agrees with that markup.
7. A ratio from one module multiplies the amounts of the others after they are added. So a cut of a firm's markup by a tenth for unsold goods takes a tenth of a rise from price rises in the same year. The book gives no rule for this order.

### The record of transfers

**A transfer is money that passes from a payer to a receiver and is not the price of anything.** A tax is a transfer, and so is interest. A markup is not: whoever buys pays it in the price. The core keeps a record of every transfer, and both sides are always named.

In the basic set only the debt module proposes transfers, and only once the government has borrowed. Other modules propose most of them.

**A loan is a transfer that is no income.** When owners lend the government money, each firm pays its part out of its earnings of the year, and its earnings do not fall: its owners have bought a bond, not lost income. When the government repays them, the firms receive the money and their earnings do not rise. The core settles a loan as it settles any transfer, and the record of the year shows what was lent and repaid. For example, three firms earn 50, 50 and 40. They lend the government 10 each, and the government pays the 30 to wage earners. The firms still earn 50, 50 and 40.

### Sales of firms and shares

**A sale is a price that is paid in full.** When a firm, a part of a firm or shares in one change hands, the buyer pays the seller in the year of the sale. The core records the payment with its payer and its receiver, as it records any price. Like any price, it is no income to anybody.

- **A firm that buys** pays whatever its earnings of the year. It pays from what it kept, and lenders lend it what it lacks. The sales module books that loan the next year, and the failure module adds it to the firm's debt. A sale does not cut what the firm pays out to its owners, as other prices do. Brav, Graham, Harvey and Michaely (2005) find that managers keep dividends and raise outside money or delay investment instead.
- **The owners of firms**, as a class, are a party to sales. They receive the price of the firms and shares they sell, and they pay out of the money they have. The core does not hold their money. The sales module adds what they received to the money owners have for equipment and to lend, and takes off what they paid. They do not spend it on goods.
- **A party that holds money**, such as a fund, pays out of what it holds. If it cannot pay a sale in full, the core stops the run.
- **A party that holds part of a firm that is sold** is paid for its part. A module that keeps such holdings declares them to the core. The owners module does so for its two kinds of fund, and the cross-border ownership module for the foreign groups. The owners of firms receive the rest.

**What is sold, and who pays.**

| Event | Buyer | Seller | Price |
|---|---|---|---|
| A merger (core, for the mergers and second country modules) | The buying firm: 0.51 in cash as far as it can pay without borrowing, the rest in its own shares | The owners of the bought firm; a fund is given shares for its part | Its worth at the start of the year times 1.45 |
| A forced sale (barriers module) | The owners of the new firm: 0.83 in money they put in, 0.17 in shares of the new firm | The selling firm | The part's worth, by employees, times 1.45 |
| A purchase across the border (cross-border ownership module) | The firms of the buying group, by their employees, in the buyer's currency: cash as for a merger, the rest in their shares | The firm's direct owners; a fund keeps its part | The direct part of its worth times 1.45, at the year's exchange rate |
| A sale back across the border | The local owners of firms, in their own currency | The firms of the foreign group, by their employees | Its worth times 1.45 |
| Shares bought by funds (owners module) | The two kinds of fund, out of what was paid into them | The direct owners | The worth of the shares |
| Shares bought by the sovereign fund (module 38) | The fund, out of the money it held at the start of the year | The direct owners | The worth of the shares |
| Insiders' trades (hype module) | Insiders for what they buy, outsiders for what insiders sell; the core books the difference | The other side | The worth of the shares |

The premium of 0.45 is the average offer premium for US public targets (module 4 gives the source). A payment in the buyer's shares is an exchange of ownership: no money moves, and the core records it with its payer, its receiver and the worth of the shares. In 15,368 US acquisitions by public bidders from 1981 to 2017, purchases of private firms were paid all in cash in 40 per cent of deals, all in shares in 39 per cent and with both in 21 per cent; purchases of subsidiaries in 76, 11 and 12 per cent (Dessaint, Eckbo and Golubov 2024, as reported by Eckbo, Malenko and Thorburn 2025, Table 2). Counting half of a mixed payment as shares, the model has a buyer pay 0.49 of the price of a firm in shares and 0.17 of the price of a part of a firm. A buyer that cannot pay the cash part out of what it keeps after its payout pays the rest in shares too, so lenders lend for a sale only what a buyer's own money falls short of in the account of sales. The core's check of the books at the end of each year finds that every sale was paid in full and that what the payer paid is what the receivers received.

**A write-off is not a transfer.** When lenders write off debt owed by a firm or by a party, no money moves and nobody receives anything. The core still records who bore the loss. A module proposes a write-off with the debt written off for each firm (or the total amount when a party such as `WAGE_EARNERS` owes it) and names the holder: the owners of firms, a party that a module has named, or each holder with the loss charged to it. The failure module and the household debt module (`finance_holds` on) name each holder: each lender firm is charged what it held of the debt written off, and any holders outside the list of firms the rest. The core checks that the losses charged come to the debt written off. It records the debtor (when a party owes it), the holder, the amount, what was charged to firms and to each party, the part owed by firms that close in the year, and what those firms were worth at the start of the year.

**Interest in pairs.** Interest on a loan goes to the holder of that loan. A transfer from firms to firms can name, for each payment, the firm that pays and the firm that receives. A firm that can pay only a part of what it is asked pays that part of each payment, and each receiver gets what its own payers paid. The failure module pays the interest on firms' debt this way.

**What the theory says about who pays.**

- On the public debt: the government bond "marks the first systematic capitalization of power, namely, the power of government to tax" (chapter 13, "The government bond"). The first lenders to kings received "a royal promise to augment his capital with future taxes" (chapter 13, "Absorbing power: state finance"). Whoever holds the bond is paid by whoever pays the tax.
- Hager states the condition: "If the group that receives the interest payments on the public debt (that is, the public creditors) is not the same as the group that pays the taxes that finances those interest payments (that is, the taxpayers), then the public debt will serve as a mode of redistribution from the latter to the former" ("What Happened to the Bondholding Class?", 2013).
- On bailouts, the book says only who receives them: "massive bailout packages for dominant capital" (chapter 17, postscript). The authors' earlier book, *The Global Political Economy of Israel* (2002), says how one was paid for: "the government stepped in with a massive bailout plan, which turned the banking stocks into government bonds for five years, redeemable at 60 per cent of their value one week before the crash" (chapter 4). It adds that the plan which followed brought "a significant wage erosion", and that "those who benefit from instability are often different from those who foot up the bill" (chapter 1).
- Tim Di Muzio and Richard Robbins say that in 2007 and 2008 "the claims of capital or creditors were the first honored, even if that required taxpayer bailouts, or the taking of money from other public resources (e.g., education health and welfare) or from labor's share of the national income" (*Debt as Power*, 2016, chapter 1).
- On privatisation, the book says that services are handed over by "giving/selling them to dominant capital" (chapter 17, footnote). The 2002 book says that state assets went to favoured owners "at bargain prices", that one buyer "ended up getting it for a song", and that the workers who had owned one group of firms "never saw a cent of the proceeds" (chapters 1 and 6).

The literature gives no rule for keeping such a record and no figure for any of these payments.

**The rule.**

1. A module proposes a transfer with a label, a payer, a receiver and an amount. The core refuses a transfer with a side it does not know.
2. A side is either firms or a party that is not a firm. The core knows two such parties from the start: wage earners and the government. A module may name more when the run starts. The public debt module names two: the richest one per cent of households, and holders of public debt that the module does not follow. Module 17 (war and the armed forces) names the armed forces.
3. No payer pays more than it has in the year. A firm has its earnings of the year before any transfer. Wage earners have the year's wages. The government has what it received in earlier years and did not pay out, plus what it receives this year. A party that a module names can only receive, unless the module says that it holds money as the government does. A module can also say that a party spends all it receives, in the same year, on what firms sell. Such a party holds nothing. The armed forces are one: they spend what the government pays them on military orders.
4. A payer asked for more than it has in a settlement stage pays each of its transfers in that stage in the same proportion. What a payer does not pay, the receiver does not get. So a government that collects less tax than it expected pays less interest.
5. The core settles transfers after the year's hiring, markups and wage are known, and before the year's mergers. No firm can be charged more than it earned and received. A firm that closes in the year employs nobody in it and sells nothing, so it pays nothing, receives nothing and lends nothing. A firm with no employees receives nothing. What a transfer gives to firms goes to the other firms in the same proportions.
6. Transfers settle in a fixed order that matches how corporate profit and public finance work, so the result does not depend on the order in which modules are listed:
   - first, borrower interest paid by firms and households (`first=True`), so lenders receive interest before paying their own funding costs and taxes;
   - second, wage earners' other payments (such as shifted burdens) and firms' pre-tax business charges (lenders' funding interest, industry-body dues, restructuring fees and employer pension contributions);
   - third, corporate taxes on earnings, evaluated at each module's enacted rate on each firm's pre-tax profit after the year's changes and pre-tax charges;
   - fourth, after-tax payouts to owning funds and takeover prices;
   - fifth, parties that hold money, with the government's deficit loan settled alongside its outlays so that firms can lend out of the public-debt interest they receive in the same year.
7. Owners lend the government what it is short of. The core adds up what each module leaves the government short of, after re-sizing corporate taxes on the year's realized pre-tax profit. It adds any tax or price the government will not collect from closing firms or payers short of income. The government first uses the money it holds. Owners lend it the rest, each firm in proportion to what it has left after taxes and non-loan charges, including public-debt interest received in the same year. So no firm is asked to lend more than it has, and the government pays all it was asked whenever its outlays outside the list of firms do not exceed all taxes, opening government cash and corporate income. In a year when outlays outside the list of firms exceed that whole sum, every firm lends all it has and the government pays each of its outlays in the same proportion. What the government has to spare repays the holders of its debt: firms, households and the holders that the public debt module does not follow, each in proportion to what it holds.
8. For each module, the core works out what each firm received less what it paid, and enters it in an income component that the module owns and cannot set by hand. The amount is replaced every year. A new firm starts with nothing in these components, even when it is a holding sold off from another firm.
9. The core keeps the year's record: every transfer with its payer, its receiver, the amount asked and the amount paid, and for every party what it received, what it paid and what it holds. Modules can read the next year the amounts asked and paid under each label, and what firms received under it less what they paid. That total always equals the total of the firms' income components that record transfers.

**Examples.** A firm that is asked for 100 and has 40 pays 40. A government that is asked for 90 and has received 50 pays five ninths of each payment. Wage earners who are asked for more than the year's wages pay the year's wages.

The wage itself is not changed by a transfer. The government in this record is the party that taxes and pays. It is set against nobody, which follows the book's view that governments and corporations are parts of one order of power.

**Which modules use the record.**

| Module | What it records |
|---|---|
| debt (main) | Once owners have lent the government money, three transfers. Firms and wage earners pay the tax that the holders of the debt press for, and the government repays as much to the holders as a loan. |
| public debt | Six or seven transfers. Firms and wage earners pay the tax to the government. The government pays the interest to firms, to wage earners (for the households outside the richest one per cent), to the richest one per cent of households, and to the holders that the module does not follow. Each holder is paid interest on what it holds. Owners lend what the tax does not cover, or the holders are repaid what it collects beyond the interest. |
| household debt | One transfer: wage earners pay the interest and firms receive it. The money lent and the money repaid are not transfers; with the sales module keeping money stocks, bank loans to households create deposits and cash repayments extinguish them, while loans held outside finance move money between non-bank owners and wage earners. |
| sales | Up to four transfers: the tax for pay to people out of work, that pay, and what owners lend for it or are repaid. It reads the record to work out what wage earners, the government and owners had to spend. |
| force | Up to four transfers. Firms and wage earners pay a tax for military orders to the government, owners lend it what the tax does not cover or are repaid, and the government pays the armed forces, which spend it on the orders. |
| privatisation | Up to four transfers. Firms and wage earners pay a tax to the government, owners lend it what the tax does not cover or are repaid, and the government pays wage earners as the pay of public employees. |
| slump spending | One transfer: the government pays government agencies that spend it on what firms sell in a slump. No tax is raised for it, so owners lend the government the money. |
| externalisation | One transfer: wage earners pay firms for the burdens that firms have shifted onto employees and communities. |
| risk shaping | No transfer. A bailout lowers the top 100's risk, which raises their worth. No money moves, so it adds nothing to the government's debt. |
| privatisation | For a takeover, the 100 largest firms pay the government a part of what it is worth. The payment is a price: it is no income to anybody and gives nobody a holding. The government repays the holders of its debt with it in the same year. |
| barriers | The owners of each new firm pay the firm that was forced to sell it, as a sale. |
| cross-border ownership | The firms of a group pay for each firm they buy across the border, and local owners pay the group for each firm sold back, as sales. |
| owners | Wage earners and the owners of firms pay into the two kinds of fund, and the funds pay the direct owners for the shares they buy, as sales. |
| hype | Insiders and outsiders pay each other for the shares that insiders trade, as a sale. |

The core itself books each merger as a sale (see "Sales of firms and shares").

A bailout does not appear as a transfer. It is a guarantee: in the Israeli case the bonds took the place of the shares, so the owners' worth was counted once. The model books it once, as the fall in risk, and adds no debt that nobody lent. The price of a takeover goes to the government, which repays the holders of its debt with it. What the government owes is then paid for, year after year, by the tax for its interest, and the public debt module records that tax and that interest.

**Money that is spent on goods is not a transfer.** A cost in a price is paid by the buyer and received by whoever sells what the cost buys. A module can mark a cost as laid out on what other firms sell. The wants module does: chapter 9 reckons "a 15 per cent markup on these advertising expenditures", so the outlay on advertising is the sales of firms that sell advertising. The sales module counts such a cost as goods that firms buy from firms.

**What has no source here.** No source says who pays the taxes for military orders and for public employment. Each is a rate on every firm's earnings and a rate on wages, which is charged on the pay of public employees too. The two rates start equal, as in US data (`wage_tax`). Each rate is set in law in the module's first year with anything to pay, and then moves with the government's account: owners have it cut after a surplus, it rises after a deficit, and the rate on earnings wears down each year (the debt module). Owners lend in proportion to what their firms have left after the year's taxes and non-loan charges, including interest and wage-earner payments received the same year. Each holder is repaid in proportion to the public debt it holds. Any tax a firm cannot pay is borrowed in the same year. Wage earners pay in money for burdens that firms shift onto employees and communities. A payer who cannot pay in full within a settlement stage pays every transfer in that stage in the same proportion. The households outside the richest one per cent are counted as wage earners. A bailout is booked as a fall in risk alone, and its worth, the rise in capitalization it brings, is a readout only. The part of its worth that dominant capital pays for a takeover is a plain setting with no source (`price_part` in the privatisation module, one half).

One number in the core is an allowance for rounding and not a rule. A firm that pays out all it has keeps one part in a million million of its earnings, because the sum that divides the year's gain among the modules cannot handle earnings of exactly nothing.

**What is doubtful.**

1. A bailout is a guarantee that is never called on. The government never pays out on it, so no tax pays for it, although the literature says that taxpayers bear it.
2. The price of a takeover has no source. The owners of the buying firms pay it out of their earnings of the year, as they pay a loan, so the firms' earnings do not fall.
3. The earnings on privatised employees are a markup and are paid in the price. What the government goes on paying to the firms that run a service after a takeover is not in the record.
4. One kind of money still has a side missing: the gain from burdens that firms shift onto later years, which nobody pays. Military orders are paid for by tax alone, and no bonds are sold for them.
5. Each module sets its corporate tax rate on the figures at the start of the year, and the core evaluates that rate on pre-tax profit after the year's changes. The public debt module's own readouts still report the start-of-year figures rather than the amounts settled at the end of the year.
6. A firm that pays all it has is left with almost no earnings, and its capitalization falls with them. No rule says what should happen to such a firm.
7. Wage earners lose part of their wages to tax and interest, and nothing in the model responds. The core publishes the loss so that a later rule can use it.

### What is added to the literature in this section

Nitzan and Bichler give no rule for how several sources of power over the same buyers combine. The following rules are this model's own, with no source:

- dividing the markup into named components
- the choice of which components multiply and which overlap
- the rule for the three premiums that hold the same buyers, its treatment of discounts, and the setting for the part of a smaller premium that counts
- putting the three premiums in one group
- the weights used in a merger
- the way the gain of the group is divided among its members
- the rule that cost cutting does not wear down a hold on buyers, which the book supports in direction only
- keeping in each component that multiplies with the base only what still stands
- working out the price from the wage, the markup and named costs
- the record of transfers and its rule for a payer who cannot pay in full

A different choice in any of these would give different results. None has been tested against historical data.

## Checks the model makes on itself

**The guard.** After each year's changes, and again after the year's mergers and foundings, the core examines every firm. It stops the run with a message if any firm has:

- employees that are negative or not a number
- earnings per employee that are negative or not a number
- hype or risk that is not a number or not above zero
- a markup component that is not above zero
- a cost per employee, wage and cost components together, that is not above zero

The message gives the year, how many firms are affected, and which modules changed those firms that year. The guard tests for impossible values. It does not hold any number inside a range.

**The check of the books.** At the end of each year the core checks the stocks it keeps against the flows of the year:

- no firm paid more than it had in the year, and wage earners paid no more than the wage bill
- the money that the government, and any other party that holds money, holds changed by what it received less what it paid, and is not below nothing
- each firm's and each other holder's holdings of the public debt changed only by what it lent the government and was repaid, and no holder was repaid more than it held
- the government's debt that the debt module reports is what all holders held at the start of the year
- a debt that a module declares, such as household debt, changed by what the module publishes as lent, less what it publishes as repaid and written off, and comes to the money owed that the module publishes
- firms' own debt, kept as a book of loans by the failure module: every loan has a borrower and a holder, a lender firm or the holders outside the list of firms; no firm holds its own debt; no loan is owed by or to a firm that closes in the year; what each firm owes is what its loans come to; and the book changed only by what the module publishes as lent, repaid, written off and cancelled
- a write-off that names each holder's loss: the losses charged come to the debt written off
- when the sales module keeps stocks of money (`Ledger.add_money`): no firm and no party holds money below zero, the firms' money comes to the published `firms_money`, a buyer in a merger takes over all its targets' money, a new firm starts with no unbacked money, and all money held by firms, wage earners, non-bank owners and parties changes over the year only by the bank deposits created less the bank deposits extinguished by cash repayments
- no firm that closes in the year is also bought in a merger, named in `firms_bought`, or spun off into a new firm
- in a merger the buyer takes over all its targets' holdings, and a new firm holds nothing

Two more checks guard the core's own arithmetic, and cannot catch a fault in a module:

- in each transfer, the receivers received what the payer paid, and the payer paid no more than it was asked
- each income component that records transfers, added up over firms, is what firms received less what they paid under its module's transfers

The core works out both sides of a transfer from one amount, so what owners, wage earners and the government receive adds up to what was paid by the way the core settles transfers, not by a separate check.

A firm that closes takes with it the debts it is owed, as it takes the debt it owes. Its owners lose its capitalization, which priced the interest it received. The core lists what ended in the year's results.

When a check fails, the core stops the run. The message gives the year, what does not balance, the module that caused it and the gap. The core allows a gap only as large as rounding by the computer: one part in a thousand million of the amounts compared. For a sum over firms the amounts are never taken as less than all income in the year. For example, in a year with an income of 100,000, a debt repaid in full may leave 0.0001 owed, and no more.

**The checks.** `checks.py` runs sixty-seven tests of the bookkeeping. All must pass. The table lists some of them.

| Check | What it tests |
|---|---|
| 1. Stillness | With no modules, nothing changes. |
| 2. Identity | Differential capitalization equals breadth × depth × hype ÷ risk, each measured for the top 100 against the average. |
| 3. Attribution | The year's gain divides among the modules with nothing left over, in either order of listing. |
| 4. Averages | Founding 1,000 small firms raises the differential capitalization of a top group that has not changed. |
| 5. Formula | With fifteen modules on, earnings per employee equal wage × markup + other income for every firm. |
| 6. Ownership | The core refuses a change to a component by a module that does not own it, and a direct change to earnings. |
| 7. Overlap | The worked example of the three premiums above comes out at 1.35, 1.485 and 1.62. |
| 8. Attribution with overlap | With two modules in the group of three premiums, the gain still divides with nothing left over, in either order of listing. |
| 9. Guard | A change that makes employee counts negative stops the run. A merger that names one firm as the target of two mergers, a firm as both buyer and target, or a firm that another merger of the year has bought is refused before any change of the year, with a message that names the module. |
| 10. Founding | The green-field module takes no employee from an existing firm, and a new firm starts without a premium it does not hold. Both hold with new firms of one size and with sizes drawn from the Census table. |
| 11. Levels | With the basic set and every other module that does not do the job of one in it, for 60 years, no firm ends a year with a gain standing beside a loss, and no base lies above the highest markup seen in the run. A stop by the core's guard, or a markup that is not a number, fails the check. If fewer than 1 in 20 people still have work, the years before that one are tested. With the netting of the record switched off, a component stands at least 8 times further from 1 than any does with it on. |
| 12. Price | A firm with a wage of 2, a base of 0.1, premiums of 1.5 and 1.2 in the group of three premiums and a cost component of 0.03 has a price of 2.36. The core refuses a direct change to a price. Every price equals the formula in every year. |
| 13. Transfers | The worked examples of transfers above come out as stated. Owners who lend the government keep their earnings, and so do owners who are repaid. Once owners have lent the government 1,000, the debt module has it tax and repay 50 the next year and 47.5 the year after; with nothing lent it proposes nothing. No transfer is paid above what was asked or above what its payer had. Runs with modules listed in opposite orders give identical figures. |
| 14. Sales account | The worked example of the sales module comes out as stated. In every year of long runs, what firms offered equals what wage earners, the government, owners and firms bought plus what was unsold, and no buyer spent more than the record of transfers and money stocks shows it had. Firms pay every tax on earnings in full; the government, wage earners and lenders pay every transfer in full whenever the government's outlays outside the list of firms do not exceed all taxes and corporate income, and in any partial-set year beyond that limit every firm lends all it had. A stop by the core's guard fails the check, and if fewer than 1 in 20 people still have work, the years before that one are tested. The money balances: wage earners and the government buy with what they have and carry the rest, and owners and firms never hold money below zero. What firms received in transfers is the same in the record and in the firms' own components. The long runs include the barriers module, whose sold holdings are new firms. The second worked example, for the tax, comes out as stated, and the government's borrowing in the account equals what the record of transfers shows owners lent. Opposite listing orders give identical figures. |
| 15. Failure | The interest that firms owe adds up to the total that lenders take. A firm that closes leaves the list and its employees are without work. A top-100 firm that fails stays. With the module switched off nothing fails. In the long run of this check owners keep every firm, so every closure is one by lenders, and every firm that closes was worth less than it owed. When some firms are bought and others close in one year, the year's gain still divides with nothing left over. |
| 16. Payers | The armed forces receive exactly the military orders that the government pays and hold nothing. The government pays out everything it collects and borrows and keeps nothing. Firms pay every tax on earnings in full, and the government pays every transfer in full whenever its outlays outside the list of firms do not exceed taxes and corporate income; in any partial-set year beyond that limit every firm lends all it had. Wage earners pay in full for the burdens on employees and communities. The outlay on advertising is on both sides of the sales account. |
| 17. Unemployment and the share | In the sabotage module, with unemployment held at 5 per cent the capitalist share does not move. Held at 15 per cent, it rises by 1 point in the first year and stands 3 points higher after 40 years, where it has stopped rising. Held at 4 per cent, it stands 2.6 points lower. |
| 18. Second country | With the border open and 26 firms of the second country tied for fifth place in capitalization, the second country module's purchases never name a firm bought in the same year, and never buy a firm that bought. In 15 years through the core, with a tenth of firms closing each year, the module's counts of employees bought inward and outward, its roadblocks and its volume of purchases inside the second country match the purchases the core made, once the module has read the core's record the next year. |
| 19. Public debt tax | Firms whose earnings, after what they paid other modules the year before, are below nothing are asked for no tax for interest on the public debt. With 60 firms, all of them in the top 100, every readout of the module stays a number. |
| 20. No earnings | When wage earners pay 500 of a wage bill of 1,000 to owners who do not spend it, 500 is unsold against priced earnings of 150. Each firm keeps the allowance for rounding of its markup, and the run goes on. Owners lend the firms the other 350, 210 and 140 in proportion to their priced earnings, and the failure module adds it to their debts. The next year owners, who earned next to nothing, buy next to no goods. A top-100 firm whose rate is −0.5 and that holds back 0.9 for want of sales keeps 0.05 of its employees. |
| 24. Idle equipment | A firm with equipment for 100 jobs that dismisses 50 people and takes 30 back on builds nothing, and the equipment of its 50 idle jobs wears to 45 in a year. A buyer takes over its target's equipment. When another firm hires 20 people beyond its equipment, the sales module counts equipment of 60 wages. |
| 32. Own markups | With step 7 of the sabotage module on, the one top-100 firm of an industry goes from a markup of 0.1000 to 0.1183, a small firm beside it to 0.1002, and a firm with a tenth of an industry that nobody holds to 0.1020. With the step off, all ten firms of the first industry go to 0.1183 and the second industry does not move. |
| 35. Production held back firm by firm | When buyers of equipment spend 460 of the 575 that their industry offers, the top-100 firm in it keeps 80 per cent of its employees and seeks the other 20 per cent by buying firms. The top-100 firm that sold everything keeps all of its employees, and so does the small firm that sold 80 per cent. With `held_by_firm` off, both top-100 firms hold back 8 per cent together. |
| 38. Sizes of new firms | Of about 200,000 new firms drawn by the green-field module, the part in each Census size class lies within 0.01 of the part in the Census table, and the new firms employ what was put into them, within 1 per cent. The average new firm is 0.25 of the average firm. |
| 39. A bailout booked once | In five years of complete crisis the bailouts raise the worth of the top firms and add nothing to the government's debt. Firms lend the government 500 and hold 500 of its debt. With no crisis there is no bailout. |
| 40. The barriers module's record of purchases | A firm buys three firms of other industries and one of its own. Its outside holdings are exactly the employees of the three. A large firm of another industry then buys it, and takes over those holdings and the employees of its own industry, and only that firm's sector gets a barrier. 400 firms close in each of five years, with the boundaries half open, and add nothing to anyone's holdings or barrier. Over 15 years with the merger module, and again with the second country module, the record names the same buyers and targets as the mergers the core makes. Every firm in it as a target has left the list, and every other firm that left the list was closed. |
| 41. The books | The core stops a run when a module scales firms' holdings of the public debt by 1.5, adds 100 to the government's money with no transfer, founds a firm that brings debt nobody lent, passes the loans of a lender that closed to another lender for nothing, or has the government repay a firm 50 when it holds 30 of the public debt. A repayment of 20 leaves the firm holding 10, and the run goes on. A scaling of one part in ten thousand million passes as rounding, and one of one part in a hundred million stops the run. A run of every module for 30 years from 3,000 firms completes without the core stopping it, and each year the debt module reports what the holders of the public debt held at the start of the year. |
| 42. The public debt as a record | Of a first debt of 600, firms hold 52 per cent, households 31 per cent and holders outside the list of firms 17 per cent, and each is paid 5 per cent of what it holds. When the government has about 100 to spare, every holder is repaid in proportion to what it holds. When the wage doubles, the debt stays what holders lent and were not repaid. A price of 50 paid to the government lowers no earnings and repays holders 50 in the same year. A party's holdings changed with no loan, and a debt reported 80 above what holders hold, each stop the run. |
| 43. Owners give up firms | Firms whose markup falls by a tenth a year return -0.055 a year, below the normal rate of 0.05 and below all firms together. After 5 such years in a row their owners shut them down: 50 small firms and one of the 10 largest. Firms short in one year only stay. The core records the whole debt of the firms given up as written off against the owners of firms, with what they were worth, which was more than they owed. With `owners_give_up` off nobody closes. In the year they close, the large firm given up proposes to buy two firms, and another large firm proposes to buy one of the small firms given up. The core makes neither purchase. The two firms stay with their own employees and debt, and the small firm counts among the closed firms. The debt of the firms at the end of the year is their debt at the start, after the year's lending and repayment, less what was written off. The firms that close pay no part of a levy on every firm. |
| 56. Money stocks and bank credit | Over 25 years with every module from 3,000 firms, total money across firms, wage earners, non-bank owners and parties changes each year only by bank deposits created less bank deposits extinguished by cash repayments, while corporate write-offs leave open lenders' deposit funding intact. Doubling sales alone adds no debt; a bank credit stop cuts its borrower's bank equipment loan to zero and leaves jobs unpaid; non-bank household loans create no deposits; and the core stops unbacked scaling or founding of money. |
| 57. Bought and closed in one year | When a buyer or a target closes in the same year, the core drops the purchase from mergers, whole-firm sales, forced barrier spin-offs and cross-border acquisitions or sell-backs, so no closing firm's employees or debt are both closed and kept alive, nobody pays for a firm that closes, and closed foreign holdings are not counted as local absorptions. |
| 59. Same-year receipts and post-change taxes | Firms lend public-debt interest and wage-earner payments received in the same year, corporate taxes apply to realized pre-tax profit after the year's changes and pre-tax business charges with zero shortfall, extreme government insolvency settles in closed form, and full-model runs pass with zero government or corporate-tax shortfalls. |
| 60. Workforce count and hiring rate | When unemployment exceeds `sufficient_reserve`, people leaving the working population lower `workforce_growth` and the workforce count while `hiring_growth` stays at natural increase, so firms at the normal markup keep hiring, regular public services keep growing and the policy-rate benchmark does not jump; below `sufficient_reserve` both rates include the people drawn in. |
| 61. Hold-on-buyers earnings conservation | Combining `leaders`, `protections` and `wants` keeps each industry's open-firm priced markup earnings equal to what `protections` alone gives across `--overlap` 0, 0.5 and 1 and `--discounts-overlap`, leaves bystanders at 1, and divides the year's gain among modules with nothing left over. |
| 62. Cost-only erosion and bounded premiums | Cost cutting erodes only a firm's standing cost advantage (`wears_holds` removed), leaving base, stagflation, war and resource advantages intact; `coalitions` fades each firm's own war gain back to its peacetime markup even when its markup sits below other firms' or its body breaks up; and `nature` moves each resource firm's own markup toward `aim` without compounding small firms past it. |
| 63. Markup spread and readouts | The core's sales-weighted percentiles of price over unit cost (`price_over_cost_p50`, `price_over_cost_p75`, `price_over_cost_p90`) match hand-worked breakpoints; `sabotage` holds a firm's base markup towards `target_markup` on top of its protection, brand, cost-cutting, stagflation and war advantages rather than cutting the base when the firm wins an advantage or raising it when costs lag, and does not pull down scarce resource industries; `protections` sets each firm's tie from its own share of industry employees rather than body-wide concert; and `coalitions` caps standing war gains at `log(1 + markup)` on near-zero margins. |
| 64. Newcomer markup and founding finance | Every markup component is classified as market-wide or firm-specific; newly founded firms inherit only their industry's unconcerted market-wide markup and enter at the current wage without same-year wage erosion; year-1 startup equipment orders cost `startup_job_cost` (0.66 wages per job) and are financed externally (`0.54` debt, `0.46` owners' equity) rather than out of first-year retained earnings (and carry startup debt when `sales` is off); and bank lending cuts and owners' cash bound entry. |
| 65. Corporate gross interest level | `Debt.start` (0.36, IMA Table S.5.a gross nonfinancial corporate interest paid over net operating surplus, 1950 to 2019) sets first-year corporate interest 1.80 times above the 0.20 net-interest figure, publishes `burden_small`, `burden_middle` and `burden_large` in Baines and Hager's 5.92 : 3.48 : 1.90 proportions, and raises `short_of_cover` and closures. |
| 66. Lender trouble and spread | Unserviced corporate loans tighten bank lending (`2.4×`) and raise new-loan rate spreads (`1.3× nrr`) the year after borrowers fall short of interest and before any firm closes; household debt write-offs enter `written_off` on `WAGE_EARNERS` (`HOLDERS` with `finance_holds` on, `OWNERS` with it off) and tighten finance lenders' next-year corporate terms; and `scorecard.py` benchmarks `debt_lost` against `data/corporate_debt_losses.csv` (0.71 per cent mean, 0.25 to 0.86 interquartile range). |
| 67. Linear markup falls and firm-level hiring | `core.squeeze` subtracts markup falls in full down to `ROUNDING` (`linear_squeeze` on, replacing the trial `sqrt(m^2 + F^2) - F` curve) so ordinary falls are unbent and post-stagflation wage catch-up returns concerted markups all the way to their pre-bout basis; unconcerted firms set hiring and cutbacks from their own markup against normal (`sabotage.own_hiring`, `greenfield.own_hiring`) so thin-markup firms cut production first while preserving employee-weighted rates across mergers and newcomer rates on births; and `costcutting` measures production cost on each firm's actual `hierarchy` pay. |
| 68. Operating losses and owner equity | `core` allows negative earnings per employee (`allow_losses` on) while pricing positive turnaround expectations (`expected_epe`), `costcutting` applies relative productivity to the wage part of value added (`COST_LOSS`, zero-sum inside each industry and leaving `L.p` unchanged), `sales` and `failure` cover operating deficits first with owners' equity infusions up to `equity_for_losses` (0.179 of firm assets a year, settled out of `owners_money` alongside a share `Exchange`) and advance the excess as uncovered debt, in either module order. |
| 69. Earnings-to-pay link | `hierarchy` raises each firm's bottom-rank pay with its value added per employee (`wage + max(e, 0)`) at elasticity `earnings_link` (0.075), holds loss-making firms at the zero-surplus floor of 1, keeps all employees averaging `wage`, leaves room for `industry_pay_factor`, and lifts the bottom-rank Gini in either module order. |
| 70. Wage-earner income loss | `core.Ledger.kept_wage_share` measures the share of employed wages kept after net taxes, transfers and household interest (`wage_earners_net`, netting intra-household `RETIRED` flows and dividing by `1 + public_pay_part`); `household_debt` and `labour` include it in kept wages and the real-wage grievance without double-counting household interest, and `resistance` rises with yearly drops in that kept share (`from_income_loss` = 0.6). |
| 71. Benefit time limit | `sales` splits unemployment pay (`benefit_limit` on) into `benefit_share` (0.37), `benefit_replacement` (0.46) and `benefit_weeks` (26 weeks, plus 13 and 20 statutory Extended Benefits weeks at 6.5 and 8.0 per cent unemployment), paying about 0.14 of the wage per unemployed person at normal unemployment without double-counting while exhausting benefits in prolonged mass unemployment. |

---

## 11. What can be sold

Name in the model: `sales`

### What it is about

Without this module the model assumes that firms sell everything they offer. This module drops that assumption. Each year it works out who had money and what that money bought. If the money does not buy all that firms offered at their prices, some goods stay unsold. Nobody is paid for unsold goods, so the loss falls on owners, and owners respond.

Think of a town where a few families own all the shops. The shop workers spend their pay in the shops. The shops decide two things: what they pay the families, about three quarters of what the families earned, and what they pay builders when they open a new shop. What the shops keep is not decided. It is whatever the families earned and were not paid. The families spend what they are paid. In a year when the shops build little and nobody else spends more than they receive, the spending does not buy back all the goods, and some stay on the shelves. The small shops then cut prices. The large shops keep their prices and take on fewer people. The town council pays its staff, and a little to each person out of work, out of a local tax at a rate set by law. When trade is poor, the council's bills stay the same or grow while the tax brings in less, so the council borrows the difference from the families, and the rate is not raised. When trade is good, the tax brings in more than the bills, the council pays the families back, and the families have the rate cut, theirs more than the workers'. The families who lent press the council to tax enough to repay them.

### What the theory says

"Can Capitalists Afford Recovery?" by Shimshon Bichler and Jonathan Nitzan (2014), sections "Underconsumption" and "Capital as power and strategic sabotage". Chapter 12, "Business as usual" with Figures 12.1 and 12.2, and "From price taking to price making". Chapter 14, Proposition 3. Chapter 4, "Realization and institutionalized waste". Chapter 8, "Separating quantity from price".

- **What counts as a crisis.** The paper says that "a crisis of accumulation is not a crisis of production or consumption, but a crisis of capitalist power". It gives two conditions for accumulation to go on. "The first and key condition is non-negative differential accumulation": the largest firms must not lose ground to the average firm. The second is that the capitalist share of income, which is the part of all income that goes to owners, holds steady or rises. A fall in sales that leaves both conditions standing is not a crisis for owners, however many people are out of work. The module reports both conditions every year.
- **Holding back can go too far.** Strategic sabotage is the book's name for the way owners earn by limiting what industry makes. Figure 12.1 shows the capitalist share rising as industry is held back, and then falling: "When business sabotage becomes excessive, pushing output toward the zero mark, the result is recession and low capitalist earnings" (chapter 12). In the module, goods that nobody buys are earnings that owners do not receive.
- **Large and small sellers respond differently.** The book reports Gardiner Means's finding on the 1930s. Competitive industries "saw massive declines in their market prices, but only moderate drops in their output and employment". In concentrated industries "prices declined slightly, while production and payroll collapsed" (chapter 12). In the module, a firm keeps its price and holds back production as far as it sets its price with others: its concert, the part of its industry with which it sets its price (sabotage module, step 7). Means compared concentrated industries with competitive ones, and a firm's concert is how concentrated the pricing it takes part in is. No firm keeps its price because of its rank. The book says nothing about how a shortfall is shared among the firms of one industry; the split in step 6 comes from evidence (see "Settings").
- **Buying in place of building.** When too much capacity threatens, "Mergers and acquisitions alleviate the problem whereas greenfield aggravates it" (chapter 14, Proposition 3). In the module, a firm seeks by purchase the employees it holds back.
- **The account is kept in money.** The book says there is no count of goods that is not based on prices: "in order to compute the quantity we first need to know the price" (chapter 8). So the module never counts goods. What firms offer is the wages they pay, plus the earnings they price for, plus the costs in their prices that they spend on what other firms sell.
- **Whose argument the account is.** The argument that goods stay unsold because owners do not spend their income belongs to Michal Kalecki and to Paul Baran and Paul Sweezy. The paper reports it: workers spend nearly all their income, while capitalists "save most of it", so a higher capitalist share means less spending. The authors say their evidence "certainly seems consistent" with it. They do not adopt it. They ask instead what a crisis is, and answer with the two conditions above.

- **The government borrows from owners.** The 2014 paper reports that after 2008 governments let their deficits rise steeply, mostly through tax cuts and payments that rise without any decision when people lose work, and that they reversed course because of the public debt. Sandy Brian Hager writes that "the government comes to finance its expenditures, on interest and everything else, by borrowing from the rich, instead of taxing them" ("Corporate Ownership of the Public Debt", 2015). His book on the public debt (2016, chapter 4, "Fiscal Conflict") adds that rises in government spending are hard to reverse. In the module the government's spending is what the modules make it pay: the pay of public employees, military orders, the interest on its debt, and pay to people out of work. Each tax is a rate on income set in law, so the government borrows from owners when that spending rises against income and repays them when it falls. A surplus is then taken off the rates (the debt module).

The book and the papers give no account of how much can be sold. The whole account below is this model's own. So is every rule for how owners respond, beyond the direction that the passages above give.

The account needs five figures that the book and the papers do not give: how much of their income firms pay out, how fast what they pay out follows what they earn, what a new job costs to equip, how much of their equipment firms replace in a year, and how much a person out of work is paid. All five are measured from the national accounts of the United States (Bureau of Economic Analysis, yearly figures for 1947 to 2019). "Settings" says what each figure measures. With the first three figures alone, the account is the one that the paper reports from Kalecki and from Baran and Sweezy: money that firms do not pay out and do not build with buys nothing.

### What the module does each year

At the start of each year the module works out the account of the year just ended. Published numbers reach other modules a year late, so the responses follow a year after the goods were left unsold.

1. **It adds up what firms offered.** This is all wages plus the earnings that firms priced for, which is each firm's wage bill times its markup. If a module has marked a cost in prices as spent on what other firms sell, such as the outlay on advertising, that cost is offered too, and firms as a whole buy exactly that much from each other. So it is never unsold in all, though one firm can sell less of it than it offered (step 6).
1a. **Firms replace worn equipment.** Every firm's price carries a cost for the equipment that wears out in the year: 8 per cent of the equipment behind each job (`replaced`), at 1.6 years of the wage (`job_cost`), so 0.13 of the wage for each employee. Firms spend it in the same year on what other firms sell, as in step 1. Firms price for their equipment at standard use, so the cost is the same for every firm, whatever equipment stands idle. Idle equipment is not replaced (capacity module). Owners' income does not include this cost, as in the national accounts, so neither the payout nor what firms keep pays for it. For example, with wages of 1,000 firms offer 128 more and buy 128 from each other. Nothing more is unsold and nobody's income changes, but every price is 0.128 of the wage higher.
2. **It works out what wage earners bought.** Wage earners spend their wages, plus payments they received, less the taxes and interest they paid, plus what households borrowed, less what they paid back. The payments come from the core's record of transfers, and the household debt module publishes what was lent and repaid. With `money_stocks` on, bank loans to households create deposits and cash repayments to banks extinguish them, while loans held outside finance move money between non-bank owners and wage earners. Wage earners also hold an opening transaction deposit balance (`wage_deposit_share`, 0.20 of opening bank deposits), which stays in `wage_earners_money` unless goods fall short of wage and government buyers or household principal repayments draw it down.
3. **It works out what the government bought.** The government buys through an agency that a module names as spending all it receives, such as the armed forces, which spends all of it. Money that the government holds buys nothing. Each module that taxes (public debt, privatisation, organised force, and this module for people out of work) sets its rate in law once, in its first year with anything to pay, to cover that year. After that the rate changes only when the taxes in law together bring in more than they pay for: then owners have the rates cut, the rate on earnings faster than the rate on wages (the debt module, step 8). At first one rate is charged on the wage bill and on every firm's earnings. When what the government pays out grows faster than income, as in a slump, the tax falls short. The core adds up what every module leaves the government short of or with to spare. The government first uses the money it holds, and owners lend it the rest, each firm in proportion to what it has left after the year's taxes. What they lend, they do not spend. When the taxes bring in more than is paid out, the government repays owners, who do not spend what is repaid either. It repays no more than the debt it owes; anything beyond that it holds, and uses before it borrows again. These loans are in the core's record of transfers, and the debt module adds them to the government's debt.
3a. **It pays people out of work.** With `benefit_limit` on, 37 per cent (`benefit_share`) of people within the statutory benefit window receive 46 per cent (`benefit_replacement`) of the wage for up to 26 weeks (`benefit_weeks`, plus 13 statutory Extended Benefits weeks at 6.5 per cent unemployment and 20 at 8.0 per cent; US Department of Labor, *Unemployment Insurance Chartbook*, and Congressional Research Service, RL34340, 2014). At 5.5 per cent unemployment this pays about 14 per cent of the wage per unemployed person (30 per cent receiving), while in a prolonged slump benefits run out instead of growing past the wage bill. With `benefit_limit` off, every person without paid work receives 13 per cent of the wage (`benefit`) indefinitely. The tax for it is set in law in the first year, in the same way. What people out of work receive is counted with what wage earners have.
4. **It works out what owners bought, and keeps stocks of money.** Firms decide what they pay out to owners and what they build. The payout does not follow earnings at once: each year it moves half of the way from last year's payout to three quarters of last year's income (`paid_out`). With `money_stocks` on, owners save 0.15 of that payout (`owners_save`, from US micro and tax-return saving data in Saez and Zucman 2016 and Mian, Straub and Sufi 2021: Saez and Zucman's 36 per cent saving rate for the top 1 per cent already includes corporate retained earnings imputed to shareholders, `1 - paid_out = 0.25`, leaving `(0.36 - 0.25) ÷ 0.75 = 0.15` saved personally out of the 0.75 paid out, 0.36 in all) and lay out the remaining 0.85 on goods, capped at the money non-bank owners have available (`owners_money`). With `money_stocks` off (and `owners_save` 0), owners lay out all they are paid. The payout target is kept level against the wage: if the wage has risen by 5 per cent, so has the target. On top of this, firms pay for the equipment of the year's new jobs, at 1.6 years of the wage for each job. With the capacity module on, a firm pays only for the jobs that its equipment did not already hold: people taken back on into idle equipment need no new equipment. Firms also order the equipment that goes with last year's cost cuts (cost cutting module, step 6). With `money_stocks` and `credit_leads_investment` on, firms finance their equipment orders out of retained cash, bank equipment loans (creating deposits independently of `owners_money`; Michal Kalecki, *Theory of Economic Dynamics*, 1954, chapter 3; McLeay, Radia and Thomas 2014) and non-bank debt and equity out of `owners_money` before owners lay out payouts on consumer goods, and financed equipment buys first out of goods so extra government or household buying does not crowd out equipment within a year. With `money_stocks` or `credit_leads_investment` off, owners buy consumer goods first and equipment waits when goods or money fall short (`plant_waits`). The jobs whose equipment could not be bought stay on order, and the capacity module counts them again the next year. With `money_stocks` on, firms (`"money held"`), wage earners (`wage_earners_money`) and non-bank owners (`owners_money`) carry stocks of money from year to year, starting from the opening bank deposit funding of the failure and household debt modules (`firm_deposit_share` 0.27, `wage_deposit_share` 0.20, non-bank owners 0.53; Federal Reserve Z.1, fourth quarter 2019), or `opening_deposits_share` (0.224 of the wage bill) when neither runs. Money that owners or firms save, or cannot spend because goods ran out, stays in their money balances for later years, and total money across all holders changes only by bank deposits created less bank deposits repaid in cash. What firms keep of owners' income is published as `kept_part`, and any plan that goods could not satisfy is reported as `owners_short`.
4a. **Each firm pays out, keeps and buys equipment for itself** (`by_firm`, with the capacity module on). Each firm carries its own money balance (`"money held"`).
   - Each firm's payout moves each year half of the way toward three quarters of its own income. A new firm starts with none. Holders of debt pay out of the interest they receive in the same way.
   - A firm whose order of equipment is larger than its income of last year pays only 0.74 of its usual payout (`pays_below`, `growing_pays`).
   - With `money_stocks` on, each firm starts with the money it held at the end of the previous year, plus its retained cash flow of the year (counting cash transfers settled by the core and corporate loan rollovers or repayments, and leaving out non-cash book entries). With `money_stocks` off, it has only what it kept of its own income of the year, less its part of what owners lent the government.
   - A firm that paid a price in cash, such as for a merger or for public services taken over (privatisation module), pays out of its own money, including the money it carried into the year (`Ledger.set_cash_rule`). When the cash price is more than the firm's own money, lenders lend it the rest, and the failure module adds that to its debt.
   - A firm then buys its own equipment out of the money it still holds.
   - For the prices, equipment orders and sales losses beyond earnings that firms could not cover out of their own money, lenders and non-bank owners supply outside funding. With `money_stocks` on, each firm's bank lender creates the bank share (`1 - outside_part`, scaled down by the lender's credit cut after a loss, failure module step 13; Chodorow-Reich 2014) as new deposits (`"bank part of sales loans"`), independently of `owners_money` when `credit_leads_investment` is on, while non-bank owners fund the outside-lender share of loans and the equity share of equipment (`1 - debt_part`) out of `owners_money` (before non-bank owners' consumer spending when `credit_leads_investment` is on, or after it when off). With `money_stocks` off, lenders lend up to what other firms and holders kept in that single year.
   - A firm founded the year before, buying its first equipment, takes 0.54 of the outside money for equipment as a loan (`debt_part`). An established firm borrows by its size, ranked each year by the equipment it holds (`debt_by_size`): 0.47 in the smaller half of firms, 0.86 in the largest tenth and 0.76 in between. Large firms borrow more of the money as debt and take less as owners' equity.
   - What is left unpaid of each firm's order stays on order for that firm, and whatever money a firm did not spend stays in its `"money held"` for the next year.

   For example, a firm of 200 employees has added 100 jobs and orders equipment for 160. Its income is 30, so it pays 0.74 of its usual payout of 13.1, which is 9.7, and buys 20.3 of equipment with the rest. Two other firms kept 20.6 between them, and lenders put it into the first firm's equipment. The firm is neither in the smaller half nor in the largest tenth, so 15.7 is a loan and 4.9 is owners' money. The other 119.1 stays on order. With all firms as one (`by_firm` off), every firm pays out in full, the equipment of all firms shares what is left, and no loan is recorded.
4b. **A party that owns part of firms is paid that part of their payout.** The sovereign fund (module 38) is one. The money comes out of what firms pay out, so the other owners lay out that much less on goods, as for what they pay into funds. For example, a fund that holds 2 per cent of a firm with a payout of 50 receives 1. In the account, the rise over the year in the money that a government agency such as that fund holds counts as owners' saving (`held_for_owners_by_agencies`): the agency pays it all out the next year, to owners for shares or to the government.
5. **What is left is unsold.** The unsold part is the unsold amount divided by all that was offered. The wages were paid in full, so the whole loss falls on owners. Their money income for the year is the priced earnings less the unsold amount, plus the interest and other payments that firms and holders of debt received. These payments come from the core's record of transfers. Next year's payout follows that income.
6. **Each firm loses what its own buyers did not buy.** A firm's loss is what it offered less what buyers spent with it. Four buyers spend: consumers (wage earners, and owners out of what they are paid), buyers of equipment (new equipment and the equipment replaced), the government, and firms for their other outlays.
   - **Each industry sells to these buyers in its own mix**, taken from the US input-output tables (see "Who buys from whom" below). Each buyer spends on each industry in proportion to what the industry offers, weighted by the industry's part of that buyer's purchases. So when firms build less, the industries that sell equipment lose most.
   - **Within an industry, buyers move away from a firm whose price rose against the others'.** A firm's part of its industry's buyers is what it offers times its price against the industry's, to the power minus 3.9 (`switching`). Prices are compared as changes over the year. A firm whose price did not move against its industry keeps its part.
   - **Some government agencies buy from the firms they name** (`named`). The armed forces buy from the firms that hold military orders (force module, step 7). The agencies that buy services taken over buy from the firms that took them over, in proportion to the employees each took (privatisation module, step 9). The rest of what the government buys goes by its mix of industries.
   - **No firm sells more than it offers.** Buyers who find a firm sold out buy from the other firms of its industry, in proportion to what each still has, and then from other industries in the same way. So the losses of all firms add up to the unsold amount.

   - A firm keeps the part of its price that its concert gives it. A firm that acts with its whole industry keeps all of it and books the whole loss once, on this year's earnings.
   - Of the rest, a firm takes half of the loss out of its price. That cut stays until a later rise of its markup restores it. It books the other half once. A firm alone with a tiny share of its industry takes half of the whole loss out of its price; a member of a body that holds 0.6 of its industry takes 0.5 × 0.4 = 0.2 of it.
   - With `L.allow_losses` on (the default), a firm whose unsold goods exceed the earnings it priced for books the excess loss directly on its earnings (`"unsold goods beyond markup"`), with no floor at zero. Owners first cover a firm's operating cash shortfall (whether from cost lag or unsold goods) by paying in new money out of `owners_money` for new shares up to 17.9 per cent of the firm's assets (`equity_for_losses`, 0.179; Banerjee and Hofmann 2020, Table A1), settled as a sale transfer from `OWNERS` to the firm (`"owners' equity for losses"`) with a matching share `Exchange` to `OWNERS`. Lenders lend any remaining shortfall (`UNCOVERED`), and the failure module adds that loan to the firm's debt. With `L.allow_losses` off, a firm keeps one part in a million million of its markup in place of a loss below zero and lenders lend the whole shortfall. The book's rule for the owner is to "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down" (chapter 12, "Is free competition free of power?").
7. **Each firm holds back its own production as far as it acts in concert** (`held_by_firm`). The module records, for each firm, the part of its own goods that it did not sell, times its concert. Next year the green-field module has that firm hold back that part of the employees it would otherwise have, and the merger module adds the same part to the employees the firm seeks by buying firms. A firm that sold everything holds back nothing, whatever the others sold. For the rest of its loss a firm answers by its price (step 6), and the sabotage module has a small firm hire less when its markup is lower. The record is kept in jobs, so a firm that buys another holds back the average of the two parts, weighted by employees. With the second country module, which runs in place of the merger module, the first country's top 100 add their own parts to what they seek at home and across the border, and the second country's five largest add theirs at home. With the setting off, the firms that act in concert hold back together: each holds back the part of all their goods that went unsold, weighted by concert.
8. **It reports the two conditions.** Differential capitalization is the average worth of a top-100 firm divided by the average worth of all firms. The first condition holds if it is not lower than 5 years before. The second holds if the capitalist share of income is not lower than 5 years before. A fall of less than 1 per cent of the level counts as steady.

When nothing is unsold, steps 6 and 7 do nothing.

**An example.** Wages are 1,000. Firms priced for earnings of 150 last year and received all of it. Until now owners were paid 150 a year. This year firms raise their markups and price for 180, so they offer 1,180. Firms that grew added 5 jobs.

- Wage earners buy 1,000.
- Three quarters of the 150 is 112.5. The payout moves half of the way from 150 to 112.5. Owners are paid 131.25 and lay it out.
- The new jobs are equipped for 5 × 3 = 15. Owners buy 131.25 + 15 = 146.25.
- 1,180 − 1,000 − 146.25 = 33.75 is unsold. The unsold part is 33.75 ÷ 1,180 = 2.9 per cent.
- Owners receive 146.25 of the 180 they priced for, so firms lose 33.75 ÷ 180 = 18.75 per cent of their priced earnings. Say a firm that acts with its whole industry has 600 employees and the other firm, alone, 400, in one industry that sells to every buyer alike. Both raised their prices by the same part, so each loses the same part of what it offers: 2.9 per cent, which is 18.75 per cent of its priced earnings.
- The first firm, with a markup of 0.18, keeps its price at 1.18 times the wage and earns 0.146 for each employee this year.
- The other firm's concert is its own share, 0.4, so it cuts its markup by 0.6 × 9.4 = 5.6 per cent, from 0.18 to 0.170, and books the rest once.
- Next year the first firm hires 2.9 points more slowly and seeks 2.9 per cent more employees by purchase, and the other 0.4 times that.
- If sales fall short again the next year, the other firm's price has fallen 0.8 per cent against the first firm's, so it takes buyers from it.
- Next year the payout moves half of the way from 131.25 to three quarters of 146.25, which is 109.7. Owners are paid 120.5.

With 17 new jobs in place of 5, the equipment would cost 51, owners would buy all of the 180 left for them, and nothing would be unsold.

The capitalist share in the example is 146.25 ÷ 1,146.25 = 12.8 per cent, not 180 ÷ 1,180 = 15.3 per cent.

The example has no tax, so the government borrows nothing.

**A second example, for the tax.** Wages are 1,000 and priced earnings 150. The government pays its employees 115 out of a tax of 115. Next year it pays them 230, and the tax at the same rate still brings in 115, so owners lend it the other 115. Wage earners have 1,115 to spend, and owners 115 less than they received. Nothing is unsold, and no firm's earnings fall because of the loan. If the pay then stops, the tax of 115 repays owners.

**When goods are unsold, and why the responses can end.** Goods are unsold in a year when the equipment of new jobs costs less than the part of their priced earnings that owners do not lay out. In a year of ordinary hiring the equipment costs more than that, and everything is sold. What the government borrows from owners it spends, and owners would not have spent it, so that comes off the unsold amount. Each response lowers the unsold amount. A price cut lowers what firms price for. A top-100 firm that takes on fewer people offers less, and the wages it does not pay are smaller than the price of the goods it does not offer. The loss ends when firms build again, or when prices have come down to what owners lay out.

**How the module records its changes.** A firm's markup is kept as a product of named parts, each owned by one module. "How modules share a quantity" explains this. The sales module owns two parts and one cost. "Unsold goods" holds a firm's price cut for as long as it stands. "Sales shortfall" is the part of its priced earnings that a firm receives this year, for example 0.944. "Unsold goods carried" is a cost of the same size as the shortfall, which keeps the firm's price where it was.

### Who buys from whom

Each of the model's industries sells to consumers, buyers of equipment and the government in a fixed mix. The mix comes from the input-output use tables of the United States, 1997 to 2019 (Bureau of Economic Analysis, summary tables before redefinitions, at producers' prices). `data/final_uses_by_industry.csv` holds what each buyer bought of each of 66 private commodities, summed over those years.

- **Consumers** are personal consumption and housebuilding.
- **Buyers of equipment** are nonresidential private fixed investment: structures, equipment and intellectual property.
- **The government** is what general government buys from firms, other than for defence: the intermediate inputs of federal nondefense and state and local government, plus their investment. Government consumption is left out, because most of it is the government's own output: its employees' pay and the wear of its equipment.
- **Defence purchases are left out.** The armed forces buy through military orders (force module), so the government's mix does not count them a second time. They were 23 per cent of what general government bought from firms. Without them, other transportation equipment, such as aircraft and ships, sells 8 per cent of its output to the government, not 48 per cent. Professional and technical services sell 24 per cent, not 35.
- Exports, imports, inventories, government enterprises and the government's own rows are left out.

Of these purchases, consumers made 0.77, buyers of equipment 0.15 and the government 0.08. `industries.py` builds this table once at the start of a run: the model's industries are given the commodities in proportion to what was bought of each, in the order of the file, with their BEA codes, names, NAICS sectors, buyer mixes (`buyer_mix`) and finance flag (`finance`), so the mix is the same in every run and any module can ask for industries by code or name. 10 per cent of the industries sell mostly equipment, such as machinery and computer services. 30 per cent, such as housing, hospitals and food, sell only or almost only to consumers.

Firms' other outlays, such as advertising, are spread over industries by what each offers. The equipment that firms replace is bought as equipment. Wage earners and owners buy by the same mix (see "What is known to be wrong or untested").

In terms of power: a firm's hold on its buyers is its place among their purchases. When owners build less, the firms that sell equipment bear the loss. A small firm that cuts its price takes buyers from a large firm that keeps its own. Chapter 12, "From price taking to price making", reports that in the Depression "competitive industries saw massive declines in their market prices, but only moderate drops in their output and employment", while in concentrated industries "prices declined slightly, while production and payroll collapsed".

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `job_cost` | 1.6 | The cost of equipping one new job at an established firm, in years of the wage | Bureau of Economic Analysis, 1951 to 2019: the net stock of private nonresidential fixed assets at current cost, divided by national income less corporate profit and net interest. The median year is 1.62, and half of the years lie between 1.46 and 1.74. The model has two incomes, owners' earnings and the wage bill, and its capitalist share is set beside profit and interest as a part of national income. So its wage bill stands for all the rest of national income, and equipment is measured against the same income. Against the wages and salaries of private industries alone, which were 0.44 of national income, the same stock was 3.0 years. |
| `startup_job_cost` | 0.66 | The startup capital cost of equipping one initial job in a newly founded firm, in years of the wage (`None` uses `job_cost`) | Census Bureau, 2014 Annual Survey of Entrepreneurs (employer startups reporting startup capital: mean $165,549 across 5.19 employees = $31,898 per employee) divided by 2014 Census SUSB mean private employer payroll per employee ($48,465) = 0.658. Startups enter with leased premises, lighter equipment and fewer structures per worker than mature corporations |
| `startup_external` | on | Whether a newly founded firm (`AGE == 0`, not spun off) finances its first-year startup equipment order externally (`debt_part` borrowed, `1 - debt_part` from `owners_money`) rather than out of first-year retained earnings | Kauffman Firm Survey, 2004 cohort (Robb and Robinson 2010, Table 4): startups have no prior retained earnings at founding and raise initial capital from external debt and owner equity |
| `replaced` | 0.08 | The part of the equipment in use that wears out in a year and that firms replace, paid for in their prices | Bureau of Economic Analysis, fixed assets of the United States, 1951 to 2019: the depreciation of private nonresidential fixed assets at current cost, divided by the net stock at the end of the year before. The median year is 0.081. With `job_cost` it gives 0.13 of the wage bill (plus active cost-cutting equipment when `replace_cuts` is on). In the same accounts depreciation was 0.13 of national income less profit and interest (half of the years between 0.10 and 0.14). Firms price "toward earning a target rate of return at some standard capacity utilization" (chapter 12, "In sum"), so the cost is priced at standard use. That firms spend all of it in the same year is this model's own reading: in US data, investment was above depreciation in every year, including all 13 years in which private employment fell. With 0, nothing is replaced and the run is the run without this step. |
| `replace_cuts` | on | Active cost-cutting equipment (`DEEP`, capacity module) is replaced in firm prices alongside standard job equipment (`replaced × job_cost × (1 + active_cuts ÷ n)`), so only idle cost-cutting equipment wears without replacement | Bureau of Economic Analysis, fixed assets of the United States: consumption of fixed capital covers all active private nonresidential structures and equipment, including labour-saving machinery |
| `price_give` | 0.5 | The part of its loss that a firm alone takes out of its price; a firm with concert c takes (1 − c) times this | This model's own choice |
| `held_back` | 1.0 | The part of what a firm that acts with its whole industry would otherwise employ that it holds back, for each unit of the unsold part of its own goods; a firm with concert c, c times this | This model's own choice. With 1, the firm employs as many people as last year's sales needed, before its hiring. |
| `held_by_firm` | on | Each firm holds back production by the unsold part of its own goods, times its concert (step 7). Off, the firms that act in concert hold back the unsold part of all their goods together | The book, chapter 12, "From price taking to price making": in the Depression, in concentrated industries "prices declined slightly, while production and payroll collapsed, sometimes by as much as 80 per cent", while competitive industries "saw massive declines in their market prices, but only moderate drops in their output and employment". Chapter 12, "The pace of industry": firms produce "as much as the 'traffic can bear'". The book does not say that a large firm reads the sales of the other large firms. |
| `buy_instead` | 1.0 | The employees a firm seeks by purchase for each job it holds back | This model's own choice. The book gives the direction only. |
| `paid_out` | 0.75 | The part of owners' money income that firms pay out to them in the long run | United States national accounts, 1948 to 2019: what firms paid out (corporate profit before tax plus net interest, which is the capitalist income of the book's Figure 12.2, less the net saving of domestic business), as a part of private wages, set against its own value and the income of the year before. In the long run it paid out 0.75 of the income: 0.73 in 1948 to 1979 and 0.77 in 1980 to 2019. The fit for the two halves has no constant term, as the rule has none. With a constant term the whole span still gives 0.75, but the halves give 0.71 and 0.62. With firms' net investment of the year before added, 1961 to 2019, the payout moves by 0.02 for each unit built, so firms do not pay out less in order to build. What they kept, 0.25 of the income (half of the years between 0.20 and 0.29), is a result of the account and is not a setting. With 1, owners as a class lay out all they receive. |
| `payout_follows` | 0.5 | The part of the gap between last year's payout and the paid-out part of last year's income that closes in a year | The same accounts, 1948 to 2019. What was paid out (the same income less the saving of business), as a part of private wages, set against its own value a year before and the income of a year before: it kept 0.49 of its earlier value, give or take 0.12. With 1, owners lay out the paid-out part of what they received the year before. |
| `plant_waits` | on | When owners and firms plan to lay out more than owners have, the equipment waits and the payout does not | From outside the tradition: Brav, Graham, Harvey and Michaely, "Payout policy in the 21st century" (NBER working paper 9657, 2003; Journal of Financial Economics, 2005), a survey of 384 financial executives. "With dividends, managers would consider raising external capital or delaying investment so that they can maintain their (inflexible) level of dividends per share." Their summary: "First maintain historic dividend level, then make incremental investment decisions." The survey finds repurchases of shares flexible; the payout here is dividends and interest, from the national accounts. The fit for `paid_out` agrees: the payout moves by 0.02 for each unit built. Owners in the model cannot raise money from outside, because what they lack was spent on goods that others bought, so the equipment waits. In terms of power: owners take their income first, and building for industry waits. Off, all that owners and firms buy counts as building, and equipment is counted for every new job, paid for or not. |
| `by_firm` | on | Each firm pays out, keeps and buys equipment for itself (step 4a). It needs the capacity module | The issue it answers: the survey behind `plant_waits` asked only firms that pay dividends, all in the top fifth of listed firms by sales, and the national accounts' 0.94 to 0.99 of capital spending paid from firms' own saving is a total that large firms dominate. Fama and French ("Disappearing dividends", Journal of Financial Economics, 2001): "Larger firms and more profitable firms are more likely to pay dividends. Dividends are less likely for firms with more investments." The book says nothing on how firms pay for equipment. Off, all firms are one, as in step 4. |
| `pays_below` | 1 | A firm pays its usual payout in full while its order of equipment is at most this many times its income of last year | Fama and French (2001, figure 6) split listed US firms the same way: by whether investment (the growth of book assets) is larger than earnings before interest. The model compares equipment ordered and not yet paid for with income after interest. |
| `growing_pays` | 0.74 | The part of its usual payout that a firm pays when its order of equipment is larger than its income | Fama and French (2001, figure 6). Of listed firms whose investment was larger than their earnings, 68.6 per cent paid a dividend in 1978 and 15.6 per cent in 1998. Of the others, 68.4 and 32.4 per cent. Such a firm was as likely to pay in 1978 and 0.48 times as likely in 1998. 0.74 is the mean of the two years, the only two the text gives. The source counts firms that pay at all. The model reads the ratio as the part of the usual payout paid, which is the same thing added up over many firms. Listed firms only. |
| `debt_part` | 0.54 | The part of the money that others put into a new firm's equipment that is lent to it. The rest is owners' money put in. With `debt_by_size` off, every firm borrows this part | Kauffman Firm Survey, 3,972 US firms founded in 2004 (Robb and Robinson, "The capital structure decisions of new firms", NBER working paper 16272, 2010, table 4; Review of Financial Studies, 2014). Debt of every kind was $59,247 of the average first-year capital of $109,016: outside debt 43.9 per cent, inside debt 5.8 and owners' personal debt 4.6. In later years outside debt was 49 to 60 per cent of new money. The source counts loans that owners took on themselves; the model puts all the debt on the firm. With 0, nothing is lent and nobody's debt grows. |
| `debt_by_size` | on | An established firm borrows by its size, ranked each year by the equipment it holds, and only a firm founded the year before borrows `debt_part` | Covas and Den Haan, "The role of debt and equity finance over the business cycle" (Bank of Canada working paper 2006-45, section 2.1 on Table 1): "Smaller firms finance a much larger fraction of asset growth with equity, whereas larger firms finance a larger fraction with debt and retained earnings". In the first year of a run every firm counts as established. |
| `small_debt_part` | 0.47 | The part lent to an established firm in the smaller half | Covas and Den Haan, Table 1: listed US firms outside finance and utilities, 1971 to 2004, ranked by the book value of assets at the end of the year before. In the smaller half, the change in liabilities was 0.417 of asset growth and the change in equity, which the paper defines as "the change in stockholders' equity minus retained earnings", was 0.471. The part owed of the money from outside the firm is 0.417 / (0.417 + 0.471) = 0.47. |
| `middle_debt_part` | 0.76 | The same for a firm between the smaller half and the largest tenth | Covas and Den Haan, Table 1, worked out from its groups: the firms up to the 99th percentile, less the smaller half and the firms from the 90th to the 99th, each group weighted by its part of assets times its asset growth. 0.757. |
| `large_debt_part` | 0.86 | The same for a firm in the largest tenth | Covas and Den Haan, Table 1, worked out in the same way from the groups from the 90th percentile up: 0.857. The groups give 0.83 from the 90th to the 95th percentile and 0.87 in the largest 1 per cent. Three limits apply to all three figures: the firms are listed firms, so the smaller half of them are larger than most firms; liabilities include what firms owe suppliers, which bears no interest; and the model ranks firms by equipment, not by all assets. |
| `benefit` | 0.13 | With `benefit_limit` off, what the government pays each person out of work in a year, as a part of the wage; with `0` the module pays nothing and taxes nothing for it | United States national accounts, 1960 to 2019: unemployment insurance paid to persons, divided by the number out of work (from the unemployment rate), as a part of wages and salaries for each employee. The median year is 0.127, half of the years lie between 0.10 and 0.15, and it was 0.16 before 1984 and 0.11 after. |
| `benefit_limit` | on | Unemployment pay applies to `benefit_share` of in-window unemployed at `benefit_replacement` of the wage and runs out after `benefit_weeks` (plus statutory `extended_weeks`). Off: pays `benefit` to every unemployed person indefinitely. | US Department of Labor, *Unemployment Insurance Chartbook*, and Congressional Research Service, RL34340 (2014) |
| `benefit_share` | 0.37 | Share of in-window unemployed people who qualify for and receive benefits | US Department of Labor, *Unemployment Insurance Chartbook*, Series A-13: regular recipiency averaged 49 per cent in the 1950s, 37 per cent in 1990 to 2007 and 27 per cent in 2011 to 2019 (0.37 is the middle period) |
| `benefit_replacement` | 0.46 | Part of the average weekly wage that a recipient's benefit replaces | US Department of Labor, *Unemployment Insurance Chartbook*, Series A-16: weekly benefit divided by average weekly wage averaged 44 to 48 per cent from 1988 (0.46 is the midpoint) |
| `benefit_weeks` | 26.0 | Regular maximum duration of state unemployment benefits, in weeks | US Department of Labor / Congressional Research Service, RL34340 (2014): 26 weeks in most states |
| `extended_weeks` | 20.0 | Additional statutory weeks under the permanent Extended Benefits program (two thirds, 13 weeks, at `extended_trigger`; all 20 weeks at `extended_high_trigger`; 0 switches extensions off) | Federal-State Extended Unemployment Compensation Act of 1970 (CRS RL34340, 2014): 13 extra weeks at 6.5 per cent Total Unemployment Rate and 20 extra weeks at 8.0 per cent |
| `extended_trigger` | 0.065 | Unemployment rate triggering 13 statutory Extended Benefits weeks (`0.65 × extended_weeks`) | The same federal statute: 6.5 per cent Total Unemployment Rate |
| `extended_high_trigger` | 0.080 | Unemployment rate triggering the full 20 statutory Extended Benefits weeks | The same federal statute: 8.0 per cent Total Unemployment Rate |
| `job_separation` | 0.20 | Yearly worker separation rate from employment into unemployment used to measure ongoing spell turnover | Current Population Survey gross worker flows, 1948 to 2007: monthly E-to-U probability of 1.7 per cent × 12 = 0.204 a year (Robert Shimer, "Reassessing the Ins and Outs of Unemployment", *Review of Economic Dynamics*, 2012, Figure 1) |
| `judged_over` | 5 | The number of years over which each condition of accumulation is judged | The 2014 paper shows its series as averages of five years. Using that span here is this model's own choice. |
| `significant` | 0.01 | A fall smaller than this part of the level counts as steady | This model's own choice. The paper speaks of "a significant violation" and gives no figure. |
| `top` | 100 | For the readout of step 8 only: the number of largest firms whose differential capitalization the first condition judges | The book, chapter 14 |
| `named` | on | A government agency that names the firms it buys from spends with them (step 6). Off, it buys by the government's mix of industries | The force module (the 1995 paper's prime contracts) and the privatisation module (the book, chapter 17, note: services are given or sold "to dominant capital") |
| `switching` | 3.9 | How buyers move between the firms of an industry: a firm's part of its industry's buyers is what it offers times its price against the industry's, to the power minus this number | From outside the tradition: Hottman, Redding and Weinstein, "Quantifying the sources of firm heterogeneity" (NBER working paper 20436, 2014; Quarterly Journal of Economics, 2016), from US scanner data on consumer goods: "We estimate substantially higher elasticities of substitution between varieties within firms than between firms (median elasticities of 6.9 and 3.9 respectively)." It is estimated from changes in prices and sales over time, as the rule uses it. A 1 per cent rise in a firm's price against its rivals takes 2.9 per cent off its sales in money. Consumer goods only; the model uses it in every industry. With 0, every firm of an industry loses the same part of what it offers. |
| `money_stocks` | on | Firms, wage earners and non-bank owners hold stocks of money from year to year (`Ledger.add_money`), bank loans create deposits and cash repayments to banks extinguish them | McLeay, Radia and Thomas (*Bank of England Quarterly Bulletin*, 2014 Q1) and Di Muzio and Robbins (*Debt as Power*, 2016, chapter 3), a CasP extension outside Nitzan and Bichler's 2009 book. Off, no firm or buyer carries money across years except wage earners and the government in the single-year account |
| `credit_leads_investment` | on | With `money_stocks` on, firms finance equipment on bank credit (creating deposits independently of `owners_money`) and non-bank debt and equity before owners spend payouts on consumer goods, and financed equipment buys first out of goods rather than waiting for what is left after household, government and payout buying. Off, bank equipment credit scales down with `owners_money` and equipment buys last after payouts | Michal Kalecki, *Theory of Economic Dynamics* (1954, chapter 3: investment is financed by firms' liquid reserves and bank credit creation and generates an equal amount of saving rather than being limited by prior saving); Nitzan and Bichler (*Capital as Power*, 2009, chapters 12 and 14); McLeay, Radia and Thomas (*Bank of England Quarterly Bulletin*, 2014 Q1); Brav, Graham, Harvey and Michaely (*Journal of Financial Economics*, 2005: managers raise external capital rather than cutting regular dividends to fund investment) |
| `owners_save` | 0.15 | With `money_stocks` on, the part of owners' payout that non-bank owners save into `owners_money` rather than spending on consumer goods | Grounded in US micro and tax-return saving data rather than a formula in Nitzan and Bichler: Saez and Zucman (*Quarterly Journal of Economics*, 2016, Figure VI: top 1 per cent saving rate 35 to 36 per cent of distributional national income, which already includes corporate retained earnings imputed to shareholders) and Mian, Straub and Sufi ("The Saving Glut of the Rich", *Quarterly Journal of Economics*, 2021). With `paid_out` at 0.75, firms already retain 0.25 of capitalist income, leaving `(0.36 - 0.25) ÷ 0.75 = 0.147` (0.15) saved personally out of payouts so that corporate and personal saving come to 0.36 in all without double-counting corporate saving |
| `firm_deposit_share` | 0.27 | The part of opening bank deposits held by firms outside finance | Federal Reserve, Financial Accounts of the United States (Z.1), fourth quarter 2019, tables L.102, L.108, L.204 and L.205: nonfinancial business checkable and time/savings deposits plus money market shares divided by total domestic private nonfinancial deposits |
| `wage_deposit_share` | 0.20 | The part of opening bank deposits held by wage-earner households; the remaining 0.53 is held by non-bank owners (`owners_money`) | Federal Reserve, Distributional Financial Accounts (Z.1 tables F.2.2.s and F.2.3.s) and Survey of Consumer Finances, fourth quarter 2019: the bottom 90 per cent of households held about 28 per cent of household deposits (`0.28 × 0.73 ≈ 0.20` of private deposits), while the top 10 per cent held the remaining household deposits |
| `opening_deposits_share` | 0.224 | Fallback opening bank deposits as a part of the first year's wage bill when neither the failure module nor the household debt module supplies opening bank deposits | FDIC Quarterly Banking Profile and BEA national income, 2019: commercial bank domestic deposits as a share of national income less profit and net interest |
| `equity_for_losses` | 0.179 | Maximum new equity that owners pay in each year to cover a loss-making firm's operating cash shortfall, as a part of the firm's assets (equipment, cash and debt holdings) | Banerjee and Hofmann (BIS Working Paper 882, 2020, Table A1, column 3): listed firms short of interest cover for three years issue new shares equal to 17.93 per cent of total assets a year |

### What it reads from other modules and what it gives them

It reads:

- `jobs_created`, from the green-field module: the employees added last year by the firms that grew
- "plant in place", "plant ordered" and "startup plant ordered", from the capacity module when it is on: each firm's equipment and last year's orders of expansion and initial startup equipment, in jobs. The module takes the unpaid parts of the orders off the equipment, prices startup jobs at `startup_job_cost` and expansion jobs at `job_cost`, and counts the equipment of the jobs beyond what is left in place of `jobs_created`
- `party_flows`, from the core: what wage earners, the government and every other party received and paid last year
- `transfers`, from the core: the record of last year's transfers, which shows what owners lent the government and what it repaid
- `capital_share` and `unemployment`, from the core
- `household_debt_lent` and `household_debt_repaid`, from the household debt module, when it is on

It publishes:

| Name in the code | What it is | Who reads it |
|---|---|---|
| `sales_cut` | What firms hold back in step 7, as an average of their parts weighted by employees times concert | Nobody, with `held_by_firm` on. Off, it is the part that every firm that acts in concert holds back, and the green-field module reads it |
| `bought_not_built` | The same, times `buy_instead` | Nobody, with `held_by_firm` on. Off, the merger module reads it |
| "jobs held back for unsold goods", "employees when jobs were held back" and "employees sought by buying" | Each firm's record of step 7, in jobs | The green-field module reads the first two, and the merger rule the last two |
| `deficit_part` | What owners lent the government last year less what it repaid them, as a part of all wages and priced earnings | Nobody |
| `benefit_paid` | What the government pays people out of work this year, as a part of the wage bill | Nobody |
| `benefit_recipients` | What part of people out of work receive unemployment pay this year | Nobody |
| `unsold` | The unsold part of all that was offered | Nobody |
| `sold_part` | The part of priced earnings that owners received | Nobody |
| `kept_part` | What owners earned less what firms paid out to them, as a part of priced earnings | Nobody. In US data it is 0.25. |
| `sales_account` | The whole account in money: what was offered, what each buyer had and bought, and what was unsold | Nobody. Checks 14 and 16 test it. |
| `plant_unpaid` | The part of the equipment that firms ordered last year that owners had no money for | The capacity module, which takes that part of each order off the firm's equipment when `by_firm` is off |
| `payers_part` | The part of all firms that paid their usual payout in full last year (step 4a) | Nobody |
| `plant_lent_part` | The part of the equipment bought last year with money that lenders lent or owners put in, beyond what each firm kept (step 4a) | Nobody |
| `sales_growth_top_percent` | The growth of what the largest 1 per cent of firms by last year's sales sold, from the year before to last year | Nobody. Compared with Crouzet and Mehrotra (2020) under "What is known to be wrong or untested". |
| `sales_growth_rest` | The same for the other 99 per cent. Firms founded in the year are left out | Nobody |
| `sales_growth_spread` | The standard deviation, across firms, of the logarithm of each firm's sales against its sales the year before | Nobody. Compared with Amaral and others (1997) in the same place. |

The module sets two records on each firm: its price of last year and what it sold last year. With `money_stocks` on, it also keeps `"money held"` and `"bank part of sales loans"` on each firm. With `by_firm` on, it sets five more records on each firm: its usual payout; what lenders lent it for equipment, which the failure module adds to its debt; and the expansion jobs, startup jobs and equipment for cuts of its order that nobody paid for, which the capacity module takes off its equipment.
| `money_stocks_on` | 1 when `money_stocks` is on, 0 when off | The failure and household debt modules |
| `firms_money` | All money held by firms (`"money held"`) at the end of the account | The core's check of the books |
| `owners_money` | Money held by non-bank owners outside firms | The failure and household debt modules, and the core's check of the books |
| `wage_earners_money` | Money held by wage earners | The household debt module, and the core's check of the books |
| `deposits_created` | Bank deposits created in the year across corporate, equipment, price and household loans | The core's check of the books |
| `deposits_repaid` | Bank deposits extinguished in the year by cash principal repayments to banks | The core's check of the books |
| `equity_for_losses_paid` | New money that owners paid into loss-making firms for new shares, as a part of everything offered | Nobody |
| `accumulation_differential` | 1 if the first condition holds, 0 if not | Nobody |
| `accumulation_share` | 1 if the second condition holds, 0 if not | Nobody |
| `crisis_of_capital` | 1 if either condition fails | Nobody |

With this module off, the green-field and merger modules take the two rates as zero. The sabotage module reads the "sales shortfall" part directly, so that its rule works on the markup that firms price for.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 3.8 per cent against 4.7 per cent
- differential capitalization in the last year 349 against 162
- firms at the end 78,896 against 38,717
- firms that close in a year 0.3 per cent against 1.6 per cent
- capitalist share of income 13.0 per cent against 12.2 per cent
- average markup 0.151 against 0.140
- markup of the top 100 0.259 against 0.230
- largest 1 per cent's share of employees 31 per cent against 27 per cent
- largest 1 per cent's share of capitalization 55 per cent against 48 per cent
- breadth 176 against 85
- employees bought each year 1.03 per cent against 1.08 per cent
- years of stagflation 18 against 13
- popular resistance 0.15 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: unsold part 0; firms paying in full 46.1 per cent; equipment not paid for 70.5 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The module alone leaves many people out of work after its first slump.** From 30,000 firms over 60 years, unemployment over the last 20 years was 20 per cent with each of two seeds, and nothing was unsold in those years. In the slump, around the 30th year, owners are paid three quarters of what they earned, firms build little and the government borrows little, so goods stay unsold, firms outside the top 100 close and the top 100 hold back hiring. With `paid_out` at 1, so that owners lay out all they earned, the slump is short and unemployment over the last 20 years was 4 per cent with both seeds. With the proletarianization module as well it was 32 and 31 per cent with `paid_out` at 0.75, and 7 per cent with 1.
- **What firms keep comes out near US data only when others spend more than they receive.** From 30,000 firms over 60 years, with the public debt, privatisation, force and household debt modules on, firms kept between 0.24 and 0.27 of what owners earned over the last 20 years in six seeds (0.25 in US data), built 0.21 to 0.23 (0.29) and the government borrowed 0.19 to 0.25 (0.26), each added up over the 20 years. Unemployment in the same runs was between 2 and 6 per cent: the run in which firms kept most and the government borrowed most was the one with most people out of work. With the module alone the government borrowed 0.10 and firms still kept 0.22. That is because in most years owners and the equipment of new jobs asked for more than was left after wage earners and the government had bought, and the part they could not buy was not spent. Money that owners do not spend for want of goods is not carried to the next year, as the money of wage earners and the government is.
- **The government's debt can grow far beyond income in a collapse.** With the module alone the debt ended at 6 years of all income; with the public debt, privatisation and force modules as well, at 7 and 11 years. The holders' pressure in the debt module lowers it but cannot hold it while income falls.
- **A rate set in law rises slowly.** It is set in the module's first year with anything to pay. After that it moves as the debt module orders: after a deficit it rises to bring in 4.5 per cent of the deficit a year, so a module whose spending starts small, such as the force module when force first rises, has a low rate for years, and the government borrows most of what it pays. In US data, rates of tax also rose in wars, which the model does not have.
- **A surplus takes money out of spending for a year.** When the top 100 take over public services, the pay of public employees falls and the tax for it does not, so the government repays owners, and once it owes nothing it holds the money until a later year in which it is short. Neither is spent. The next year owners have the rates cut by a part of that surplus (the debt module), so a surplus wears away over a few years and does not build up over decades.
- **In a year when everything would be sold anyway, what the government buys with borrowed money is taken from what owners could buy.** Wage earners and the government buy first, and owners buy what is left.
- **Equipment waits to be paid for in most years, and the default run swings in a cycle of about six years.** Each firm pays out, keeps and buys equipment for itself (step 4a). In the default run from 30,000 firms (seeds 0 to 5), over the last 20 years, firms bought 0.031 to 0.034 of the wage bill in equipment for new jobs and cuts, and 28 to 40 per cent of each year's order. Equipment ordered and not yet paid for was 0.38 to 0.56 years of what firms spend on equipment, against 0.24 years of unfilled orders of nondefense capital goods other than aircraft in US data, 1992 to 2019 (the scorecard's test "Equipment ordered and not yet paid for"). With all firms as one (`by_firm` off), it was 2.8 to 3.2 years. Lenders and owners outside each firm paid for 22 to 25 per cent of the equipment bought. Only 38 to 51 per cent of firms paid their usual payout in full. Unemployment swings between about 3 and 6.5 per cent, and closures come in bursts, from a handful of firms in a year to several thousand. Firms under five years old owe 0.4 to 0.6 of a year's sales, older firms 0.27 (seeds 0 and 3, year 60). With nothing lent for equipment (`debt_part` 0 and `debt_by_size` off), unemployment over the last 20 years is 5.2 per cent (seed 0), 0.14 per cent of firms close in a year, and the worst year is 8.4 per cent. The government borrows 0.05 to 0.07 of owners' income, against 0.26 in US data. Nothing cancels an order.

  How US firms pay for equipment: from 1952 to 2019 the gross saving of nonfinancial corporations was 0.99 of their capital spending in the median year. New shares added nothing (median -0.005 of capital spending), and new debt 0.26, much of which bought financial assets (Federal Reserve, Financial Accounts, table F.103). So US firms pay for equipment mostly with what they keep, as here; for the outside part, each firm's bank lender creates the bank share as deposits (rationed when the lender has lost money) and non-bank owners supply the rest out of `owners_money`.

  With public hiring and the redistribution law both off, unemployment over the last 20 years is 12.1 and 11.7 per cent (seeds 0 and 1), and the worst year 19.5 and 14.9. Orders then wait 0.16 and 0.32 years, close to the US figure, because the government borrows less. Equipment for a job cost 3 years of the wage before it was measured against the income that the model's wage bill stands for. At that cost the orders were bought in the slump, and unemployment over the last 20 years was 3.5 to 4.0 per cent in the default run, and 3.8 and 4.2 with public hiring and the law off.
- **Owners as a class cannot raise their income, measured against the wage, in a year with no new jobs and no new lending.** What they price for beyond what they are paid stays unsold. In such years the capitalist share can rise only because wages fall.
- **The measured figures are for one country and one period.** They are averages for the United States from 1947 to 2019. `paid_out` counts as kept by firms only corporate saving (0.25); `owners_save` (0.15 of the 0.75 paid out) adds the remaining 0.11 that rich households save out of distributed payouts to reach Saez and Zucman's 0.36 total saving rate (Saez and Zucman 2016; Mian, Straub and Sufi 2021). The book's own figure for buildings and equipment is a ratio to capitalization (chapter 10: Tobin's Q has averaged 1.24) and gives no cost for each job without a figure for capitalization for each employee, so it was not used.
- **In a collapse, firms can be left with almost no earnings for decades.** With the proletarianization module as well, from 30,000 firms, the tax that the holders of the public debt press for came to 21 to 29 per cent of the wage bill in the 40th to 42nd years, and the government used it to repay them. They do not spend what is repaid, so wage earners could not buy back the wage bill, and more was unsold than firms priced as earnings. From then on the top 100 are the only firms left, each keeps only the allowance for rounding of its markup, and unemployment over the last 20 years was 92 per cent with two seeds. Nothing in the model lets the government default or the holders take less.
- **Sales firm by firm leave out three things.**
  - The government buys from industries by its mix in the use tables, except for military orders and services taken over from it, which it buys from the firms that hold them. Counter-cyclical spending (`slump_spending`) follows the general government industry mix rather than targeting specific contractors.
  - The mix of each industry is fixed. A firm that buys a firm of another industry keeps its own industry's mix.
  - Firms buy no materials or parts from each other. Only their other outlays, such as advertising, and the equipment they replace are bought from firms. So the use tables' purchases between industries are not used.
- **Wage earners and owners buy by one mix of industries.** Better-paid households spend in a different mix, but not by enough to change which industries sell. In the Consumer Expenditure Survey for 2023 (Bureau of Labor Statistics, table 2, quintiles of income before taxes), 9 per cent of the spending of the highest fifth of households would have to move between 13 kinds of goods to match the mix of the other four fifths. The highest fifth spends more on vehicles (10 against 7 per cent), education and entertainment, and less on food at home, utilities and health care. Owners' payout buys about 12 per cent of what consumers buy in the model, so a mix of their own would move about 1 per cent of consumers' spending between industries. The highest fifth is not the same as owners, so this gives only the size of the effect.
- **Goods, not money, limit equipment in most years.** In the default run from 30,000 firms (seed 0), every good offered was sold in 56 of 60 years. Equipment then gets only what is left after wage earners, the government and owners' payout have bought. Firms had kept more money than that: in year 34 they had 0.015 of all that was offered, after their payout, and could buy 0.001 in equipment. When firms' own money is more than the goods left, each firm spends the same part of its own money on equipment, up to its order (step 4a). Owners cannot spend more than they have, so equipment cannot take goods that wage earners and the government would buy.
- **Firms' sales move much less than in the data.** In the default run from 30,000 firms (seeds 0 to 5, last 20 years), the standard deviation of a firm's yearly sales growth is 0.02 to 0.04 at every size. Amaral and others (1997) find that it falls with size, as size to the power minus 0.20, in all publicly traded US manufacturing firms from 1974 to 1993. In the model nothing moves one firm's buyers but its price.
- **The top 1 per cent's sales move less than the rest's from 30,000 firms, as in the data, but not always from 300,000.** In the same runs the growth of the top 1 per cent's sales moves by 0.81 to 0.86 times as much as the rest's with the growth of all sales, and 0.87 and 1.10 from 300,000 firms. Crouzet and Mehrotra (2020) find 2.5 against 3.1, a ratio of 0.81, for the fall of sales with a fall of GDP in US manufacturing. This is a result, not a setting. The model's slumps are mild: all sales grew by between -1.5 and +6.6 per cent a year in these years.
- **Replacing worn equipment does not lift spending.** Firms collect the cost in their prices and spend it the same year, so it is on both sides of the account. It raises every price by 0.13 of the wage, and so changes what other modules read from prices: for example, the unsold part is now a part of a larger total, and price rises from markups are a smaller part of the price. From 30,000 firms over 60 years, unemployment over the last 20 years with every module went from 3.3 to 4.0 per cent to 3.4 to 4.0 over six seeds (average 3.7 both times), and from 4.2 and 4.0 to 4.2 and 4.0 from 300,000 firms. With public hiring and the redistribution law both off it went from 9.2 and 10.6 to 8.2 and 10.3. With the sales module and the basic set alone it went from 17.8 to 20.3 (seed 0), through a second slump in year 46. In a screen of 100 random mixes (seed 0), 39 were identical, the median did not move, and the changes ran from 5.1 points lower to 1.9 points higher. No run stopped.
- **Money paid for firms buys nothing and takes nothing away.** It passes from owners to owners. The same holds for what top-100 firms pay for public services, which the government uses to retire debt.
- **How owners' saving and bank credit move money balances.** In the flow account of a year, `owners_saved` equals what the government and other parties that hold money spent beyond what they received, because owners' income is what was sold less the wages. With `money_stocks` on, firms and non-bank owners hold stocks of money from year to year (`"money held"` and `owners_money`), and the rise in their money plus what government agencies hold for them equals `owners_saved` plus net bank deposit creation (`deposits_created - deposits_repaid`). Neither firms' money nor `owners_money` falls below zero (checks 51 and 56).
- **Two costs in prices and one income are left out.** The cost difference of the cost cutting module is a saving or a lag against the wage and is paid to nobody. The module's own cost for unsold goods is not a payment. The gain from burdens that firms shift onto later years (externalisation module) is an entry in a firm's accounts and not money, so owners cannot spend it.
- **Public services are not goods on offer.** Public employees (privatisation module) are paid from a tax and spend their pay on what firms sell. What they make is not sold.
- **Part of the government's debt is a price and not a loan.** The debt module puts a price on a fixed part of all income, which it takes to be the government's interest. A rise in that price is not counted as borrowing and nobody spends it. Only the borrowing and repayment of this module and the borrowing of the risk shaping module are added to it as money.
- **Stagflation and the cost of unsold goods.** The stagflation module works out its price rise on a firm's markup and not on its costs, so a firm that carries unsold goods has its price raised by slightly less than intended.
- **A second country.** The second country's five largest firms seek by buying the jobs they hold back only if they are also among the top 100 of both countries together. With `held_by_firm` off, they add `bought_not_built` to what they seek although they hold back no hiring.
- **Hiring stops through a whole period of stagflation.** At full intensity the stagflation module takes 6 points off every hiring rate, and an ordinary hiring rate is 2 to 4 per cent a year. So for several years no firm adds a job, and firms build nothing. In the United States accounts firms built less than nothing in one year only of the 60 from 1960 to 2019. The 6 points are a setting of the stagflation module with no source.
- **Many people can be out of work while both conditions hold.** Differential capitalization falls in most years of a slump, because top-100 firms book their whole loss.
- **Tested in 112 runs of mixes from 30,000 firms with one seed, eight of them with two, and in three runs from 300,000 firms.** In the 60 runs with this module, mean unemployment over the last 20 years was 20.8 per cent (median 6.3), and 19 runs ended with fewer than 1,000 firms. With every module on, it was 1.3 and 1.8 per cent from 30,000 firms with two seeds, and 2.3 per cent from 300,000. There the government borrowed in 42 to 46 years of 60, at most 7 per cent of all income, and repaid in 12 to 16. With the sales, public debt, privatisation and force modules, the government repaid in each of the first 25 years while unemployment fell from 7 to 4 per cent, and borrowed from the slump onward.

What should happen: while firms hire, everything is sold and the module does nothing. In a year when hiring stops and nobody else spends more than they receive, what firms do not pay out buys nothing and some goods stay unsold. Owners receive less than they priced for, firms alone cut prices, and firms that act together hold back hiring and buy firms. The capitalist share falls. The government borrows in a slump, because what it pays out holds while income falls, and repays in a boom. The loss ends when prices have come down to what owners lay out, or when hiring starts again. What happens now is different: without other modules that tax, the slump does not end, because firms close faster than hiring starts again. With them, the government's debt can grow without a limit.

---

## 12. Productive capacity and idle equipment

Name in the model: `capacity`

This module alters simulation dynamics only when the sales module (module 11) is active; without `sales`, it acts purely as a readout.

### What it is about

A firm that lays off workers in a slump still owns their machines and buildings. When it hires workers back, it can put that idle capacity back into use without ordering new capital goods; a firm must buy new equipment only when its workforce grows past the capacity it already owns. This module tracks each firm's paid-for productive capacity (measured in jobs supported at normal business utilization) so the sales module charges investment outlays only for net capacity expansions and cost-cutting equipment.

For example, suppose two firms each hold equipment for 100 jobs. The first lays off 50 workers and hires 30 back the following year: because it already has capacity for 100 jobs, it buys no new equipment. The second firm expands from 100 to 120 workers: it must equip 20 additional jobs at `job_cost = 1.6` annual wages per job, generating 32 wages of capital-goods demand for equipment-producing industries.

### What the theory says

Chapter 12, "The pace of industry", "In sum" and endnotes; Chapter 14, on mergers and Proposition 3.

- **Normal utilization includes deliberate spare capacity.** *Capital as Power* argues that "business can tolerate neither full-capacity utilization nor maximum growth" (chapter 12), pricing products "toward earning a target rate of return at some standard capacity utilization" — typically estimated in the 70–90 per cent range. Because this module measures capacity at that standard utilization rate, "idle capacity" means unused capacity beyond normal spare capacity.
- **Mergers add no new capacity, whereas green-field expansion does.** In a merger "no new capacity is created", and "Mergers and acquisitions alleviate the problem whereas greenfield aggravates it" (chapter 14, Proposition 3). Accordingly, an acquiring firm inherits its target's equipment without placing new capital-goods orders.

The book states no quantitative rules for capacity tracking, depreciation of idle equipment, or asset disposal on firm closure; the rules below are specific to this model.

### What the module does each year

1. **Initial state.** At the start of a run, every firm holds paid-for job capacity equal to `L.n ÷ (1 - start_idle)` (`plant_use = 1 - start_idle`, `idle_part = start_idle`). Under the stated start and 1950 (`82.8` per cent utilization against the 1948–2025 Federal Reserve G.17 mean of `79.8` per cent), `start_idle` is `0.0`; under the present start (`2021–2025` mean `77.1` per cent) `starts.py` sets `start_idle` to `0.034` (`3.4` per cent idle equipment above normal spare capacity), and under drawn historical years to `max(1 - cap[y] ÷ 79.8, 0)`.
2. **Capacity orders for expansion.** A firm employing more workers than its paid-for capacity (`plant_held`) orders new equipment for the excess jobs (`ORDERED`), published in aggregate as `places_built` (a share of total employment).
3. **Depreciation of idle capacity.** Active job equipment and active cost-cutting equipment (`replace_cuts` on in `sales`) are maintained continuously through routine replacement built into firm prices (`replaced = 0.08`, sales module step 1a). Any capacity exceeding current employment (`idle_plant`, plus the idle share of cost-cutting equipment) is not maintained and depreciates by `wear` (`0.067` per year by default, measured after removing utilization wear-and-tear).
4. **Transfers of equipment across firms.**
   - An acquiring firm inherits all of its target's equipment, active or idle, and a reorganised firm in the failure module (`restructured`) keeps its equipment intact.
   - A liquidated firm's equipment exits the industry with it, matching the sabotage module's capacity accounting, *Capital as Power* chapter 15 ("Tobin's Q": in downturns expanding capitalists still "prefer pricier new factories over the inexpensive secondhand assets available on the market"), and low physical recoveries in Chapter 7 liquidations (Ramey and Shapiro, *Journal of Political Economy*, 2001; Bris, Welch and Zhu, *Journal of Finance*, 2006; Kermani and Ma, *Quarterly Journal of Economics*, 2023). Newly founded firms' use of leased premises and secondhand equipment is captured in `startup_job_cost = 0.66`.
   - Forced spin-offs (`barriers` module) move equipment and corporate debt proportionally with zero new equipment ordered.
   - Public-sector jobs transferred to private firms (privatisation module) arrive with their existing equipment, distributed across acquiring firms in proportion to employees times concert.
   - Military contractor hires (`force` module, with `military_plant` on) draw first on each contractor's existing idle defence capacity (*Capital as Power* chapter 12, endnote 172: US military contractors sometimes operate at as little as 10 per cent of capacity in peacetime) and arrive with government-furnished defence capacity for any wartime surge beyond idle capacity, ordering no private civilian equipment.
5. **Interaction with the sales module.** When `capacity` is active, the sales module charges `job_cost` (1.6 annual wages per job, or `startup_job_cost = 0.66` for initial startup jobs) only for jobs exceeding paid-for capacity (`ORDERED`), rather than for all employment growth.
6. **Reconciling unpaid orders (one-year lag).** During settlement, the sales module records how much of each firm's equipment order went unfunded (`UNPAID`, or aggregate `plant_unpaid` when firm-level sales accounts are off). At the start of the next step, `plant_held` deducts that unpaid portion from `PLANT`, so unfunded capacity is automatically re-ordered while existing employees work the paid-for equipment above normal utilization (`plant_use > 1.0`) until the order backlog clears (an optional `max_use` ceiling caps further hiring on credit-rationed firms). For example, if a firm expands from 100 to 120 workers and only half of its 20-job order is funded, its paid-for capacity is 110 (`plant_use = 120 ÷ 110 ≈ 1.09`) and the remaining 10 jobs are re-ordered the following year.
7. **Lagged utilization readouts.** Because funding outcomes for a year's orders are settled at the end of that step, `plant_use` and `idle_part` report the prior year's employees (`EMPLOYED`) relative to the equipment paid for by the end of that prior year (excluding firms that closed during the step).
8. **Cost-cutting equipment.** Firms that reduced unit costs in the prior step (cost-cutting module, step 6) order dedicated equipment (`DEEP`, `DEEP_ORDERED`), measured in job-equivalents of standard equipment and funded alongside job-capacity orders (with unfunded portions carried forward while the firm employs people). With `replace_cuts` on in the sales module, firm prices cover routine replacement of active cost-cutting equipment (`1 + active_cuts ÷ n`), while any idle portion depreciates at `wear`; cost-cutting equipment supports no additional jobs and is reported as a share of total paid-for equipment (`cuts_part`).

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `wear` | 0.067 | Annual depreciation rate applied to unreplaced idle job capacity and idle cost-cutting equipment | BEA US fixed assets (`data/private_investment.csv`) and Federal Reserve G.17 manufacturing utilization (`data/capacity_utilisation.csv`), 1948–2025: first-differenced regression slope `0.000178` per point of utilization (`r = 0.49`), removing `0.000178 × 79.8 = 0.0142` of active wear-and-tear from the `0.0811` median depreciation rate to leave `0.0669` (`0.067`) of time-based obsolescence and structural aging when idle (compare Fraumeni, *Survey of Current Business*, 1997; Nadiri and Prucha, *Economic Inquiry*, 1996, `0.059`; Basu and Kimball, NBER WP 5915, 1997). Active equipment in use wears out and is replaced at `Sales.replaced = 0.08` |
| `start_idle` | 0.0 | Starting share of paid-for job capacity standing idle above standard `79.8` per cent utilization | Federal Reserve G.17 (`data/capacity_utilisation.csv`, 1948–2025 mean `79.8` per cent): `0.0` under the stated and 1950 starts (`82.8` per cent in 1950); `starts.py` sets `0.034` for the present start (`2021–2025` mean `77.1` per cent) and `max(1 - cap[y] ÷ 79.8, 0)` for drawn historical years |
| `military_plant` | on | Military contractor hires (`force` module) use existing idle defence capacity first and arrive with government-furnished defence capacity beyond it, ordering no private equipment | *Capital as Power* (2009), chapter 12, endnote 172 (citing U.S. Congress, Office of Technology Assessment, 1991: US military contractors sometimes operate at as little as 10 per cent of capacity), and US Department of Defense government-owned / government-furnished defence equipment (Hooks 1991). Off: military hires order private commercial equipment |
| `max_use` | None | Optional physical utilization ceiling (such as `1.25 = 1 ÷ 0.80` of standard `80` per cent utilization) capping further hiring at firms whose prior equipment order went unpaid | `None` leaves hiring uncapped while credit-led equipment finance clears `97.5` per cent of orders within the year |
| `top` | 100 | Kept so saved runs load; unused by any rule | Legacy parameter |

The capital cost of equipping one additional job (`job_cost = 1.6` annual wages at established firms and `startup_job_cost = 0.66` annual wages for initial startup jobs) is a setting of the sales module.

### What it reads from other modules and what it gives them

When present in the list of firms, the module inspects:

- `privatisation_jobs` (privatisation module): public-sector employees transferred to private firms this year
- `_military_hires_fn` (`force` module, reading `force_hires`): military contractor hires carried out this year
- `UNPAID`, `UNPAID_STARTUP` and `UNPAID_CUTS` (or aggregate `plant_unpaid` when `sales.by_firm` is off) from the sales module: unfunded portions of last year's equipment orders
- `"plant for a cost cut"` (cost-cutting module): equipment required by last year's unit-cost reductions

It maintains six per-firm attributes (`"plant in place"`, `"plant ordered"`, `"startup plant ordered"`, `"plant for cuts"`, `"plant for cuts ordered"`, and `"employees when equipment was counted"`), the first five of which are read by the sales module, and publishes four scalar figures:

| Name in the code | What it is | Who reads it |
|---|---|---|
| `plant_use` | Ratio of prior-year employees to paid-for job capacity at normal utilization (above 1.0 indicates above-normal utilization) | Scorecard test "Equipment in use" |
| `idle_part` | Share of paid-for job capacity standing idle beyond normal spare capacity at the end of last year | Nobody |
| `places_built` | New job capacity ordered this year as a share of current employment | Nobody |
| `cuts_part` | Share of total paid-for equipment acquired for cost-cutting | Nobody |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures (average without the module, then with it):

- unemployment over the last 20 years 5.8 per cent against 4.7 per cent
- differential capitalization in the last year 203 against 162
- firms at the end 43,907 against 38,717
- firms that close in a year 1.3 per cent against 1.6 per cent
- capitalist share of income 11.0 per cent against 12.2 per cent
- average markup 0.133 against 0.140
- markup of the top 100 0.215 against 0.230
- top 100's share of employees 24 per cent against 22 per cent
- largest 1 per cent's share of employees 36 per cent against 27 per cent
- largest 1 per cent's share of capitalization 58 per cent against 48 per cent
- depth 1.64 against 1.52
- breadth 106 against 85
- differential risk 0.91 against 0.87
- differential hype 1.06 against 1.09
- employees bought each year 1.15 per cent against 1.08 per cent
- what firms keep of owners' income 27 per cent against 25 per cent
- what the government borrows of owners' income 5 per cent against 1 per cent
- openness of the national boundary 0.99 against 0.25
- popular resistance 0.24 against 0.18

Its own figures, averaged over the last 20 years across the six seeds: capacity utilization (`plant_use`) 1.04; idle capacity (`idle_part`) 0.1 per cent; new capacity ordered (`places_built`) 5.7 per cent.

See "What each module changes in the default run" near the start of this file for the measurement protocol.

### What is known to be wrong or untested

- **Paired with `sales` alone, idle capacity slightly prolongs recoveries.** Firms that lay off workers in a slump re-hire into idle equipment (up to 12 per cent of capacity in 30,000-firm runs), cutting capital-goods demand by 10–20 per cent while idle capacity exceeds 1 per cent. Over the last 20 of 60 years, unemployment with `sales` alone was 24.8 and 22.8 per cent with `capacity` on vs 22.2 and 21.1 per cent without it (30,000 firms, two seeds), and 20.3 vs 19.2 per cent from 300,000 firms (one seed).
- **Across broader module combinations its net effect on unemployment is small.**
  - Adding `public_debt`, `privatisation`, `force`, and `household_debt` gave 13.4 and 14.8 per cent unemployment with `capacity` vs 12.3 and 15.4 per cent without (30,000 firms), and 10.4 vs 10.3 per cent (300,000 firms).
  - Adding `proletarianization` left unemployment near 31 per cent, with 36 per cent of capacity standing idle for decades.
  - Across 50 random module subsets containing `sales` (one seed), median unemployment barely moved (6.8 vs 6.9 per cent), and no run halted.
- **Net investment in the model remains somewhat lower than the US 1951–2019 average.** Routine depreciation replacement of active job equipment and active cost-cutting equipment is funded inside prices (`replaced = 0.08`, `replace_cuts` on), giving gross equipment spending near `0.17` of the wage bill (matching the US `0.168` median on national income less profit and net interest), while net additions average about `0.02–0.03` of the wage bill (US: `0.047`).
- **Equipment orders and utilization.** With credit-led equipment finance (`credit_leads_investment` on in `sales`), `97.5` per cent of ordered equipment is funded in the year it is ordered (`plant_waiting` under `0.01` years), and capacity utilization (`plant_use`) averages `0.97` over the last 20 years (inside the normalized Federal Reserve G.17 interquartile band of `0.96–1.04`), with idle capacity (`idle_part`) around `2.8` per cent.
- **Liquidated firms' physical assets exit the industry** (while acquired targets and reorganised Chapter 11 firms keep all of their equipment, and startups' use of leased and secondhand assets is priced via `startup_job_cost = 0.66`).

---

## 13. Price leaders and followers within an industry

Name in the model: `leaders`

### What it is about

This module can move earnings between the firms of one industry according to their concert when the industry's average price rises or falls. By default both `lead` and `hold` are 0, so the module changes nothing unless a run switches one of them on for a comparison.

Both settings reproduce outcomes measured in US data rather than mechanisms:
- `lead` sets the straight-line slope between inflation and markups across asset-size groups reported in Nitzan's thesis (1992, chapter 9). Who raises prices ahead of costs in inflation, and how wages and smaller firms catch up afterwards, is run by the stagflation module instead.
- `hold` applies Gardiner Means's finding on administered prices in the 1930s Depression (*Capital as Power*, chapter 12) inside one industry whenever an industry's price falls for any reason. Kept prices when buyers spend less than firms offer are already run by the sales module. With `hold` above 0, firms in concert gain in every price fall and cannot trail the average.

When switched on for a comparison, the module moves earnings only between the firms of one industry and leaves each industry's total earnings unchanged.

### What the theory says

Chapter 12, "From price taking to price making" and "The markup and the target rate of return". Chapter 16, "Small and large firms" with Figure 16.3, "Capitalization risk" and "The imperative of crisis". Jonathan Nitzan, "Inflation as Restructuring" (doctoral thesis, 1992), chapter 9, with Figures 9-12, 9-14 and 9-15.

- Gardiner Means found "not one but two types of prices". Market prices are "relatively flexible" and "prevalent in competitive industries". Administered prices are "relatively inflexible, changing only infrequently, responding slowly to market conditions and typical of concentrated industries" (chapter 12).
- In the Depression "competitive industries saw massive declines in their market prices, but only moderate drops in their output and employment", while in concentrated industries "prices declined slightly, while production and payroll collapsed".
- "Modern firms, particularly the leading ones, begin with a long-term target rate of profit, and then back-calculate the markup" (chapter 12).
- The book reports that the markup of the 500 largest United States firms was on average 1.6 times the markup of all business, and that "dominant capital tended to beat the average when inflation rose and trail it when inflation fell" (chapter 16). Dominant capital is the book's name for the largest firms.
- The largest firms "do not simply react passively; they take the initiative" (chapter 16).
- Their gains "are always short-lived: they last only as long as the underlying bout of inflation continues" (chapter 16, "Capitalization risk").
- The thesis calls the large corporations "the modern inflation makers, while the smaller firms operate as inflation takers". The first price rises come from the large firms, and "these initial inflationary increases may be subsequently followed by smaller firms". The gains of smaller firms "are derived gains, crucially dependent on the inflation consensus among the large firms".
- The thesis sorts manufacturing corporations into eight groups by the size of their assets. The cut-offs are 5, 10, 25, 50, 100 and 250 million dollars and 1 billion dollars. It finds that "the relationship between inflation and the markup was much tighter for the largest firms than it was for the smaller ones". A footnote adds that when the markup of each group is treated as a straight-line function of inflation, "both the estimated slope coefficient and as its associated significance level rose with corporate size".
- The thesis also says that "direct firm-to-firm redistribution does not alter the labour share of income".

The book and the thesis give the direction of each effect and no universal slope. They do not say how much of the higher markup of large firms arises inside industries and how much comes from the industries that large firms are in.

### What the module does each year

In the first year of a run the module only remembers each industry's average price. With the defaults `lead` 0 and `hold` 0, every firm's size premium stays at 1 in later years too. When switched on:

1. **It gives each firm a standing: its concert.** That is the part of its industry with which the firm sets its price, from 0 to 1 (sabotage module, step 7). A member of a body that holds the whole industry stands at 1, and a small firm alone near 0. No firm stands higher because of its rank or its size.
2. **It compares each firm's standing with the average standing in its industry.**
3. **It measures how each industry's average price moved over the last year.**
4. **Where the price rose (`lead` above 0), firms that act together lead.** The module sets how much higher the markup of a firm of standing 1 is than the markup of a firm of standing 0 in that industry: `lead` times the rate at which the price rose. Each unit of standing multiplies the markup by the same factor, so a firm in between gets the part that matches its standing. The difference is set afresh each year, so it shrinks when the rise slows and is gone when the price is still.
5. **Where the price fell, `hold` or `trail_falls` acts.** With `trail_falls` off and `hold` above 0, the module sets the difference between the price of a firm of standing 1 and the price of a firm of standing 0 equal to `hold` times the fall, and a firm that keeps its price above its industry's falling price loses employees (`(1 + gap)` to the power `-volume_cost`). With `trail_falls` on and `lead` above 0, the straight line of `lead` runs through falls as well: a firm of standing 1 gets `1 / (1 + lead × fall)` times the markup of a firm of standing 0, so firms in concert fall behind when prices fall, and `hold` is not used.
6. **The industry's earnings stay the same.** The module scales the markups so that what the firms above the industry's average gain, the firms below it lose. In an industry whose firms all have the same standing, the module does nothing.

**An example with `lead` 4.** An industry has a markup of 0.20 and its price rose 5 per cent last year. A firm of standing 1 then has `1 + 4 × 0.05 = 1.2` times the markup of a firm of standing 0. If the average standing in the industry is 0.4, a firm of standing 1 becomes about `0.20 × 1.2^0.6 = 0.223` and a firm of standing 0 becomes about `0.20 ÷ 1.2^0.4 = 0.186`, scaled slightly so the industry earns what it did. With `trail_falls` on and a 5 per cent price fall, the firm of standing 1 instead gets `1 ÷ 1.2 = 0.833` times the markup of the firm of standing 0.

**An example with `hold` 1.** The same industry's price, 1.20, fell 2 per cent, with `trail_falls` off. The difference in price between standing 1 and standing 0 is set at 2 per cent of 1.20, which is 0.024, or 0.12 of the markup: a firm of standing 1 gets 1.12 times the markup of a firm of standing 0 (about 0.214), keeps its price about 1.2 per cent above the industry's, and loses about 0.6 per cent of its employees.

**How the module records its changes.** The module owns one part of the markup, named "size premium", one of the three parts that hold the same buyers (size, protection and wants). When a firm has more than one of them, only the largest counts in full.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `lead` | 0.0 | How much higher the markup of a firm of standing 1 is than of a firm of standing 0, for each unit of yearly price rise | Outcome in US data: the straight-line fit of markups on inflation across asset-size groups in Nitzan (1992, chapter 9); 0 by default so it is not fed in, and no source gives a single number |
| `hold` | 0.0 | With `trail_falls` off, the part of a fall in the industry's price that a firm of standing 1 does not follow | Outcome in US data: Gardiner Means's Depression finding (*Capital as Power*, chapter 12), applied inside one industry; 0 by default because kept prices when goods go unsold are run by the sales module |
| `trail_falls` | off | Runs the straight line of `lead` through falls in an industry's price so firms of higher standing trail in a fall; `hold` is not used | Outcome in US data: Nitzan (1992, chapter 9) |
| `volume_cost` | 0.5 | With `hold` above 0, the employees lost for each unit of price kept above the industry's falling price. The sabotage module uses the same figure for a price rise. | This model's own choice |
| `levels_others` | off | A switch kept for comparisons. When on, the size premium also cancels differences by standing that other modules left. | This model's own choice |

The size premium keeps its name, and follows the firm's concert rather than its size.

### What it reads from other modules and what it gives them

It reads nothing that another module publishes. It reads prices, markups, employees and concert from the list of firms, and it remembers each industry's average price from the year before.

It publishes `leader_premium`, the average difference it set across all industries (0 at default settings). No module reads it.

### What it changes in the default run

At default settings (`lead` 0 and `hold` 0) the module changes no figure in any run.

### What is known to be wrong or untested

- **`lead`, `hold` and `trail_falls` reproduce outcomes from US data rather than mechanisms.** They are kept at 0 and off by default for comparisons only.
- **When switched on, the rule measures things differently from its sources.** The thesis sorted manufacturing firms by assets and compared their markups with producer price inflation in manufacturing as a whole, whereas `lead` uses concert and each industry's own price. Means compared concentrated industries with competitive ones, whereas `hold` applies that contrast inside one industry.
- **When switched on, the module takes slightly more from an industry than it gives when the protections or wants module also raises a firm's markup.** A firm's gains from several of these parts overlap, and its losses do not.

What should happen: at default settings the module leaves every firm's size premium at 1 and changes nothing. With `lead` above 0, markups inside each industry spread out by concert while prices rise and close up when the rise slows; with `trail_falls` also on, firms in concert fall behind their neighbours when prices fall. With `hold` above 0 and `trail_falls` off, firms in concert hold a higher markup than their neighbours when prices fall and lose employees.

---

## 14. Opening and closing merger boundaries

Name in the model: `boundary_contest`

Runs by default. Module 9 (`envelope`) provides a simpler threshold-based alternative and can replace it via `--with envelope`; the two cannot run together because both govern the sector and national merger boundaries.

### What it is about

Two regulatory boundaries restrict which takeover targets a firm can buy beyond its own industry: a sector boundary (`perm_sector`) around its two-digit NAICS sector and a national boundary (`perm_nation`) around the wider domestic economy. Whereas module 9 opens boundaries automatically once reachable targets run low, this module models deregulation and re-regulation as a tug-of-war:

- **Corporate–government push for opening:** firms acting in concert, backed by their sway over government agencies, press to open boundaries when nearby acquisition targets are exhausted and stagflation is low.
- **Regulatory roadblocks holding boundaries shut:** opposition stirred up by prior merger waves (`roadblocks`) resists further opening and can re-close open boundaries when corporate push subsides.

For example, large banks that have consolidated commercial banking may lobby to repeal restrictions on buying insurers. How hard they lobby depends on how few banks remain to buy, how much influence they hold over government, and whether they are already profiting through inflationary price hikes; whether deregulation passes depends on the regulatory roadblocks accumulated from earlier mergers.

### What the theory says

Chapter 14, "Dominant capital" and Propositions 2, 4 and 5; Chapter 15, "Differential advantage", "Three transformations", "Breaking the envelope" and "Globalization"; Chapter 17, "Amalgamation versus stagflation" and "Coalitions"; Jonathan Nitzan, "Regimes of differential accumulation: mergers, stagflation and the logic of globalization" (2001); Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013).

In the book, an "envelope" is a boundary around an industry, sector, or country, and "amalgamation" means growth through mergers and acquisitions.

- **Why concerted firms push outward:** "For amalgamation to run ahead of overall growth, dominant capital must successively break its 'envelopes', spreading from the industry, to the sector, to the national economy, and ultimately to the world as a whole" (chapter 14, Proposition 5). Without deregulation, dominant capital reaches "the boundaries of its own corporate universe with few or no takeover targets to speak of" (chapter 15).
- **Corporate–government coalitions:** chapter 14 defines dominant capital as "the leading corporate–government coalitions", and chapter 15 notes that mergers leave large firms "increasingly intertwined with other larger firms and government bodies, and more involved in setting policies and regulations". Hager (2013), citing Henry Carter Adams, highlights concentrated public-debt ownership as a channel of corporate sway over the state.
- **Roadblocks and reversals:** "as amalgamation builds up momentum, it also generates higher and higher roadblocks, contradictions and counter-forces" (chapter 15), such as the 1933 Glass-Steagall Act ("which reversed an earlier diversification trend", Nitzan 2001) and antitrust thresholds. A footnote on South Africa under exchange controls illustrates why sector boundaries open before national ones. Meanwhile, the general public is largely "impartial to breadth", so `resistance` plays no direct part here.
- **Hesitation during stagflation and rival competition after opening:** dominant capital "is often half-hearted about indiscriminate deregulation, particularly when such deregulation allows competitors to undermine its differential margins" (chapter 15), and jurisdictional integration "pits dominant capital against new rivals under new circumstances".

The literature identifies the actors, motives, and counter-forces without specifying an equation or parameter values; the multiplicative contest below is this model's formulation.

### What the module does each year

1. **Corporate push to open (`boundary_push`).** Computed as the product of three factors in `[0, 1]`:
   - **Target exhaustion (`need`):** the excess of `1 - pool_open` (published as `pressure`) above `threshold` (`0.5`, matching modules 9 and 35), divided by `1 - threshold` and clipped to `[0, 1]`.
   - **Government sway (`sway`):** the concert-weighted share of public debt held by firms (`government_debt_dominant ÷ government_debt`, or `in_concert` if public debt is zero), divided by `full_sway` (0.25) and capped at 1.0. No firm gains sway from its size rank.
   - **Commitment to mergers:** `1 - hesitation × stagflation_intensity` (`hesitation` 0.3), reflecting partial hesitation over broad deregulation during inflationary depth regimes while still letting an exhausted envelope break open under prolonged pressure.
2. **Hold against opening (`boundary_hold`).** Set to `hold × roadblocks × (1 - barrier_bargain)`, where `roadblocks` comes from the resistance module and `barrier_bargain` reflects any regulatory concessions won via domestic divestitures (barriers module; 0 when inactive).
3. **Opening boundaries (`push > hold`).** Boundary openness rises by `speed × (push - hold)` (`speed` 0.5). The sector boundary (`perm_sector`) opens first; once `perm_sector` reaches 1.0, excess push opens the national boundary (`perm_nation`).
4. **Re-closing boundaries (`hold - push > close_margin`).** Boundary openness falls by `speed × (hold - push - close_margin)`. The outer boundary (`perm_nation`) closes first, followed by `perm_sector`.
5. **Markup erosion from new rivals.** In any year where a boundary opens by `opened > 0`, wider competition trims concerted markups: each firm's `"rival cost"` markup component is multiplied by `1 - rival_cost × opened × concert`. Opening a boundary completely from 0 to 1 reduces the markup of a firm with `concert = 1.0` by 10 per cent (`rival_cost = 0.10`), scaled proportionally for partial openings and lower concert.

**Example.** Suppose firms acting in concert hold 80 per cent of reachable employment (`pressure = 0.8`, so `need = (0.8 − 0.5) ÷ 0.5 = 0.6`), concert-weighted corporate holdings exceed 25 per cent of public debt (`sway = 1.0`), and `stagflation_intensity = 0.2` (`commitment = 1 − 0.3 × 0.2 = 0.94`). Then `push = 0.6 × 1.0 × 0.94 = 0.564`. With `roadblocks = 0.2` and no divestiture bargain, `hold = 0.2` and `net = 0.364`, so `perm_sector` rises by `0.5 × 0.364 = 0.182` (for instance from 0.300 to 0.482), and a firm with `concert = 1.0` loses `0.10 × 0.182 = 1.82%` of its markup. If targets are still plentiful (`pressure ≤ 0.5`, `push = 0`) while `roadblocks = 0.5`, `hold - push = 0.5` exceeds `close_margin = 0.3` by `0.2`, closing the boundary by `0.5 × 0.2 = 0.10` that year.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `full_sway` | 0.25 | Concert-weighted share of public debt at which corporate sway over government reaches 1.0 | This model's own choice |
| `hold` | 1.0 | Weight on `roadblocks` opposing boundary opening | This model's own choice |
| `speed` | 0.5 | Annual movement in boundary openness per unit of net push or excess hold | This model's own choice |
| `close_margin` | 0.3 | Margin by which `hold` must exceed `push` before an open boundary begins closing | This model's own choice |
| `rival_cost` | 0.10 | Fraction of markup lost by a firm with `concert = 1.0` when a boundary opens from 0 to 1 | This model's own choice |
| `threshold` | 0.5 | Share of reachable employment held in concert before deregulation push begins (`0` switches off) | Matches modules 9 and 35 |
| `hesitation` | 0.3 | Share of deregulation push held back at `stagflation_intensity = 1` (`1.0` halts push completely at full stagflation) | Chapter 15 ("Globalization": dominant capital is "often half-hearted about indiscriminate deregulation"); numeric value is this model's own choice |
| `top` | 100 | Kept so saved runs load; unused by any rule | Legacy parameter |

### What it reads from other modules and what it gives them

It reads:

- `pool_open` (mergers or second-country module): share of reachable employment not yet held in concert, plus `in_concert` from the core as a fallback when `government_debt` is zero
- `government_debt` and `government_debt_dominant` (debt module): total and concert-weighted corporate holdings of public debt
- `stagflation_intensity` (regime module, module 15 by default or module 7)
- `roadblocks` (resistance module)
- `barrier_bargain` (barriers module; 0 when inactive)

It updates `perm_sector` and `perm_nation` in `L.shared` (read by the merger modules) and publishes `pressure`, `boundary_push` (read by `barriers`), and `boundary_hold`.

### What it changes in the default run

Because `barriers` reads `pressure`, this module cannot simply be omitted; replacing it with module 9 (`--with envelope`) over 30,000 firms and 60 years (seeds 0 to 5) produces these averages (`envelope` first, then `boundary_contest`):

- unemployment over the last 20 years 5.0 per cent against 4.7 per cent
- differential capitalization in the last year 196 against 162
- firms at the end 42,898 against 38,717
- capitalist share of income 12.9 per cent against 12.2 per cent
- average markup 0.147 against 0.140
- markup of the top 100 0.252 against 0.230
- top 100's share of employees 23 per cent against 22 per cent
- largest 1 per cent's share of employees 28 per cent against 27 per cent
- largest 1 per cent's share of capitalization 52 per cent against 48 per cent
- breadth 100 against 85
- employees bought each year 0.75 per cent against 1.08 per cent
- years of stagflation 19 against 13
- what firms keep of owners' income 24 per cent against 25 per cent
- openness of the national boundary 0.00 against 0.25

Its own figures, averaged over the last 20 years across the six seeds: pressure on merger boundaries 41.8 per cent; hold against opening 0.231.

See "What each module changes in the default run" near the start of this file for the measurement protocol.

### What is known to be wrong or untested

- **Government sway relies on a single proxy** (concert-weighted holdings of public debt, following Hager's reading of Adams).
- **Markup erosion follows Nitzan and Bichler's qualitative remarks on new rivals** rather than Mancur Olson's coalition-breaking mechanism, from which the book borrows only the phrase "jurisdictional integration".
- **Closing a boundary halts new cross-boundary mergers without forcing divestitures,** because the ledger does not record which boundary past acquisitions crossed (sector-level forced spin-offs are handled separately by `barriers`).
- **Concerted firms push or hold back as a single bloc,** whereas the book also describes competing coalitions with opposing stakes in deregulation.

Expected behaviour: boundaries start closed while industry concentration and sway are low, open progressively during merger waves (raising `roadblocks` as merger volume swells), pause or partially re-close during stagflation bouts when `commitment` drops, and reopen once merger pressure resumes.

---

## 15. Price consensus

Name in the model: `regime_consensus`, `regime_targets` and `regime_ahead`, all in `modules/regimes.py`

The file `modules/regimes.py` holds three versions of one module. Each decides when the largest firms turn from buying firms to raising prices. Price consensus, `regime_consensus`, runs by default. The other two can run in its place: add `--with regime_targets` or `--with regime_ahead` to the command. So can module 7, which makes the same choice by another rule, with `--with regime`. Only one of these modules runs at a time. "Which modules run", near the top of this file, says why this one is the default.

### What it is about

Each version decides when the top-100 firms turn from buying other firms to raising prices together. The book says they prefer buying, and fall back on price rises when buying dries up. A period of such price rises, which comes with unemployment, is called stagflation. Each version sets one number between 0 and 1, the intensity of stagflation, and the stagflation module acts on it.

Module 7 decides by comparing the mergers of the last 5 years with those of the last 20. A rule with a 20-year memory can produce a rhythm of about 20 years by itself. The three versions here use no such memory, so that the two kinds of rule can be compared. They differ in what makes the large firms turn:

- **Targets left** (`regime_targets`) looks at how many firms are left to buy. It turns when the top 100 already hold more than half of what they can reach.
- **Merger pace** (`regime_ahead`) compares this year's buying with the growth of employment. It turns in any year in which the employees bought, as a part of all employees, do not exceed the growth of employment as a whole.
- **Price consensus** (`regime_consensus`) waits for a consensus. It has the same motive as `regime_targets`. But the large owners hesitate, and prices rise fast only when people are too weak to resist.

### What the theory says

Chapter 14, Propositions 1, 2, 5, 7 and 8. Chapter 15, "Three transformations". Chapter 16, "The imperative of crisis", "The stagflation norm", "The politics of inflation" and "Stop-gap". Chapter 17, "Amalgamation versus stagflation" and "A new type of cycle". Jonathan Nitzan, "Regimes of differential accumulation: mergers, stagflation and the logic of globalization" (2001), the section on depth and the concluding section.

Breadth is the book's name for growing by having more employees, mainly through mergers. Depth is its name for earning more for each employee, mainly through price rises. Dominant capital is its name for the largest firms.

The motive for the turn:

- Inflation "is not the weapon of first choice. It is only when the gains from breadth dry up that dominant capital, seeing its differential accumulation undermined, moves reluctantly toward relying on inflationary redistribution" (chapter 16, "Stop-gap").
- Inflation is "a much more potent response to declining mergers and acquisitions" (chapter 14, Proposition 7).
- "Occasional discontinuities in the process" of amalgamation "push dominant capital toward an alternative regime of stagflationary redistribution" (Proposition 8).
- What dries up the gains: dominant capital "is bound to reach its 'envelope', namely the boundaries of its own corporate universe with few or no takeover targets to speak of" (chapter 15).
- The measure of success: "For amalgamation to run ahead of overall growth, dominant capital must successively break its 'envelopes'" (Proposition 5).

What ends a period:

- "When amalgamation resumed, with dominant capital breaking through its existing envelope and into a broader universe, stagflation promptly abated" (chapter 17).
- The 2001 paper asks what happens otherwise: "if, after this merger wave ends, there is indeed no new universe to conquer, what will bring stagflation to an end?"

Why a motive is not enough:

- The benefits of inflation "come with mounting 'risks' which the large owners and leading government officials are often hesitant to take" (chapter 16, "Stop-gap").
- Buyers do not pay higher prices willingly: "they are forced. And the way to force them is by creating, imposing and maintaining various forms of social crisis, apparent or real" (chapter 16, "The stagflation norm").
- These crises work in two ways. "On the one hand, they undermine the ability of most people to resist price increases. On the other hand, they enable a consensus to emerge within dominant capital that inflation can be used with relative impunity."
- The consensus is fragile. Dominant capital has to "cap overall growth", or else "coordination is bound to disintegrate into a price war, leading to disinflation or even outright deflation" (chapter 16, "The imperative of crisis").
- Under inflation "the ruling class itself starts to bicker over the spoils of the process, over how to manage it and over whether or not to terminate it" (chapter 16, "The politics of inflation").

No clock:

- "There is nothing automatic or equilibrating about them", and "there is no inherent reason why amalgamation and stagflation should be cyclical in the first place" (chapter 17, "A new type of cycle").

The book and the paper give no rule, no threshold and no rate for any of this. Nothing in them says that dominant capital compares recent years with earlier years.

### What the module does each year

All three versions share two steps.

- **Cohesion.** Each works out cohesion exactly as module 7 does. Cohesion is a number between 0 and 1 that says how far firms can act together. It starts from the employees' average concert (the sabotage module's `in_concert`). Unemployment above 5 per cent raises it, unemployment below 5 per cent lowers it, and popular resistance lowers it.
- **The limit.** The intensity of stagflation cannot be above 4 times cohesion, or above 1, or below 0.

Between those two steps, each version moves the intensity in its own way.

**Targets left** (`regime_targets`)

1. It reads the part of their reach that the top 100 already hold.
2. If that part is above one half, the intensity rises by 0.15. If not, it falls by 0.10.

For example, the top 100 hold 62 per cent of what they can reach. The intensity rises from 0.30 to 0.45. If a boundary opens next year and they hold only 40 per cent of the wider field, it falls to 0.35.

**Merger pace** (`regime_ahead`)

1. It takes the employees bought last year as a part of all employees (`merger_volume`).
2. It works out gross employment expansion over the same year: how fast total employment grew, floored at the growth of the working population (`normal_growth_floor`, on) so that employment contractions in a slump do not count as merger booms.
3. If `merger_volume` exceeds `buy_to_build_turn` (`0.11`) times that expansion, buying is running ahead and the intensity falls by 0.10. If not, the intensity rises by 0.15. In the first year of a run there is nothing to compare, and the intensity stays at 0.

For example, firms bought firms with 0.30 per cent of all employees, and employment grew 1.7 per cent (`0.11 × 1.7 = 0.19` per cent). Buying is ahead (`+0.11` points), so the intensity falls.

**Price consensus** (`regime_consensus`)

1. It checks the motive: do the top 100 hold more than half of what they can reach?
2. It works out how unable people are to resist. This is a number between 0 and 1. It is unemployment above 5 per cent, counted as complete at 5 points above, times one minus popular resistance.
3. With the motive, the intensity rises by 0.02 when people can resist fully, and by up to 0.15 when they cannot resist at all. Without the motive, it falls by 0.10.
4. If employment grew faster than the working population, the intensity falls by 5 times the excess. It represents coordination breaking into a price war.
5. Popular resistance lowers the intensity by 0.2 times resistance times the active intensity (`scale_resistance_fall`, on). It represents the rulers bickering over whether to stop an ongoing inflation bout.

The slow rise of step 3 itself cuts hiring, through the stagflation module. So the top 100 make the unemployment that lets their own consensus form.

For example, the motive is present and the intensity starts at 0.30. Unemployment is 8 per cent and popular resistance is 0.25. People's inability to resist is (0.08 − 0.05) ÷ 0.05 × (1 − 0.25) = 0.45. Step 3 adds 0.02 + 0.13 × 0.45 = 0.0785 to reach 0.3785. Employment grew 2.0 per cent and the working population 1.7 per cent, so step 4 takes off 5 × 0.003 = 0.015 to leave 0.3635. Step 5 takes off 0.2 × 0.25 × 0.3635 = 0.0182, leaving 0.3453 (a net rise of 0.0453).

### Settings

Settings of all three versions:

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `rise_per_year` | 0.15 | How much the intensity rises in a year when the rule says turn. Module 7 uses the same figure. | This model's own choice |
| `fall_per_year` | 0.10 | How much the intensity falls in a year when the rule says do not turn. Module 7 uses the same figure. | This model's own choice |
| `limit_per_cohesion` | 4.0 | The intensity cannot be more than this many times cohesion. Module 7 uses the same figure. | This model's own choice |
| `cohesion_from_unemployment` | 20.0 | The rise in cohesion for each unit of unemployment above usual, as in module 7 | This model's own choice |
| `usual_unemployment` | 0.05 | The usual level of unemployment | This model's own choice |

Further settings of `regime_targets` and `regime_consensus`:

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `reach_held_to_turn` | 0.5 | The part of their reach that the top 100 must hold before buying counts as dried up. Module 9 uses the same figure for the point at which a boundary starts to give. | This model's own choice |

Further settings of `regime_ahead`:

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `buy_to_build_turn` | 0.11 | Ratio of `merger_volume` to employment expansion above which buying counts as running ahead (`1.0` with `normal_growth_floor` off restores plain `merger_volume - growth`) | Median US buy-to-build ratio (`11.1` per cent over 1887 to 2017 in Francis 2018; `13.2` per cent over 1950 to 2007 in Nitzan and Bichler, `data/mergers.csv`) |
| `normal_growth_floor` | on | Floor the expansion benchmark at `workforce_growth` so employment contractions in a slump do not count as buying running ahead | Chapter 14, Proposition 5, and chapter 15, "Buy-to-build" |

Further settings of `regime_consensus`:

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `rise_if_resisted` | 0.02 | The yearly rise in intensity when there is a motive and people can resist fully | This model's own choice |
| `cannot_resist_gap` | 0.05 | How far unemployment must stand above usual for people to be counted as wholly unable to resist | This model's own choice |
| `price_war_fall` | 5.0 | The fall in intensity for each unit by which the growth of employment exceeds the growth of the working population | This model's own choice |
| `resistance_fall` | 0.2 | The proportional yearly fall in intensity at full popular resistance | This model's own choice |
| `scale_resistance_fall` | on | Scale the fall from popular resistance by active `stagflation_intensity` (`off` subtracts a flat amount even near zero intensity) | Chapter 16, "The politics of inflation": bickering arises over how to manage or end an active inflation bout |

### What it reads from other modules and what it gives them

All three read `unemployment` from the core (the part of the code in `core.py` that keeps the list of firms and does the bookkeeping), `in_concert` from the sabotage module and `resistance` from the resistance module. `regime_targets` and `regime_consensus` read `pool_open` from the mergers module. `regime_ahead` reads `merger_volume` from the mergers module.

Each publishes `stagflation_intensity` and `cohesion`, as module 7 does. Each also publishes one number for reporting, which no module reads:

- `regime_targets` publishes `breadth_dried`, the part of their reach that the top 100 hold.
- `regime_ahead` publishes `breadth_lead`, the amount by which buying runs ahead of the growth of employment.
- `regime_consensus` publishes `impunity`, people's inability to resist.

### What it changes in the default run

It cannot be left out, because the stagflation module reads its `stagflation_intensity`. These are the changes when module 7 runs in its place (`--with regime`):

- differential capitalization in the last year 94 against 162
- firms at the end 31,338 against 38,717
- firms that close in a year 5.4 per cent against 1.6 per cent
- capitalist share of income 13.3 per cent against 12.2 per cent
- average markup 0.159 against 0.140
- markup of the top 100 0.275 against 0.230
- top 100's share of employees 14 per cent against 22 per cent
- largest 1 per cent's share of employees 18 per cent against 27 per cent
- largest 1 per cent's share of capitalization 38 per cent against 48 per cent
- breadth 42 against 85
- differential risk 0.91 against 0.87
- differential hype 1.17 against 1.09
- inflation 0.98 per cent a year against 0.12 per cent a year
- employees bought each year 0.94 per cent against 1.08 per cent
- years of stagflation 27 against 13
- what firms keep of owners' income 27 per cent against 25 per cent
- what the government borrows of owners' income -9 per cent against 1 per cent
- openness of the national boundary 0.12 against 0.25
- popular resistance 0.21 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: cohesion of the top 100 0.153; intensity of stagflation 0.000491.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Mergers and stagflation move in opposite directions across all three versions, though less tightly than the book's `−0.95` US figure for 2007.** Over 60 years from 30,000 firms (seeds 0 to 5), the five-year smoothed correlation between `merger_volume` and `stagflation_intensity` averages `−0.52` (`−0.34` to `−0.65`) under `regime_consensus`, `−0.58` (`−0.38` to `−0.76`) under `regime_targets` and `−0.49` (`−0.14` to `−0.72`) under `regime_ahead` (against `+0.18`, `−0.17` and `+0.02` before fresh-envelope accounting, valuation confidence, `depth_crowd`, `buy_to_build_turn` and `scale_resistance_fall`).
- **Boundary openings end stagflation bouts, until the last envelope is used up.** Across the six 30,000-firm seeds, `pool_open` rising above `0.50` as sector, national and cross-border boundaries open turns `stagflation_intensity` down in 35 years under `regime_consensus` and 114 years under `regime_targets` (against 0 under `regime_consensus` when domestic bodies in outside industries were counted as already holding cross-boundary combinations). Once all three envelopes have opened and filled, only popular resistance and recovery end later bouts.
- **The rhythm of about 22 years does not come from the memory of module 7.** With `regime_targets`, periods of stagflation came every 22 to 24 years in a trial run of 119 years, although that version asked for stagflation in every year. The rhythm is made elsewhere. Each period raises popular resistance. The boom that follows takes unemployment very low. Cohesion falls close to zero, and the next period waits until unemployment and resistance have returned towards their usual levels.
- **`regime_targets` never ends a period of stagflation while the boundaries stay shut.** The 2001 paper asks the same question of the real world and leaves it open.
- **`regime_ahead` puts off stagflation until the top 100 are very large.** In a trial run no period of stagflation came for almost 80 years. By then the top 100 employed more than half of all employees.
- **The three versions can see only one kind of crisis.** The book's crises include war, reparations, default and oil embargoes. These rules see only unemployment.
- **Dominant capital is one group with one intensity.** The book's consensus forms among particular groups of firms and governments.
- **The measures are this model's own choice.** These are:
  - reading "the gains from breadth dry up" from how many firms are left to buy
  - reading it from one year of buying against one year of growth, for which Proposition 5 supplies only the phrase "run ahead of overall growth"
  - the measure of people's inability to resist
  - the three separate amounts that lower the intensity
- **What full-size runs show.** These are runs of 60 years from 300,000 firms, read from figures printed every five years.
  - Module 7 gave a first period of stagflation after about 40 years. Differential capitalization ended at 8,121.
  - `regime_targets` gave a first period about 8 years earlier and a second before the run ended. Differential capitalization ended at 5,516.
  - `regime_ahead` gave no stagflation at all. The top 100 came to employ 31 per cent of all employees, against 19 per cent with module 7. Differential capitalization ended at 8,836.
  - `regime_consensus` gave one long mild swell. The intensity did not pass 0.2, inflation stayed under 2 per cent a year, and unemployment stayed between 2.5 and 5.4 per cent. The capitalist share peaked near 16 per cent, against 28 per cent with module 7. Differential capitalization rose throughout and ended at 8,697. With module 7 and with `regime_targets`, it fell at the start of every period.

What should happen: with `regime_targets`, stagflation should begin as soon as the top 100 hold half of their reach. With `regime_ahead`, there should be no stagflation while buying outruns the growth of employment, and a period should check itself, because the cut in hiring slows the growth of employment. With `regime_consensus`, periods of stagflation should begin slowly, be milder, and be ended by resistance before they reach full intensity.

---

## 16. Coalitions inside dominant capital

Name in the model: `coalitions`

### What it is about

Without this module the model treats the 100 largest firms as one group with one interest. The book says they are not. It describes two rival groups among the largest firms. One, built around oil and arms, does well out of conflict and rising prices. The other, built around civilian technology and takeovers, does well out of calm and open markets. Chapter 17 calls the first the "Weapondollar–Petrodollar Coalition" and the second the "Technodollar–Mergerdollar Alliance".

This module marks out the two groups and lets them pull in different directions.

- When the oil and arms firms earn less than the other large firms, a level of conflict rises.
- Conflict raises the prices of the oil and arms firms. It can help to start stagflation, which is a period of rising prices together with unemployment.
- In quiet years the technology and takeover firms buy more firms than other buyers do.

### What the theory says

Chapter 17, "The role of the Middle East", "Coalitions" with Figure 17.3, and the postscript. Jonathan Nitzan and Shimshon Bichler, "Bringing Capital Accumulation Back In: The Weapondollar-Petrodollar Coalition" (1995), sections 4 and 5. Shimshon Bichler and Jonathan Nitzan, "Putting the State in its Place" (1996). Jonathan Nitzan and Shimshon Bichler, *The Global Political Economy of Israel* (2002), chapters 5 and 6.

Dominant capital is the book's name for the largest firms and the government agencies allied with them. Differential accumulation is its name for growing faster than the average. Depth is growing by earning more for each employee, mainly through price rises. Breadth is growing by having more employees, mainly through mergers.

The two groups:

- The history of differential accumulation "depends crucially on what happens within dominant capital. This process includes the inner conflicts between various corporate-state coalitions and alliances that comprise the nuclei of dominant capital" (chapter 17, "Coalitions").
- "During the depth phase of the 1970s and 1980s, differential accumulation was led by a 'Weapondollar-Petrodollar Coalition' made up of large oil companies, armament contractors and OPEC."
- That period "was accompanied by heightened conflict and violence", with "military conflict, especially in the Middle East, contributing to rising energy prices, and therefore to higher inflation" (chapter 17, "The role of the Middle East").
- The challenge came from "a new 'Technodollar-Mergerdollar Alliance', a group based on civilian high-tech and corporate takeovers".
- Figure 17.3 measures each group by its "share of global market capitalization". The oil and arms firms held "nearly 14 per cent" in 1981 and "a meagre 4 per cent" in 2000, when the other alliance held 20 per cent.
- When mergers fell away after 2000, "it was the brinkmanship of the Weapondollar-Petrodollar Coalition that saved the day. The coalition managed to put the Bush clan back in the White House, inflame the Middle East, raise the price of oil and provide the necessary spark for inflation" (chapter 17, postscript).

The "danger zone", from the 1995 paper. The paper calls the large oil companies the "Petro-Core".

- "As long as the Petro-Core's rate of return exceeds the big economy's average, the oil companies' performance will appear satisfactory or even superior, leading to a moderate stance on Middle Eastern affairs. When their performance falls below the 'normal', however, we enter the so-called 'danger zone': for the Petro-Core, the status quo of non-violent tension is no longer sufficient and open hostilities become increasingly appealing."
- From 1966 to 1991 "every 'danger zone' was followed by an outbreak of Middle East 'energy conflict'". After each conflict "the Petro-Core's rate of return moved to surpass or at least match the Fortune 500 average". And "no 'energy conflict' erupted without the Petro-Core first falling into a 'danger zone'".
- The price of oil carries "'embargo effects' and 'war premiums'". When a crisis passed, "the price began to stagnate or fall". The paper says the "precise magnitude" of such premiums cannot "be easily determined".

A limit and an ending, from the 2002 book:

- Hostilities "were beneficial only up to a point", because "excessively high oil prices tended to encourage energy substitution, weaken profits in downstream operations, and lure entry from potential competitors".
- The pattern "was by no means eternal. Indeed, after the 1990/91 Gulf War, a new 'danger zone' opened up - and yet this time there was no 'energy conflict' to close it".
- The reason: "By the early 1990s, civilian business offered much better ways to beat the average. Furthermore, the new civilian avenues required relative openness and stability, the very opposite of the conflict and stagflation with which the Weapondollar-Petrodollar Coalition fuelled the earlier depth regime."
- Chapter 6 says that the prosperity of the new coalition "rested on three breadth-related poles". These were the lifting of controls on the movement of capital, the sale of state assets, and expansion into new markets.

These sources give a hypothesis and the direction of each effect. They give no rates. Chapter 17 says that an analysis of the coalitions "is beyond the scope of this volume".

### What the module does each year

At the start of a run every firm is given a label from its industry (`industries.py`). Oil firms (`oil_industries`: BEA `211` Oil and gas extraction, `213` Support activities for mining, which is 96 per cent oil and gas drilling and support in the 2022 Economic Census, and `324` Petroleum and coal products, which is 96 per cent refineries and lubricants) and arms firms (`include_arms`: firms drawn inside BEA `332`, `334` and `3364OT` at the receipt shares of the 12 six-digit Census ordnance, guided missile, defence electronics, aircraft, naval ship and military vehicle industries, 4.4, 15.2 and 85.0 per cent) are labelled as oil and arms firms. Oil firms and arms firms remain separate groups (`industries.oil_firms` and `industries.arms_firms`). Civilian technology firms (`takeover_industries`: BEA `334` Computer and electronic products excluding arms firms, `511` Publishing and software, `513` Broadcasting and telecommunications, `514` Data processing and internet publishing, and `5415` Computer systems design) are labelled as technology and takeover firms. All other firms have no label. A firm keeps its label for good, a new firm takes the label of its industry and arms draw, and a merged firm has the label of the buyer. In the steps below, each group means the firms that carry its label, weighted by concert.

1. **It checks whether the oil and arms firms are in the danger zone.** It compares their earnings for each employee with those of all firms, each firm weighted by its concert: the part of its industry with which it sets its price (sabotage module, step 7). So a firm takes part in a coalition, and in dominant capital, as far as it acts in concert, and never by its rank. If they earn less, they are in the danger zone.
2. **It moves the level of conflict,** a number between 0 and 1. In the danger zone the level rises. The rise is 0.5 times the weight of the oil and arms firms: their capitalization divided by the capitalization of both groups together. Outside the danger zone the level falls by 0.15.
3. **It works out the year's violence.** This is the level of conflict or the intensity of stagflation, whichever is higher.
4. **Violence raises the prices of the oil and arms firms.** At full violence each oil and arms firm raises its price by an extra 6 per cent times its concert (`ln(1 + w × r)` added to its accumulated `war gain`), while wages stay as they are. At lower violence the rise is in proportion. Each firm gives up half a per cent of its employees for each per cent of this rise. No other firm gets the rise.
5. **Quiet wears the war gain away.** The module keeps each firm's own accumulated war gain on top of its peacetime markup (Nitzan and Bichler 1995, section 4). In a year with no violence the firm loses 20 per cent (`fade`) of that accumulated war gain, whether its total markup sits above or below other firms' and without touching peacetime advantages. With some violence it loses less, in proportion (`fade × (1 − violence)`). Where the core's rule for a fall softens a drop near zero markup, only the log price drop actually taken is subtracted from `war gain`, so the rest fades in later quiet years.
6. **It passes a spark to the stagflation module.** The spark is half the level of conflict. It is smaller while the employees' average concert (`in_concert`) is below a quarter. The stagflation module acts as if the intensity of stagflation were at least as high as the spark.
7. **Quiet lets the technology and takeover firms buy more.** In a year with no violence, buyers in the takeover industries seek to buy half as much again as other buyers. The advantage shrinks in proportion to the violence and is gone at full violence.
8. **It reports the size of each group:**
   - the part of all capitalization held by firms with each label, which is the measure of Figure 17.3
   - the part of the top 100's capitalization held by each group, as a readout only

The module never moves earnings from one group to the other. One gains on the other in the book's differential sense: its part of the total rises and the other's part falls.

**An example.** Weighted by concert, the oil and arms firms hold 15 per cent of all capitalization and the technology and takeover firms 10 per cent. The weight of the oil and arms firms is 15 ÷ 25 = 0.6. They earn less for each employee than all firms weighted by concert, so the level of conflict rises from 0 to 0.5 × 0.6 = 0.30. The intensity of stagflation is 0.1, so the year's violence is 0.30.

- An oil and arms firm that acts with its whole industry has a markup of 0.20, carrying an accumulated log war gain of 0.02 from an earlier conflict. It loses 0.2 × (1 − 0.30) × 0.02 = 0.0028 of that log war gain, and gains ln(1 + 0.06 × 0.30) = 0.0178, a net log price rise of 0.0150.
- Its price for each unit of wage goes from 1.2000 to 1.2000 × exp(0.0150) = 1.2182, so its new markup is 0.2182, and its stored war gain becomes 0.0350.
- It gives up 0.9 per cent of its employees.
- The employees' average concert is 0.20. The spark is 0.5 × 0.30 × (4 × 0.20) = 0.12.
- Buyers in the takeover industries seek 1 + 0.5 × (1 − 0.30) = 1.35 times the usual amount of buying.

**How the module records its changes.** A firm's markup is kept as a product of named parts, each owned by one module. "How modules share a quantity" explains this. This module owns the part named "war premium". A war premium of 1.2 says that the firm's markup still stands a fifth higher because of what it gained from violence. The module proposes each year's change as an amount of markup. The core adds it to the amounts that other modules propose for the same firm (see "How markup components combine").

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `oil_industries` | `("211", "213", "324")` | BEA codes or names of the oil industries in the oil and arms coalition | Figure 17.3 (`OILINWD`) and the 2002 book, Figure 5.9 (`SPOILDMV`, `SPOILIMV`). Mapping onto BEA `211`, `213` and `324` is this model's own choice. |
| `include_arms` | on | Firms drawn as arms makers (`industries.ARMS`) also belong to the oil and arms coalition | The 1995 paper, section 2 (16 Arma-Core contractors) and Figure 17.3 (`AERSPWD`). Choosing arms firms by the 2022 Economic Census receipt shares of the 12 six-digit ordnance, missile, defence electronics, aircraft, naval ship and tank industries inside BEA `332`, `334` and `3364OT` is this model's own choice. |
| `takeover_industries` | `("334", "511", "513", "514", "5415")` | BEA codes or names of the civilian technology industries in the technology and takeover coalition (excluding arms firms in `334`) | Figure 17.3 (`TECNOWD`) and the 2002 book, chapter 6, note 20 (US Department of Commerce definition of information technology: hardware, software and services, communications equipment and services). Mapping onto BEA codes is this model's own choice. |
| `conflict_sectors`, `takeover_sectors` | none | Optional sector numbers for comparisons with numbered sectors; when none, the named industries above are used | For comparison runs only |
| `rise` | 0.5 | The yearly rise in the level of conflict in the danger zone, when no technology and takeover firm acts in concert | This model's own choice |
| `fall` | 0.15 | The yearly fall in the level of conflict outside the danger zone | This model's own choice |
| `price_rise` | 0.06 | The extra yearly price rise of the oil and arms firms at full violence | This model's own choice |
| `volume_cost` | 0.5 | The employees given up for each unit of that price rise. The sabotage module uses the same figure. | This model's own choice |
| `fade` | 0.2 | The part of a firm's accumulated war gain that is lost in a year with no violence | This model's own choice |
| `own_war_premium` | on | Fade each firm's own accumulated war gain (`war gain`); off is the comparison rule against other firms' markups | Nitzan and Bichler (1995), section 4: war premiums sit in addition to the peacetime basis and fade as crisis diffuses |
| `spark` | 0.5 | The part of the level of conflict that reaches the stagflation module | This model's own choice |
| `concert` | 4.0 | The spark is complete when the employees' average concert is one part in this many. Module 7 uses the same figure. | This model's own choice |
| `takeover_edge` | 0.5 | The extra buying that the technology and takeover firms seek in a year with no violence. 0.5 means half as much again. | This model's own choice |
| `top` | 100 | For the readouts of each group's part of the 100 largest firms only | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `in_concert` from the sabotage module: the employees' average concert
- `stagflation_intensity` from the module that chooses between buying firms and raising prices (module 15 by default, or module 7)

It publishes:

- `conflict_spark`, which the stagflation module reads. It counts as zero when this module is off.
- `merger_appetite`, one number for each industry, which the mergers module reads. It counts as 1 when this module is off.
- `conflict`, the level of conflict, which module 17 (war and the armed forces) and the ownership of nature module read
- `danger_zone`, the amount by which the oil and arms firms fall short of all firms weighted by concert, for reporting
- `coalition_conflict_share`, `coalition_takeover_share`, `coalition_conflict_top` and `coalition_takeover_top`, the four sizes of step 8

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- firms that close in a year 2.0 per cent against 1.6 per cent
- capitalist share of income 12.7 per cent against 12.2 per cent
- average markup 0.148 against 0.140
- markup of the top 100 0.255 against 0.230
- top 100's share of employees 21 per cent against 22 per cent
- breadth 77 against 85
- differential risk 0.90 against 0.87
- differential hype 1.17 against 1.09
- inflation 0.19 per cent a year against 0.12 per cent a year
- employees bought each year 1.04 per cent against 1.08 per cent

Its own figures, averaged over the last 20 years and the six seeds: level of conflict 0.0149; oil and arms coalition's share of the top 100 12.7 per cent; technology and takeover coalition's share of the top 100 11.6 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Mapping the coalitions onto BEA and Census industries is this model's own choice.** Figure 17.3 measures global listed oil, aerospace/defence and technology indices (`OILINWD`, `AERSPWD`, `TECNOWD`). In the BEA final-use table, crude oil extraction (`211`) has almost no final uses of its own because crude oil is sold as an input to refineries (`324`), so at 40 to 400 industries the oil firms sit in `324` (petroleum and coal products) and `213` (drilling and support). Arms firms are drawn at random inside `332`, `334` and `3364OT` by the 2022 Economic Census receipt shares of 12 six-digit ordnance, missile, defence electronics, aircraft, naval ship and military vehicle industries, which include civilian aircraft alongside military ones.
- **The comparison is of earnings for each employee.** The papers compare rates of return on owners' equity. The model does not record equity.
- **The measure of each group's weight is this model's own choice.** So is making the spark smaller while firms act little in concert.
- **The form of the extra buying by the technology and takeover firms is this model's own choice.** The sources say only that this group was "based on" takeovers.
- **Much of what the sources describe is missing.** OPEC, the governments that imported arms and the governments that backed each coalition are not in the model. The cycle in which oil income pays for arms imports is not modelled. The technology and takeover firms do not press for the opening of boundaries, although the 2002 book names the lifting of capital controls as the first of its three poles.
- **Hype plays no part.** The book says that high technology was "firing up both investor's hype and the stock market". Unless the hype module is on, hype stays at 1, so the technology and takeover firms gain only by buying.

What should happen: during a wave of mergers the technology and takeover firms should gain a larger part of the top 100's capitalization. Whenever the oil and arms firms earn less than the top 100, a short spell of conflict should follow and lift them back to the average or above. During a period of stagflation the oil and arms firms should gain on the technology and takeover firms. In quiet years after that period they should drift back towards the average and fall into the danger zone again.

---

## 17. War and the armed forces

Name in the model: `force`

### What it is about

Stagflation is a period of rising prices together with unemployment. Without this module the model cannot tell a war from ordinary stagflation. This module keeps one number between 0 and 1, the level of military force. Nothing sets that number from outside. It follows the stagflation that the largest firms themselves produce.

Military force does three things that ordinary stagflation does not:

- it gives orders to arms makers, who grow at the expense of every other firm
- it puts people to work while prices rise
- it holds down the popular resistance that rising prices provoke

In both a war and a depression, firms can push prices up. In a war there are also jobs and little open protest.

### What the theory says

Chapter 12, "The differential underpinnings of universal sabotage" and the footnote on military contractors. Chapter 13, the passage on war finance and "The government bond". Chapter 16, "The stagflation norm". Chapter 17, "Amalgamation versus stagflation", "Oscillating regimes: a bird's eye view" and "The role of the Middle East" with Figure 17.2 and its footnotes. Jonathan Nitzan and Shimshon Bichler, "Bringing Capital Accumulation Back In: The Weapondollar-Petrodollar Coalition" (1995), sections 2 and 5. Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapter 5. Shimshon Bichler and Jonathan Nitzan, "Dominant Capital and the New Wars" (2004), with Figure 16. Nitzan and Bichler, "New Imperialism or New Capitalism?" (2006).

Dominant capital is the book's name for the largest firms. Depth is its name for growing faster than the average by earning more for each employee, mainly through price rises.

War is not an outside event:

- Chapter 12 lists "the use of force, including military, for differential business ends" among the ways owners beat the average.
- "War and organized violence – nominally the archenemies of the 'free market' – had been absorbed into capital", and "the government bond represents a share in the organized violence of society" (chapter 13).

Force belongs to depth:

- In depth, "sustaining such accumulation-through-crisis requires entrenchment, fortified power arrangements and a greater use of force and violence" (chapter 17).
- The depth regime of the 1930s "was marked by the massive use of military force", and that of the 1970s "was accompanied by heightened conflict and violence".
- Figure 17.2 "shows a positive long-term correlation between inflation in the industrialized countries on the one hand and the global arms trade expressed as a share of world GDP on the other". The book says this "points to the conflictural underpinnings" of the regimes.
- A footnote adds that "military contracts ... lead deliveries roughly by three years".

What force does for inflation:

- Buyers pay higher prices because "they are forced. And the way to force them is by creating, imposing and maintaining various forms of social crisis, apparent or real". The first example given is "military hostilities during the First World War" (chapter 16).
- Such crises "undermine the ability of most people to resist price increases".

Who gains:

- The 1995 paper reports that "the largest 100 contractors accounted for between 62 and 72 per cent" of United States military contract awards from 1966 to 1991.
- Sixteen large contractors took 3.8 per cent of the net profit of the 500 largest firms in 1974 and 10.7 per cent in 1985, as military budgets rose. The paper concludes that "this persistent military bias served to enhance the relative power of the Arma-Core", its name for the large arms makers.
- It reports Michal Kalecki's prediction that a rise in military budgets "would bring a redistribution of income from the old to the new groups".
- The arms sellers "succeeded in avoiding price competition".
- Military contractors "sometime operate at as little as 10 per cent of their capacity – while earning superior rates of return" (chapter 12, footnote).

How large military spending has been:

- Figure 16 of the 2004 paper gives United States military spending as a part of all income: 15 per cent in the First World War, 43 per cent in the Second, 15 per cent in the Korean war, 10 per cent in the Vietnam war and 3.8 per cent in 2000.

What force does to labour:

- The 2002 book reports Kalecki's argument that military spending "might have lessened the disciplinary impact of unemployment", but "the 'shortfall' was more than compensated for by the direct use of force and violence in the name national security". In his model of fascism "full employment was sustained by military spending in preparation for war".

Force does not last by itself:

- "Military expenditures must be legitimized by external threats", so "domestic weapon procurement is inherently unstable" (1995 paper).
- The 2004 paper says that the oil and arms coalition "needs an atmosphere of permanent threat". War needed "dominant capital on board", and this came when "the collective mindset of dominant capital has finally started to shift from breadth to depth".
- The 2006 paper says that war is "detrimental to capital mobility, the lifeline of global breadth".

These sources give no rule for when force is used or how much, and no rate for any of its effects.

### What the module does each year

Every arms firm (`industries.arms_firms`, drawn inside BEA `332`, `334` and `3364OT` at the 2022 Economic Census receipt shares of the 12 six-digit ordnance, missile, defence electronics, aircraft, naval ship and military vehicle industries; or `arms_industries` if named) is an arms contractor as far as it acts in concert: its weight is its concert, the part of its industry with which it acts, through a body or alone (sabotage module, step 7). Oil firms receive no military orders. The 1995 paper defines the "Weapondollar" core as firms "large and sufficiently dependent on defence contracts", a group that "included the ten top DoD contractors every year"; a body is how firms press the state for orders. No firm is a contractor because of its rank. The other firms that make arms receive the rest of the orders (step 8), but they hire no military jobs for them.

1. **The contractors carry out last year's plan.** They hire or dismiss the number of people that the module planned a year ago, each in proportion to its size times its concert. In a year of dismissals a contractor keeps at least 10 per cent of its employees. The military jobs are jobs of the contractors, so there are never more of them than the contractors employ. When other modules cut the contractors, or a contractor leaves the top 100, the jobs beyond what the contractors employ are gone. Otherwise the module would dismiss nine in ten of a contractor's employees every year, for jobs that no longer exist, until the contractor employed almost nobody.
2. **The module works out the call for military force.** This is the largest of three numbers: the intensity of stagflation, the coalitions module's level of conflict (when that module is on), and concerted firms' slump demand for military orders (`slump_force` times the employment gap above 5 per cent unemployment times `in_concert`). In Kalecki's "military Keynesianism" (Nitzan and Bichler 2002, chapter 5, pages 206–209), big business opposes civilian full-employment spending that competes with private firms and empowers workers, and presses instead for defence orders that flow to concerted arms contractors without cutting markups while repression offsets tighter labour markets.
3. **The level of military force moves towards the call.** If the call is above the level, the level closes one third of the gap. If the call is below, the level closes 15 per cent of the gap. So force builds up over about three years and fades over ten to fifteen.
4. **The module plans military jobs for next year.** At full force, military spending is 15 per cent of all income, and the contractors receive 67 per cent of it. All income is the wage bill and every firm's earnings. The module counts the contractors' part as the jobs it pays for at the contractors' prices. So when their prices are twice the average, the same spending calls for half the jobs. At a lower level of force the number is in proportion. The plan is the difference between that number and the military jobs that exist. One year's hiring may take at most half of the people who are out of work.
5. **Other modules make room.** The green-field module sets the planned military hiring aside before it lets other firms hire, so employment cannot pass the working population. The contractors keep their markup while they grow.
6. **The module publishes a rate of repression.** It is 15 per cent at full force, and less in proportion. The resistance module removes that part of the level of popular resistance each year.
7. **A tax and loans pay for the year's orders.** The orders are what the military jobs make, at the contractors' prices. The government pays the armed forces for them, and they spend all of it on the orders. The module charges a rate on every firm's earnings, contractors included, and a rate on wages, which starts equal to it (`wage_tax`). The rate on wages is charged on the wage bill of firms and on the pay of public employees. The rates are set in law in the first year with orders, to cover them. After that it moves with the government's whole account (the debt module, step 8). Owners have the rates cut after a surplus. The rates rise after a deficit. The rate on earnings wears down each year. With orders at 4 per cent of all income, the rate is about 4 per cent. When the orders later cost more than the tax brings in, owners lend the government the difference. When they cost less, the tax repays owners. A firm cannot pay more than it earns. The module records what it ordered from each firm in money, and the sales module has the armed forces spend with those firms.
8. **The other firms that make arms receive the rest of the orders.** The contractors receive 67 per cent of all military orders (`top_part`). Each contractor's part is in proportion to what it makes times its concert. The armed forces order the other 33 per cent from the arms firms (`industries.arms_firms`), in proportion to what they make times one less their concert. Each firm's part is what it makes in money. So these firms receive 0.33 ÷ 0.67, about half of what the contractors receive. The same tax pays for it. They fill the orders from what they make and hire nobody for them. With `smaller_orders` off, the contractors' part is all that the armed forces order.

The module raises no price. The contractors gain in the book's differential sense: their part of the total rises, and every firm pays for the orders that only they receive.

**An example.** The intensity of stagflation is 0.6 and the level of military force is 0.3. The level rises by a third of the gap, to 0.4. The contractors' orders should now be 0.15 × 0.67 × 0.4 = 4.0 per cent of all income. With the contractors' prices at the average, that pays for jobs of about 4.0 per cent of the working population. Military jobs are 2.0 per cent, so the module plans to hire another 2.0 per cent next year. Unemployment is 7 per cent. Half of the people out of work is more than 3 per cent of the working population, so the limit on hiring does not bind. The rate of repression is 0.15 × 0.4 = 6 per cent. If popular resistance stands at 0.30, the resistance module takes 0.018 off it. If this is the first year with orders, the rate set in law for the orders of the 2.0 per cent already in military jobs is about 2 per cent of wages and of earnings. Next year, with 4.0 per cent in military jobs, the tax at that rate covers about half of the orders and owners lend the government the rest.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `arms_industries` | none | Optional BEA codes or names of arms industries; when none, `industries.arms_firms` picks out the arms firms drawn from the 12 six-digit Census ordnance, missile, defence electronics, aircraft, naval ship and military vehicle industries inside BEA `332`, `334` and `3364OT` (`arms_sectors` is kept only for numbered-sector comparisons) | The 1995 paper, section 2, and the 2022 Economic Census (`data/concentration_industries_2022.csv`). Mapping onto those codes is this model's own choice. |
| `lag` | 3.0 | The years from a military contract to its delivery. The level of military force closes one part in this many of the gap each year. | The book, chapter 17, footnote. The way the rule uses it is this model's own choice. |
| `fade` | 0.15 | The part of the gap closed each year while the call is below the level | This model's own choice |
| `military_part` | 0.15 | Military spending as a part of all income at full force | This model's own choice. 15 per cent is the reading for the First World War and for the Korean war in the 2004 paper's chart, where the Second World War reads 43 per cent. The paper does not give it as the level that full force brings. |
| `top_part` | 0.67 | The part of military orders that goes to the contractors | This model's own choice. It is the middle of the 62 to 72 per cent that the 1995 paper reports for the 100 largest military contractors, a group measured after the fact. |
| `take` | 0.5 | The most that one year's military hiring may take of the people out of work | This model's own choice |
| `repress` | 0.15 | The part of popular resistance removed in a year at full force | This model's own choice |
| `hold` | 0.1 | The smallest part of its employees that a contractor keeps in a year of dismissals | A plain limit with no source |
| `floor` | 0.005 | The lowest level of unemployment. The green-field module uses the same figure. | A plain limit with no source |
| `top` | 100 | For the readout `force_contractors_top` only | The book, chapter 14 |
| `by_income` | on | The jobs called for are what the contractors' part of the orders pays for at their prices, with the orders `military_part` of all income at full force. Off, the jobs are that part of the working population. | The 2004 paper measures military spending as a part of national product. |
| `wage_tax` | 1.0 | The rate on wages as a part of the rate on earnings, when the rates are set in law | US data: federal taxes on labour income against those on capital income, 1951 to 2017, with personal income tax shared between the two by the incomes it is charged on (national accounts tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and an average of 0.94, and range from 0.45 in the early 1950s to 1.47 in 2009. |
| `smaller_orders` | on | The armed forces order the rest beyond `top_part` from the firms that make arms, as far as they act alone (step 8) | The 1995 paper and the 2002 book, chapter 5, "The weapondollar-petrodollar coalition", which gives the same 62 to 72 per cent and adds that some firms "relied more heavily on defence sales, but were probably not big enough to exercise political leverage". Sharing the rest by what each firm makes, and the firms hiring nobody for it, are rules made for this model. In the source the rest went to every contractor outside the 100 largest, which may include firms that do not make arms. |
| `slump_force` | 2.2 | Slump demand for military force per unit of employment gap above `usual_unemployment` (0.05) at full concert; `0` switches slump military orders off | US federal defence outlays (`A824RC`, 1949 to 2017 peacetime excluding Korean and Vietnam war mobilizations, 56 years): nominal defence outlays rose by `0.108` of `income` per year (SE `0.050`, `t = 2.17`; defence share of `income` rose by `0.125`, SE `0.054`, `t = 2.31`) per unit of employment gap above 5 per cent unemployment; `0.108 ÷ (0.15 ÷ 3) = 2.16 ≈ 2.2` (Kalecki 1943, 1967; Baran and Sweezy 1966; Nitzan and Bichler 2002, chapter 5, pages 206–209) |
| `usual_unemployment` | 0.05 | Baseline unemployment rate above which a slump employment gap opens | Matches the resistance and counter-cyclical spending modules |

### What it reads from other modules and what it gives them

It reads `stagflation_intensity` from the module that chooses between buying firms and raising prices (module 15 by default, or module 7), and `industries.arms_firms` from the list of firms. When the coalitions module is on, it also reads `conflict`.

It publishes:

- `force_hires`, the military hiring planned for the year. The green-field module and the privatisation module read it. It counts as zero when this module is off.
- `repression`, the yearly rate of repression. The resistance module and the organised labour module read it. It counts as zero when this module is off.
- `force`, the level of military force, which the ownership of nature module reads
- `force_jobs`, military jobs as a part of the working population, which the energy module reads
- `force_contractors_top`, the contractors' part of the top 100's capitalization, for reporting
- `force_tax`, the rate of the tax for military orders on earnings, for reporting
- `force_orders`, the year's military orders from all firms as a part of all income, which the debt module reads to measure a war

It owns the income named "tax for military orders", which the core fills in with what each firm paid. The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping. It sets a record on each firm, "military orders": what the armed forces ordered from it in the year, in money. The sales module reads it the next year.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- firms at the end 40,931 against 38,717
- firms that close in a year 1.3 per cent against 1.6 per cent
- what the government borrows of owners' income 2 per cent against 1 per cent

Its own figures, averaged over the last 20 years and the six seeds: level of military force 0.0197; military jobs 0.1 per cent; military orders 0.3 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Every period of stagflation becomes a war.** The rule makes force follow stagflation in proportion. The book says that depth "requires" more force. It does not say that force follows in proportion. Any likeness between a run and Figure 17.2 is therefore built in and is not a finding.
- **The rule for the tax has no source in the book.** Chapter 13 says that the government bond capitalizes "the power of government to tax", and that capitalists "financed 'national' wars to multiply their capitalization many times over". So wars are paid for by a tax and by borrowing from owners, as here. No source says how the tax for arms is divided. The rate on wages starts equal to the rate on earnings, from US data: federal taxes on labour income against those on capital income, 1951 to 2017, with personal income tax shared between the two by the incomes it is charged on (national accounts tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and an average of 0.94, and range from 0.45 in the early 1950s to 1.47 in 2009. The top 100 pay the same rate as everybody else. A lower rate for the largest firms because of their rank would make size a cause of power. In US data the largest corporations paid a lower effective rate (Hager and Baines 2020). The rate is set when force first rises and orders are still small, so most of a later build-up is paid for by borrowing.
- **Orders are counted at the contractors' prices.** When the contractors' markup stands far above the average, the same orders pay for fewer military jobs, so force puts fewer people to work. The orders, as a part of all income, are what `military_part` says.
- **Military spending is counted as jobs.** This is this model's own choice. The model counts employees and has no record of sales.
- **Besides the tax, force has two costs, and both arise in other modules.** Lower unemployment lets wages gain on prices in the sabotage module. Lower unemployment also loosens the cohesion of the top 100 in the module that chooses between buying firms and raising prices. That limits the intensity of stagflation.
- **Much of what the sources describe is missing.** Soldiers are not counted, so the armed forces take nobody out of the working population. Arms exports and buyers of arms abroad are not in the model, although Figure 17.2 measures exports. The destruction of war is not modelled. The module closes no boundary and slows no merger, although the 2006 paper says war harms the movement of capital. There is no popular resistance to war itself.
- **Military spending does not absorb unsold goods here.** The module "What can be sold" counts the armed forces as a buyer that spends the tax. The tax takes from wage earners and owners what the armed forces spend, so the orders add no spending of their own. Only borrowing for arms could. With the sales module on, a rise in the orders is at first mostly borrowed, because the rate of tax held there follows the rate charged slowly.

What should happen: with no stagflation, the level of military force is zero and the module does nothing. When stagflation begins, military force should rise behind it with a delay of two or three years. The contractors should grow much faster than the rest of the top 100. Unemployment and popular resistance should rise less than in ordinary stagflation. The period of stagflation might last longer, because resistance is what ends it in this model. When it ends, military force should fade over ten to fifteen years, and the contractors should dismiss the people they hired.

---

## 18. Who owns the firms

Name in the model: `owners`

### What it is about

The model's list of firms says nothing about who owns each firm. This module adds that. For every firm it keeps one more number: the part of the firm that its own large owners hold directly. The rest is held through funds, such as pension funds and mutual funds, which hold shares in many firms at once.

Think of a family that founded a company and at first owns all of it. Once the company is large enough to be traded on a stock exchange, the family sells shares to funds a little at a time. It keeps a block large enough to stay in control.

The module only reports. It changes no price, no earnings, no employment and no capitalization, so every other figure of a run is the same with it on or off. This is deliberate, and it follows the book, which says that owning at a distance changes nothing in how firms behave.

### What the theory says

Chapter 12, "The absentee ownership of power". Chapter 13, "Owners and technocrats" and "Sovereign owners?". Chapter 14, "The universe of owners". Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013), Table 2. Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015). Joseph Baines and Sandy Brian Hager, "From Passive Owners to Planet Savers? Asset Managers, Carbon Majors and the Limits of Sustainable Finance" (2022).

Owners stand far from production:

- "Modern capitalists have become investors of 'funds', absentee owners of pecuniary wealth with no direct industrial dealings" (chapter 12).
- "Currently, roughly half of all capitalist assets are owned indirectly through institutional investors such as pension and mutual funds, hedge and sovereign funds, insurance companies, banks and corporations."
- "The ultimate owners of these assets, whether big or small, exercise little voice in the management of the underlying production processes. For the most part, they merely buy and sell shares of these assets and collect the flow of dividends. Often, their diversification is so extensive that they don't know exactly what they own."
- The largest direct owners are just as far from production. They spend their energies on "cutting and pasting assets through endless deals of divestment and merger".

Two kinds of owner (chapter 14):

- "The vast majority of owners" hold assets for use, "primarily savings and pensions", and "these assets give their owners little or no control over other people".
- "A small minority of owners" holds assets for accumulation, and these "give their owners direct and indirect control over other people".
- "We focus not on individual owners, but on groups of owners."

Owners, not managers, are in charge (chapter 13):

- "The separation of ownership from control was never much more than a 'pseudofact'", and "it is not the engineers and bureaucrats, but the capitalists who are in the driver seat".
- "Whether the capitalists are absent or present, the logic of their mega-machine seems to enforce this accumulation on society with increasing mechanical exactitude."
- Governments that set up investment funds of their own "are further integrating, if not locking themselves, into the larger architecture of capitalist power".

Measurements for the United States:

- Hager's Table 2 gives the part of each kind of asset that the richest one per cent of households hold. For corporate stocks it was 61.5 per cent in 1922, 76 per cent in 1953 and 51.3 per cent in 2010. For pension assets it was 8 per cent in 1922, 5.5 per cent in 1953 and 15.3 per cent in 2010.
- Pension funds "are indeed widely owned, with the top percentile of US households owning only 15 percent of their total assets in 2010". Mutual funds are "heavily concentrated, with the top percentile owning 47 percent of their total assets in 2010" (Hager 2015).
- The three largest fund managers "own more than 20 percent of shares in the average S&P 500 company" (Baines and Hager).
- "Effective control can be exercised with stakes as low as five percent." Baines and Hager report that Maurice Zeitlin showed that control needs "as little as five to 10 percent ownership stakes".
- These managers "much more often than not oppose rather than support" shareholder proposals on the environment.

These sources say who owns and how much at certain dates. They give no rule for how ownership passes from direct owners to funds, and they name no effect of that passage on prices, earnings or mergers.

### What the module does each year

The module keeps, for every firm, the part that its own owners hold directly. Three kinds of fund hold the rest: defined benefit pension funds, defined contribution accounts and owners' funds such as mutual funds. Each fund is a party that holds money and shares. Pensions are deferred pay, held for use: money paid in from wages comes back to retired people and to people who leave a job, who spend it. Owners' funds are held for accumulation. The pension figures are those of private plans, because firms in the model are private employers. Public employees (privatisation module) are paid by the government, and their pensions belong with the government; the model does not keep them.

1. **It keeps a record of the listed firms.** Every firm of the first year is listed, because the funds already hold part of each (step 2). A new firm is held wholly by its own owners and is not listed. A firm comes to be listed in the year after it pays part of a price in its own shares: its shares then pass to outside owners. Public bidders paid all or part of 4,042 of 6,755 purchases of private firms in their own shares (Dessaint, Eckbo and Golubov 2024, the source of core.py's `STOCK_PART`), and the acquirers that Moeller, Schlingemann and Stulz (2004) count are all listed. A listed firm stays listed until it closes or is bought. Funds buy only listed firms. No firm is listed by its rank, and no count of firms enters the rule. US data, to set beside the run as a result: about 5,800 listed domestic companies on average from 1980 to 2018 (Hager and Baines 2020), against about 7 million corporate tax returns in 2023 (IRS).
2. **The funds start with US holdings.** Each fund starts with the part of every firm that US funds of its kind held of US corporate equities at the end of 2019: 0.017 for defined benefit plans, 0.033 for defined contribution plans and 0.224 for mutual funds. Each pension fund also holds the part of the public debt that US plans of its kind held of marketable Treasury debt, taken from what firms hold, and the public debt module pays it interest. No fund starts with money.
3. **Direct owners offer shares.** The direct owners of a listed firm never sell a controlling block of 10 per cent. Each year they offer 5 per cent of what they hold above it.
4. **Defined benefit funds.** Wage earners and firms pay in 0.71 per cent of the wage bill, firms 97 per cent of it, and the fund pays retired people 1.68 per cent of it, spread over them. What the fund cannot pay in a year with the money it holds and what wage earners and firms pay in, firms make up, in proportion to their wage bill times the part of US workers with such a plan in establishments of their size: 6 per cent under 100 workers, 13 per cent at 100 to 499, 36 per cent at 500 or more.
5. **Defined contribution accounts.** Wage earners pay in 3.68 per cent of the wage bill, and the accounts pay retired people 3.90 per cent of it, out of the retired pool. Each year the part of the working accounts that belongs to the people who retire moves to the retired accounts.
6. **Owners' funds.** Owners pay in 26.5 per cent of what the funds held and take out 26.1 per cent. The two are set against each other and only the difference is paid, as a price. Owners do not spend it on goods.
7. **Each fund pays out first, then trades shares.** A fund pays out with the money it holds and what wage earners and firms pay in. Owners of firms pay last in the year, out of the money they received in it for firms and shares they sold. A defined benefit fund that lacks money is made up by firms in the same year. The other funds pay out less and sell shares to the direct owners. Owners who lack the money pay for them with other shares, which the fund holds the next year. What wage earners paid in beyond what the fund pays out buys shares on offer during the year.
7a. **Each fund puts all the money it has left into shares at the end of the year.** After the owners of firms have paid, each fund buys shares from the direct owners with all the money it still holds: interest and repayments of the public debt, the price of its part of firms that were sold, and what owners paid it. The core settles this purchase last (core.py). The fund holds the shares from the next year. It may buy any shares of listed firms above the controlling blocks, beyond the 5 per cent that direct owners usually offer. So no fund holds money from one year to the next. Every purchase and sale of shares is paid as a sale in the core's record.

   The reason is the sales account. The model creates no money, and owners hold none from one year to the next. So money that a fund keeps at the end of a year is money that owners spent and did not have: in the default run, about 0.1 to 0.2 per cent of owners' income in most years, and 8 per cent in the first year, when firms paid a defined benefit fund more than it needed.
8. **Insiders trade with the owners' funds.** The hype module records the insiders' position in each firm of the top 100. This module moves the part of it not yet moved into direct holdings, within the controlling block and the whole firm, and books the money between the insiders and the owners' funds out of what each holds.
9. **It traces everything back to households.** The richest one per cent hold 51.3 per cent of directly held shares, 15.3 per cent of pension funds and 47 per cent of owners' funds.

When one firm buys another, the merged firm has the buyer's pattern of ownership. The buyer pays for the bought firm, and each fund is paid for its part of it.

The shares a pension fund holds give power to its managers, not to the wage earners whose pay it holds. The model does not yet build their voting.

### Settings

The private plans' figures are from the Department of Labor, Private Pension Plan Bulletin, Abstract of 2022 Form 5500 Annual Reports (September 2024), Tables A1 and C8, against a private wage bill of $10.4 trillion in 2022 (BEA table 6.6 and BLS).

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `sell_rate` | 0.05 | The part above the block that direct owners offer each year | This model's own choice |
| `control_block` | 0.10 | The block that direct owners never sell | The upper end of the "five to 10 percent" that Baines and Hager report from Zeitlin |
| `db_in`, `db_out` | 0.0071, 0.0168 | What defined benefit funds take in and pay out, as parts of the wage bill | Department of Labor, Private Pension Plan Bulletin Historical Tables, Tables E13 and E16: contributions and benefits disbursed (including direct rollovers out), against national income less corporate profit and net interest, 2014 to 2023 |
| `dc_in`, `dc_out` | 0.0368, 0.0390 | What defined contribution accounts take in and pay out, as parts of the wage bill | The same tables and years |
| `db_firms_part` | 0.970 | The part of it that employers pay | Form 5500, plans with 100 or more participants: $69.2 billion of $71.3 billion |
| `db_access` | 0.06, 0.13, 0.36 | The part of workers with a defined benefit plan in establishments of under 100, 100 to 499 and 500 or more workers | BLS, Employee Benefits in the United States, March 2025 |
| `dc_start_retired` | retired people's part of all people of 20 and over | The part of the accounts held by retired people at the start | No source |
| `start_db`, `start_dc` | 0.0172, 0.0328 | The part of every firm that the pension funds hold at the start | Federal Reserve, Financial Accounts of the United States, tables L.118.b, L.118.c and L.224, end of 2019: private defined benefit and defined contribution plans' direct holdings against all US corporate equities ($53.3 trillion). Individual retirement accounts hold shares mostly through mutual funds |
| `db_bonds`, `dc_bonds` | 0.0162, 0.0102 | The part of all the public debt held that the pension funds hold at the start | The same tables and L.210: the plans' Treasury securities against all marketable Treasury securities ($16.6 trillion), end of 2019 |
| `of_in`, `of_out` | 0.265, 0.261 | What owners pay into owners' funds and take out, as parts of what the funds held | Investment Company Institute, 2026 Fact Book, tables 17, 22 and 24: new sales and regular redemptions of long-term mutual funds against total net assets, 2010 to 2019 |
| `start_of` | 0.2238 | The part of every firm that owners' funds hold at the start | Financial Accounts, table L.224, end of 2019: mutual funds' part of all US corporate equities, which includes what retirement accounts hold through them |
| `rich_direct`, `rich_wage_funds`, `rich_profit_funds` | 0.513, 0.153, 0.47 | The parts that the richest one per cent hold | Hager 2013, Table 2, and Hager 2015, for 2010 |
| `top` | 100 | How many firms count as dominant capital | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads `retired`, `retiring_part` and `retired_death` from the ages module, and the insiders' position that the hype module keeps on each firm.

It publishes, at the start of each year: `owners_indirect` (the part of all capitalization held through funds), `owners_indirect_top`, `owners_wide`, `owners_income_direct`, `owners_income_wage_funds`, `owners_income_profit_funds`, `owners_top_percent_cap`, `owners_top_percent_income`, `owners_reach`, `owners_placed`, `owners_fund_money`, `owners_pension_in`, `owners_pension_out` and `owners_pension_net` (what is paid into pension funds and accounts, what they pay out, and the difference, as parts of all income), `owners_funds_net`, `owners_insider_shift` and `owners_db_funded`. No other module reads them.

### What is known to be wrong or untested

- **The funding rule follows the fall of shares.** In a slump the worth of a defined benefit fund's shares falls, firms must pay more in, and that money is not spent.
- **Pensions of public employees and individual retirement accounts are left out.**
- **The model counts firms, not establishments,** when it gives defined benefit plans to firms by size.
- **Each kind of fund is one total,** and funds receive no part of what firms pay out on their shares.
- **The rule for how ownership passes to funds is this model's own choice.**
- **A merger is always a purchase for money.**
- **Banks, insurance companies, exchange-traded funds and firms that hold shares in other firms are left out.**
- **Debts are not traced,** and the salaries of the richest one per cent are counted as wages.
- **Ownership has no effect on what firms do,** and fund managers do not vote.

---

## 19. Hype as a lever

Name in the model: `hype`

### What it is about

Hype is how far owners' expectations run ahead of what a firm will earn. Without this module it stays at 1 for every firm: owners expect exactly what comes. This module lets it move, and lets a group of well-placed owners profit from the movement.

Think of a company about to announce a takeover. A few people know. They buy shares quietly. The announcement comes, commentators talk the company up, and the share price rises faster than its earnings. The few who knew sell near the top to people who did not. A year later the earnings come in below what was hoped, and the price falls back. The book calls the few "insiders" and the others "outsiders", and it says that this is why hype matters: it is a way for some owners to gain at the expense of others.

The module uses three more terms.

- **The multiple** of a firm is the earnings that owners expect for the coming year, divided by the earnings that have already arrived. It is the hype number that the model keeps for the firm. A multiple of 1.1 says that owners expect a tenth more than the firm last earned.
- **Revealed hype** is what the multiple turns out to have been worth. A year later the module divides what was expected by what did arrive. If owners expected 2.2 and 2.1 arrived, revealed hype is 1.048: they expected about 5 per cent too much. This is the book's own definition of hype.
- **The insiders' position** in a firm is the part of the firm that insiders have bought from outsiders beyond what they usually hold. A position of 0.04 means they hold an extra 4 per cent of the firm. A position below zero means they have sold, or have sold shares they do not own in order to buy them back cheaper later, which is called selling short.

### What the theory says

Chapter 11, "Decomposition", "Movers and shakers of hype", "Flocks of experts and the inefficiency of markets", "Let there be hype", and the appendix on forecasters' estimates with Figure 11.2. Chapter 12, the passage on goodwill and "The absentee ownership of power". Chapter 15, "Differential advantage". Chapter 17, the account of the 1990s. Jonathan Nitzan and Shimshon Bichler, "Dominant Capital and the New Wars" (2004). Shimshon Bichler and Jonathan Nitzan, "A CasP Model of the Stock Market" (2016).

What hype is (chapter 11):

- Hype is "the ratio of expected future earnings to actual future earnings". It is "the ex post collective error of capitalists when pricing the asset", and it "is revealed only once the earnings are reported". So hype is measured against the earnings that arrive, and never against a correct price.
- "When they are excessively optimistic, the hype factor is greater than 1. When they are exceedingly pessimistic, hype is less than 1."
- Expectations "eventually converge to actual earnings", so hype "tends to revert to a long-term mean value of 1".

How forecasters behave (chapter 11):

- Their errors "tend to be large, persistent and very similar to those of their peers". They "act as a herd", and "their adjustment is painfully lethargic". They "pay far more attention to the changing sentiment of other analysts than to the changing facts".
- The appendix says that estimates "are usually set at the beginning of the year as some positive multiple of current earnings". Forecasters "underestimate earning when they are rising" and "overestimate them when they are stable or falling".

Insiders (chapter 11):

- If the movements of hype are large and follow a pattern, "this situation would open the door for 'insiders' to practically print their own money and therefore to try to manipulate hype to that end".
- An insider "knows something about future earnings that other capitalists do not", for example "a KKR partner who is secretly orchestrating a big leveraged buyout". That knowledge "allows them to buy assets for which earning expectations fall short of 'true' earnings — and wait".
- The "active insider" goes further. This insider "knows not only how to identify hype, but also how to shape its trajectory", and works "in loosely organized pacts of capitalists, public officials, pundits and assorted 'opinion makers'".
- The book's example is the scheme of risky home loans in the United States in the 2000s: "the active insiders in the scheme leveraged their positions — and then stirred the capitalist imagination and frothed the hype to amplify their gains many times over".
- "By definition, a rise in hype inflates the fortunes of outsiders who unknowingly happened to ride the bandwagon."
- The whole round: "Since hype is a cyclical process, its reversion works both ways. And so, as the upswing builds momentum and hype becomes excessive, those 'in the know' start selling the market short to those who are not in the know. Eventually — and if need be with a little inside push — the market tips. And as prices reverse direction, the short-positioned insiders see their fortunes swell as fast as the market sinks. Finally, when the market bottoms, the insider starts accumulating under-hyped assets so that the process can start anew."
- Nothing among the forecasters stops this: "there is no built-in 'mechanism' to stop the insiders", and "it is enough to influence or co-opt those who lead (the mean estimate) in order to shift the entire pack".
- "A dollar invested in changing earning expectations could yield a return far greater than a dollar spent on increasing the earnings themselves."

Hype and mergers:

- A merged firm is worth more than its parts because of "the power to increase differential earnings, raise differential hype and reduce differential uncertainty" (chapter 12).
- "Mergers often generate differential hype that owners can leverage to their own advantage" (chapter 15).
- In the 1990s high technology "was firing up both investor's hype and the stock market, giving mergers and acquisition repeated shots of adrenalin" (chapter 17). The 2004 paper says that "corporate takeover thrives on investors' hype and an open takeover pool".

Outsiders:

- Owners through funds "merely buy and sell shares of these assets", and "often, their diversification is so extensive that they don't know exactly what they own" (chapter 12).

Observations that are not rules:

- For one index of 500 firms from 1988 to 2006, the appendix reports hype readings between 1.43 and 0.74, a mean of 1.02, and a cycle of "four to five years" in forecasters' errors. The module uses none of these as a setting. They are outcomes to compare a run with.
- The 2016 paper says that when "the level of hype" is "already high", "increasing it further … becomes harder and harder".

These sources define hype and give the direction of every effect and the order of the insiders' moves. They give no rule and no rate. Chapter 14 says the book refers "to hype and risk only in passing". The book gives no rule for this. The whole rule below was made for this model.

### What the module does each year

In this module, insiders are owners who know what is about to happen to the multiple of a firm that belongs to a body of its industry, and who can shape it. Outsiders are all other owners.

1. **It works out revealed hype.** For each firm it takes last year's multiple, times the wage-unit earnings for each employee a year ago (`real_surprise`, on by default), divided by the wage-unit earnings for each employee now, so general wage-price inflation is not mistaken for an unexpected real gain. It works out the same number for all firms together.
2. **Forecasters as a group correct part of the common error.** All multiples are revised by one common amount. It removes half of the error that the arrived earnings revealed for all firms together.
3. **Each firm's own error is corrected more slowly.** A firm's multiple is also corrected for 20 per cent of the amount by which its own error differs from the common one.
4. **Acquisitions push multiples up, as far as firms act in concert.** Firms buy as far as they act in concert (module 4), so the push goes to each firm by its concert: half of the employees acquired in the year before, as a part of the employees of all firms weighted by concert, times the firm's own concert. No firm gets the push because of its rank.
5. **Insiders trade ahead of the change.** They know the change that steps 2, 3 and 4 are about to bring to each firm that belongs to a body of its industry, and they trade only those firms. They buy 1 per cent of a firm for each per cent of rise that is coming and sell 1 per cent for each per cent of fall. Their position in a firm cannot be more than 10 per cent of the firm in either direction. They close their position in a firm that has dropped out of the top 100. Every trade is paid at the firm's worth at the start of the year. Insiders are a party that holds money. They pay outsiders for what they buy, and outsiders pay them for what they sell. The core books the difference as one sale. Insiders pay out of the money they hold. When it is too little, all their purchases of the year are cut in the same proportion. Outsiders here are the owners of firms, who pay out of the money they have.
6. **Insiders push the multiple their way.** They talk up firms they hold and talk down firms they have sold short. The push is the cohesion of the top 100 times the insiders' position as a part of the largest position allowed. Cohesion is a number between 0 and 1 that says how far the top 100 can act together. The module that chooses between buying firms and raising prices publishes it.
7. **Hype feeds mergers.** The module publishes the hype of all firms weighted by concert divided by the hype of all firms. The mergers module multiplies the amount each buyer seeks by this number.
8. **It counts what insiders gain, in two parts.**
   - The change that steps 2, 3 and 4 bring is the one insiders knew of when they traded. Their position times the change in capitalization it brings passes from outsiders to insiders. Outsiders are on the other side of every trade, so this is what they lose against a year in which insiders neither traded nor talked. It is negative when insiders hold a position against the change, which happens while they close a position step by step.
   - The change that the insiders' talk of step 6 brings is paid by nobody. It raises or lowers the capitalization of the firm for every holder, outsiders included, in proportion to what each holds. A short position counts as a negative holding. The insiders' part of this change is their position times it.

   The module reports both parts as a part of all capitalization, each year and as a running total. This follows the book: "a rise in hype inflates the fortunes of outsiders who unknowingly happened to ride the bandwagon".
9. **With the owners module also on, the trades show in who owns the firms.** The direct owners of the firms that belong to bodies are the insiders and the owners' funds are the outsiders. The owners module reads the insiders' position the next year, moves the part of it not yet moved into direct holdings, and books the money between the insiders and the owners' funds (module 18, step 8). Without the owners module, this module books the trades with the owners of firms.

No step tells hype when to turn. A rise in the multiples of the top 100 is followed a year later by earnings that fall short of what was expected. Steps 2 and 3 then pull the multiples down, and the pull grows with the error. When the fall that is coming outweighs the rise, insiders sell. Their push weakens as they sell and turns downward when they are short. When the multiples have fallen below what earnings bear out, the same steps work in the other direction.

**An example.** A member of a body had a multiple of 1.10. Its earnings for each employee rose from 2.00 to 2.10. Its revealed hype is 1.10 × 2.00 ÷ 2.10 = 1.048. Revealed hype for all firms together is 1.02.

- Step 2 lowers the multiple by about half of 2 per cent, which is 1.0 per cent.
- Step 3 lowers it by a fifth of the remaining 2.7 per cent, which is 0.5 per cent.
- Weighted by concert, firms employ 20 per cent of all employees, and firms bought firms with 1 per cent of all employees. A firm that acts with its whole industry has its multiple raised by 0.5 × 1 ÷ 20 = 2.5 per cent, and one with a concert of 0.4 by 1 per cent.
- The change that is coming is a rise of about 1.0 per cent. Insiders already hold an extra 3 per cent of the firm, and they buy 1 per cent more. Their position is 0.04.
- Cohesion is 0.2. Step 6 adds a push of 0.2 × 0.04 ÷ 0.10 = 8 per cent.
- The multiple rises by about 9 per cent, from 1.10 to 1.20. The firm's capitalization rises by the same 9 per cent: 1.0 per cent from steps 2 to 4 and 8.4 per cent from the talk.
- From outsiders to insiders passes 0.04 × 1.0 per cent, which is 0.04 per cent of the firm's capitalization.
- The talk adds 8.4 per cent to the firm's capitalization, shared by every holder. The insiders' extra 4 per cent of the firm gets 0.04 × 8.4 per cent, which is 0.34 per cent of the firm's capitalization.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `herd` | 0.5 | The part of the common error that all forecasters remove from every multiple each year | This model's own choice |
| `own` | 0.2 | The part of a firm's own further error that is removed each year | This model's own choice |
| `goodwill` | 0.5 | The push on the multiple of a firm that acts with its whole industry for each unit of employees acquired last year, as a part of the employees of all firms weighted by concert | This model's own choice |
| `trade` | 1.0 | The part of a firm that insiders buy or sell for each unit of change that is coming | This model's own choice |
| `bound` | 0.10 | The largest position insiders can hold in a firm, in either direction. It limits positions and not hype. | This model's own choice |
| `lever` | 1.0 | The yearly push on a multiple when insiders hold their largest position and cohesion is 1 | This model's own choice |
| `takeover` | 1.0 | The per cent rise in what buyers seek for each per cent by which the hype of the top 100 exceeds the hype of all firms | This model's own choice |
| `block` | 0.10 | With the owners module on, the part of a firm that direct owners are not pushed below. It is the controlling block of that module. | This model's own choice |
| `real_surprise` | on | Measure each firm's remembered earnings per employee in wage units (as in the power index of Bichler and Nitzan 2016) so general wage-price inflation does not mimic an unexpected real gain (`off` uses nominal earnings per employee) | Bichler and Nitzan, "A CasP Model of the Stock Market" (2016), section 5.1 |
| `top` | 100 | How many firms count as dominant capital | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `merger_volume`, from the mergers module
- `cohesion`, from the module that chooses between buying firms and raising prices
- `systemic_fear`, from the module on eruptions. Every upward push of steps 4 and 6 is multiplied by one minus this number. It counts as zero when that module is off.
- `power_fear`, from the module on the power index and systemic fear. Every change of the year to a multiple, up or down, is multiplied by one minus this number. It counts as zero when that module is off.
- the number that the owners module keeps for each firm, when that module is on

It publishes `merger_hype`, the number of step 7. The mergers module reads it, and so do the modules for a second country and for cross-border ownership. It counts as 1 when this module is off.

It also publishes eleven numbers for reporting:

| Name in the code | What it is |
|---|---|
| `hype_average` | The multiple of all firms taken together |
| `hype_dominant` | The multiple of the top 100 |
| `hype_revealed` | Revealed hype for the year just ended, all firms together |
| `hype_insiders` | The insiders' position in the top 100 as a part of the largest allowed: +1 when fully bought, −1 when fully sold short |
| `hype_passed_year` | The part of all capitalization that passed from outsiders to insiders in the year, through trades on the change that insiders knew of. It is negative when insiders lost. |
| `hype_passed` | The running total of `hype_passed_year` |
| `hype_passed_dominant` | The same running total, with each year's gain measured against the capitalization of the top 100 alone |
| `hype_talk_year` | The change in all capitalization that the insiders' talk brought in the year, as a part of all capitalization. Every holder shares it and nobody pays it. |
| `hype_talk_insiders` | The running total of the insiders' part of that change, as a part of all capitalization |
| `hype_insiders_money` | The money insiders hold from their trades, as a part of all capitalization. It is what they have gained by selling dearer than they bought. |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- firms at the end 43,347 against 38,717
- capitalist share of income 12.9 per cent against 12.2 per cent
- average markup 0.146 against 0.140
- largest 1 per cent's share of capitalization 44 per cent against 48 per cent
- breadth 94 against 85
- differential risk 0.90 against 0.87
- differential hype 1.00 against 1.09
- inflation 0.17 per cent a year against 0.12 per cent a year
- employees bought each year 0.95 per cent against 1.08 per cent
- openness of the national boundary 0.09 against 0.25

Its own figures, averaged over the last 20 years and the six seeds: hype of the top 100 1.16; average hype 1.05.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Insiders know the coming change exactly.** The book says only that insiders know "something about future earnings that other capitalists do not", which gives them "a better sense" of whether a firm is over- or under-hyped. They still lose in some years, because they close a position step by step. In the default run from 30,000 firms with seed 0, trades on the known change lost in 16 of 60 years, and never more than 0.07 per cent of all capitalization in a year. They gained up to 0.34 per cent in a year.
- **The size of every gain depends on the limit on positions.** The limit of 10 per cent is this model's own choice, and gains scale with it.
- **The insiders' push is tied to cohesion.** This is this model's own choice.
- **Insiders trade only top-100 firms.** They are one group, and the module does not say which owners belong to it. Outsiders are not divided either, so the module cannot say which of them lose.
- **Forecasters are taken to foresee mergers.** They forecast earnings for each employee, so they are taken to know how many employees a firm will gain by buying.
- **The correction arrives a year late.** A module sees only the list of firms as it stood at the start of a year.
- **Only gains from changes in hype are counted in step 8.** The money paid for shares is booked as well, and insiders hold what they gained by it. They never spend it.
- **Insiders start with no money.** In their first years they can buy only as much as they sell.
- **What passes is measured against a year without insiders.** That year is this model's own choice of comparison. The book does not say against what the outsiders' loss is measured.
- **The owners module does not learn of the trades of step 9** when it works out the mix of the two kinds of fund.
- **The record of what step 9 has moved can drift.** In a year when both the owners module and this module change a firm's direct holdings, the core multiplies their two factors. The shares this module moves are then its own change times the owners module's factor. With the default settings that factor is never below 0.95, because direct owners offer at most 5 per cent a year of what they hold above the controlling block. The record counts this module's own change alone, so it can drift from the shares moved, and the difference builds up from year to year.
- **The average level of hype affects nothing else.** Only the hype of the top 100 against the average has consequences.
- **The form of the two links to fear is this model's own choice.** The link to `systemic_fear` is based on the one sentence of the 2016 paper quoted above.

What should happen: revealed hype for all firms together should stay near 1 over a long period. It should be below 1 while earnings rise and above 1 after they stop rising. During a wave of mergers the hype of the top 100 should rise against the average, insiders should be buyers, and mergers should be larger than without the module. When the wave slows, insiders should sell and then sell short, and the hype of the top 100 should fall back. Insiders should gain from their trades over a whole swing, and lose in some years while they close a position. Their talk should bring them more than their trades take from outsiders.

---

## 20. Risk shaping

Name in the model: `risk_shaping`

### What it is about

Every firm in the model has a number called risk. It is 1 when owners are sure of the earnings they expect, and higher when they are less sure. A higher risk means a lower capitalization. Without this module the risk of the largest firms rises when they raise prices and when the population pushes back, and only a merger lowers it. This module adds what the book says the largest owners do about their own risk: they lower it through their ties to government.

Think of a large bank or manufacturer in a crash. The government guarantees the bank, so its owners stop fearing for their earnings, and when a firm tied to government makes an operating loss, falls short of its debt interest or takes loan write-offs, the government borrows from bondholders and pays cash to cover a share of that shortfall (`bailout_paid`). A small untied firm in the same crash gets almost nothing and bears its own losses.

The module lowers the risk of firms and pays crisis rescues to distressed firms, each by its own tie to government. No firm is protected because of its rank.

### What the theory says

Chapter 11, "Risk and power" and "The degree of confidence". Chapter 12, "The rise of the modern corporation". Chapter 13, "Owners and technocrats" with Figure 13.1, "Government capitalized" and "The government bond". Chapter 15, "Differential advantage" with its footnotes. Chapter 16, "Capitalization risk" and "The politics of inflation". Chapter 17, the postscript and the footnote on Kalecki. Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapters 1 and 4. Bichler and Nitzan, "Systemic Fear, Modern Finance and the Future of Capitalism" (2010). Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014) and "A CasP Model of the Stock Market" (2016). Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015).

Large owners shape their risk (chapter 11):

- "When capitalists are fully confident, δ is 1. Otherwise, δ is bigger than 1, and it increases as confidence decreases." The symbol δ is the book's sign for risk.
- "Big capitalists do not take the odds as given; they try to change them. They struggle to increase their earnings and surrounding hype, and they similarly try to tame volatility. They are not only risk takers, they are also risk shapers."
- "For the large capitalists, reducing earning volatility is a major obsession."

They do it through size and through government:

- "Risk reduction has more to do with power than with efficiency" (chapter 12).
- "By making the fused entities ever larger, increasingly intertwined with other larger firms and government bodies, and more involved in setting polices and regulations, mergers stabilize earnings growth and therefore reduce differential risk" (chapter 15). A footnote adds that consolidation "makes it easier for firms to collude as well as to fuse with government organs".
- Of the benchmark rate of return, chapter 11 says that "the absence of 'risk' here is secured by … the government".
- "Capital must be seen as incorporating government power" (chapter 13). The same chapter reads the falling volatility of the capitalist share of income in Figure 13.1 as evidence that "the mega-machine of capital has strengthened its grip over society".
- "The establishment of capital-friendly regulations and macro stabilization policies helped them reduce earning volatility – and, by extension, their own perceptions of risk" (the 2010 paper).

Who is protected in a crisis, and who pays:

- Governments "suspended their commitment to 'free markets' and 'sound finance' in favour of massive bailout packages for dominant capital" (chapter 17, postscript).
- Of the Israeli crash of 1983: "dominant capital was bailed out by the government, whereas most of the less fortunate investors, including some moderately big players, realised they were left out" (the 2002 book, chapter 4).
- The Israeli government acted "to prevent a decumulation meltdown". It "stepped in with a massive bailout plan, which turned the banking stocks into government bonds for five years, redeemable at 60 per cent of their value one week before the crash". The owners gave up their shares and took bonds in their place, so their worth was counted once.
- A government bond is a capitalization of "the power of government to tax" (chapter 13, "The government bond").
- In the crisis after 2007 "it is overwhelmingly large corporations at the top of the business hierarchy that have enjoyed the current 'flight to safety'" into government bonds (Hager).

Protection has limits:

- "The conflict over earnings invites resistance; and resistance breeds volatility and uncertainty" (chapter 11).
- A footnote to chapter 17 reports Kalecki's view that governments are "torn between their need to maintain their popular legitimacy on the one hand and to protect the capitalist class on the other".
- After the Israeli bailout "capitalist confidence was seriously shaken" (the 2002 book).
- "The greater the power, the greater the resistance to power." When the volatility of income is already low, increasing power further "becomes harder and harder" (the 2016 paper).

These sources give no rule and no rate. The 2016 paper found "no discernable decline in earnings volatility" from the 1980s and drew no conclusion about risk. No passage says that a bailout raises popular resistance.

### What the module does each year

1. **It measures each firm's tie to government:** how much others would lose if it failed. The tie is the larger of two parts, each between 0 and 1. The first is the firm's share of its own industry's employees: the product and the jobs that would go. The second, for a lender, is its part of the lending of the lenders of its own industry: what its creditors and borrowers would lose. Both are parts of the firm's industry. A part of all lending would shrink as a run has more firms, because a larger run has more industries with as many firms in each. These are the grounds on which the US government chose whom to rescue: "to assure continuation of a product or service", "to maintain existing levels of employment", "to protect those with an economic stake in the recipient from disastrous losses" and "to prevent a broader financial collapse" (GAO, "Guidelines for Rescuing Large Failing Firms and Municipalities", GGD-84-34, 1984; Lockheed, Chrysler and New York City). Continental Illinois was rescued for "systemic risk": "almost 2,300" banks had funds in it, 66 of them more than all their own capital (FDIC, History of the Eighties, chapter 7). The firm's worth does not enter its tie.
2. **It measures how deep the crisis is.** For guarantees that compress risk across dominant capital (step 5), the level of crisis is the larger of two numbers between 0 and 1: unemployment above its usual 5 per cent (where 10 per cent or more counts as 1), damped down to 0 as concerted inflation (`inflation_push`) reaches 5 per cent because stagflationary policy tightens into the slowdown rather than guaranteeing valuations (`bailout_in_stagflation`, off by default; chapter 16, "Policy autonomy and the capitalist creorder"), and `systemic_fear` from the eruptions module. For cash rescues of distressed firms that suffer operating or loan losses (step 7, such as Lockheed in 1971 or Chrysler in 1979), unemployment slack counts without the inflation damping.
3. **It allows for popular resistance.** Popular resistance is the resistance module's number, between 0 and 1, for how strongly the population pushes back. Every protection in steps 4 and 5 is multiplied by one minus that number. At a resistance of 1 the government can protect nobody.
4. **Routine protection.** Every firm loses a part of the amount by which its risk stands above 1. The part is 5 per cent, times its own tie, times the number of step 3. It represents the regulation and policy that large firms and government set together.
5. **Bailouts.** In a crisis every firm loses a further part of the amount by which its risk stands above 1. The part is 50 per cent, times the level of crisis, times its own tie, times the number of step 3. A firm with a small share of its industry and no lending receives almost nothing. The two protections together cannot remove more than the whole amount above 1.
6. **A guarantee is worth what the taxes behind it are worth.** The bailout of step 5 is also multiplied by the part of last year's interest on its debt that the government was able to pay. The public debt module publishes that part. It is 1 when every taxpayer could pay, and it is taken as 1 when that module is off.
7. **Guarantees and paid rescues.** A guarantee by government agencies lowers the risk of the firms tied to government (step 5), raising their capitalization (`bailout_worth`). When a firm tied to government also suffers an operating loss, falls short of its corporate debt interest, or takes corporate or household loan write-offs in a crisis, the guarantee is called on: the government borrows from owners (`lend_to_government`, adding to public debt) and transfers cash (`bailout_paid`) covering `rescue_part` (0.80, the public-sector share of direct resolution losses in the US savings and loan cleanup; Curry and Shibut, *FDIC Banking Review*, 2000, Table 4) times the crisis level, the firm's tie, `1 − resistance` and step 6's tax backing. Profitable tied firms receive no cash, and small untied firms receive almost nothing.
8. **The bailout is resented.** The module works out how far the bailouts alone lowered the risk of all firms, weighted as the core weights risk. It publishes that fall, and the resistance module adds it to next year's rise in popular resistance. Higher resistance then weakens the next protection through step 3. The resistance module also raises the risk of the top 100 whenever resistance rises.
9. **It reports** the numbers listed below.

**An example.** A firm employs 30 per cent of its industry and lends nothing, so its tie is 0.3. Unemployment is 8 per cent, which is three fifths of the way from 5 to 10, and neither of the other two measures is higher, so the level of crisis is 0.6. Popular resistance is 0.2, so the number of step 3 is 0.8.

- Routine protection removes 0.05 × 0.3 × 0.8 = 1.2 per cent of the risk above 1.
- The bailout removes 0.5 × 0.6 × 0.3 × 0.8 = 7.2 per cent of it.
- The firm, with a risk of 2, therefore ends the year with a risk of 1 + 1 × (1 − 0.084) = 1.916, and its capitalization rises by about 4.4 per cent.
- If that firm was worth 10,000, the bailout alone added about 380 to it. The module reports 380 as the worth of the bailout. The government's debt does not change.
- The bailout alone lowered the firm's risk from 2 to 1.928, a fall of about 3.7 per cent. If every firm had the same risk and tie, popular resistance would rise by a further 0.037 next year.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `routine` | 0.05 | The part of a firm's risk above 1 that routine protection removes in a year, when its tie is 1 and there is no resistance | This model's own choice |
| `bailout` | 0.5 | The further part removed in a complete crisis, when the tie is 1 and there is no resistance | This model's own choice |
| `rescue_part` | 0.80 | Share of a tied firm's crisis cash shortfall (operating loss, unpaid debt interest and loan write-offs) paid by deficit-financed government rescue at full crisis, full tie and zero resistance; `0` switches paid rescues off | Timothy Curry and Lynn Shibut, "The Cost of the Savings and Loan Crisis: Truth and Consequences" (*FDIC Banking Review*, 2000, vol. 13, no. 2, Table 4, page 31): out of $145.7 billion in direct resolution costs from 1986 to 1995 ($152.9 billion total), the US public sector bore $116.5 billion, 0.80 of direct losses (0.81 of total costs, $123.8 billion), alongside GAO `GGD-84-34` (1984), FDIC *History of the Eighties* chapter 7 (1997) and CBO *Final Report on the TARP* (2024, Table 1) |
| `bailout_in_stagflation` | off | Off: stagflation tightens policy rather than triggering risk-compressing bailouts across dominant capital (`inflation_push` damps unemployment slack in step 5 while distressed firms still qualify for step 7 cash rescues). On: restores the older `stagflation_intensity` trigger | Chapter 16 ("The politics of inflation" and "Policy autonomy and the capitalist creorder") |
| `anger` | 1.0 | The rise in popular resistance for each unit fall in the logarithm of all firms' risk that bailouts bring. A fall of 5 per cent is a fall of about 0.05 in the logarithm. | This model's own choice |
| `usual_unemployment` | 0.05 | The unemployment that counts as no crisis | This model's own choice, the same figure as in the resistance module |
| `crisis_span` | 0.05 | The points of unemployment above the usual level that count as a complete crisis | This model's own choice |
| `top` | 100 | For the readout `risk_differential` only | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `unemployment`, which the core (the part of the code in `core.py` that keeps the list of firms and does the bookkeeping) publishes
- `stagflation_intensity` from the module that chooses between buying firms and raising prices (module 15 by default, or module 7)
- `resistance` from the resistance module (module 8)
- `systemic_fear` from the eruptions module, taken as 0 when that module is off
- `public_debt_service` from the public debt module, taken as 1 when that module is off

It publishes eight numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `protection_anger` | The fall in all firms' risk from bailouts, times the `anger` setting | The resistance module adds it to the yearly rise in popular resistance |
| `bailout_worth` | What the year's bailout guarantee adds to all firms' capitalization, in money | Nobody |
| `bailout_paid` | What the government borrowed and paid in cash rescues to distressed tied firms, as a part of all income | Nobody |
| `government_tie` | The tie of step 1 | Nobody |
| `crisis_level` | The level of crisis of step 2 | Nobody |
| `risk_relief_routine` | How far routine protection alone lowered all firms' risk in the year | Nobody |
| `risk_relief_bailout` | How far the bailouts alone lowered it | Nobody |
| `risk_differential` | The risk of the top 100 divided by the risk of all firms | Nobody |

Cash rescues (`bailout_paid`) are borrowed by the government from bondholders (`lend_to_government`), adding to `government_debt`.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- capitalist share of income 13.1 per cent against 12.2 per cent
- average markup 0.150 against 0.140
- markup of the top 100 0.253 against 0.230
- differential risk 0.98 against 0.87
- differential hype 1.16 against 1.09
- inflation 0.22 per cent a year against 0.12 per cent a year
- years of stagflation 17 against 13
- popular resistance 0.16 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: tie to government 46.5 per cent; level of crisis 0.0908.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The whole rule is this model's own choice.** The sources say that:
  - large owners shape their risk
  - they do it through size and government
  - bailouts go to dominant capital
  - power meets resistance

  The form of every step and every number is this model's own.
- **Step 8 is the least supported.** No source says that bailouts raise popular resistance. The step applies general statements about power and resistance to bailouts.
- **The tie falls in a crisis.** It is measured by capitalization, and the capitalization of the top 100 falls in a period of stagflation.
- **Measuring crisis by unemployment, stagflation and fear is this model's own choice.**
- **Booking a bailout as a fall in risk alone is this model's own choice.** The model has no government that holds firms' shares, so it cannot book the Israeli exchange of shares for bonds. The worth of a bailout is taken as the rise in capitalization that it brings. This needs no number, but no source says so.
- **Cash rescues are grants rather than preferred shares or loans.** In the Capital Purchase Program of the TARP (CBO 2024), rescued banks later repaid the Treasury with dividends. Here cash rescues (`bailout_paid`) are deficit-financed grants to distressed tied firms, and holders of the added public debt press all taxpayers, firms and wage earners alike, for repayment once unemployment falls in recovery (the debt module).
- **Step 6 has no passage of its own.**
- **Smaller owners are not made to carry the risk,** although the Israeli case suggests that they were left with the losses.
- **All hundred firms are protected alike.** No firm is closer to government than another.
- **The module lowers the risk number directly.** It does not lower the year-to-year variation of earnings, which is what Figure 13.1 measures.

What should happen: during a merger wave the tie should grow, and routine protection should lower the risk of the top 100 a little faster than mergers alone do. During a period of stagflation the bailouts should offset part of the rise in risk that price rises bring, so differential capitalization should fall less than it does without the module. The bailouts should raise popular resistance above the level that price rises alone produce. Higher resistance should shrink the protection and end the period sooner.

---

## 21. Who holds the public debt and who pays for it

Name in the model: `public_debt`

### What it is about

The government owes a debt, and it pays interest on that debt every year. The debt is what its holders lent it and were not repaid, and the debt module (module 2) and the core keep the record of who holds it. This module gives the first year's holders their parts, pays each holder its interest and says who pays the tax that funds it.

Think of a government that pays 20 in interest in a year. Large firms hold many government bonds and receive a large part of the 20. The same 20 is raised by a tax on all income, most of which is wages. So wage earners pay in more than they get back, and the holders of bonds get back more than they pay in.

The book calls the largest firms and their allies in government dominant capital. The model uses the 100 largest firms to represent it. The module gives these firms more of the interest as they grow, and a lower rate of tax.

### What the theory says

Chapter 13, "The government bond" and "Government capitalized". Chapter 5, the passage on interest in the national accounts. Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013), Figure 2, Table 2 and the section "Mapping redistribution". Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015), Table 1, section 3 and note 1. Sandy Brian Hager, *Public Debt, Inequality, and Power* (2016). Sandy Brian Hager and Joseph Baines, "The Tax Advantage of Big Business" (2020).

What the book says:

- The government bond "marks the first systematic capitalization of power, namely, the power of government to tax", and "the government bond represents a share in the organized violence of society" (chapter 13).
- Government activities, among them "tax arrangements with various governments", "all bear on the differential level and temporal pattern of capitalist income". So "a significant proportion of all private property is, in fact, capitalized government power" (chapter 13).
- Interest on the public debt is "paid usually to capitalist owners of the public debt" (chapter 5).

The book says nothing more about who holds the debt or who pays for it. Hager supplies that.

When the debt redistributes income:

- "If the group that receives the interest payments on the public debt (that is, the public creditors) is not the same as the group that pays the taxes that finances those interest payments (that is, the taxpayers), then the public debt will serve as a mode of redistribution from the latter to the former."

Who holds the debt in the United States:

- The richest one per cent of households held 45 per cent of the household share of the public debt in 1922, 17 per cent in 1969, 42 per cent in 2010 and 56 per cent in 2013.
- The 2,500 largest corporations held 66 per cent of the corporate share in 1957 to 1961, 65 per cent in 1977 to 1981 and 82 per cent in 2006 to 2010. In the same three periods they held 62, 70 and 81 per cent of all corporate assets. Hager remarks on "the remarkable synchronicity of public debt and general asset concentration".
- "When the share of wealth owned by wealthy households and large corporations increases or decreases, so too does their share of the public debt."
- In a crisis the large holders gain more: "In 2006 before the onset of the crisis, large corporations owned 77 percent of the corporate share of the public debt and this share grew to 86 percent in 2010", and "it is overwhelmingly large corporations at the top of the business hierarchy that have enjoyed the current 'flight to safety'".
- In the 1950s "US households owned on average 31 percent of the US public debt, US businesses 52 percent and the rest of the world only three percent".

Who pays the tax:

- "There is technically no way to determine precisely who pays the taxes that finance interest payments on the public debt", because no tax is set aside for interest.
- "The federal income tax system has done little to offset the growing inequity in the distribution of federal interest payments."
- "Corporate income taxes make up only 10 percent of total US federal revenues." The effective tax rate of the largest corporations fell from 45 per cent in 1956 to 1961 to 22 or 23 per cent later.
- "We should expect an increase in the degree of monopoly (power) of large corporations to be bound up with a decrease in their ETR relative to smaller corporations" (Hager and Baines; ETR is the effective tax rate). In recent years the largest tenth of corporations paid 28 per cent of their income in tax worldwide, and the other nine tenths paid 41 per cent.

Hager's argument about the present:

- "The federal government has come to rely on borrowing from wealthy households and large corporations instead of taxing them." The debt itself grows as the taxes of large owners fall.
- Because large corporations and wealthy households pay much of the federal tax, the present United States debt "does not redistribute income from the taxpaying masses to the aristocracy of government bondholders as it did in nineteenth-century Britain".

These sources give measurements at certain dates. They give no rule and no rate for how holdings or tax rates move.

### What the module does each year

1. **It works out the year's interest.** Each holder is paid the normal rate of return on what it holds at the start of the year. All holdings together are the government's debt that the debt module publishes.
2. **Three groups of holders.** Before the first year the module gives each group its part of the first year's debt. Firms keep 52 per cent. Households get 31 per cent directly, and the richest one per cent of households 42 per cent of that. Government agencies and holders abroad get the remaining 17 per cent. From then on only firms lend, and the government repays every holder in proportion to what it holds, so each group's part is a result of the run. Without the debt module's record, the groups receive these parts of the interest on the debt the debt module publishes.
3. **It divides the firms' holdings among the firms.** Each firm holds the public debt that the debt module records for it. In the first year the firms hold their part of the debt in proportion to their capitalization, as Hager finds holdings and assets are concentrated alike. After that each firm's holdings grow by what it lends the government and fall by what the government repays it. The core keeps this record. So which firms hold the debt is a result of the run: a firm that had nothing to spare in the years when the government borrowed holds little.
4. **The top 100's part is measured, not set.** The module reports the part of the firms' holdings that the largest 0.05 per cent of firms hold (`public_debt_top_holders`), to set beside Hager's figures: the largest corporations, 0.05 per cent of all, held 82 per cent of the corporate holdings in 2006 to 2010 and 66 per cent in 1957 to 1961. With `by_holdings` off, each firm holds debt in proportion to its capitalization, and in a crisis the top 100 hold more. The book's sources call this the flight to safety. When unemployment is above 5 per cent, each unit of a top-100 firm's capitalization then counts for more. At 10 per cent unemployment or above it counts 1.83 times, and between 5 and 10 per cent it rises in proportion. The 1.83 is worked out from Hager's 77 and 86 per cent for 2006 and 2010, which are results in his data, so with the record of holdings the module no longer uses it.
5. **It sets a tax for the interest.** The tax is one rate on all income: on all wages, the pay of public employees among them, and on each firm's earnings before any income from the public debt. The rate is set in law in the first year to cover that year's interest. After that it moves with the government's whole account (the debt module, step 8). Owners have the rates cut after a surplus. The rates rise after a deficit. The rate on earnings wears down each year. When the interest costs more than the tax brings in, owners lend the government the difference. When it costs less, the tax repays the holders. A tax on income takes a part of income, so a firm that has no income pays none. For example, a firm that earns 3 from its markup but paid 5 to other modules' taxes last year has earnings of minus 2 and pays no tax for interest. A firm whose capitalization is below nothing holds no public debt.
6. **Firms that act together pay a lower rate.** Each firm's rate, as a part of the rate in law, is one minus its concert: the part of its industry with which it acts, through a body it joins and pays for or alone (sabotage module, step 7). Bodies press the state, and lobbying is one thing they do: a study that Hager and Baines (2020) cite finds that "firms spending more on lobbying face a lower worldwide ETR in the following year". The reduction is multiplied by one minus the level of popular resistance, which is the resistance module's number, between 0 and 1, for how strongly the population pushes back. Wage earners and the other firms make up what such firms do not pay. No firm pays less because of its rank, and no count of firms enters the rule. Hager and Baines find US listed firms in the largest tenth by revenue paying 0.70 of the federal rate of the rest in 2010 to 2018 and leave the cause open; that figure is a result to compare, not an input.
7. **It asks the core to make six payments.** The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping. Two are the tax: each firm pays its tax to the government, and wage earners pay theirs. Four are the interest, which the government pays out of the tax it has received, to each group by what it holds: to firms in proportion to their holdings, to wage earners for the households outside the richest one per cent, to the richest one per cent of households, and to the holders that the module does not follow. In the first year these are 52, 18, 13 and 17 per cent of the interest. No payer pays more than it has. A firm cannot pay more tax than it earns in the year, wage earners cannot pay more than all wages, and the government cannot pay out more than it collected. The section on how the core settles payments between firms, wage earners and the government describes this.
8. **The core adds the result to each firm's earnings.** For each firm it enters the interest received less the tax paid, for each employee, as an income called "public debt income". The amount is replaced every year, so it is never counted twice. It is not a markup, and the core keeps it apart from the markup. A newly founded firm starts with none.
9. **It reports** the numbers listed below. A number that is a part of something that is nothing, such as the gain of the firms outside the top 100 when there are none, is reported as 0.

The wage itself is not changed. The core records what wage earners pay and receive.

**An example.** All income is 1,000: wages are 880 and firms earn 120. The government's debt is 400, held in the parts of the first year, and the normal rate of return is 5 per cent, so the interest is 20. The top 100 earn 40 of the 120 and hold a third of all capitalization and a third of the public debt that firms hold. Unemployment is 5 per cent and popular resistance is 0.

- Firms receive 52 per cent of the interest, 10.4. The top 100 receive a third of that, 3.47. The other firms receive 6.93.
- Wage earners receive 18 per cent, 3.6. The richest one per cent of households receive 2.6. The holders that are not followed receive 3.4.
- The top 100 pay two thirds of the rate of everybody else. The rate that raises 20 is 2.03 per cent on wages and on other firms, and 1.35 per cent on the top 100.
- The top 100 pay 0.54 and receive 3.47. They gain 2.93, which is 7.3 per cent of their other earnings.
- The other firms pay 1.62 and receive 6.93. They gain 5.31, which is 6.6 per cent of their other earnings.
- Wage earners pay 17.84 and receive 3.6. They lose 14.24, which is 1.6 per cent of all wages.
- If this is the first year, the rates stay at 2.03 and 1.35 per cent. If firms later lend the government 200 more, the debt is 600 and the interest is 30. Firms then hold 408 of it and receive 20.4. The same rates still raise about 20, and owners lend the government the other 10.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `firms_part` | 0.52 | The part of the first year's public debt that firms hold | Hager 2015, note 1: United States businesses in the 1950s. Using it for the first year's debt only is this model's own choice. The same note gives 23 per cent for 2009 to 2014. |
| `household_part` | 0.31 | The part of the first year's debt that households hold directly | The same note, for the 1950s. Using it for the first year only is this model's own choice. The note gives 9 per cent for 2009 to 2014. |
| `rich_households` | 0.42 | The part of household holdings that belongs to the richest one per cent | Hager 2013, Table 2, for 2010. Using it for the first year only is this model's own choice. The table gives 24.6 per cent for 1962. |
| `by_holdings` | True | Pay firms their part of the interest by the public debt each holds, from the debt module's record. False divides it by capitalization, with the flight to safety. | Corrects a fault: firms lent by what they had to spare and were paid by capitalization, so a firm could be paid for money it never lent. |
| `top_holders` | 0.0005 | For a readout only: the part of all firms counted as the largest holders | Hager 2015, Table 1: the 2,675 largest corporations, 0.05 per cent of all, in 2006 to 2010. He ranks them by assets; the model ranks firms by capitalization. |
| `flight_weight` | 1.83 | How many times more debt a unit of capitalization of a firm acting with its whole industry holds in a complete crisis; a firm with less concert, in proportion. Used only with `by_holdings` off. | This model's own working. Hager prints no such weight. It is the number that turns a part of 77 per cent into a part of 86 per cent, his readings for the 2,500 largest corporations in 2006 and 2010. That is one crisis and a different group of firms. |
| `usual_unemployment` | 0.05 | The unemployment at which there is no flight to safety | This model's own choice |
| `crisis_span` | 0.05 | The points of unemployment above the usual level that count as a complete crisis | This model's own choice |
| `tax_advantage` | 1.0 | How far a firm's tax rate falls, as a part of the rate in law, for each unit of its concert | This model's own choice. At 1.0 a member of a body that holds a third of its industry pays two thirds of the rate in law, with no resistance. |
| `wage_tax` | 1.0 | The rate on wages as a part of the rate on earnings. 1 means one rate on all income. | US data: federal taxes on labour income against those on capital income, 1951 to 2017, with personal income tax shared between the two by the incomes it is charged on (national accounts tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and an average of 0.94, and range from 0.45 in the early 1950s to 1.47 in 2009. Hager notes that no tax is set aside for interest. |
| `top` | 100 | For the readouts of the 100 largest firms only | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `government_debt` from the debt module (module 2)
- `unemployment` and `transfers`, which the core publishes
- `resistance` from the resistance module (module 8)

When the privatisation module is on, the government repays the holders with what it receives for public services, so their holdings fall.

It publishes fourteen numbers. Only `public_debt_service` is read by another module.

| Name in the code | What it is |
|---|---|
| `public_debt_dominant` | The top 100's part of the whole public debt, firms and other holders together |
| `public_debt_dominant_of_firms` | The top 100's part of what firms hold |
| `public_debt_tax_dominant` | The part of the tax that the top 100 pay |
| `public_debt_tax_wages` | The part of the tax that is paid from wages |
| `public_debt_relative_tax` | The top 100's tax rate as a part of the rate of others |
| `public_debt_net_dominant` | The net gain of the top 100, as a part of their other earnings |
| `public_debt_net_others` | The net gain of all other firms, as a part of their other earnings |
| `public_debt_net_firms` | The net gain of all firms, as a part of all income |
| `public_debt_net_wages` | The interest paid to wage earners less the tax on wages, as a part of all wages |
| `public_debt_rich_households` | The part of all interest paid directly to the richest one per cent of households |
| `public_debt_flight` | How far unemployment stands above 5 per cent, on a scale where 10 per cent is 1 |
| `public_debt_markup_part` | For each industry, the part of earnings that does not come from the public debt |
| `public_debt_service` | The part of last year's interest that the government was able to pay. It is 1 unless taxpayers could not pay in full. The risk shaping module reads it. |
| `public_debt_top_holders` | The part of the firms' holdings that the largest 0.05 per cent of firms by capitalization hold. A result, to set beside Hager's 82 per cent for 2006 to 2010. |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 3.9 per cent against 4.7 per cent
- differential capitalization in the last year 204 against 162
- firms at the end 52,160 against 38,717
- firms that close in a year 2.4 per cent against 1.6 per cent
- markup of the top 100 0.217 against 0.230
- top 100's share of employees 19 per cent against 22 per cent
- breadth 100 against 85
- employees bought each year 1.16 per cent against 1.08 per cent
- years of stagflation 4 against 13
- what firms keep of owners' income 29 per cent against 25 per cent
- openness of the national boundary 1.00 against 0.25
- popular resistance 0.15 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: public debt held by the top 100 25.8 per cent; relative tax rate of the top 100 0.619; tax for interest paid from wages 96.3 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Only firms lend.** Households and holders abroad never lend more, so their part of the debt falls as they are repaid and as firms lend. Hager finds that the part held by the richest one per cent of households rose from 17 per cent in 1969 to 42 per cent in 2010, and that holders abroad held 48 per cent in 2009 to 2014.
- **Three of Hager's figures set the holders of the first year's debt.** He shows that they moved.
- **The flight to safety of one crisis is applied to every crisis.** Measuring crisis by unemployment is also this model's own choice.
- **The form of the tax advantage is this model's own choice.** The sources say that the tax rate of large corporations falls as their power rises, and tie it to lobbying. They give no formula, and the measure of power, concert, is this model's own choice. Letting popular resistance shrink the advantage is also this model's own choice.
- **The rate of tax for interest is set once and kept.** This is this model's own choice. So is taxing earnings before income from the public debt and not after. A firm that made a loss is not taxed and is not paid back. A refund for losses would be a payment from the government, and the module makes none. The interest on what owners lend is itself borrowed. So the debt would grow at the normal rate of return if nothing pressed for repayment. In the debt module, the holders of the debt press for repayment.
- **The rate of tax for interest is set on the figures at the start of the year, and applied to each firm's pre-tax profit after the year's changes.** The module's own readouts still report the start-of-year figures.
- **The model uses the 100 largest firms where Hager uses the 2,500 largest corporations.**
- **Households outside the richest one per cent are counted as wage earners.**
- **Financial corporations lend on the same rule as other firms,** in proportion to what they have left after taxes and non-loan charges (including household and corporate loan interest received the same year), so finance holds about 2 to 9 per cent of the corporate share at 30,000 firms and 18 to 19 per cent at 100,000 firms, whereas Hager finds that financial corporations hold nearly all of it (98 per cent).
- **Holders abroad and government trust funds are not followed.**
- **Interest on the holdings of a firm that closes goes to other firms.** The core gives what a transfer pays to closing firms to the other firms in the same proportions, so in a firm's last year its interest goes to the other holders.
- **The owners of firms are not traced.** The module cannot add what the richest households receive through the corporations and funds they own.
- **Hager's finding that government papers came to speak the language of bondholders has no place in the rule.**
- **The whole net amount arrives in the first year of a run.** The capitalist share of income steps up at once.
- **Nothing answers the loss of wage earners.** They pay most of the tax, and no rule in the model responds.

What should happen: the capitalist share of income should be higher with the module than without it, because firms receive 52 per cent of the interest and pay a part of the tax only as large as their part of all income. Wage earners should pay most of the tax and lose on balance. During a merger wave the top 100's part of the debt should rise with their part of all capitalization, and their tax rate should fall. In a crisis the flight to safety should widen their advantage. The effect on differential capitalization should be small, because the interest is small beside the markup. When the risk of the top 100 is high, their capitalization is low for their earnings, and their holdings of debt should then be low for their earnings as well.

---

## 22. The normal rate of return following employment

Name in the model: `policy_rate`

### What it is about

The normal rate of return is the rate that owners feel sure they can get. Every firm's capitalization is its expected earnings divided by this rate, so a lower rate makes every firm worth more. Without this module the rate is fixed at 5 per cent. This module moves it.

Think of a central bank. When firms hire fast, it raises the rate of interest. When hiring is slow, it lowers the rate, and every share and bond is then worth more. The paper this module is based on argues that owners gain from slow hiring in this way.

The module treats this as the conduct of government, which the book counts as part of the same order of power as business. Nothing is entered from outside: the growth of employment comes from the hiring that other modules produce, and the population's resistance brings the conduct about.

### What the theory says

Chapter 12, "Business as usual", "The normal rate of return and the natural rate of unemployment", "Pecuniary power: ancient versus capitalist" and "In sum". Chapter 13, "Government capitalized". Chapter 14, the equations for differential capitalization. Chapter 16, "Capitalization risk". Bichler and Nitzan, "A CasP Model of the Stock Market" (2016), sections 7.2 to 7.5 and section 8, with Figures 11 and 12.

The rate is a convention, and it is tied to holding industry back. The book calls that holding back strategic sabotage.

- The normal rate of return is "a fuzzy magnitude, a convention that varies among business owners and over time". The book speaks of "the ever-fluctuating capitalist normal rate of return" (chapter 12).
- The tactics by which owners restrict each other yield "a natural rate of unemployment on the one hand and a corresponding normal rate of return on the other" (chapter 12).
- The owner of a firm is told: "produce only if you expect to earn at least the normal rate of return. Otherwise, shut down." The book reads this as sabotage: "this unwillingness to produce for less than some conventional rate of return is the very manifestation of industrial sabotage" (chapter 12).

The rate is tied to the government bond:

- The government bond market "reflects, through its benchmark yield, the universal normal rate of return" (chapter 13).
- "Government deliberations and decisions are constantly under the long shadow of the bond market, and even central bankers, who ostensibly 'determine' the short-term 'risk-free' rate of interest, in fact take their cue from the 'market'" (chapter 12).
- "The normal rate of return is common to dominant capital and the average and therefore drops from the ratio" (chapter 14). So the rate has no place in differential capitalization, breadth or depth.

What the 2016 paper found for the United States:

- The growth of employment is "an inverse proxy of strategic sabotage".
- "Until the middle of the twentieth century, there was little or no connection between the two series (Pearson coefficient of –0.12). But from the early 1960s onward, employment growth has been a nearly perfect five-year leading predictor for interest rates: the lower the rate of growth of employment (and therefore the greater the strategic sabotage), the lower the subsequent rate of interest (with a Pearson correlation of +0.89)." The two series are the yearly growth of employment, five years earlier, and the yield on ten-year government bonds. Neither is averaged.
- "Since lower interest rates boost capitalization, you can clearly see how strategic sabotage worked to fuel capitalized power."
- The crisis of the 1930s "was ultimately resolved by creordering the entire mode of power", and "one of the key pillars of Keynesianism was discretionary countercyclical economic policy". Creorder is the book's word for an order that is always being remade.
- After 1939 capitalists "expected higher employment growth to bring about tighter money, higher interest rates and therefore lower capitalization. This expectation took a bit to materialize, but as Figure 12 shows, eventually it became self-fulfilling."
- "The consequence of tighter policy may be lower employment growth and lower profit here and now".
- "The government is not some sort of exogenous distortion or an external alley but an integral component of the capitalization of power and the regulation of strategic sabotage".
- The paper names the pattern "a CasP policy cycle – the idea that government policy, insofar as it caters to the imperative of capitalized power, favours low employment growth in order to enable low rates of interest".
- The paper also reports that its power index moved with the growth of employment until 1939 and against it afterwards.

These sources give a correlation and a lead of five years. A correlation says how closely two series move together. It does not say how far one moves when the other moves. The sources give no rule and no figure for that, and they do not say what brings a re-ordering of the mode of power about.

### What the module does each year

1. **It holds the rate at 5 per cent at first.** This is the starting rate of the model. The module leaves the rate alone until step 2 has happened.
2. **Resistance brings a change of policy.** Popular resistance is the resistance module's number, between 0 and 1, for how strongly the population pushes back. In the first year in which it stands above 0.3, the government adopts a policy of leaning against the growth of employment. The policy is never given up. Its strength grows by one twentieth each year and is complete after twenty years.
3. **The rate follows the growth of employment of five years earlier and trailing price inflation.** The module takes the yearly growth of employment, averaged over ten years, as that average stood five years ago, and subtracts the growth of the working population. It also takes the yearly rise in the average price of all firms over the last 5 years (`inflation_window`). The normal rate of return is the starting rate, plus the employment difference times `slope` (1.0) and the trailing inflation rate times `inflation_slope` (0.74), both multiplied by the strength of the policy. The rate cannot go below 1 per cent or above 20 per cent.
4. **The rate bears on hiring.** The sabotage module (module 1) has a markup at which small firms hire neither more nor less than the working population grows, 0.10 by default. The module publishes a number that multiplies that markup. The number is 1 at the starting rate. It moves away from 1 by a quarter of the proportion by which the rate differs from the starting rate. A higher rate therefore makes small firms hire less, and a lower rate makes them hire more.
5. **It reports** the numbers listed below.

Every firm's capitalization is divided by the same rate. Step 3 therefore raises or lowers all capitalization in one proportion and leaves differential capitalization as it was. Differential capitalization is the average capitalization of the top 100 firms divided by the average of all firms. Only step 4 can reach it.

**An example.** The change of policy happened ten years ago, so the strength of the policy is one half. Over the ten years that ended five years ago, employment grew by 0.7 per cent a year on average. The working population grows by 1.7 per cent a year, so employment fell short by 1 point.

- The rate is 5 − 1 × 1 × 0.5 = 4.5 per cent.
- Every firm's capitalization is then 5 ÷ 4.5 = 1.11 times what it would be at the starting rate.
- The rate is one tenth below the starting rate. The number of step 4 is 1 − 0.25 × 0.1 = 0.975. Small firms now hire faster than the working population grows when the markup of their industry is above 0.0975. At the starting rate it has to be above 0.10.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `slope` | 1.0 | How many points the rate moves for each point of employment growth | A plain setting with no source. The 2016 paper gives the direction and no size. The value 1 was chosen only because it is the simplest. It makes no claim about any country or period. |
| `lag` | 5 | The years by which the rate follows the growth of employment | The 2016 paper, Figure 12: from the early 1960s, employment growth "has been a nearly perfect five-year leading predictor for interest rates". The rate there is the yield on ten-year government bonds; the model uses the figure for the normal rate of return. |
| `window` | 10 | The years over which the growth of employment is averaged | No source: this model's own choice. The 2016 paper averages employment growth over ten years only in Figure 11, where it is set against the power index: "smoothed as a ten-year moving average". Figure 12, the relation this rule uses, plots "the annual rate of growth of employment (lagged 5 years)" against the yield on ten-year government bonds. Its lead of five years is measured on yearly growth, with no average. |
| `established_at` | 0.3 | The level of popular resistance at which the government adopts the policy | This model's own choice |
| `materialize` | 20 | The years from the change of policy until the policy has its full strength | This model's own choice. Twenty years is the distance from 1939 to "the early 1960s" in the paper's account of the United States. That is one episode, and the paper gives no general length. |
| `inflation_slope` | 0.74 | Points of the normal rate of return per point of trailing price inflation once the policy is active (`0` switches the inflation response off) | Chapter 16 ("Capitalization risk" and "Policy autonomy and the capitalist creorder"); in US data (`GS10.csv`, `CPIAUCNS.csv` and `casp_model_2016.xlsx`, 1955 to 2015), regressing the ten-year Treasury yield jointly on 5-year-lagged 10-year employment growth and 5-year consumer price inflation raises R² from 0.60 to 0.81 with an inflation slope of 0.74 (univariate slope 1.02, r = +0.87) |
| `inflation_window` | 5 | Years over which yearly price inflation is averaged | Matches the multi-year persistence of US bond inflation yields across 1965 to 1984 |
| `hiring` | 0.25 | How far the markup of step 4 moves, in proportion, for each unit of proportional change in the rate | This model's own choice |
| `lowest` | 0.01 | The rate cannot fall below this | A plain limit with no source. It exists because capitalization is divided by the rate, so the rate must stay above zero. |
| `highest` | 0.20 | The rate cannot rise above this | A plain limit with no source |
| `top` | 100 | How many firms are counted in the power index | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads `resistance` from the resistance module (module 8). It also reads the growth rate of the working population, which is a number that all modules share.

It sets the normal rate of return, which is one number shared by the whole model.

It publishes six numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `policy_rate_markup` | The number of step 4 | The sabotage module multiplies it into the markup at which small firms hire neither more nor less than the working population grows |
| `policy_rate` | The normal rate of return it has set | Nobody |
| `policy_rate_force` | The strength of the policy, from 0 to 1 | Nobody |
| `policy_rate_employment_growth` | The lagged growth of employment that the rate follows | Nobody |
| `policy_rate_power_index` | The average capitalization of the top 100 firms divided by the wage, at the start of the year. The 2016 paper calls this the power index. | Nobody |
| `policy_rate_power_index_customary` | The same index worked out at the starting rate | Nobody |

### What it changes in the default run

Leaving it out gives the same run in every seed. The policy starts only when popular resistance reaches 0.3 (`established_at`), and resistance never passes 0.23 in these runs. So the normal rate of return stays at 5 per cent.

Its own figures, averaged over the last 20 years and the six seeds: policy rate 5.0 per cent; strength of the policy 0.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The size of every movement depends on a setting with no source.** Only the direction and the timing of the movements can be read as results.
- **The two limits on the rate have no source.** With the slope at 1 neither was reached in any run. With a slope of 4 the rate reached the lowest limit, and that limit then decided how far capitalization rose. A relation of power inside the model should take the place of both limits.
- **What triggers the change of policy is this model's own choice.** The paper says only that a crisis was resolved by re-ordering the mode of power. Tying the change to popular resistance, the level of 0.3, the twenty equal steps, and the rule that the policy is never given up are all this model's own choice.
- **The lag, the average and the twenty years come from the paper's account of one country.**
- **What the growth of employment is measured against is this model's own choice.** The paper does not say. The module measures it against the growth of the working population.
- **The rate is fixed before the change of policy.** The book calls the rate "ever-fluctuating".
- **The form of step 4 and its strength of a quarter are this model's own choice.** The book says that activity is conditional on the normal rate of return. It gives no rule.
- **Price rises do not move the rate,** although chapter 16 lists the normal rate of return among the things "affected by inflation".
- **There is one rate.** Chapter 13 says that each type of instrument had its own.
- **Holders of bonds do not appear as a group that presses on government.** The rule states the outcome and not the contest.
- **The paper's link from sabotage to systemic fear is not in this module.**
- **A lower rate enlarges the government's debt.** The debt module works out that debt as a fixed interest payment divided by the normal rate of return, so the debt grows and the interest stays the same.
- **The first rise of the rate depends on a fault elsewhere.** After a period of stagflation unemployment falls to its lowest possible level, and the rush of hiring that takes it there is what first raises the rate.
- **The timing of periods is very sensitive.** A period of stagflation is a run of years in which the top 100 raise prices together while hiring is cut. A change of one point in the rate moved the later periods by about five years. A comparison of two runs in a single year can therefore mislead.

What should happen: before the change of policy nothing should differ from a run without the module. After it, the rate should fall some years after every period of slow hiring and rise some years after every boom. All capitalization and the power index should move in the opposite direction to the rate. A high rate should slow hiring, and slow hiring should lower the rate five years later. A long crisis should be followed by a lower rate and a higher power index, which is the direction of the paper's reading of the United States after the 1980s.

---

## 23. Protections as barred entry

Name in the model: `protections`

### What it is about

A protection here means a patent, a copyright, a licence, a concession or an exclusive contract. It is a right, enforced by government, to keep others out. A firm that holds one can charge more, because nobody else may sell the same thing beside it.

Think of a drug company with a patent. While the patent lasts, no rival may make the drug, and the company sets a high price. When the patent ends, rivals come in and the price falls.

The module holds no knowledge and no invention. It holds only the protection, because the book says that the protection is the thing owners put a price on. Large firms are closer to government, so they obtain protections more often and keep them longer.

### What the theory says

Chapter 12, "The differential underpinnings of universal sabotage" and "Immaterial assets". Chapter 13, "Government capitalized" with its footnote on Microsoft. Chapter 9, the passage on law and religion. Chapter 14, "The figurative identity" and the passage on exclusion. Chapter 15, the footnote to "Differential advantage". Chapter 16, "Cost cutting". Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapters 3, 4 and 6. Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). Joseph Baines and Sandy Brian Hager, "Rentiership and Intellectual Monopoly in Contemporary Capitalism" (2023).

Owners capitalize the protection, not the knowledge (chapter 12):

- "On its books, Microsoft – like any other corporation – capitalizes not the invention itself, but the patent or copyright that defends it".
- "Unless the innovation is protected, everyone can use it, and what everyone can use nobody can profit from".
- "A corporation – no matter how 'innovative' it claims to be – can only capitalize the protection of knowledge, never the knowledge itself".

Protection works by keeping others out (chapter 12):

- "For the profits of one owner (or a coalition of owners) to beat the average, others must be prevented from accessing the same earnings". The means include "exclusive contracts", "patent and copyright laws" and "legal monopolies".
- "For the benefiting owner, the differential gain accrues because the necessary industrial limitation is borne by other owners."
- "When exclusion cannot be ensured, like in the case of software development or the manufacturing of microchips, soaring production often overshoots into excess capacity and falling profits".
- Final commodities "can often be protected through patents, copyrights and other exclusionary threats", while improvements in production "proliferate easily, and this rapid spread quickly dilutes the initial advantage" (chapter 16).

A protection is a tie to government:

- The owners of Microsoft "can profit differentially from this software only insofar as they can prevent others from using it without pay". This depends "on the extent to which Microsoft can harness the government apparatus to its own end" (chapter 13).
- If the protection were withdrawn: "The most likely result is that Microsoft's earnings and capitalization will drop sharply if not collapse altogether. The magnitude of the drop represents the extent to which Microsoft capitalizes the government" (chapter 13).
- Businesses that deal in patents and copyrights "capitalize both the law and the extent to which it is enforced" (chapter 9). Where copying is not punished, the governments' "contribution to Microsoft's bottom line is likely to remain negligible" (chapter 13, footnote).
- Consolidation "makes it easier for firms to collude as well as to fuse with government organs" (chapter 15, footnote).

Cases of grants and renewals:

- In Israel in the 1950s the government worked "through the selective handout of exclusive concessions, certificates and licences", and "these property rights quickly turned into gold mines for those lucky enough to get them" (the 2002 book).
- In the 1990s the Israeli cable companies fought "to renew their exclusive free licence to deliver cable services for another 15 years" and "to extend this licence into internet and telephone services". Each side had its own minister.
- "If technology advances in leaps and bounds, but its protection consolidates even faster, the result would be fatter margins" (the 2002 book).
- "Without the legal protection that patents provide to make their products artificially scarce, the rents of pharmaceutical companies would quickly evaporate" (Baines and Hager).

Two cautions from chapter 14:

- "The fact that a certain corporation was granted a patent, that it had the government move to its side … cannot, in and of itself, tell us much about that company's rate of differential accumulation."
- Small owners are not shut out in principle: "there is nothing to prevent … a university dropout from incorporating Microsoft".

These sources give no rule and no rate for who obtains a protection, how much it raises a markup, or how often it is renewed.

### What the module does each year

1. **It works out each firm's tie to government agencies.** The tie is a number between 0 and 1: the firm's own share of its industry's employees (`tie_by_own_share`, on). Trade associations lobby together for industry-wide rules that raise the baseline markup of every member (sabotage module, step 8), whereas individual firms lobby alone for firm-specific exclusions such as patents, copyrights and exclusive licences (Bombardini and Trebbi, "Competition and political organization: together or alone in lobbying for trade policy?", *Journal of the European Economic Association*, 2012; Kerr, Lincoln and Mishra 2011). In US Census and Patent Office linked data from 1997 to 2011, only 0.40 to 0.60 per cent of employer firms, employing about a fifth of workers, held or applied for patents (Dinlersoz, Goldschlag, Myers and Zolas 2018, Table 4). With `tie_by_own_share` off, a firm's tie is its concert, which gives every member of an industry body a high chance of obtaining and renewing a protection and puts more than half of all employees under protection at once. The firm's worth does not enter its tie, so no firm wins or keeps a protection because of its rank.
2. **It grants protections.** A firm without a protection obtains one with a yearly chance of 0.2 per cent plus 10 per cent times its tie. A protection lasts fifteen years.
3. **A protection raises the firm's markup.** The module keeps a number for each firm called the protection premium. It is 1.5 for a protected firm and 1 for every other firm. The premium multiplies the firm's own markup, so a markup of 0.10 becomes 0.15. The firm's price rises with its markup, and the wage does not.
4. **In the year of the grant the firm loses some employees.** A higher price sells less. The firm gives up half a per cent of its employees for each per cent by which its price rises.
5. **A protection bars entry.** For each industry the module publishes the part that is not under protection. The part under protection is the protected firms' part of the industry's employees. The green-field module (module 3) founds fewer new firms in that proportion. The sabotage module (module 1) allows small firms less of the extra hiring that a high markup would otherwise bring, in the same proportion.
6. **Protections end or are renewed.** When the fifteen years are over, the protection is renewed for another fifteen with a chance equal to the firm's tie. Otherwise it ends, and the firm's premium returns to 1 in the same year.
7. **Popular resistance weakens enforcement.** Popular resistance is the resistance module's number, between 0 and 1, for how strongly the population pushes back. The amount by which the premium stands above 1, and the bar on entry of step 5, are both multiplied by one minus that number.
8. **It reports** the numbers listed below.

When one firm buys another, the merged firm keeps the buyer's protection and its remaining years. A protected buyer therefore extends its protection over what it buys, and the protection of a bought firm ends.

The protection premium is one of the three parts of the markup that hold the same buyers (size, protection and wants). The price leaders and wants modules own the other two. "How markup components combine" above explains what happens when a firm has more than one.

**An example.** A firm employs a fifth of its industry, so its tie is 0.2.

- Its chance of obtaining a protection this year is 0.002 + 0.10 × 0.2 = 2.2 per cent. For a firm with a hundredth of its industry the chance is 0.3 per cent.
- It obtains one. Popular resistance is 0, so its premium is 1.5 and its markup rises from 0.10 to 0.15. With a wage of 1, its price rises from 1.10 to 1.15, which is 4.5 per cent. It gives up 2.3 per cent of its employees.
- If popular resistance were 0.2, the premium would be 1 + 0.5 × 0.8 = 1.4.
- The part of the industry that is open is 0.8, so a fifth fewer new firms are founded there.
- In fifteen years the protection has a 20 per cent chance of being renewed.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `premium` | 0.5 | How far a protection raises a firm's markup under full enforcement. 0.5 means one and a half times. | This model's own choice |
| `term` | 15 | The years a protection lasts | This model's own choice. Fifteen years is the renewal that the Israeli cable companies sought for one licence. That is one case, and the sources give no general term. |
| `grant_any` | 0.002 | The yearly chance that a firm without a protection obtains one, whatever its tie | This model's own choice |
| `grant_tied` | 0.10 | The further yearly chance at a tie of 1 | This model's own choice |
| `renew` | 1.0 | The chance that an ending protection is renewed, at a tie of 1 | This model's own choice |
| `bar` | 1.0 | The part of entry that is barred in an industry wholly under protection, under full enforcement | This model's own choice |
| `volume_cost` | 0.5 | The employees given up for each unit of price rise in the year of the grant | This model's own choice, the same figure as in the sabotage module |
| `against` | "own" | What the premium multiplies. "own" is the rule: the firm's own markup. "neighbours" is kept for comparisons only: the premium is then set so that the firm stands at one and a half times the average of the unprotected firms of its industry. | This model's own choice |
| `tie_by_own_share` | on | Whether each firm's tie for obtaining and renewing a protection is its own share of its industry's employees. Off, the tie is the firm's concert from industry bodies. | Bombardini and Trebbi (2012): firms lobby alone for product-specific protection and through trade associations for industry-wide rules; Dinlersoz and others (2018), Table 4: patent-holding firms employ about a fifth of US workers. Using the employee share directly is this model's own choice. |
| `top` | 100 | How many of the largest firms the readouts measure | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads `resistance` from the resistance module (module 8), taken as 0 if none is published.

It publishes eight numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `protection_open` | For each industry, the part that is not under protection | The green-field module multiplies the founding of new firms by it. The sabotage module multiplies the extra hiring of small firms by it. |
| `protected_share` | The part of all employees who work for protected firms | Nobody |
| `protected_top` | The part of the top 100 firms that hold a protection | Nobody |
| `protection_tie_top` | The average tie of the top 100 | Nobody |
| `protection_premium` | The markup of protected firms against the unprotected firms of their industries, at the start of the year | Nobody |
| `protection_grants` | The number of protections granted in the year | Nobody |
| `protection_renewals` | The number renewed | Nobody |
| `protection_lapses` | The number that ended | Nobody |

It owns the part of the markup named "protection premium". The cost cutting module (module 5) does not wear this premium down, which follows the sentence from chapter 16 quoted above.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 4.0 per cent against 4.7 per cent
- firms that close in a year 2.3 per cent against 1.6 per cent
- largest 1 per cent's share of capitalization 52 per cent against 48 per cent
- differential hype 1.14 against 1.09
- what the government borrows of owners' income -1 per cent against 1 per cent
- popular resistance 0.17 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: top 100 with a protection 66.2 per cent; employees in protected firms 19.7 per cent; protection premium 1.61.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The whole rule is this model's own choice.** The sources say that a protection:
  - is what owners capitalize
  - works by exclusion
  - depends on enforcement
  - leaves earnings to collapse when it is withdrawn

  The form of every step and every number is this model's own.
- **Measuring a firm's tie to government by its size is this model's own choice.** So is letting popular resistance weaken enforcement, and so is measuring the bar on entry by the protected firms' part of the industry's employees.
- **A protection does not lower the risk of its holder,** although chapter 13 says that government power bears on "earnings and risk".
- **Rival firms do not contest a grant or a renewal,** although the cable case is such a contest.
- **A large firm cannot buy a small firm to take over its protection,** although the 2002 book describes large firms buying new technology "through corporate takeover". In a merger the buyer keeps only its own protection.
- **All protections have the same strength and the same term.**
- **Protections do not differ between countries,** because the model has one country.
- **What a premium multiplies has been tried both ways.** In runs of 60 years from 300,000 firms, the two values of `against` gave the same figures before the first period of stagflation. After it, "neighbours" gave more: differential capitalization in the year labelled 1950 was 8,182 against 7,755. Only one set of random numbers was run, and a difference of that size after a period is not safe from chance. The book gives no guidance on the point.
- **Letting cost cutting wear the premium down has been tried.** It lowered differential capitalization in the year labelled 1920 from 1,546 to 1,401. It also recorded protected firms as having fallen behind in their methods, which chapter 16 contradicts.

What should happen: in a run from firms of similar size, every tie is near zero early on, and a few small firms should obtain protections and lose them fifteen years later. As mergers make some firms very large, their ties should approach 1, and they should obtain protections and keep them. The top 100's earnings for each employee should then rise against the average, and differential capitalization should be higher than without the module. The capitalist share of income should rise, because protected prices rise and the wage does not. The bar on entry should limit hiring and raise unemployment a little. In a period of stagflation popular resistance should weaken enforcement and narrow the premium.

---

## 24. Privatisation

Name in the model: `privatisation`

### What it is about

This module lets the largest firms take over public services. Without it, the largest firms add employees in two ways: they hire, and they buy other firms. This module adds a third way. It keeps a count of public employees, who work for the government and for no firm. The largest firms take over some of these employees when they are able to act together and the population does not stop them.

For example, a city runs its own water works. The city hands the water works to a large company for half of what it is worth. The same people do the same work, but a company earns a markup on it.

The book calls the largest firms and their allies in government dominant capital. The model uses the 100 largest firms in its place. The book calls growth by adding employees breadth.

### What the theory says

Chapter 17, "The role of the Middle East", the passage on the breadth phase that began in the late 1980s, with its footnote on government expenditure. Chapter 9, the passage on the two trajectories of the price system. Chapter 4, the passage on the welfare state since the 1970s. Chapter 5, "Public management". Chapter 15, "Green-field". Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapters 1, 3 and 6. Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), the conclusion. Nitzan and Bichler, "New Imperialism or New Capitalism?" (2006).

Privatisation is a way for dominant capital to grow in size:

- "The ideological demise of public ownership and the 'mixed economy' opened the door for privatization of state assets and government services, which, from the viewpoint of dominant capital, was tantamount to green-field investment" (chapter 17). Green-field investment is the book's name for growing by hiring and building.
- "The combination of expansion into less developed countries, privatization and corporate amalgamation helped sustain a powerful breadth drive for large Western corporations despite the lacklustre growth of their 'parent' countries" (chapter 17).
- Government expenditures "have risen from 14 per cent of GDP in the 1960s to 17 per cent in the 1980s, and remained more or less at that level since then" (chapter 17, footnote).
- "The privatization of such services — including transportation, water, infrastructure, education and security — typically takes the form of giving/selling them to dominant capital, which in turn contributes to differential accumulation in a manner similar to green-field investment" (the same footnote). Differential accumulation is the book's name for growing faster than the average.
- "Part of this involved the sale of government-owned enterprises, but there was a much bigger prize here, namely the privatisation of government itself" (the 2002 book).
- "Much of this activity could be turned over to private hands; and since these usually ended up being the largest firms, the effect was tantamount to boosting differential accumulation through external breadth" (the 2002 book).
- One of the two paths along which the price system spread "privatized and priced more and more social activities" (chapter 9).
- "The privatization of state-owned firms and public services" is part of "the global pool of takeover targets" (the 2001 paper).

The terms of the handover (the 2002 book):

- State assets went to favoured owners "at bargain prices". One buyer "ended up getting it for a song".
- The state planned to "plow some of the privatisation proceeds" into a fund. So the proceeds go to the government.
- The group of state-owned firms in Israel "functioned more as a storage facility for privatisation targets, than as an accumulation-driven organisation".
- In privatisation, the thing that let money make money "was often having the right political friends".

What stops the largest firms from taking over public services:

- With opposition neutralised "there has been little to prevent the wholesale spread of capitalism", and "large chunks of the public domain have been privatized and handed over to the capitalists" (chapter 4).
- "Once communism collapsed in the late 1980s, government officials and politicians around the world seemed all too eager to dismantle their own welfare states" (chapter 5).
- The public sector, "no matter how large and active, remained subservient to the logic of laissez faire individualism and the interests of its large capitalists" (chapter 5).

These sources give no rule and no rate for how fast public services are taken over. They give no figure for the price. They do not say what built the public services in the first place.

### What the module does each year

1. **It keeps a count of public employees.** Public employees work for the government and for no firm. They are not in the model's list of firms, and they are not counted in the working population that firms hire from. At the start they are 5 per cent of that working population. Each year their number grows at the rate at which the working population grows.
2. **It works out how far the largest firms can take over public services.** This number is cohesion, times one minus the defence:
   - Cohesion is a number between 0 and 1 for how far firms are able to act together, from the bodies they join and pay for. Module 7, which chooses between buying firms and raising prices, publishes it.
   - The defence is twice the level of popular resistance, and never more than 1. Popular resistance is a number between 0 and 1 for how strongly the population pushes back. The resistance module publishes it.

   No takeover can happen when cohesion is 0, or when popular resistance is one half or more.
3. **Firms that act in concert plan a takeover for next year.** These are the members of a body of their industry (sabotage module, step 8), each weighted by its employees times its concert, the part of its industry with which it acts. The book says the services went "to dominant capital", and the bodies are how firms press the state; no firm takes over public services because of its rank. The plan is 30 per cent of the public employees, times the number of step 2. It cannot be more than a quarter of the weighted employees of those firms.
4. **Next year they carry out the takeover.** The planned number of employees stop being public employees and join those firms. Each receives a part in proportion to its employees times its concert. Each keeps its earnings for each employee and its price, so the services earn a markup once a firm holds them. The green-field module (module 3) adds the same number of people to the working population. It sets the same number of jobs aside before it lets other firms hire.
5. **They pay a price.** The worth of a takeover is the capitalization it adds to the firms that take it over. The price is one half of the worth. Each such firm pays the government the price of what it takes over, in the same year. The owners pay it out of their firms' earnings of the year, as they pay a loan, so no firm's earnings fall. The government repays the holders of its debt with it in the same year, each in proportion to what it holds (module 2). The module publishes the price.
6. **The takeover does not count as new capacity.** The sabotage module (module 1) lowers markups in an industry where capacity grows faster than the working population. It does not see the takeover.
7. **The government hires when the population resists.** While popular resistance is above 0, the government plans to hire some of the people who are out of work. The number is 16 per cent of those people, times the level of popular resistance. In the following year they leave the working population and become public employees. The module counts these public jobs apart from the other public employees, and they do not grow with the working population.
7a. **These public jobs end as firms hire again.** The people without work at firms are those out of work and those in the public jobs of step 7. When their number falls from one year to the next, the public jobs fall by the same proportion raised to the power 1.14. For example, a fall of 10 per cent ends 11 per cent of the jobs. In the following year those people join the working population again and look for work at firms. When the number does not fall, no job ends. A takeover takes from these jobs and from the other public employees in proportion.
8. **A tax and loans pay the public employees.** The government pays each public employee 1.04 times the average pay of firms' employees (`public_pay`), and each in a public job of step 7 0.46 times it (`relief_pay`). The module charges a rate on every firm's earnings and a rate on wages, which starts equal to it (`wage_tax`). Public employees pay the taxes on wages on their pay, as other employees do. So this tax, and every other tax on wages, is charged on the wage bill of firms and on the pay of public employees. The module publishes that pay as a part of the wage bill, and the taxes read it the next year. The rates are set in law in the first year to cover that year's pay. After that it moves with the government's whole account (the debt module, step 8):
   - Owners have the rates cut after a surplus.
   - The rates rise after a deficit.
   - The rate on earnings falls a little each year.

   When the pay costs more than the tax brings in, owners lend the government the difference. This happens when the number of public employees grows or firms' wages fall. When the pay costs less, the tax repays owners. A firm cannot pay more than it earns.
9. **The government goes on paying for the services taken over.** Government agencies buy them from the firms, at the wage of the employees who were public employees. That number of employees grows each year with the working population. The same tax pays for it. So a takeover moves spending from public pay to purchases from firms. It does not leave the tax bringing in more than the government pays out. In the sales module's account the government agencies are buyers that spend all they receive in the same year. They buy from the firms that took the services over, each in proportion to the employees it took. A firm that buys such a firm takes over its part. The book's note on privatisation in chapter 17 says that government expenditures "haven't fallen. They have risen from 14 per cent of GDP in the 1960s to 17 per cent in the 1980s, and remained more or less at that level since then". Paying the wage and not the price is this model's own choice. With `go_on_buying` off, the government stops paying for a service once it is taken over.
10. **It reports** the numbers listed below.

**An example.** The working population is 30 million, so there are 1.5 million public employees at the start. The members of bodies employ 2 million, weighted by their concert, and are worth 100 million together. Cohesion is 0.4 and popular resistance is 0.1.

- The defence is 2 × 0.1 = 0.2, so the number of step 2 is 0.4 × 0.8 = 0.32.
- The plan is 0.3 × 0.32 × 1.5 million = 144,000 employees. That is below the limit of a quarter of 2 million.
- Next year a member with 20,000 weighted employees receives 1,440 more.
- The takeover adds 7.2 per cent to the weighted employees of those firms, so it is worth 7.2 million. They pay 3.6 million, and the government repays its holders 3.6 million, so its debt falls by that much.
- If 1.5 million people are out of work, the government plans to hire 0.16 × 0.1 × 1.5 million = 24,000 of them.
- Say 200,000 people hold the public jobs of step 7. The people without work at firms fall from 1.7 million to 1.5 million, a fall of 11.8 per cent. Then 1 − (1.5 ÷ 1.7)^1.14 = 13.3 per cent of those jobs end. So 26,600 people go back to looking for work at firms the next year.
- The government pays the 1.5 million public employees 1.5 million wages. If firms pay 28 million wages and earn 4 million, the rate is 1.5 ÷ 32 = 4.7 per cent.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `start_part` | 0.05 | Public employees at the start, as a part of the working population | This model's own choice. The book's 14 to 17 per cent of gross domestic product is for the world from the 1960s. It is a figure to compare with, and not a setting. |
| `absorb` | 0.3 | The part of public employees that the top 100 take over in a year when nothing holds them back | This model's own choice |
| `defend` | 2.0 | How much each unit of popular resistance lowers the number of step 2 | This model's own choice |
| `max_growth` | 0.25 | The most that one year's takeover may add to the employees of the top 100, as a part of those employees | A plain limit with no source |
| `build` | 0.16 | The part of the people out of work whom the government hires in a year at full popular resistance. 0 switches public hiring off. | US emergency work programmes (Darby 1976, tables 1 and 2). Emergency workers rose from 0.47 million in 1933 to 2.48 million in 1934, the fastest rise in US data. The rise of 2.0 million is 0.16 of the 12.4 million out of work in 1933. Applying it at full resistance, and less at lower resistance, is this model's own choice. |
| `release` | 1.14 | How fast the public jobs of step 7 end as the people without work at firms fall (step 7a). The jobs fall by the proportion of that fall raised to this power. 0 switches it off, and the jobs then grow with the working population as other public employees do. | Darby 1976, table 2. From 1936 to 1942 the people without regular work fell from 9.03 to 2.66 million, and emergency workers from 3.65 to 0.91 million. The logarithm of the second fall is 1.14 times the logarithm of the first. Single years in which the number fell give 0.64 to 2.6. |
| `floor` | 0.005 | The part of the working population that is always out of work. The government hires only from the people out of work beyond it. | A plain limit with no source, the same figure as in the green-field module |
| `price_part` | 0.5 | The part of the worth of a takeover that the top 100 pay. 0 gives the services away, and 1 sells them at their full worth. | A plain setting with no source. One half is the middle between giving and selling at full worth. |
| `public_pay` | 1.04 | Pay of a public employee, as a part of the average pay of firms' employees | Wages and salaries for each full-time equivalent employee of government against private industries, 1948 to 2025, the average of the yearly ratios (Bureau of Economic Analysis, national accounts table 6.6). The years range from 0.93 in 1953 to 1.13 in 2009. |
| `relief_pay` | 0.46 | Pay in a public job of step 7, as a part of the average pay of firms' employees | The annual wage of a US emergency worker against the average annual earnings for each full-time employee in all industries, 1934 to 1940 (Darby 1976, table 1). The years range from 41 to 50 per cent. Darby counts full-time and part-time emergency workers together, so the pay of a full-time job may be a little higher. |
| `wage_tax` | 1.0 | The rate on wages as a part of the rate on earnings, when the rates are set in law | US data: federal taxes on labour income against those on capital income, 1951 to 2017, with personal income tax shared between the two by the incomes it is charged on (national accounts tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and an average of 0.94, and range from 0.45 in the early 1950s to 1.47 in 2009. |
| `on_average_pay` | on | Public pay is a part of the average pay of firms' employees. Off, a part of the wage. | Table 6.6 compares with average pay. |
| `pay_taxed` | on | Public employees pay the taxes on wages on their pay. Off, they pay none. | In US data the taxes on wages are charged on all pay. |
| `go_on_buying` | on | Whether government agencies go on buying the services taken over (step 9). Off, the government stops paying for them. | The book, chapter 17, the note on privatisation: government expenditures "haven't fallen" |

### What it reads from other modules and what it gives them

It reads:

- `cohesion` from module 7, which chooses between buying firms and raising prices
- `resistance` from the resistance module (module 8)
- `force_hires` from module 17 (war and the armed forces), taken as 0 when that module is off. These are people the armed forces plan to hire, and the government does not count them as out of work.

It owns the income named "tax for public employment". The core, the part of the code in `core.py` that keeps the list of firms and does the bookkeeping, fills it in with what each firm paid. It names one party, "government agencies buying services taken over": the government agencies that buy the services taken over and spend all they receive on what firms sell. It sets a record on each firm, "services taken over": the public employees the firm took over in all years. The sales module reads it the next year.

It publishes twelve numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `privatisation_jobs` | The number of employees to be taken over next year | The green-field module sets these jobs aside before other firms hire |
| `public_workforce_change` | The planned takeover, less the planned public hiring, plus the people planned to leave the jobs of step 7 (step 7a) | The green-field module adds it to the working population |
| `public_release_rate` | The people planned to leave the jobs of step 7, as a part of the working population | Nobody |
| `public_relief_part` | The people in the jobs of step 7, as a part of everyone without work at firms. In the US it was 0.34 to 0.40 in each year from 1936 to 1942 (Darby 1976, table 2). | Nobody |
| `privatisation_proceeds` | What the top 100 were asked to pay for the year's takeover, in money | No module reads it |
| `public_pool` | Public employees as a part of all working people | Nobody |
| `privatisation_door` | How far the largest firms can take over public services (step 2) | Nobody |
| `privatisation_rate` | The planned takeover as a part of the working population | Nobody |
| `public_hiring_rate` | The planned public hiring as a part of the working population | Nobody |
| `privatised_part_of_top` | The part of the top 100's employees who were public employees | Nobody |
| `public_pay_tax` | The rate of the tax of step 8 on earnings | Nobody |
| `public_pay_part` | What public employees are paid in the year, as a part of the wage bill of firms. It is 0 with `pay_taxed` off. | Every tax on wages, the next year (`wages_taxed` in the core) |
| `services_bought` | What government agencies pay for the services taken over (step 9), as a part of the wage bill | Nobody |

When the public debt module is on, a smaller government debt means less interest, less tax and less interest paid to the holders of the debt.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- firms at the end 44,020 against 38,717
- average markup 0.152 against 0.140
- markup of the top 100 0.275 against 0.230
- top 100's share of employees 17 per cent against 22 per cent
- largest 1 per cent's share of employees 25 per cent against 27 per cent
- depth 1.86 against 1.52
- breadth 76 against 85
- differential risk 0.92 against 0.87
- differential hype 1.18 against 1.09
- employees bought each year 1.03 per cent against 1.08 per cent
- years of stagflation 16 against 13
- openness of the national boundary 0.11 against 0.25
- popular resistance 0.21 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: public employment 1.8 per cent; top 100 employees from privatisation 20.5 per cent; services taken over, bought by government 4.6 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply three things.** The receivers are dominant capital. The gain works like green-field growth. The takeovers began when opposition to them collapsed. Every number is this model's own choice. So are the form of the rule in step 2 and the sharing of the takeover among the top 100 in proportion to their employees.
- **Step 6 is an interpretation.** The book says that green-field growth threatens prices because it adds capacity. Privatisation hires without building. The book does not draw that conclusion itself.
- **Steps 7 and 7a take their sizes from one episode.** The book does not say what moves people into or out of public employment. Chapter 5, "Public management", says only that "public-sector salaries were kept low" and that in periods of "belt tightening" the maxim was "if in doubt, minimize". Both sizes come from the US emergency work programmes of 1933 to 1943. Since 1945 the US has not used public employment in this way. Government payrolls were 13 to 19 per cent of nonfarm employment from 1939 to 2019 (Bureau of Labor Statistics). They fell by about 0.7 million from 2010 to 2013 while unemployment was still high. Tying the hiring to popular resistance is this model's own choice. So is letting the other public employees grow with the working population. Setting `build` to 0 switches step 7 off.
- **The price has no source.** The sources say "giving/selling" and "bargain prices" and give no figure. Using the proceeds to repay the holders of the government's debt is this model's own choice.
- **The rule for the tax has no source in the book.** The book says that a government bond capitalizes "the power of government to tax" (chapter 13). It gives no rule for who pays for public services. The pay and the rates come from US data (the settings table). The pay leaves out pensions and other benefits. The rate on wages in US data is charged on all pay, public pay among it.
- **After a takeover the government pays the wage and not the price.** Government agencies pay the wage of the employees taken over. Other buyers pay the markup on them.
- **The model does not sell a state-owned firm as a whole firm.** It models only the takeover of employment.
- **Public employees have no industries.** Privatised employees take the industry of the firm that receives them.
- **Privatisation provokes no resistance of its own.** This follows the book's remark that the population is "impartial to breadth". It may be too kind.
- **A takeover without step 9 starts a slump.** With `go_on_buying` off, the government stops paying for a service once the top 100 take it over, but the tax for it stays in law. The tax then brings in about 1 per cent of the wage bill more than the government pays out (year 22, every module, public hiring off, 30,000 firms, seed 0). The surplus repays owners, who do not spend it, and goods first go unsold in year 16. That run had a slump of about 19 per cent unemployment over the last 20 years, which public hiring hid. With every module on, from 30,000 firms:

  | | Step 9 on | Step 9 off |
  |---|---|---|
  | Unemployment over the last 20 years, seeds 0 to 5 | 3.5 to 4.1 per cent | 6.6 to 7.3 per cent |
  | The same, with public employees counted as out of work | 5.6 to 6.2 per cent | 17.4 to 18.1 per cent |
  | The same, with public hiring off (`build` 0), seeds 0 and 1 | 9.0 and 11.1 per cent | 18.4 and 20.0 per cent |
  | What the government borrows, as a part of owners' income | 0.04 to 0.06 | 0.33 to 0.40 |

  With step 9 on, the government borrows far less than in US data, where it borrowed 0.26 of owners' income from 1960 to 2019.
- **A slump still comes as the working population grows more slowly.** With step 9 on and public hiring off, goods go unsold in more of each year from year 42. Unemployment reaches 17 per cent by year 59 (30,000 firms, seed 0). With public hiring on, that slump does not show within 60 years. Three rules cause it:
  - Firms pay for equipment only for new jobs (sales module). The model has no building that does not depend on hiring.
  - Firms hire about as fast as the working population grows, and the top 100 never faster (sabotage module).
  - That growth slows as fewer people are left outside wage employment (proletarianization module): from 1.6 per cent a year in year 20 to 1.4 per cent in year 45.

  Between years 40 and 49, building falls from 4.2 to 3.1 per cent of the wage bill, and the top 100 grow from 18 to 24 per cent of all employees. Unsold goods then lower markups and hiring further. Once unemployment passes 8 per cent, in year 53, people leave the working population and its growth turns negative. Unemployment over the last 20 years, public hiring off, seeds 0 and 1:

  | Run | Unemployment |
  |---|---|
  | Every module | 9.0 and 11.1 per cent |
  | Without the proletarianization module (growth stays 1.7 per cent) | 4.6 and 5.2 |
  | Without takeovers (`absorb` 0): the slump starts about eight years later | 4.4 and 4.3 |
  | A trial with building of 3 per cent of the wage bill every year, whatever the hiring | 3.9 and 4.1 |
  | A trial in which people leaving the working population do not lower firms' hiring | 8.7 and 10.2 |
  | A trial in which the top 100 hire as fast as other firms | 9.7 and 9.8 |

  The figures in both tables are from runs without the redistribution module (module 44). In those runs the model counted equipment for every new job, paid for or not. With that law as well, every module and public hiring off give 4.0 and 4.3 per cent: the law pays wage earners what owners would have kept, so goods sell. With the law off as well, the default run gives 8.5 and 8.3 per cent over the last 20 years (seeds 0 and 1).
- **Public hiring goes on while resistance lasts.** Step 7 hires whenever popular resistance is above 0, even when unemployment is back near 5 per cent. In the default run resistance stays between 0.14 and 0.48 for the last 30 of 60 years (30,000 firms, seed 0). So the government still hires about 0.1 per cent of the working population a year at the end. Step 7a ends jobs in the years when the people without work at firms fall, 23 of 60 years in that run. Over the last 20 years the jobs of step 7 hold 0.42 to 0.51 of everyone without work at firms (seeds 0 to 5). In the US from 1936 to 1942 they held 0.34 to 0.40.
- **The module counts public hiring and military hiring apart.** The government hires only from people out of work whom module 17 (war and the armed forces) does not plan to hire.

What should happen:

- Early in a run the top 100 hold little and cohesion is near zero, so takeovers should be slow.
- As mergers raise concentration, cohesion should rise and takeovers should speed up. Privatisation should add to a merger wave and not replace it.
- The top 100's part of all employees and differential capitalization should both be higher than without the module.
- During a period of stagflation, popular resistance should stop takeovers, and public hiring should add public employees and lower unemployment.
- After that period takeovers should stay nearly stopped while resistance fades.

---

## 25. Specific barriers won by resistance

Name in the model: `barriers`

It runs alongside module 14 (`boundary_contest`, opening and closing merger boundaries).

### What it is about

This module lets resistance put up barriers that keep the largest firms of one sector inside their own industry. Without it, the model keeps one number, called roadblocks, for everything that slows mergers down. This module turns that number into a barrier for each sector. A barrier here is a prohibition. The firm's own industry is its line of business.

For example, a law bars banks from owning factories. While the law stands, banks cannot buy outside banking. If the law is strict enough, they must also sell the factories they already own. Years later the banks press to have the law relaxed, and in time it is.

The module keeps one barrier for each sector, as a number between 0 and 1. It applies to every firm whose own industry is in that sector and that holds parts outside its own line, through the firms it bought, and is worth something. A law that bars holdings outside a line binds whoever holds them, so no firm is bound, or spared, because of its rank.

### What the theory says

Chapter 15, "Three transformations" with its footnote on the Glass-Steagall Act, and "Breaking the envelope". The book's envelope is a boundary around an industry, sector or country. Chapter 13, on corporations and government agencies as parts of one mode of power. Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), the conclusion. Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapter 2, footnote 24, and chapter 6, "The Brodet Report" and "Releasing Value". Nitzan and Bichler, "Going Global: Differential Accumulation and the Great U-turn in South Africa and Israel" (2001).

Mergers produce their own obstacles (chapter 15). The book's word for merger is amalgamation.

- Amalgamation "is restricted by the ability of broader state institutions to quickly accommodate the new corporate formations".
- "As amalgamation builds up momentum, it also generates higher and higher roadblocks, contradictions and counter-forces".
- The footnote gives examples: "The 1933 Glass-Steagall Act, for instance, barred US banks from making industrial investments, a prohibition that only recently has been relaxed. Similar transformational effects were brought on by the post-war dismantling of the Japanese Zaibatsu, by the 1990s unbundling of South African holding groups and the divestment of Israeli banks of their 'non-financial' holdings".

The examples are of two kinds. The first bars a group from buying outside its line of business. The second makes a group sell what it already holds outside that line.

More barriers of the first kind:

- "In many sectors global amalgamation is approaching 'antitrust thresholds' as they are now called, and in some of them … it has already triggered regulatory intervention" (the 2001 paper on regimes).
- Mergers are limited "by societal and technological barriers on corporate concentration" (the paper on South Africa and Israel).

Forced sales in South Africa and Israel:

- The South African unbundling was one side of a pact with the African National Congress and the unions: "dominant capital accepts the need to unbundle its oligopolistic 'stranglehold' over the economy (selling parts of it to black entrepreneurs, including the unions) in return for gradual capital decontrols and the ability to diversify abroad".
- An Israeli government committee required the banks to "reduce their holdings in any 'real' company to 20 per cent or less" (the 2002 book).
- "The great octopus of domestic assets had to be first chopped down into vendible units". The committee "said nothing on how to prevent the divested companies from being re-amalgamated into different groupings". "The real purpose of the report was never to lower concentration, but to change its nature."

Barriers are worn down:

- The Glass-Steagall prohibition "only recently has been relaxed". The Israeli rules "could be easily circumvented".
- "Amalgamation is simply too important to give up" (chapter 15).
- The refocusing of firms on their core activities "is bound to become exhausted, pushing dominant capital back toward conglomeration" (chapter 15).

These sources give no rule for which group a barrier falls on, how fast it rises, or how it is worn down. They give no rates.

### What the module does each year

1. **It records what each firm has bought outside its own industry.** The merger module (module 4) publishes which firms were bought each year and by whom. The module reads that record the next year. The employees a firm bought in industries other than its own are its outside holdings. It keeps them as parts of the firm's employees.
   - A bought firm brings its employees in its own industry. If it had outside holdings itself, they pass to its buyer.
   - Sizes are taken at the start of the year of the purchase.
   - A firm that closed under the failure module was not bought, so it adds to nobody's holdings.
   - The module numbers every firm, so that it can find a buyer again a year later. A firm that was bought or closed leaves the record.
2. **It works out what raises each barrier.** Two numbers do:
   - The counter-force is the level of roadblocks plus half the level of popular resistance, and never more than 1. Both come from the resistance module (module 8). Roadblocks rise with the volume of mergers. Popular resistance says how strongly the population pushes back.
   - The exposure of a sector is the outside holdings of its firms as a part of all employees in the economy, divided by 1 per cent, and never more than 1.

   Each year the barrier of a sector rises by 0.3, times the counter-force, times the exposure.
3. **A barrier limits buying.** A top-100 firm can always buy in its own industry. What it can buy beyond depends on how open two boundaries are: one around its sector and one around the rest of the economy. The merger module multiplies both by one minus the barrier of the buyer's sector.
4. **A high barrier forces sales.** While the barrier of a sector is above 0.5, each firm in that sector that holds parts outside its line sells a quarter of each of its outside holdings every year. A sold holding below the size of the average firm stays where it is.
   - If a quarter would be smaller than the average small firm, the firm sells the whole holding.
   - A firm does not sell a holding that is itself smaller than the average small firm.
   - A firm never sells more than nine tenths of itself.

   Each sold holding becomes a new firm in the industry where it was bought. The new firm takes the seller's markup, other income, costs, price, hype and risk. So the sale changes who holds the employees and leaves total capitalization unchanged. Any top-100 firm that no barrier holds back can buy the new firm again.

   The new firm's owners pay the seller in the same year: the part of the seller's worth at the start of the year that goes with the employees sold, times 1.45 (`premium`, the premium paid in acquisitions), partly in cash out of the money owners have and partly in shares of the new firm (`stock`). The new firm takes the same part of the seller's debt, interest and working money, and the seller keeps the rest. If the seller closes in the same year, the core cancels its forced sale so that its employees, equipment and debt close once with the seller.
5. **Corporate pressure wears barriers down.** Each year a barrier falls by 5 per cent of its height times the pressure on merger boundaries (`pressure`), published by module 14 (`boundary_contest`) or, when module 9 (`envelope`) runs instead, by module 9. A barrier does not decay on its own.
6. **Forced sales are traded for openings.** The module keeps a running level of forced sales, measured as a part of the top 100's employees. Each year it keeps four fifths of last year's level and adds this year's sales. It publishes the level as the bargain. Module 14 weakens, in that proportion, what keeps the next boundary shut.
7. **It reports** the numbers listed below.

**An example.** Roadblocks are 0.4 and popular resistance is 0.2, so the counter-force is 0.4 + 0.5 × 0.2 = 0.5. The firms of one sector hold employees outside their own industries equal to 0.5 per cent of all employees, so the exposure of that sector is 0.5.

- The barrier of the sector rises by 0.3 × 0.5 × 0.5 = 0.075 in the year.
- Suppose the barrier has reached 0.6 and the top 100 press on their boundaries at 0.4. The top 100 wear it down by 0.05 × 0.6 × 0.4 = 0.012 a year.
- With the sector boundary open by 0.3, a top-100 firm in this sector can reach only 0.3 × (1 − 0.6) = 0.12 of the firms beyond its industry.
- The barrier is above 0.5. So a firm with 40,000 employees, of whom 4,000 were bought in one other industry, must sell 1,000 of them this year. They become a new firm of 1,000 employees in that industry.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `raise_rate` | 0.3 | The yearly rise of a barrier at full counter-force and full exposure | This model's own choice |
| `premium` | 0.45 | What the new owners pay above the worth of the part sold, as a part of it | The premium paid in acquisitions; module 4 gives the source |
| `full_exposure` | 0.01 | A sector's exposure is complete when the outside holdings of its top-100 firms reach this part of all employees | This model's own choice. It is loosely based on the words "antitrust thresholds" and "stranglehold over the economy". |
| `popular_part` | 0.5 | How much of popular resistance counts toward the counter-force beside roadblocks. 0 leaves roadblocks alone. | This model's own choice |
| `wear_rate` | 0.05 | The part of a barrier that the top 100 wear away in a year when the top 100 press on their boundaries as hard as they can | This model's own choice |
| `sell_above` | 0.5 | The height of a barrier above which a sector's top-100 firms must sell outside holdings | This model's own choice |
| `sell_part` | 0.25 | The part of each outside holding sold in a year of forced sale | This model's own choice |
| `bargain_rate` | 1.0 | How far module 14 weakens what keeps the next boundary shut for each unit of the running level of forced sales | This model's own choice |
| `bargain_keep` | 0.8 | The part of the running level of forced sales that carries over to the next year | This model's own choice |
| `top` | 100 | How many firms count as dominant capital | The book, chapter 14 |

One number in the code is not a setting. A firm stops selling when the next sale would take its sales past nine tenths of its employees. This is a plain limit with no source.

### What it reads from other modules and what it gives them

It reads:

- `roadblocks` and `resistance` from the resistance module (module 8)
- `pressure` from module 9 (`envelope`), or from module 14 (`boundary_contest`) when that runs instead
- `boundary_push` from module 14, in place of `pressure`
- `firms_bought` from the merger module, the record of who bought whom. With no merger module nothing is bought, and no firm has outside holdings.

It publishes eight numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `line_barrier` | The barrier of each sector | The merger module, as in step 3 |
| `barrier_bargain` | The running level of forced sales, times `bargain_rate`, and never more than 1 | Module 14 multiplies what keeps the next boundary shut by one minus this number |
| `barrier_level` | The average barrier, weighted by where the top 100's employees are | Nobody |
| `barrier_highest` | The highest barrier | Nobody |
| `barrier_lowest` | The lowest barrier among sectors that have a top-100 firm | Nobody |
| `barrier_sectors_selling` | The number of sectors under forced sale | Nobody |
| `barrier_outside_part` | The part of the top 100's employees that are outside holdings | Nobody |
| `barrier_sales` | The year's forced sales as a part of all employees | Nobody |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 6.6 per cent against 4.7 per cent
- differential capitalization in the last year 133 against 162
- firms at the end 15,185 against 38,717
- firms that close in a year 2.2 per cent against 1.6 per cent
- capitalist share of income 15.9 per cent against 12.2 per cent
- average markup 0.190 against 0.140
- markup of the top 100 0.253 against 0.230
- top 100's share of employees 69 per cent against 22 per cent
- largest 1 per cent's share of employees 71 per cent against 27 per cent
- largest 1 per cent's share of capitalization 89 per cent against 48 per cent
- depth 1.18 against 1.52
- breadth 105 against 85
- differential risk 0.95 against 0.87
- differential hype 1.01 against 1.09
- inflation 0.25 per cent a year against 0.12 per cent a year
- employees bought each year 1.18 per cent against 1.08 per cent
- years of stagflation 21 against 13
- what the government borrows of owners' income 5 per cent against 1 per cent
- openness of the national boundary 0.37 against 0.25
- popular resistance 0.24 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: average barrier 0.787; sectors under forced sale 19; forced sales 1.5 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The whole rule is this model's own.** The sources name the barriers, say that mergers generate them, and say that they were relaxed or got around. The form of every step and every number is this model's own choice.
- **Popular resistance adds to the counter-force although the book says the population is "impartial to breadth".** Breadth is the book's name for growing by adding employees, which includes mergers. The rule lets resistance count because a popular movement and the unions won the South African unbundling. Setting `popular_part` to 0 removes it.
- **One barrier covers all the top-100 firms of a sector.** The footnote speaks of banks and of holding groups.
- **A barrier does not stop outsiders from buying into a sector,** although the separation of banking from industry worked in both directions.
- **An occupying power dismantled the Zaibatsu.** The rule has no place for one.
- **The Israeli unbundling made room for foreign buyers.** The model has one country.
- **The new owners are owners as a class, not particular owners.** They put in all the money, and the new firm borrows nothing for its price.
- **A forced sale is priced like a purchase,** with the premium paid in acquisitions. No source gives the price of a forced sale.
- **Barriers arise in every sector that has a top-100 firm.** They are less specific than the title promises.
- **Barriers do not rise and then fall.** In the default run from 30,000 firms, seeds 0 to 5, the average barrier passes 0.5 in year 27 or 28. Over the last 20 years it stays between 0.79 and 0.94, and at least 17 of the 20 sectors are under forced sale in every year. The wearing down is too weak to bring a barrier down for long, so the barriers do not relax as the footnote reports.
- **What the default run shows.** From 30,000 firms, seeds 0 to 5, over 60 years:
  - Outside holdings reach 0.40 to 0.43 of the top 100's employees in year 26 to 28.
  - Forced sales then bring them down to 0.14 to 0.17 over the last 20 years.
  - Forced sales over the last 20 years are 1.0 to 1.1 per cent of all employees a year.

What should happen:

- While the sector boundary is shut, no top-100 firm holds anything outside its industry, and no barrier should appear.
- Once the boundary begins to open, outside holdings should grow. Barriers should rise in the sectors whose top-100 firms hold the most.
- A barrier should first slow the buying of those firms and then force sales.
- Forced sales should lower the top 100's part of all employees and differential capitalization.
- Fewer mergers should lead to stagflation. The book treats stagflation as what dominant capital turns to when mergers recede.
- Buyers kept inside their industries should find fewer firms to buy. So they should press harder on the boundaries and wear the barriers down.
- So a barrier should rise, stay for some decades, and fall.

---

## 26. Proletarianization

Name in the model: `proletarianization`

### What it is about

Proletarianization means turning people who live outside wage work into people who must work for a wage. This module works out how fast the working population grows. Without it, the working population grows by a fixed 1.7 per cent every year. The module keeps a count of people who live outside wage work: on the land, in households, or in other countries. Employers and government draw them in when few people are out of work. The drawing slows as fewer people are left outside wage work.

For example, half the people of a country still farm for themselves. While factories are short of workers, people leave the land for the towns. Once most have left, that source of new workers runs dry.

The book calls growth by adding employees breadth. It says that the number of people not yet drawn in is the upper limit of that growth.

### What the theory says

Chapter 14, Table 14.2, "External Breadth: Green-field Investment". Chapter 17, the passage on the 1950s and 1960s. Chapter 12, the passage on Figure 12.3. Nitzan and Bichler, "Going Global: Differential Accumulation and the Great U-turn in South Africa and Israel" (2001). Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapters 1, 2 and 3. Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), the conclusion. Bichler and Nitzan, "Dominant Capital and the New Wars" (2004).

The ceiling:

- Green-field growth, which is growth by hiring and building, "involves a net addition of employees". "Its upper ceiling is the extent of proletarianization" (chapter 14).
- It "involves the redistribution of new demand, principally generated by population growth and by proletarianization", and it is "far more sustainable, particularly as long as significant portions of the population are yet to be proletarianized" (the paper on South Africa and Israel).
- "Half of the world's population still lives pretty much outside the capitalist fold" (the 2001 paper on regimes).

Many people outside wage work is not enough:

- "Having a large rural population does not guarantee proletarianization, which can stall for cultural or religious reasons."
- In South Africa "roughly half the population is still rural and yet to be proletarianized", and the potential "is capped by lingering racial conflict, massive crime, growing corruption, and an AIDS epidemic".

What it does to dominant capital, the book's name for the largest firms and their allies in government:

- "Periods of rapid population growth and proletarianization tend to loosen the internal cohesiveness of corporate coalitions, making differential price increases both more difficult and less desirable."
- "The situation changes markedly when population growth subsides or when proletarianization runs into barriers". Then "the core groups gravitate, with a mixture of fear and greed, toward depth". Depth is the book's name for earning more for each employee, mainly by raising prices.
- Accumulation "during the nineteenth century was anchored largely in proletarianization" (the 2004 paper). So the process was strongest when the largest firms held least.

Cases:

- After 1967 in Israel there was "a growing need 'for a cheap, mobile labour force, with no social rights'", and "this was achieved by the proletarianisation of the Palestinian population". The annexation "was tantamount to a massive injection of breadth", and "by the mid-1970s, with the integration complete, growth again plummeted" (the 2002 book).
- The same book speaks of "'proletarianisation-ready' populations in and outside one's own society", and of "the controlled proletarianisation of a rapidly growing immigrant population".
- People can be drawn in a second time: "the postwar rebuilding of Europe and Japan … in some sense was equivalent to the re-proletarianization of their societies", and "the result was a powerful breadth engine" (chapter 17).

A figure to compare with: chapter 12 reports that United States population growth was 2.2 per cent a year between the Civil War and 1900, and 1.6 per cent between 1900 and the Great Depression.

These sources give no rule for how fast people are drawn in, and no rates.

### What the module does each year

1. **It keeps a count of people outside wage work.** They work for no firm, and they are not counted in the working population that firms hire from. At the start there is one such person for every person in the working population.
2. **Both groups grow by natural increase.** With the ages module on (module 45), the rate is the natural increase that module publishes: people coming of working age and from abroad, less people who retire. Without it, each grows by 1 per cent a year.
3. **It works out how strongly employers want more workers.** This number is one minus unemployment divided by 8 per cent, and never below 0. It is 1 when nobody is out of work. At 8 per cent unemployment or more, employers have enough people out of work to hire from, and draw nobody in. The setting for this level is `sufficient_reserve`.
4. **Popular resistance holds back the drawing.** Popular resistance is a number between 0 and 1 for how strongly the population pushes back. The resistance module publishes it. The part of the drawing held back is twice that number, and never more than 1.
5. **It plans how many people to draw in next year.** The plan is 2 per cent of the people outside wage work, times the number of step 3, times one minus the part held back in step 4.
6. **People leave wage work when unemployment is high.** When unemployment is above 8 per cent, the module plans for a fifth of the people out of work beyond that level to leave the working population next year. They join the people outside wage work and can be drawn in again.
7. **It sets two shared rates for next year.** `workforce_growth` is the natural increase, plus the planned drawing, minus the planned leaving, each measured as a part of the working population; the green-field and armed-forces modules read it to update the count of people in the working population. `hiring_growth` is the natural increase plus the planned drawing, without subtracting the people leaving; the sabotage, policy-rate and privatisation modules read it as the normal pace at which firms hire and regular public services grow, so unemployed people leaving the working population do not make operating firms dismiss employees or undercut prices. In the first year of a run the starting rate of 1.7 per cent still applies to both, and the module counts the people that rate adds beyond natural increase as drawn from outside wage work.
8. **Drawing people in weakens the largest firms' ability to act together.** Module 7, which chooses between buying firms and raising prices, keeps a number called cohesion for how far the top 100 firms are able to act together. This module publishes a number that module 7 multiplies into cohesion. It is 1 divided by the sum of 1 and 40 times the planned drawing, where the drawing is measured as a part of the working population. It is 1 when nobody is drawn in.
9. **It reports** the numbers listed below.

The module adds no firm and changes no firm. It acts only through `workforce_growth`, `hiring_growth` and cohesion.

**An example.** The working population is 30 million, and 30 million people live outside wage work. Unemployment is 5 per cent and popular resistance is 0.

- The number of step 3 is 1 − 5 ÷ 8 = 0.375.
- The plan is 0.02 × 0.375 × 30 million = 225,000 people, which is about 0.75 per cent of the working population.
- Next year's growth of the working population and pace of hiring are both about 1 + 0.75 = 1.75 per cent.
- The number for cohesion is about 1 ÷ (1 + 40 × 0.0075) = 0.77, so cohesion is about a quarter lower than it would otherwise be.
- If unemployment were 12 per cent, nobody would be drawn in, and 0.2 × (12 − 8) = 0.8 per cent of the working population would leave wage work: `workforce_growth` would be 1 − 0.8 = 0.2 per cent while `hiring_growth` stayed at 1 per cent.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `start_outside` | 1.0 | People outside wage work at the start, for each person in the working population | This model's own choice. It borrows the word "half" from two sentences about the world and South Africa near the year 2000. Those sentences say nothing about the country or the starting year of a run. |
| `natural_increase` | 0.010 | The yearly growth of both groups without the ages module | This model's own choice |
| `draw_rate` | 0.02 | The part of the people outside wage work drawn in during a year when nobody is out of work and nothing holds the drawing back | This model's own choice |
| `sufficient_reserve` | 0.08 | The unemployment at which employers have enough people out of work and draw nobody in | This model's own choice |
| `stall` | 2.0 | The part of the drawing held back for each unit of popular resistance | This model's own choice |
| `falls_back` | 0.2 | The part of the people out of work beyond `sufficient_reserve` who leave the working population in a year. 0 switches this off. | This model's own choice |
| `loosen` | 40.0 | How strongly the drawing lowers cohesion. 0 switches this off. | This model's own choice |
| `separate_hiring_growth` | `True` | Keep `hiring_growth` at natural increase plus drawing in (`False` couples it to `workforce_growth`, for comparisons) | This model's own choice |

### What it reads from other modules and what it gives them

It reads `unemployment`, which the core publishes, and `resistance` from the resistance module (module 8). The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping.

It sets `workforce_growth` (for the count of people in the working population) and `hiring_growth` (for the pace at which firms hire and regular public services grow), both shared through `L.shared`.

It publishes seven numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `breadth_cohesion` | The number of step 8 | Module 7 multiplies it into cohesion |
| `proletarianization_rate` | The planned drawing as a part of the working population | The organised labour module, which lets newly drawn-in people thin out organisation |
| `outside_population` | People outside wage work as a part of all people | Nobody |
| `proletarianization_drive` | The number of step 3 | Nobody |
| `proletarianization_barrier` | The part held back in step 4 | Nobody |
| `falling_back_rate` | The planned leaving of step 6 as a part of the working population | Nobody |
| `workforce_growth_made` | The growth rate it has set | Nobody |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- differential capitalization in the last year 236 against 162
- firms at the end 53,298 against 38,717
- top 100's share of employees 20 per cent against 22 per cent
- largest 1 per cent's share of capitalization 54 per cent against 48 per cent
- depth 1.69 against 1.52
- breadth 105 against 85
- differential risk 0.93 against 0.87
- differential hype 1.24 against 1.09
- inflation 0.21 per cent a year against 0.12 per cent a year
- what firms keep of owners' income 31 per cent against 25 per cent

Its own figures, averaged over the last 20 years and the six seeds: people outside wage work 35.8 per cent; growth of the working population 1.3 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply five things:**
  - The ceiling is the number of people not yet drawn in.
  - The drawing answers a need for workers.
  - It can stall.
  - It weakens the cohesion of dominant capital while it lasts.
  - Its end turns dominant capital toward raising prices.

  Every number and the form of every step are this model's own choice.
- **The form of step 3 is based only on the words "a growing need".**
- **Measuring the hold-back by popular resistance is this model's own choice.** The sources name cultural and religious reasons and racial conflict. The model has one level of popular resistance.
- **The form of step 6 is this model's own choice.** The book's case of people drawn in a second time followed a war. The rule lets high unemployment do what the war did.
- **Without the ages module, natural increase is a setting.**
- **The drawing does not weaken wages.** The sources call the drawn-in labour "cheap". The model has one wage.
- **The model leaves out how people are drawn in.** The sources describe confiscation of land, occupation and controlled immigration.
- **People outside wage work do not resist on their own account.**
- **People outside wage work buy nothing.** The "new demand" of the 2001 paper appears only as new workers.
- **The model does not tell people drawn from abroad from people drawn from the land,** because it has one country.

What should happen:

- At the start of a run unemployment is 5 per cent and the number of step 3 is a little under one half. The working population should grow by about 1.75 per cent a year, close to the fixed 1.7 per cent used without the module.
- The growth rate should then fall year by year, as people outside wage work become fewer beside the working population.
- Slower growth should mean less hiring and fewer new firms, so the top 100 should come to employ a larger part of all employees.
- During a period of stagflation the drawing should stop, because unemployment and popular resistance are both high, and some people should leave wage work.
- After that period the drawing should start again only as resistance fades.
- Cohesion should be lower early in a run, when many people are being drawn in.

---

## 27. Organised labour

Name in the model: `labour`

### What it is about

This module works out how far employees are organised in unions, how much they strike, and how strong labour is. Without it, the model uses one number for how strongly the population pushes back, called popular resistance, in two rules about wages. This module takes over those two rules. It keeps a count of how far the employees of each industry are organised, works out how much they strike, and publishes a number for the strength of labour.

For example, in one year prices rise faster than wages. Workers join unions. If jobs are easy to find, they strike, and wages catch up. If unemployment is high, they fear for their jobs and stay at work, and a large union that does not strike counts for little.

Popular resistance keeps its other jobs. It still weakens the ability of the 100 largest firms to act together, weakens their hold on their markups, and raises their risk.

### What the theory says

Chapter 16, "Workers and capitalists", "Patterns" and "The politics of inflation". Chapter 13, the passage on the workers of the bourgs. Chapter 1, the passage on the growth of large units. Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014), the sections on Figures 9, 10, 15 and 16. Bichler and Nitzan, *The Global Political Economy of Israel* (2002), chapter 3 and chapter 4, "The Histadrut Contra Workers". Nitzan and Bichler, "Going Global" (2001), section 7.3. Bichler and Nitzan, "Growing Through Sabotage" (2020), footnote 35. Jordan Brennan, "Rising Corporate Concentration, Declining Trade Union Power, and the Growing Income Gap: American Prosperity in Historical Perspective" (Levy Economics Institute, 2016). Brennan was a student of Nitzan.

What price rises do depends on the strength of labour (chapter 16):

- Inflation in the United States moved income from workers to firms for half a century. But "in Germany and France, two countries where labour is relatively strong, the impact of inflation on labour/capital redistribution has been far less clear".
- The consequences of inflation "depend on the relative power of the leading firms, capital in general and labour groups, among others; this relative power can change over time and so can the distributional outcomes".
- Under inflation the population "starts to resist and fight back" and "wants to be compensated by higher wages".

Unemployment disciplines workers (the 2014 paper):

- "Whenever unemployment rises, the rate of change of the real wage falls – and vice versa when unemployment falls". The real wage is the wage measured against prices.
- The paper speaks of "the role of rising unemployment in disciplining workers". "The threat and exercise of unemployment remains central and crucial – not only temporarily as Marx suggested, but permanently".
- A caution from the same paper: after the early 1940s the level of the real wage rose together with unemployment. So unemployment governs how fast wages move and not where they stand.

Strikes, force and large unions:

- "When they revolted (the first known strikes took place in Flanders during the thirteenth century) the retaliation – often coordinated within and between the bourgs – was usually swift and violent". The class struggle "was never merely an 'industrial dispute'" (chapter 13).
- Chapter 1 names "the growth of large units – big business, large government and organized labour" as one development. The 2020 paper lists "large labour unions" among the "large power coalitions".
- A large union is not the same thing as strong labour. Of the Israeli union federation: "attempts to boost the central power of the Histadrut were aimed not to empower workers, but to weaken them", and the federation "accepted its role as a restraining factor in the labour market" (the 2002 book).
- Newly drawn-in labour "broke the Histadrut's monopoly" (the 2002 book).
- "Strikes, uprisings, isolation, sanctions, or war" matter "through their expected impact on future profit", and are reduced to "'present value' and 'risk premia'" (the paper "Going Global").

Brennan's measurements for the United States:

- He separates "the amassment of power from the exercise of power". The part of employees who belong to unions is the first, and strike activity is the second.
- "The extent of strike activity is tightly and positively correlated with the rate of growth of hourly earnings".
- "Trade union power, manifested in union density and strike activity, progressively redistributes income".
- "In 1900, unionization was below 3 percent". Union membership reached "a historic high of 29 percent in 1954".

These sources give no rule for how organisation grows, how often organised employees strike, or how much a strike wins. They give no rates.

### What the module does each year

1. **It keeps the organised part of each industry.** This is the part of the industry's employees who are organised. At the start it is 3 per cent in every industry.
2. **It measures the grievance.** The grievance is how far the kept real wage has fallen below its recent best. The real wage is the wage divided by the average price, and with `include_transfers` on it multiplies by `L.kept_wage_share()` (`(1 + wage_earners_net + retired_net) ÷ (1 + public_pay_part)`), the share of wages kept after net taxes, transfers and household interest (Nitzan and Bichler, *The Global Political Economy of Israel*, 2002; Daveri and Tabellini, *Economic Policy*, 2000). The module compares this year's kept real wage with the best of the last 10 years. The grievance is the shortfall divided by 5 per cent, and never more than 1. It is the same in every industry, because the model has one wage and one average price.
3. **Employees organise.** The unorganised part of an industry shrinks by 5 per cent, times the grievance, times a number for the size of the firms in the industry. That number runs from 0.3 to 1 with the part of the industry held by firms that act in concert: each firm's employees times its concert, the part of its industry with which it acts (sabotage module, step 7). It is high where a body, or a few large firms, hold the industry, and low where many small firms act alone. No firm's rank enters it.
4. **Organisation wears down.** The organised part of an industry shrinks by its own size times the sum of three things:
   - a yearly loss of 3 per cent
   - the repression that module 17 (war and the armed forces) publishes
   - 5 times the part of the working population that the proletarianization module reports as newly drawn in from outside wage work

   The second and third are 0 when those modules are off.
5. **Unemployment holds back strikes.** Discipline is unemployment divided by 25 per cent, and never more than 1. Militancy, the will to strike, is the grievance times one minus discipline. The strike activity of an industry is its organised part times militancy. It is the part of the industry's employees who are on strike in the year.
6. **A union that does not strike counts for less.** An organisation that is not striking counts for half its size. In an industry wholly held by firms that act in concert it counts for a quarter. In between, the part falls in proportion. This rule models a large union that the largest firms have turned into a restraint on its own members.
7. **It works out the strength of labour.** The strength in an industry is its organised part, times the sum of two things: the part of step 6, and the rest multiplied by militancy. When militancy is 1, the strength equals the organised part. The strength in the whole economy is the average over industries, weighted by employees.
8. **Two of the basic modules (1 to 10) use the strength in place of popular resistance.**
   - The sabotage module (module 1) has a level of unemployment at which wages keep pace with prices. It uses the strength in each industry to raise that level, by 5 points at full strength.
   - The stagflation module (module 6) decides what part of each price rise wages obtain. It uses the strength in the whole economy. At full strength wages obtain the whole rise.
9. **Strikes raise the risk of the firms they hit.** The module multiplies the risk of every firm in an industry by 1 plus the strike activity of the industry. Each year it removes last year's rise before it applies this year's, so the rise lasts only as long as the strikes.
10. **It reports** the numbers listed below.

**An example.** The best real wage of the last 10 years was 0.91, and this year it is 0.88. The shortfall is 3.3 per cent, so the grievance is 0.66. In one industry firms that act in concert hold 60 per cent of the employees, weighted by concert, and 10 per cent of the employees are organised. Unemployment is 5 per cent.

- The number for the size of firms is 0.3 + 0.7 × 0.6 = 0.72.
- New organising adds 0.05 × 0.66 × 0.72 × 0.9 = 2.1 points. The yearly loss takes away 0.03 × 10 = 0.3 points. The organised part becomes 11.8 per cent.
- Discipline is 5 ÷ 25 = 0.2, so militancy is 0.66 × 0.8 = 0.53.
- Strike activity is 11.8 × 0.53 = 6.2 per cent of the industry's employees.
- An organisation here that is not striking counts for 0.5 × (1 − 0.5 × 0.6) = 0.35 of its size. The strength of labour is 0.118 × (0.35 + 0.65 × 0.53) = 0.082.
- The level of unemployment at which wages keep pace with prices rises by 5 × 0.082 = 0.4 points in this industry.
- The risk of every firm in the industry is 6.2 per cent higher while the strikes last.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `start` | 0.03 | The organised part of employees at the start. The 1950 and present starts set it from the data: 0.304 and 0.101 | Brennan 2016: "In 1900, unionization was below 3 percent" |
| `memory` | 10 | The years over which the best real wage is remembered | This model's own choice |
| `full_grievance` | 0.05 | The shortfall of the real wage below its remembered best at which the grievance reaches 1 | This model's own choice |
| `organise` | 0.05 | The part of the unorganised employees who organise in a year when the grievance is 1, in an industry wholly held by firms that act in concert | This model's own choice |
| `small_units` | 0.3 | The rate of `organise` in an industry where every firm acts alone with a tiny share, as a part of the rate above | This model's own choice |
| `fade` | 0.03 | The part of organisation lost each year when nothing else acts on it | This model's own choice |
| `dilution` | 5.0 | The part of organisation lost for each unit of the working population newly drawn in. It is used only with the proletarianization module. | This model's own choice |
| `discipline_at` | 0.25 | The unemployment at which the fear of losing a job silences strikes altogether | This model's own choice |
| `quiet_part` | 0.5 | The part of an organisation that counts toward strength when it is not striking | This model's own choice |
| `cooption` | 0.5 | The part of the strength of a union that is not striking lost in an industry wholly held by firms that act in concert. 0 switches this off. | This model's own choice |
| `strike_risk` | 1.0 | The rise in a firm's risk for each unit of the part of its industry's employees on strike. 0 switches it off. | This model's own choice |
| `include_transfers` | on | Include net taxes, transfers and household interest (`wage_earners_net`, via `L.kept_wage_share()`) in the kept real wage of step 2. Off: gross wage divided by price only. | Accounting identity for disposable real wages; Nitzan and Bichler (2002), Daveri and Tabellini (2000) |

### What it reads from other modules and what it gives them

It reads:

- `unemployment`, which the core publishes. The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping.
- `repression` from module 17 (war and the armed forces), taken as 0 when that module is off
- `proletarianization_rate` from the proletarianization module, taken as 0 when that module is off

It publishes eight numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `labour_strength_by_industry` | The strength of labour in each industry | The sabotage module, in place of popular resistance, as in step 8 |
| `labour_strength` | The strength of labour in the whole economy | The stagflation module, in place of popular resistance, as in step 8 |
| `labour_organisation` | The organised part of all employees | Nobody |
| `labour_organisation_by_industry` | The organised part of each industry's employees | The hierarchy module, which pays organised employees more |
| `labour_organisation_held` | The organised part in the industries more than half held by firms that act in concert | Nobody |
| `strike_activity` | The part of all employees on strike | Nobody |
| `labour_grievance` | The grievance of step 2 | Nobody |
| `labour_militancy` | The militancy of step 5 | Nobody |
| `real_wage` | The wage divided by the average price | Nobody |

Both modules read popular resistance as usual when this module is off.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- differential capitalization in the last year 180 against 162
- firms at the end 42,353 against 38,717
- capitalist share of income 12.5 per cent against 12.2 per cent
- average markup 0.149 against 0.140
- markup of the top 100 0.257 against 0.230
- top 100's share of employees 21 per cent against 22 per cent
- largest 1 per cent's share of employees 28 per cent against 27 per cent
- depth 1.64 against 1.52
- differential risk 0.90 against 0.87
- what firms keep of owners' income 27 per cent against 25 per cent
- popular resistance 0.20 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: organised employees 16.8 per cent; strike activity 6.2 per cent; real wage 0.757.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply six things:**
  - The outcome of price rises depends on the strength of labour.
  - The population demands higher wages when prices rise.
  - Unemployment disciplines workers.
  - Strikes meet force.
  - A large union can be turned against its members.
  - Strikes reach owners as risk.

  The form of every step is this model's own choice. So is every number except the starting 3 per cent.
- **Tying organising to the industries of the largest firms is based only on a few words about large units.**
- **Unemployment acts on strikes and not on organisation.** This follows the caution of the 2014 paper, and Brennan's report that union membership surged during the Depression.
- **Brennan's study is not by Nitzan and Bichler.** It borrows the term "countervailing power" from Galbraith, which they do not use.
- **Organised employees earn more only through the hierarchy module.** That module reads the organised part of each industry, `labour_organisation_by_industry`, and pays it 1.16 times other employees of the same rank. The extra pay moves pay between employees. It takes nothing from owners.
- **A strike costs owners no earnings.** It raises their risk only.
- **Strikes do not feed popular resistance.** The retaliation of chapter 13 comes only when module 17 (war and the armed forces) is on.
- **The rule has no laws.** Brennan reports that organisation rose and fell with particular laws.
- **The lower weight of a union that does not strike is fixed.** The largest firms do nothing to bring it about.
- **The strength of labour never came near the level at which wages keep pace with prices.** The runs do not show the case of Germany and France.
- **Its reading of repression and of newly drawn-in people has not been tested.**

What should happen:

- While mergers go on and prices are steady, the real wage should slip only slightly. The grievance should stay low, and organisation should stay near its starting level.
- When the largest firms turn to raising prices, the real wage should fall and the grievance should reach 1. Employees should organise, fastest in the industries of the largest firms.
- Unemployment should hold back strikes while it is high. Strikes should spread as hiring recovers.
- The strength of labour should then give wages a larger part of each price rise and lower markups, so the real wage should recover.
- When the real wage has recovered to its best level in the last 10 years, strikes should stop and organisation should fade slowly.
- During a wave of strikes the risk of the top 100 should rise more than the average risk, because their industries are the most organised.

---

## 28. Household debt

Name in the model: `household_debt`

### What it is about

This module lets wage earners borrow, and makes them pay interest out of their wages to the firms. Without it, wage earners keep the whole of their wages.

For example, a family's pay buys less each year because prices have risen faster than wages. It takes out a loan to keep up. From then on a part of every pay packet goes to the lender. Households borrow most when wages fall behind prices. The model produces such years by itself, when the largest firms raise prices together.

The module keeps the household debt as one running total for the whole economy. Households as a whole owe it. Firms in finance industries lend it, and the module records what households owe each of them.

### What the theory says

Chapter 9, "The capitalization of every thing" and "Human beings", with the footnote on micro-credit. Chapter 13, the passage on the separate rate of return of each instrument of credit. Chapter 16, "Workers and capitalists". Bichler and Nitzan, "New Imperialism or New Capitalism?" (2006), the section on capitalization. Tim Di Muzio and Richard H. Robbins, *Debt as Power* (2016), chapters 1, 2, 4 and 5. Sandy Brian Hager, *Public Debt, Inequality, and Power* (2016), chapters 1 and 5. Di Muzio, Robbins and Hager use the theory of Nitzan and Bichler and add to it.

A household loan is a part of the borrower's working life, owned by the lender (chapter 9):

- "Nowadays, every expected income stream is a fair candidate for capitalization." To capitalize an income is to put a present price on it.
- Workers "borrow money to buy a car, take a mortgage to purchase a home, or open a line of credit to acquire what they otherwise can't with their immediate income".
- "As borrowers, they commit themselves to repaying the principal and interest, a liability that the lending institution happily discounts as an asset."
- "Now, to settle their debt the workers need to work (or beg) for an income. In other words, they need to devote part of their life to the bank. And it is this part of the worker's life that the bank capitalizes as an asset on its balance sheet."
- A footnote adds that "these options are available only to a minority of the world's workers, although 'micro-credit' banks and similar innovations gradually extend the Bernoullian principle even to the most wretched".
- The 2006 paper says what the worth of such a loan depends on: "the value of her mortgaged home, car, and line of credit together being dependent on her expected lifetime earnings and the risk of her being laid off".
- Chapter 13 says that in the early history of credit each type of instrument had "its own 'benchmark' and 'normal rate of return'".

Nitzan and Bichler say nothing more about household debt. Di Muzio and Robbins add these points:

- Lenders gain by finding more borrowers: "one way to expand earnings is by expanding the pool of debtors. One of the major inventions here was the creation and development of the consumer and various types of consumer credit 'products'".
- Households borrow when wages fall behind: "as wages have stagnated or fallen for the majority in mature economies, there has been an increasing reliance on consumer credit to finance necessities like food, medicine, and electricity".
- Lending costs the lender nothing, because "borrowers are not borrowing money that exists when they use bank products, but money created on computer screens".
- Lending is a right held by few: "the entire commercial banking system depends on this type of exclusive right to issue credit", and banks "have what could be called an 'effective monopoly'".
- They say that "there is always more debt in the system than the ability to repay", and that lenders "can send in lawyers, judges, and police".
- They report that household debt in the rich countries rose to 130 per cent of the income that households keep after tax by 2007.

Hager says what the borrowing does to resistance:

- He writes that "access to cheap credit allows low- and middle-income Americans to maintain consumption habits in the face of decades-long wage stagnation".
- "Household debt serves as a compensatory mechanism", and widespread credit "helps to dampen resentment toward the top percentile".
- He reports that the debts of the lower half of United States households rose from 0.61 of their income in 1989 to 1.37 in 2007.

Chapter 16 says that inflation in the United States "has been associated with a systematic redistribution of income from workers to firms". The basic modules (1 to 10) produce that lag of wages behind prices, and this module measures it.

Chapter 13, "Government capitalized", says who gains from lending: of "financial 'intermediaries' such as Deutsche Bank", "The differential earnings of this group depend, among other things, on interest rate differentials and credit volumes".

US data say who the lenders are. The Federal Reserve's Financial Accounts (Z.1, release of 11 September 2026) list who holds home mortgages (table L.218) and consumer credit (table L.222). Finance firms held this part of the two together at the end of each year:

| Year | Finance firms | Government | Firms outside finance | Households and charities |
|---|---|---|---|---|
| 1955 | 0.82 | 0.03 | 0.09 | 0.07 |
| 1970 | 0.88 | 0.03 | 0.04 | 0.05 |
| 2006 | 0.96 | 0.02 | 0.01 | 0.01 |
| 2025 | 0.90 | 0.09 | 0.003 | 0.003 |

Finance firms here are banks, credit unions, insurers, pension funds, finance companies, the mortgage enterprises and pools that the government sponsors, and issuers of securities backed by loans. The government's part in 2025 is mostly student loans.

These sources give no rule for how fast households borrow, what they pay, or how lenders share the lending among themselves. They give no rates.

### What the module does each year

The wage bill is the wage times the number of people employed. The module measures most of its amounts against it.

1. **Lenders reach more wage earners.** The module keeps the part of wage earners to whom lenders offer credit. It is 10 per cent at the start. Each year the part not yet reached shrinks by 0.2 times the employees' average concert (sabotage module, `in_concert`).
2. **It measures how far the wage has fallen behind.** With `include_transfers` on, the wage that households keep is the wage times `L.kept_wage_share()` (which removes net taxes and transfers alongside last year's household interest, from `wage_earners_net`, while keeping intra-household retirement flows inside households), divided by the average price. With `include_transfers` off, it removes only last year's household interest. The module compares this year's figure with the best figure of the last 10 years. The shortfall is the part by which this year is below that best.
3. **Households borrow.** The new borrowing of the year is one half, times the part of wage earners that lenders reach, times the shortfall, times the wage bill.
4. **Households repay.** They repay one tenth of the money owed at the start of the year.
5. **Lenders charge interest.** Household loans carry twice the normal rate of return, which is 10 per cent when the normal rate is 5 per cent. The interest of the year is that rate times the money owed.
6. **The module writes off debt that households cannot pay interest on.** Interest cannot take more than 15 per cent of the wage bill. If it would, the module cancels the debt above the amount at which interest is exactly 15 per cent, records the write-off in the core on `WAGE_EARNERS` (charged to each finance holder by what it holds when `finance_holds` is on, or to owners otherwise), and stores each finance firm's loss in `"household debt lost"` so the failure module tightens that lender's corporate lending and loan spread next year. When firms lay people off, the wage bill shrinks, and this limit comes nearer.
7. **Finance firms lend, and hold the debt.** This is the setting `finance_holds`, on by default.
   - The lenders are the firms in finance industries. These are the industries whose commodity in the US input-output tables is finance or insurance, 6 per cent of them (24 of 400, 5 of 80): banks and other lenders, dealers in securities, insurance carriers, and funds and trusts.
   - Each lender's part of the year's new loans is its part of the lenders' capitalization.
   - The module then values every holding at one price, so that together the holdings come to the money owed. Repayments and write-offs fall on each holder by what it holds.
   - A lender that closes takes its loans with it, as a firm that closes takes its own debt with it (the failure module, step 8). Households no longer owe them: the money owed is what the lenders in the list hold. This is this model's own choice.
   - The module declares the debt to the core. Each year the core checks that the holdings changed by what was lent, less what was repaid and written off, and that they come to the money owed.
   - A firm that buys a lender takes over its loans, so a firm outside finance can hold some.
   - Each firm receives the interest on what households owe it, whatever its other earnings.

   With `finance_holds` off, each industry receives interest in proportion to its earnings before this interest, multiplied by a weight. The weight is 1 in an industry where every firm acts alone with a tiny share. It is 5 in an industry wholly held by firms that act in concert (each firm's employees times its concert, sabotage module, step 7), and it rises in proportion in between. Every firm of an industry receives the same proportion of its other earnings. A firm whose earnings are below 0 receives nothing.

   With the sales module keeping money stocks, household loans held by finance firms (`finance_holds` on) create bank deposits (`household_bank_lent`) and cash principal repayments extinguish them (`household_bank_repaid`), moving open banks' deposit funding in the failure module pound for pound. With `finance_holds` off, new loans are funded out of `owners_money` (capped at half of `owners_money` plus that year's household principal repayment) and repayments return cash to `owners_money`, creating no deposits.
8. **Wage earners pay and firms receive.** The module proposes one payment each year: wage earners pay the interest, and the firms receive it in the proportions of step 7. The core settles it, as the section "The record of transfers" describes. The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping. Wage earners cannot pay more than the wage bill, counting every payment asked of them. The core records what each firm receives as an income named "household interest". It is kept apart from the firm's markup and does not enter its price. Lending takes nothing from the earnings of the lenders.
9. **Borrowing lowers resistance.** Popular resistance is a number between 0 and 1 for how strongly the population pushes back. The module publishes twice the year's new borrowing, measured as a part of the wage bill. The resistance module (module 8) lowers popular resistance by the published number times its own level.
10. **It puts a price on the debt and reports.** The price of the debt is the year's interest, divided by the normal rate of return and by a risk of 1 plus the rate of unemployment. The module publishes it with the other numbers listed below.

The wage itself does not change. Because the module names wage earners as the payer, the model counts the interest once when it works out the capitalist share of income.

**An example.** The wage bill is 1,000. Lenders reach 30 per cent of wage earners, and the employees' average concert is 0.20. Households owe 100. The wage that households keep was 0.90 at its best in the last 10 years and is 0.81 this year. Unemployment is 6 per cent.

- The part reached grows by 0.2 × 0.20 × 0.70 = 0.028, to 32.8 per cent.
- The shortfall is 1 − 0.81 ÷ 0.90 = 10 per cent.
- New borrowing is 0.5 × 0.328 × 0.10 × 1,000 = 16.4.
- Households repay 10 and then owe 100 − 10 + 16.4 = 106.4.
- The interest is 10 per cent of 106.4, which is 10.64. That is 1.06 per cent of the wage bill, far below the limit of 15 per cent.
- Two finance firms are worth 3,000 and 1,000. Of the new loans of 16.4 they lend 12.3 and 4.1. Each firm's holdings are then valued so that all holdings come to 106.4. If they now hold 79.8 and 26.6, they receive 7.98 and 2.66 of the interest.
- The number of step 9 is 2 × 16.4 ÷ 1,000 = 0.033. If popular resistance is 0.30, it falls by 0.033 × 0.30 = 0.01.
- The price of the debt is 10.64 ÷ (0.05 × 1.06) = 201.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `start_reach` | 0.10 | The part of wage earners to whom lenders offer credit at the start | This model's own choice. The book says only "a minority". |
| `extend` | 0.20 | How fast the part not yet reached shrinks, for each unit of the employees' average concert | This model's own choice |
| `memory` | 10 | The years over which the best level of the wage that households keep is remembered | This model's own choice |
| `cover` | 0.5 | The part of the shortfall that households with credit make up by borrowing | This model's own choice |
| `repay` | 0.10 | The part of the money owed that is repaid each year | This model's own choice |
| `rate_multiple` | 2.0 | The rate on household loans as a multiple of the normal rate of return | This model's own choice |
| `ceiling` | 0.15 | The largest part of the wage bill that interest can take. Debt above it is written off. | A plain limit with no source |
| `finance_holds` | on | Firms in finance industries lend to households and hold the debt. Each receives the interest on what it holds. | Who lends is from US data: the Federal Reserve's Financial Accounts, tables L.218 (home mortgages) and L.222 (consumer credit). At the end of 2025 financial firms held 90 per cent of the two together: 98 per cent of home mortgages and 69 per cent of consumer credit. They include the government-sponsored enterprises and their mortgage pools, which held 64 per cent of home mortgages. The federal government held 31 per cent of consumer credit, as student loans, and the model has no such lender. In 1960 financial firms held 86 per cent of the two. Sharing the new loans by capitalization is this model's own choice. |
| `lender_weight` | 5.0 | With `finance_holds` off: the interest an industry receives for each unit of its other earnings when firms that act in concert hold all of it, as a multiple of an industry where every firm acts alone | This model's own choice |
| `placate` | 2.0 | The fall in popular resistance, as a part of its level, for each unit of new borrowing measured as a part of the wage bill. 0 switches this off. | This model's own choice |
| `layoff_risk` | 1.0 | The rise in the risk used to price the debt for each unit of unemployment. It affects only the reported price of the debt. | This model's own choice |
| `start_principal` | 0.0 | The money owed at the start, as a part of the yearly wage bill | This model's own choice |
| `top` | 100 | For the readout of the interest that the 100 largest firms receive only | The book, chapter 14 |
| `include_transfers` | on | Include net taxes and transfers (`wage_earners_net`, via `L.kept_wage_share()`) in the wage that households keep in step 2 alongside household interest. Off: household interest only. | Accounting identity for disposable household wages; Di Muzio and Robbins (*Debt as Power*, 2016), Nitzan and Bichler (*The Global Political Economy of Israel*, 2002) |

### What it reads from other modules and what it gives them

It reads:

- `unemployment`, which the core publishes, and `in_concert`, the employees' average concert, which the sabotage module publishes.
- the wage, the normal rate of return, and each firm's employees, industry, earnings, price and capitalization

It keeps, for each firm, the money that households owe it (`"household debt held"`) and the household debt written off on its book this year (`"household debt lost"`), which the failure module reads.

It publishes seventeen numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `household_debt_placation` | The number of step 9 | The resistance module (module 8) |
| `household_debt_lent` | The new loans to households in the year | The sales module, and the core's check of the books |
| `household_debt_repaid` | The principal that households repaid in the year | The sales module, and the core's check of the books |
| `household_bank_lent` | The part of `household_debt_lent` lent by finance firms, which creates bank deposits when `money_stocks` is on | The failure and sales modules |
| `household_bank_repaid` | The part of `household_debt_repaid` repaid to finance firms, which extinguishes bank deposits when `money_stocks` is on | The failure and sales modules |
| `opening_household_deposits` | Opening deposit funding (`1 - 0.113` of `start_principal` when `finance_holds` is on) | The failure and sales modules |
| `household_debt_defaulted` | The money written off in the year, from step 6 | The core's check of the books |
| `household_debt` | The price of the debt, from step 10 | Nobody |
| `household_debt_principal` | The money that households owe | The core's check of the books |
| `household_debt_pledged` | The year's interest as a part of the wage bill | Nobody |
| `household_debt_reach` | The part of wage earners that lenders reach (step 1) | Nobody |
| `household_debt_shortfall` | The shortfall of step 2 | Nobody |
| `household_debt_borrowing` | The year's new borrowing as a part of the wage bill | Nobody |
| `household_debt_written_off` | The debt cancelled in the year as a part of the wage bill | Nobody |
| `household_debt_dominant` | The part of the interest that goes to the 100 largest firms | Nobody |
| `household_debt_capital_share` | The capitalist share of income, which is the earnings of all firms as a part of all income, with the interest counted once | Nobody |
| `household_debt_markup_part` | For each industry, the part of its earnings that does not come from household interest | Nobody |

The module owns the income named "household interest". The core fills it in from the payment of step 8, and the amount is replaced every year. The resistance module reads 0 for the number of step 9 when this module is off.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- capitalist share of income 11.4 per cent against 12.2 per cent
- popular resistance 0.22 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: interest pledged from wages 0.9 per cent; household interest to the top 100 46.3 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply five things:**
  - A household loan is a part of the borrower's working life with a price put on it.
  - Lenders raise their earnings by finding more borrowers.
  - Households borrow when wages fall behind.
  - The borrowing dampens resentment.
  - The worth of the loan depends on the risk of lay-off.

  The form of every step and every number are this model's own choice.
- **Lenders do not choose.** Each finance firm lends households by its capitalization. No lender decides for itself how much to lend, to whom, or when to stop.
- **The government lends households nothing.** In US data it held 0.09 of household debt in 2025, mostly student loans.
- **Finance firms do not lend the government what households pay them.** The core lets a firm pay this year only out of its earnings without this year's transfers, and household interest is a transfer. So finance firms hold a smaller part of the public debt than of all capitalization. Hager finds that finance firms held 0.98 of what US firms held of the public debt in 2000 to 2010.
- **Households stop borrowing 10 years after a fall in the wage,** even if the wage never recovers. The module measures the shortfall against the best level of the last 10 years.
- **Di Muzio and Robbins are not Nitzan and Bichler.** Their account of money created as bank debt (*Debt as Power*, 2016) is a CasP extension outside the 2009 book; with the sales module keeping money stocks, bank loans to households create deposits and cash repayments extinguish them, while without the sales module lending and repayment change only what households owe and what lenders hold.
- **The core checks household debt against this module's published flows and checks money against bank deposit creation.** The module works out the new principal from the year's lending, repayment and write-offs, and scales the holdings to it; with `money_stocks` on, the core also checks that total money changed only by bank deposits created less bank deposits repaid.
- **Interest does not enter prices and does not force growth.** Di Muzio and Robbins hold that it does both.
- **Nobody trades the debt.** It has no price apart from the published one.
- **Debt does not discipline workers.** The organised labour module does not read how much wage earners owe.
- **The model does not tell mortgages, student loans and card debt apart.**
- **A newly founded firm receives no interest until the following year.**
- **The debt stays far below the levels the sources report.** Di Muzio, Robbins and Hager report debts above one year's income. In the default run (seed 0) the money owed is 0.09 of a year's wages over the last 20 years, and at most 0.13.
- **The limit of 15 per cent has never been reached.** No run wrote off any debt, so step 6 is untested.
- **Who receives the interest, in default runs.** These runs had every module, from 30,000 firms (seeds 0 to 5) and from 300,000 firms (seeds 0 and 1), over the last 20 of 60 years.
  - Finance firms hold 0.94 to 0.97 of household debt. The rest passed to firms outside finance that bought lenders.
  - Finance firms receive 0.11 to 0.12 of all firms' earnings from 30,000 firms, and 0.10 from 300,000. With `finance_holds` off they receive 0.04 to 0.06.
  - The top 100 receive 0.16 to 0.57 of the interest. With `finance_holds` off they receive 0.57 to 0.68.
  - Finance firms hold 0.04 to 0.07 of firms' holdings of the public debt, about as much as with `finance_holds` off. Hager finds 0.98 for US finance firms in 2000 to 2010.
  - Unemployment over the last 20 years is 4.8 to 5.0 per cent, as with `finance_holds` off. Differential capitalization at year 60 is 227 to 282, against 232 to 309 with it off.

What should happen:

- While mergers go on and prices are steady, wages should slip only slightly against prices, and the debt should stay very small.
- Lenders should reach more wage earners as the 100 largest firms come to employ more people.
- When the largest firms turn to raising prices, the wage that households keep should fall and households should borrow. Interest should take a growing part of the wage bill for as long as that period of stagflation lasts.
- The capitalist share of income should then be higher than without the module. The interest should go to the lenders, and most of it to the largest of them.
- The borrowing should hold popular resistance down, so wages should recover more slowly and the period should last longer.
- After the period, households should repay the debt over about 10 years, and the largest firms should give back their gain from interest.
- The limit of step 6 should be reached only in a long period of stagflation with high unemployment.

---

## 29. Hierarchy inside the firm

Name in the model: `hierarchy`

### What it is about

The model knows how many employees each firm has. It says nothing about who gives orders to whom inside a firm. This module works out a chain of command for every firm from its number of employees, and a rate of pay for each rank of that chain. A larger firm has more ranks, and each rank is paid more than the one below, so a larger firm pays more on average. Each firm pays its employees that average. The module then reports how unequal pay is, and how much more large firms pay than small ones.

Think of a workshop of five people and a corporation of 100,000. The workshop has an owner and four workers. The corporation has shop-floor workers, supervisors, managers, directors and a chief executive, and each layer is paid more than the one below. The larger the firm, the more layers it has, and the higher the pay at the top.

Each firm's pay is part of its cost, so it is in its price. It does not change the firm's earnings. Wage earners receive it with the wage. With `own_pay` off, every firm pays the one wage, the module only measures, and every other figure of a run is the same with the module on or off.

### What the theory says

Blair Fix, "A Hierarchy Model of Income Distribution" (Working Papers on Capital as Power, 2018), sections 2 to 5 and appendices A, B, D and E. Blair Fix, "Hierarchy and the Power-Law Income Distribution Tail" (2018), which prints the same equations. The book, chapter 14, the passage that follows equation 4. Nitzan and Bichler use the word "hierarchy" often and give no rule for pay inside a corporation. Fix supplies one, and he builds on their theory by name.

The book explains why it measures a corporation by its employees (chapter 14):

- "Ever since they first emerged in the power civilizations of the ancient river deltas, hierarchical organizations have been measured by 'head', or capita."
- "The number of 'heads' under one's immediate command – relative to the number of heads commanded by others – is indicative of one's immediate power."

Fix ties pay to command:

- "Building on Nitzan and Bichler's capital as power hypothesis, I propose that capitalist income is derived from power – hierarchical power. By owning firms, capitalists earn the legal right to helm firm hierarchies. From this position of power, capitalists can partition firm income streams as they see fit."
- "I propose that one's power within a social hierarchy is proportional to the number of subordinates under one's control."

His model of a firm is based on three assumptions, taken from studies of the payrolls of a few real firms:

- "Firms are hierarchically structured, with a span of control that increases exponentially with hierarchical level." The span of control is the number of people in one rank divided by the number in the rank above.
- "The ratio of mean pay between adjacent hierarchical levels increases exponentially with hierarchical level."
- Pay inside one rank is spread in the same way in every rank.

Fix writes these as equations. This file counts ranks from the bottom, so rank 1 is the lowest. The span of control between rank h − 1 and rank h is a number a times the exponential of a number b times h. The average pay of rank h is the average pay of rank h − 1 times a number r to the power h. The top rank is the last rank that holds at least one person.

Fix says what kind of model this is: "The hierarchy model is not built on micro principles. It is not dynamic, and it is not agent based." "It is essentially an extrapolation."

He reports what it finds:

- He finds that "the tail of the distribution is almost completely determined by hierarchy", and that "without large, hierarchically organized firms, there would be no power law distribution of top incomes". A power law here means that the number of people with a given income falls off as a fixed power of the income. That power is called the exponent, and a smaller exponent means that more people have very high incomes.
- The pay of chief executives in the United States rose after 1980 together with the part of income going to the best paid one per cent and with the part of income paid as dividends. Fix reproduces this by raising the number r.

Both papers print the equations. Neither prints the values of a, b or r that Fix fitted. The values are drawn in charts.

In Fix's model each firm's average pay is the pay of its bottom rank times the average of its ranks' multiples (his equation 24). His table of settings says the pay of the bottom rank "sets the base level income of the firm, which determines firm average pay", and that it is "specific to each firm". He draws it at random for each firm, from a distribution fitted to listed US firms, and not by size. So in his model a larger firm pays more on average only because it has more ranks.

How a firm's pay enters its price comes from the book. Chapter 12, "The markup and the target rate of return", reports that firms "started by calculating what they considered to be 'normal' unit cost", and "they tacked onto this cost a 'conventional' markup". A firm's own pay is part of its unit cost, so the markup is added to it.

The book gives no rule for pay between firms. Chapter 8, "Reducing skilled to unskilled labour", notes how far it differs: "a Pfizer chemist earning $150,000 a year" against "an Intel assembly-line worker whose wage is only $10,000".

The book says a firm's earnings depend on its employees' organisation. Chapter 14, "Government capitalized", says DaimlerChrysler's differential earnings "depend on the relative strength of DaimlerChrysler's labour unions". Jordan Brennan's study of US unions (2016), which uses the book's account of inflation, finds that "labor unions are progressively redistributive – they redistribute income from capital to labor and from the upper to the lower income brackets". The size of the gain to members comes from Farber, Herbst, Kuziemko and Naidu (2021). Over 1936 to 2016, they find, "the premium remains somewhere between ten and twenty log points over a nine-decade period that saw density ... both increase and then decrease".

Firms of the same size also differ in pay according to what each firm earns per employee. David Card, Ana Rute Cardoso, Joerg Heining and Patrick Kline, "Firms and Labor Market Inequality: Evidence and Some Theory" (*Journal of Labor Economics*, 2018), survey matched worker-firm studies of rent sharing. Across studies that control for who the employees are, the elasticity of wages with respect to value added per worker lies between 0.05 and 0.10 (a 10 per cent rise in value added per worker raises pay by 0.5 to 1.0 per cent), with a flat floor at the zero-surplus threshold where a firm has no positive surplus to share (Card, Cardoso and Kline 2016). No study splits this elasticity by whether employees are organised.

### What the module does each year

1. **It works out the ranks of each firm.** The span of control between rank h − 1 and rank h is 1.2 times the exponential of 0.125 times h. So rank 2 holds the people of rank 1 divided by 1.54, rank 3 holds the people of rank 2 divided by 1.75, and the steps widen toward the top. Each count is rounded down to a whole number. The top rank is the last rank that holds at least one person. The same two numbers apply to every firm.
2. **It fits the ranks to the firm's employees.** The model gives the total employees of a firm and not the size of its bottom rank. The module works out the total for a long list of bottom ranks and reads the bottom rank back from the total, as Fix does. The bottom rank then takes whoever is left after the higher ranks are counted, so the ranks add up to the firm's employees exactly. A firm with fewer than one employee has one rank.
3. **It sets the pay of each rank.** The average pay of rank h is the average pay of rank h − 1 times 1.1 to the power h. Rank 2 is paid 1.21 times rank 1, and rank 3 is paid 1.33 times rank 2.
4. **It sets each firm's own pay.** Each firm's bottom rank varies by the organisation of its industry (step 5), its value added per employee (step 5a) and any industry agreement on pay (`industry_pay_factor`), and the overall level is set each year so that all employees of all firms average the wage. In the default run from 30,000 firms, a firm of 1 employee pays about 0.65 of the wage, a firm of 100 pays about 0.94, a firm of 1,000 pays about 1.01 and a firm of 100,000 pays about 1.07. The difference from the wage is a cost marked as pay (`own pay`). It is in the firm's price, the markup is added to it, and wage earners receive it with the wage. The module sets it at the start of each year from the firm's employees and earnings then. A new firm pays the wage until the next year. With `own_pay` off, the module reads the one wage as the average pay of every firm, and sets the pay of the bottom rank of each firm so that the pay of all its ranks adds up to the firm's employees times the wage.
5. **It pays organised employees more.** The organised labour module (module 27) publishes the part of each industry's employees who are organised. In every rank of a firm, that part is paid 1.16 times the rest of the rank, which is a premium of 0.15 in logarithms. So a firm whose industry has half its employees organised pays 1.08 times a firm of the same size whose industry has none. The premium is part of the firm's own pay in step 4, and the pay of the bottom rank is set with it, so all employees of firms still average the wage. Organised employees gain against other employees, not against owners. The organised labour module acts against owners through the markup. Without that module, or with `union_premium` at 0, this step does nothing.
5a. **It raises a firm's bottom-rank pay with its value added per employee.** Each firm's bottom-rank pay multiplies by `(1 + max(e, 0) / wage) ** earnings_link` (`earnings_link` = 0.075), where `wage + max(e, 0)` is the firm's value added per employee above the zero-surplus floor. For example, if the wage is 1.00 and one firm earns 0.32 per employee (value added 1.32) while another of the same size earns 0.20 (value added 1.20, 10 per cent higher in the first), the first firm pays `1.10 ** 0.075 = 1.0072` times the second (0.72 per cent more across every rank). A firm making an operating loss sits at the zero-surplus floor of 1 rather than cutting wages toward nothing. All employees of firms still average the wage. With `earnings_link` at 0, this step does nothing.
6. **It measures the top rank.** The pay of the top rank divided by the wage is the ratio that Fix calls the CEO pay ratio. The hierarchical power of the top rank is the employees of the firm divided by the number of people in the top rank.
7. **It measures income from ownership by rank, as Fix proposes.** The hierarchical power of a rank is one plus the number of people in the ranks below it, for each person in the rank. Fix finds that the part of a chief executive's income that comes from ownership is 0.05 times the logarithm of their hierarchical power. The module applies this to every rank. It counts a rank's pay as the part of income that does not come from ownership. This is a readout only: nobody is paid by it, and owners stay one party.
8. **It reports** seventeen numbers, listed below. They are measured at the start of the year.

**An example.** A firm has 100 employees. The rule gives it six ranks, with 44, 28, 16, 8, 3 and 1 people from the bottom up. Each rank is paid a multiple of the bottom rank: 1, 1.21, 1.61, 2.36, 3.80 and 6.73. The average of these multiples over the 100 people is 1.41. If all employees of firms average 1.49 times the pay of the bottom rank, as in year 60 of the default run, this firm pays 1.41 ÷ 1.49 = 0.95 of the wage on average. Its bottom rank is paid 0.67 of the wage, and the one person at the top 4.5 times the wage, with a hierarchical power of 100.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `span_a` | 1.2 | The number a in the span of control | This model's own choice. Fix prints no value. 1.2 is the middle of the range on the axis of his Figure 29, which runs from 0.8 to 1.6. |
| `span_b` | 0.125 | The number b, which sets how fast the span of control widens toward the top | This model's own choice. It is the middle of the range on the axis of the same chart, which runs from 0.075 to 0.175. |
| `pay_scaling` | 1.1 | The number r, which sets how fast pay rises from rank to rank | This model's own choice. Fix gives every firm its own value, and his charts draw it between 1.0 and 1.3. |
| `tail` | 0.01 | The part of employees counted as the best paid | Fix uses the best paid one per cent |
| `largest_firm` | 10,000,000,000 | The largest number of employees that the list of step 2 covers | A limit of the arithmetic, with no source |
| `grid` | 4,000 | The number of entries in that list | A limit of the arithmetic, with no source |
| `top` | 100 | How many firms count as dominant capital, which is the book's name for the largest firms | The book, chapter 14 |
| `own_pay` | on | Each firm pays its employees the average pay of its ranks (step 4). Off: every firm pays the wage. | Fix's equation 24, with the bottom rank paid the same in every firm, which is this model's own choice |
| `large` | 500 | The smallest firm counted as large in the readout of the pay gap | The size classes of the Census Bureau's Statistics of US Businesses |
| `small` | 20 | Firms below this many employees count as small in that readout | The same tables |
| `union_premium` | 0.15 | How much more organised employees are paid than others of the same rank, in logarithms (step 5). 0 switches it off. | Farber, Herbst, Kuziemko and Naidu, "Unions and Inequality over the Twentieth Century" (Quarterly Journal of Economics, 2021): from household surveys of 1936 to 2016, "the premium remains somewhere between ten and twenty log points". The premium there is the gap in income between union households and similar households without a union member. 0.15 is the middle of that range. Applying it to every rank, the top ranks included, is this model's own choice. |
| `earnings_link` | 0.075 | Elasticity of a firm's bottom-rank pay with respect to its value added per employee, `wage + max(e, 0)` (step 5a). 0 switches it off. | Card, Cardoso, Heining and Kline, "Firms and Labor Market Inequality: Evidence and Some Theory" (*Journal of Labor Economics*, 2018): studies that allow for who the employees are find an elasticity of wages to value added per worker of 0.05 to 0.10, with a flat floor at zero surplus (Card, Cardoso and Kline 2016). 0.075 is the middle of that range. Applying it uniformly across ranks is this model's own choice. |
| `gradient_slope` | 0.05 | The part of income from ownership for each unit of the logarithm of hierarchical power (step 7). A readout only. | Fix (2018), equation 3, "Kfrac = 0.05 ln(P)", fitted to the part of pay that about 40,000 US chief executives received as stock options, 1992 to 2015 |

### What it reads from other modules and what it gives them

It reads `labour_organisation_by_industry` from the organised labour module, when that module runs. It also reads each firm's employees, industry and capitalization.

It owns the cost component `own pay`. Other modules read it through each firm's price and the wage bill.

It publishes seventeen numbers. Nobody reads any of them.

| Name in the code | What it is |
|---|---|
| `hierarchy_ranks_average` | The number of ranks in the firm of the average employee |
| `hierarchy_ranks_dominant` | The average number of ranks in the 100 largest firms |
| `hierarchy_ranks_most` | The number of ranks in the firm that has the most |
| `hierarchy_top_pay_median` | The pay of the top rank in the middle firm, as a multiple of the wage |
| `hierarchy_top_pay_99` | The same for the firm that stands above 99 per cent of firms |
| `hierarchy_top_pay_dominant` | The average pay of the top rank in the 100 largest firms |
| `hierarchy_top_pay_highest` | The highest pay of the top rank in any firm |
| `hierarchy_power_dominant` | The average hierarchical power of the top rank in the 100 largest firms |
| `hierarchy_top_percent_share` | The part of all pay that goes to the best paid one per cent of employees |
| `hierarchy_top_percent_held` | The part of the best paid one per cent who work in the 100 largest firms |
| `hierarchy_gini` | The Gini index of pay among all employees. It is 0 when everyone is paid the same and close to 1 when one person receives nearly everything. |
| `hierarchy_tail_exponent` | The exponent of a power law fitted to the pay of the best paid one per cent, with Fix's estimator |
| `hierarchy_pay_large_small` | Average pay in firms of 500 or more employees divided by average pay in firms of fewer than 20. It is 0 if either group is empty. The scorecard sets it beside US data (test "Pay in large firms against small"). |
| `hierarchy_pay_dominant` | Average pay in the 100 largest firms divided by the average pay of all employees of firms |
| `hierarchy_base_pay_gini` | The Gini index of the pay of the bottom rank between firms, each firm counted once |
| `hierarchy_ownership_share` | The part of employees' income that comes from ownership, by step 7 |
| `hierarchy_ownership_top_percent` | The same part for the best paid one per cent of employees |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- differential capitalization in the last year 138 against 162
- firms at the end 34,207 against 38,717
- firms that close in a year 2.2 per cent against 1.6 per cent
- breadth 75 against 85

Its own figures, averaged over the last 20 years and the six seeds: top pay in the top 100 102; pay in large firms against small 1.25; Gini index of pay 0.252.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The form of the rule is Fix's, and none of its numbers is a figure he prints.** The two numbers for the span of control are readings of a chart. The value of r is picked from the range his charts draw.
- **Every firm has the same r, and bottom-rank pay omits skill sorting.** Fix gives every firm its own value of r and its own pay in the bottom rank, each drawn from a distribution fitted to listed US firms. The module draws neither. Both are fitted to what firms paid, which is an outcome, and a random draw would give it no cause. Firms here differ in pay by size, by the organised part of their industry and by value added per employee (`earnings_link` = 0.075), without worker sorting by occupation or skill across industries and firms. Pay in the bottom rank therefore still differs far less between firms than in Fix's listed firms: its Gini index between firms is 0.022 to 0.030 over the last 20 years of the default run (0.019 to 0.023 at 100,000 firms, including first-year entrants still at the starting wage), against "roughly 0.35" in Fix's listed-firm sample (which he notes is too low for all firms).
- **Agreements between firms on pay have a slot that no module yet fills.** `agreed_pay` reads `industry_pay_factor` by industry when published, and defaults to 1.
- **Large firms pay somewhat less more than small ones than in US data.** In the default run from 30,000 firms, firms of 500 or more employees pay 1.35 to 1.37 times what firms of fewer than 20 pay over the last 20 years (1.35 to 1.37 at 100,000 firms). In the Census Bureau's Statistics of US Businesses, annual payroll per employee in such firms was 1.43 times that in small firms in 2017 and 1.49 times in 2021. Part of the US gap comes from differences in skill and industry composition between large and small firms, which the model does not separate.
- **Pay does not always rise with size.** Because each rank holds a whole number of people, a firm of 20 pays 0.82 of the wage and a firm of 10 pays 0.85. The steps are Fix's.
- **The pay of the top ranks counts as pay.** Fix and the theory treat much of it as income from ownership. The model counts it in the wage bill, because the national accounts that its capitalist share is set beside count executives' pay as compensation of employees.
- **Lenders lend more to firms that pay more.** The failure module lends against a firm's sales, and a firm's sales include its pay. So a small firm borrows less than if it paid the wage, and a large firm more. Small and new firms then fail less often. In the default run from 30,000 firms (seeds 0 to 5), 0.2 to 0.7 per cent of firms close in a year over the last 20 years, against 0.5 to 1.5 per cent with every firm paying the wage. Firms under five years old owe 0.36 to 0.54 of a year's sales, against 0.43 to 0.61. Of the new firms, 91 per cent are still there after five years (seed 0), against 81 per cent. Both move away from US data.
- **The bottom rank takes the remainder.** This rule has no source. It is needed because a firm's employees in the model are not a whole number.
- **The model counts the 100 largest firms as dominant capital.** Fix uses the 350 largest firms.
- **Pay does not differ inside a rank.** Fix's third assumption is left out, so the top of the distribution of pay is a set of steps, and the fitted exponent is rougher than his.
- **The number r is fixed.** The module therefore cannot show what Fix reports: top pay rising together with the capitalist share of income, which is the earnings of all firms as a part of all income. A rule that tied r to the markup would be a rule Fix does not give. In trial runs the first period of stagflation raised the capitalist share from 11 to 29 per cent and left every measure of pay nearly unchanged. A period of stagflation is a run of years in which the 100 largest firms raise prices together while hiring is cut.
- **Owners' income is not handed to the top ranks.** Step 7 measures Fix's proposal and pays nothing by it. By that measure, 0.088 of employees' income would come from ownership over the last 20 years of the default run, and 0.28 of the income of the best paid one per cent. The owners in the model receive 0.13 of all income.
- **Government agencies and businesses that are not corporations are not in the list of firms.** Their hierarchies are not counted.
- **Nothing responds to the pay of the top rank.** Popular resistance, the model's number for how strongly the population pushes back, does not read these numbers.
- **What own pay changes in the default run.** From 30,000 firms (seeds 0 to 5), unemployment over the last 20 years is 4.8 to 4.9 per cent, against 4.6 to 4.9 with every firm paying the wage. The worst year is 6.3 to 6.5 per cent, against 6.4 to 7.3. After 60 years 55,000 to 61,000 firms are left, against 51,000 to 59,000, and differential capitalization is 329 to 367, against 302 to 331. The 100 largest firms pay 1.06 times the average pay. From 300,000 firms, unemployment is 4.6 per cent for both seeds, against 4.6 and 4.5.
- **What the pay of organised employees changes.** In the default run the organised part of all employees is 0.16 to 0.19 over the last 20 years. In year 60 of seed 0, firms in the most organised tenth of industries pay 1.00 of the wage, and firms in the least organised tenth 0.97. Firms of 500 or more employees pay 1.26 to 1.27 times what small firms pay, against 1.25 without the premium, and the 100 largest firms pay 1.08 times the average, against 1.06. Unemployment over the last 20 years is 4.8 to 4.9 per cent from 30,000 firms, as without it, and 4.7 and 4.6 per cent from 300,000 firms.

What should happen: in a run from firms of similar size, at the start the pay of the top rank should be a modest multiple of the wage everywhere, and the best paid one per cent should receive only a few times what their number would suggest. As mergers build large firms, the largest firms should gain ranks, and the pay of their top rank should rise in jumps, because each added rank multiplies it. The best paid one per cent should come to be found mostly inside the 100 largest firms, and the fitted exponent should fall. A period of stagflation should leave the measures almost unchanged, because it changes markups and not the number of employees of the large firms.

---

## 30. The shaping of wants

Name in the model: `wants`

### What it is about

Firms spend money to shape what buyers want: advertising, sales promotion and the restyling of goods. In this module the spending buys no earnings by itself. It buys a hold on buyers, and a hold counts only against the holds of the other sellers in the same industry.

Think of two soft drinks that cost the same to make. One has been advertised for decades and the other is new. Buyers ask for the first by name, so its maker can charge more, and its sales are steadier from year to year. If both makers advertised equally, neither would gain, and buyers would pay for both campaigns in the price.

The module moves earnings between the firms of one industry. It lowers the risk of the firms that hold more buyers than their size suggests. It adds each industry's spending to that industry's prices.

### What the theory says

Chapter 9, "Human beings", the passage on the consumer and its footnote. Chapter 12, "Strategic sabotage", "The markup and the target rate of return" and "The differential underpinnings of universal sabotage". Chapter 7, "Financial intermediation, advertising and insurance". Chapter 11, "The degree of confidence". Bichler and Nitzan, "Dominant Capital and the New Wars" (2004). Bichler and Nitzan, "Growing Through Sabotage" (2020). David Troy Cochrane, "Differentiating Diamonds: Transforming Knowledge and the Accumulation of De Beers" (Working Papers on Capital as Power, 2017). James McMahon, "Is Hollywood a Risky Business? A Political Economic Analysis of Risk and Creativity" (2018).

Shaping wants makes buyers predictable, and that is what owners pay for (chapter 9):

- Capitalism shapes what people want and, more than that, "makes these 'preferences' sufficiently predictable for capitalists to translate them into expected profit discountable to present value".
- It is "this shaping – i.e. the very creation of a predictable 'representative' consumer" that "gets capitalized". To capitalize something is to put a present price on the income expected from it.
- The same passage gives the only figures. "Capitalists worldwide are estimated to spend up to $600 billion annually just to remind us of these options. If we assume a 15 per cent markup on these advertising expenditures, we get $90 billion of net profit. This sum represents roughly 5 per cent of global net corporate income". Ninety billion dollars is 5 per cent of 1,800 billion dollars. The spending of 600 billion dollars is therefore one third of net corporate income.
- The estimate leaves out "sales promoting expenditures buried in the 'cost of production'".

Advertising is one of the means by which one owner gains at the cost of others:

- Chapter 12 speaks of "the imperative of restricted access: for the profits of one owner (or a coalition of owners) to beat the average, others must be prevented from accessing the same earnings". The means "include direct limitations, such as predatory pricing, formal and informal collusion, advertising and exclusive contracts". "For the benefiting owner, the differential gain accrues because the necessary industrial limitation is borne by other owners" (chapter 12). The book calls such limitation strategic sabotage: business earns by holding industry back.
- Advertising, "like every social activity", is "invariably differential" (chapter 7). Differential means measured against others and not in absolute amounts.
- The large capitalists "try to tame volatility" and are "risk shapers" (chapter 11).
- The differential profit of General Motors "depends on a sophisticated propaganda war which creates wants and shapes desires" (the 2004 paper).

Two studies by others apply the theory:

- Cochrane: "In order to beat the average, capitalists engage in a struggle of differentiation. Advertising is part of that process." The response that a seller hopes for "is a differential purchase. In other words, sellers wish for buyers to choose their product rather than another."
- He reports that the profit of De Beers fell against the average until its national campaign of 1939 and rose against it for three decades afterwards. He calls advertising "an important, but uncertain, piece" of that reversal.
- McMahon reports that the large film studios lowered their risk after 1980 "both absolutely and differentially, relative to dominant capital". He puts this down to making the behaviour of audiences "more predictable", and he says that the studios depend on "the habitual return of audiences".

These sources give no rule for how much any firm spends, for what the spending does to a markup, or for how long its effect lasts. They give no rate except the one third.

### What the module does each year

The module keeps two numbers for every firm. The outlay part is the part of its earnings that the firm spends on shaping wants. The hold is the firm's standing with the buyers of its industry.

1. **Each firm sets its outlay.** The usual outlay part is one third of earnings, and every firm starts there. A firm whose markup stands below the average markup of its industry raises its outlay part by 10 per cent of itself in that year. One twentieth of any part above one third lapses each year. The part is never below one third and never above one half.
2. **A large campaign counts for more.** The weight of a firm's campaign is its outlay in money raised to the power 1.25. An outlay of 100 has a weight of 316. Ten outlays of 10 have a weight of 178 together. A firm's part of the summed weights of its industry is its part of the year's persuasion.
3. **A hold is built and lost over years.** Each year a firm's hold moves one fifth of the way toward its part of the year's persuasion. A firm that exists at the start has the hold that its outlay supports. A newly founded firm starts with no hold. A firm that buys another keeps its own hold and does not receive the hold of the firm it buys.
4. **The module measures each firm's lead.** The lead is the firm's part of all the holds in its industry, divided by its part of the industry's employees, minus one. A firm with a lead above zero holds more of the buyers than of the capacity. The leads of an industry, weighted by employees, add up to zero. The rule counts no lead above 1.
5. **A lead earns a premium.** The module works out by how much each firm's markup should be multiplied, as a fraction: a fraction of 0.07 multiplies it by about 1.07. The fraction is 0.2 times the lead, less the amount by which the firm's outlay part exceeds the average outlay part of its industry. A firm that spends more than its industry does on average pays the excess from its own earnings. The module then scales the premiums of an industry so that the industry earns what it did. What it gives to some firms it takes from the other firms of the same industry, and each firm loses at most a part of its own markup, as in the price leaders module.
6. **The premium is recorded as a part of the markup that the module owns.** This part is named "wants premium", and the module sets it afresh every year. A premium therefore ends in the year the lead is lost. The premium is one of three parts of a markup that are holds on the same buyers. The other two are the size premium of the price leaders module and the protection premium of the protections module. By default only the largest of the three counts in a firm's markup. "How markup components combine" explains this.
7. **The industry's outlay goes into its prices.** The module owns a cost named "outlay on wants". Each year it sets that cost, for every firm of an industry, to the industry's average outlay part times the industry's markup. This is the industry's outlay for each employee, counted in wages. The core is the part of the code in `core.py` that keeps the list of firms and does the bookkeeping. It adds this cost to the wage and the markup when it works out the price. Buyers pay for their own persuasion. The money goes to the firms that sell persuasion, which are firms of the model like any others, and the module tells the core so.
8. **Held buyers are predictable buyers.** Each year a firm with a lead above zero loses a part of the amount by which its risk stands above 1. The part is 0.1 times the lead. A firm without a lead gets no relief.
9. **It reports** five numbers, listed below.

When every firm of an industry has a hold in proportion to its size, every lead is zero. All the outlay of the industry then yields nothing but its cost in the price.

**An example.** The wage is 1. An industry has a markup of 0.10 and an average outlay part of 0.35. One firm has 10 per cent of the industry's employees and 13 per cent of its holds. It spends 0.34 of its earnings. Its risk is 2.

- Its lead is 0.13 ÷ 0.10 − 1 = 0.3.
- Its markup should be multiplied by about 1 + 0.2 × 0.3 − (0.34 − 0.35) = 1.07. Suppose the other firms of the industry balance this, so that nothing is scaled.
- Its wants premium is 1.07, and its markup is 0.107.
- The outlay on wants is 0.35 × 0.10 = 0.035 for each employee of every firm in the industry.
- The firm's price is 1 + 0.035 + 0.107 = 1.142. A firm of the same industry with no premium charges 1.135.
- Its risk falls from 2 to 1 + 1 × (1 − 0.1 × 0.3) = 1.97.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `customary` | 1/3 | The usual outlay as a part of earnings | Worked out for this model from chapter 9, which prints no such ratio. The book's "up to $600 billion" of spending and its "roughly 5 per cent" imply net corporate income of about 1,800 billion. The book calls these sums "tentative". An upper estimate for the world in one year is used here as the usual level of every firm, so this is a plain setting. |
| `ceiling` | 0.5 | The largest part of its earnings that a firm will spend | A plain limit with no source |
| `step` | 0.10 | The rise in a firm's outlay part, as a proportion of itself, in a year when its markup trails its industry's | This model's own choice |
| `ease` | 0.05 | The part of the outlay above the usual level that lapses each year | This model's own choice |
| `reach` | 1.25 | The power to which an outlay is raised to give the weight of a campaign | This model's own choice |
| `build` | 0.2 | The part of the way a hold moves each year toward the firm's part of the year's persuasion | This model's own choice |
| `tilt` | 0.2 | The difference from the industry's markup, as a fraction of it, for each unit of lead | This model's own choice |
| `most_lead` | 1.0 | The largest lead the rule counts | A plain limit with no source |
| `steady` | 0.1 | The part of a firm's risk above 1 that is removed each year for each unit of lead | This model's own choice |
| `fade` | 1.0 | The part of the way a firm's premium moves each year toward the premium of step 5. The value 1 is the rule. A value below 1 makes a premium fade over years after a lead is lost, and is meant for comparisons only. | This model's own choice. No source gives a rate. |
| `top` | 100 | How many firms count as dominant capital, which is the book's name for the largest firms | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads no number that another module publishes. It reads each firm's employees, industry, earnings, markup, risk and capitalization.

It owns two named entries of each firm: the markup part "wants premium" and the cost "outlay on wants".

It publishes five numbers. Nobody reads any of them.

| Name in the code | What it is |
|---|---|
| `wants_outlay_part` | The outlay of all firms as a part of all earnings |
| `wants_outlay_small` | The same for the firms outside the 100 largest |
| `wants_lead` | The average lead of the 100 largest firms |
| `wants_premium` | The average fraction of step 5 in the 100 largest firms |
| `wants_risk_relief` | The year's fall in the risk of the 100 largest firms from step 8 |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 4.3 per cent against 4.7 per cent
- differential capitalization in the last year 214 against 162
- firms at the end 48,439 against 38,717
- firms that close in a year 0.8 per cent against 1.6 per cent
- average markup 0.147 against 0.140
- markup of the top 100 0.250 against 0.230
- top 100's share of employees 21 per cent against 22 per cent
- breadth 101 against 85
- differential risk 0.83 against 0.87
- employees bought each year 1.04 per cent against 1.08 per cent
- what firms keep of owners' income 27 per cent against 25 per cent
- what the government borrows of owners' income 4 per cent against 1 per cent

Its own figures, averaged over the last 20 years and the six seeds: outlay on wants 42.1 per cent; lead of the top 100 on buyers 0.0512.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply five things.** Wants are shaped. The shaping is differential. It makes buyers predictable. Predictability is capitalized. The limitation is borne by other owners. The form of every step and every number is this model's own.
- **All the gain of the large firms comes from one number with no source.** The power of 1.25 in step 2 is the only reason why a large firm gains a lead from the same outlay part as a small firm. No passage states it. In a trial run with the power set to 1, the 100 largest firms had a lead below zero and a markup 5 to 7 per cent below their neighbours.
- **The rule that a trailing firm spends more is this model's own choice.** It applies the book's phrase "not to maximize but to exceed" to this one tool.
- **The whole average outlay passes into the price.** No source says how much does.
- **The sellers of persuasion are not told apart.** Buyers pay the outlay in the price, and firms that sell persuasion receive it as sales. Chapter 9 reckons "a 15 per cent markup on these advertising expenditures". The model does not say which firms these are, so the 5 per cent of corporate income that the book ascribes to them does not appear as theirs. With the sales module on, the outlay is counted as goods that firms buy from firms.
- **The general effect is left out.** Chapter 9 describes a whole population made predictable for all sellers. The rule lets the gains cancel when all firms do the same.
- **A firm's markup is not made steadier from year to year.** Step 8 lowers risk in its place.
- **A hold does not bar entry.** A new firm is founded as usual and then earns less than its neighbours for a few years.
- **A hold cannot be bought together with the firm that built it.** A firm that grows fast by buying therefore has a smaller lead than its size suggests.
- **Fear is not in the rule.** Chapter 9 names it as the second path beside the promise of pleasure.
- **Popular resistance does not respond to the shaping of wants.** Popular resistance is the model's number for how strongly the population pushes back.
- **A protected firm pays for a hold that adds nothing to its markup.** With the protections module on, only the larger of a firm's wants premium and protection premium counts. In a run of 60 years from 300,000 firms, the 100 largest firms had an average wants premium of 1.17 and an average protection premium of 1.37 in the year labelled 1920, and such a firm still spent the same part of its earnings on wants. With the two premiums multiplied, differential capitalization in 1920 was 2,021 against 1,793. Differential capitalization is the average capitalization of the 100 largest firms divided by the average of all firms.
- **Whether a premium should end at once or fade has no source.** With `fade` at 0.3 in runs of 60 years from 300,000 firms, differential capitalization in the year labelled 1920 was 1,673 against 1,704, and from 1930 on the two runs could not be told apart. A hold already moves only one fifth of the way each year, so a second slowness adds little.
- **The outlay raises the price level from the first year.** The average price starts at 1.133 where it starts at 1.100 without the module. In a run of 60 years from 300,000 firms the outlay averaged between 0.033 and 0.161 of the wage.
- **The price leaders module also sets differences in markup by size inside an industry.** How the two rules overlap has not been studied.

What should happen: in a run from firms of similar size, every lead should be near zero at the start, and the module should do almost nothing. In every industry about half the firms trail in any year, so the outlay should creep above one third everywhere and prices should rise a little, with no gain to anyone. As mergers build large firms, the large firms should gain a lead over their small neighbours, because a large campaign counts for more. Their markup should then stand above the markup of their industry. The small firms of the same industries should earn less, trail, and spend more. The earnings per employee of the top 100 against the average should be higher than without the module, and their risk should be a little lower. The capitalist share of income and unemployment should hardly change, because the module only moves earnings between the firms of one industry. Where the largest firms come to be most of an industry, their lead should shrink toward zero, because they are then the average of that industry.

---

## 31. Eruptions that change the rules

Name in the model: `eruptions`

### What it is about

Without this module the model keeps one number for how strongly the population pushes back, called popular resistance. That resistance works inside the rules: it wins wages, loosens the hold of the largest firms on prices, and raises their risk. This module adds the other kind of resistance, which for a short time puts the rules themselves out of force.

Think of a general strike or a revolution. For a few years nobody can be sure that prices will hold, that orders will be obeyed, or that a share in a company will still be worth anything. Then the old order returns.

The module keeps one number, the level of the eruption, between 0 and 1. It is 0 in ordinary years. While it is above 0, four rules of other modules are switched off in proportion, and every firm's risk is higher. The module invents no new rule. What people build while the rules are off is outside the model.

### What the theory says

Bichler and Nitzan, "Growing Through Sabotage" (2020), sections 8.1 and 11.1 with footnote 33. The book, chapter 1, "The capitalist creorder and humane society"; chapter 11, "The degree of confidence"; chapter 17, the last page before the postscript and the postscript. Bichler and Nitzan, "Systemic Fear, Modern Finance and the Future of Capitalism" (2010), the sections on systemic fear and on the future of capitalism.

There are two kinds of resistance (the 2020 paper):

- Resistance "takes two forms: power-replacing and power-negating. The two forms can coexist in actual struggles, but they are clearly distinct conceptually."
- The first kind "is internal to the power struggle itself". Governments, corporations, labour unions and other organisations "constantly contest each other's power".
- The second kind "is external to the power struggle proper. It originates not from a quest for power, but from its very negation – namely, the desire to undo hierarchy altogether in favour of autonomy and cooperation. This latter drive is often latent, buried under the dead weight of hierarchical power, but it is always there".
- "Most of the time, this quest for autonomy is latent and largely invisible. But occasionally it erupts, usually unpredictably, to stir society, if only for a brief historical moment, toward greater creativity, cooperation and self-rule." A footnote lists such eruptions, from the English Civil War and the French Revolution to May 1968 and the Arab Spring.
- After such a shift "the ever-present Machiavellian force is likely to kick back", so hierarchy returns.

The order depends on the confidence of the rulers (the book):

- The patterns of accumulation "show the conviction of the rulers that they are in command – and that those whom they command cannot resist. This conviction, though, is never certain. Confronted with sufficient opposition, whether explicit or implicit, it can crumble. And when it does crumble, the result is to shatter the 'determinism' of the rulers, the patterns of their differential accumulation and, possibly, the entire state of capital that defines their rule" (chapter 17). Differential accumulation is the book's name for growing faster than the average.
- The postscript to chapter 17 says that "power is confidence in obedience". It goes on: "In modern capitalism, this certainty is manifested in the ability of capitalists to control and systematize the upward movement of prices."
- The risk that owners attach to a firm expresses, inversely, "the degree of confidence capitalists have in their own predictions" (chapter 11).

The 2010 paper describes the loss of confidence:

- "When the ruling class is no longer certain of its ability to govern, it becomes indecisive; indecision inhibits ruthlessness; lack of ruthlessness fuels opposition; and effective opposition is the other side of disintegrating rule."
- Under the surface, "redistribution requires greater sabotage and larger doses of force, and as social stress builds up, the stage is set for the crucial inversion".
- Of the 1930s: "the rulers were no longer confident in the obedience of the ruled", and "the very institution of capitalization was put into question, so even if future earnings could somehow be predicted, it didn't seem certain that future ownership claims on these earnings could be priced and transacted".

The book also warns against any rule of this kind (chapter 1). The book uses the word creorder for a society seen as an order that is always being made and remade, and it sets the humane society against the capitalist one:

- The humane society "exists mostly as an unknown potential". "Occasionally, though, it erupts, often without warning, to challenge and sometimes threaten the institutions of capitalist power. These eruptions – and their consequences – do not follow a pre-set pattern. They cannot be systematically theorized."
- The language of capitalist power "can never anticipate when and how they will erupt".

These sources give no rule and no rate, and they say that there can be none.

### What the module does each year

1. **It counts the years of strain.** Each year in which popular resistance stands at or above 0.4 adds one to a count. A year below 0.4 puts the count back to zero.
2. **An eruption may begin.** In each year without an eruption, the chance that one begins is 10 per cent times the count. The module decides by a random draw from its own supply of random numbers. Lasting resistance therefore makes an eruption likely, and the year in which it comes is not fixed in advance.
3. **The eruption runs its course.** The level stands at 1 for three years. After that it loses half of itself each year, and it is put to zero when it falls below 0.05. No new eruption can begin while one lasts. The count of step 1 starts again from zero afterwards.
4. **Four rules of other modules are switched off in proportion to the level.**
   - The sabotage module (module 1) holds the markup of an industry toward a high target where the 100 largest firms are strong. During an eruption it loses that hold, and those industries drift toward the normal markup like any other.
   - The stagflation module (module 6) makes the 100 largest firms raise prices together while hiring is cut. A run of such years is called a period of stagflation. During an eruption the strength of this falls, and at level 1 it stops.
   - The merger module (module 4) lets each large firm seek other firms to buy. During an eruption each buyer seeks less, and at level 1 nobody buys a firm. The second country and cross-border ownership modules stop their buying in the same way.
   - The resistance module (module 8) lets the repression that the armed forces module (module 17) publishes wear resistance down. During an eruption repression wears down less, and at level 1 nothing.
5. **Every firm's risk rises.** The risk of every firm is multiplied by 1 plus one half of the level. Each year the module removes last year's rise before it applies this year's, so the rise lasts only as long as the eruption. Every firm is treated alike, so all capitalization falls and differential capitalization is nearly unchanged. Differential capitalization is the average capitalization of the 100 largest firms divided by the average of all firms.
6. **It reports** the level, the count of years and the number of eruptions so far. It also publishes the level under the name `systemic_fear`, which the hype and risk shaping modules read.

When the eruption fades, the old rules return exactly as they were.

**An example.** Popular resistance has stood above 0.4 for three years in a row. The chance of an eruption this year is 3 × 10 = 30 per cent. Suppose the draw starts one. The level is 1 this year and for the next two years. It is then 0.5, 0.25, 0.125 and 0.0625 in the four years that follow, and 0 in the year after, so the eruption lasts seven years in all. In the three full years the risk of every firm is 1.5 times what it would be, so every firm's capitalization is a third lower. No firm is bought, prices are not raised together, and repression has no effect. In the fourth year the level is 0.5: risk is 1.25 times what it would be, each buyer seeks half of what it otherwise would, and the largest firms have half their usual hold on markups.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `threshold` | 0.4 | The level of popular resistance that counts as very high | This model's own choice. In the basic set of modules 1 to 10, popular resistance peaks between 0.4 and 0.5 in an ordinary period of stagflation, so a higher figure would give no eruption in a run of 60 years. |
| `chance` | 0.1 | The yearly chance of an eruption for each year in a row at or above the threshold | This model's own choice |
| `lasts` | 3 | The years an eruption stands at full strength | This model's own choice. The 2020 paper says only "a brief historical moment". |
| `restore` | 0.5 | The part of the level that is lost each year after that | This model's own choice |
| `least` | 0.05 | A level below this is put to zero | A plain limit with no source |
| `frees_markups` | 1.0 | The part of the largest firms' hold on markups that a full eruption removes | This model's own choice |
| `stops_price_rises` | 1.0 | The part of concerted price rises that a full eruption stops | This model's own choice |
| `stops_buying` | 1.0 | The part of the buying of firms that a full eruption stops | This model's own choice |
| `stays_force` | 1.0 | The part of repression that a full eruption stops | This model's own choice |
| `fear_risk` | 0.5 | The rise in every firm's risk at a full eruption | This model's own choice |

### What it reads from other modules and what it gives them

It reads `resistance`, the level of popular resistance, from the resistance module (module 8).

It publishes eight numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `eruption_frees_markups` | The level times the setting `frees_markups` | The sabotage module (module 1) |
| `eruption_stops_price_rises` | The level times the setting `stops_price_rises` | The stagflation module (module 6) |
| `eruption_stops_buying` | The level times the setting `stops_buying` | The merger module (module 4), and the second country and cross-border ownership modules |
| `eruption_stays_force` | The level times the setting `stays_force` | The resistance module (module 8). It matters only when the armed forces module is on. |
| `systemic_fear` | The level | The hype and risk shaping modules |
| `eruption` | The level | Nobody |
| `eruption_strain` | The count of years of step 1 | Nobody |
| `eruption_count` | The number of eruptions so far | Nobody |

Every module that reads one of these numbers reads 0 when this module is off.

### What it changes in the default run

Leaving it out gives the same run in every seed. An eruption needs popular resistance of 0.4 (`threshold`), and resistance never passes 0.23 in these runs.

Its own figures, averaged over the last 20 years and the six seeds: eruptions so far 0.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply five things.** Resistance that negates power is distinct from resistance inside the rules. It erupts occasionally and briefly. Sufficient opposition can make the confidence of the rulers crumble. The patterns of accumulation are then shattered. Hierarchy tends to return. The form of every step and every number is this model's own.
- **The rule goes against the letter of the book.** The book says that eruptions "cannot be systematically theorized". A rule that makes an eruption likely after some years of high resistance does theorize them. The rule keeps the timing open by a random draw, and it is based on the other passages, which speak of "sufficient opposition" and of stress that "builds up".
- **One number measures two things.** The module measures the hidden drive toward autonomy by the same number that measures resistance inside the rules. The 2020 paper calls the two "clearly distinct conceptually". The model holds only one level of popular resistance.
- **Stopping the buying of firms is based on one sentence.** The book says that the population is "impartial to breadth", which is growth by adding employees. The rule still stops mergers, because of the 2010 paper's sentence about ownership that could not be "priced and transacted".
- **Nothing lasting changes.** The module closes no boundary and breaks up no firm. An eruption cannot end the rule of capital, although the book says that it possibly can. The old rules return unchanged, where the 2020 paper expects the returning hierarchy to stand higher than before.
- **An eruption cannot be put down by force** before it has run its course.
- **The fear of an eruption does not act on the rulers** before one begins.
- **Systemic fear is not measured.** Bichler and Nitzan measure it by the way owners price shares. This module only sets the number equal to the level of the eruption.
- **The old rules returned into the same conditions.** Popular resistance stayed above 0.85 through that second eruption, because unemployment was still high, and the largest firms were raising prices together again five years later.
- **The stop to repression has never been exercised.** In the default run popular resistance never passes 0.23 in 60 years, so no eruption occurs.

What should happen: while popular resistance is low, the level should be zero and every figure should be the same as without the module. An eruption should come some years into a period of stagflation, because a period is what raises popular resistance. The period should then stop at once, prices should stop rising, hiring should recover, and wages should gain on prices. Mergers should stop for the same years, so the top 100 should employ a smaller part of all employees afterwards. The markups of the industries of the largest firms should fall toward the normal level, so differential capitalization should fall. That is what the book means by the shattering of the patterns of differential accumulation. All capitalization should fall by about a third while the eruption is at full strength. Popular resistance should fade after the eruption, because the inflation and the unemployment that fed it are gone. When the rules return, module 7 should find that mergers have been low, and it might turn the largest firms toward price rises again. That would be the return of hierarchy that the 2020 paper describes.

---

## 32. Energy capture and hierarchy

Name in the model: `energy`

### What it is about

The model counts everything in money. This module keeps a second count, in units of energy, of how much energy the society uses in a year. It divides that energy into two flows. One goes to keeping the chain of command in place: managers, armies, and the work of holding down resistance. The other is everything else, which people live on.

Think of two countries that burn the same amount of fuel. In one, a large part runs offices that supervise other offices, an army and a police force. In the other, most of it heats homes and grows food. The paper this module follows says that the second country's people are better off, and that the first country's rulers have more power.

Energy enters no price, no markup, no earnings and no capitalization. The count touches the rest of the model in one place only. When the energy that people live on falls, popular resistance rises. Popular resistance is the model's number, between 0 and 1, for how strongly the population pushes back.

### What the theory says

Bichler and Nitzan, "Growing Through Sabotage: Energizing Hierarchical Power" (2020), sections 1.1, 3.1, 8, 9, 10, 11 and 12, with footnote 32 and Table 2. Blair Fix, "Energy and Institution Size" (PLoS ONE, 2017), sections 2 and 4 and appendices H and I. Blair Fix, "Putting Power Back Into Growth Theory" (Review of Capital as Power, 2015), the section "Hierarchy and Growth". The book of 2009 has no account of energy.

The 2020 paper starts from a count of energy and not of money. It divides the energy that a society converts in a year by the number of people, and calls the result energy capture per head. It measures energy in gigajoules per head per year. A gigajoule is one billion joules, roughly the energy in 30 litres of petrol.

The two flows:

- "Our starting point in modelling the relationship between energy conversion and hierarchy formation is to split the total energy captured/converted by society into two distinct flows: (1) hierarchical energy that serves to impose, sustain and augment hierarchical power, and (2) livelihood energy that provides for subsistence and wellbeing."
- The paper writes the part of all energy that goes to hierarchy as H.

Why hierarchy uses energy:

- "Since the exertion of hierarchical power against opposition necessitates strategic sabotage, and because sabotage requires energy to be carried out, hierarchical structures, regardless of their specific purpose, consume energy. Everything else being the same, the more hierarchical the institution or organization, the greater the energy needed simply to erect and sustain it." Strategic sabotage is the book's name for the way power is exercised by holding others back.
- The activities it lists are "standing armies, organized religion, education and conditioning, a legal system, various bureaucracies, police forces, ongoing propaganda".
- The paper adds that "greater resistance tends to require more energy to sustain any given level of hierarchy", and that this energy is "over and above that consumed by the higher strata of the hierarchies".

The two flows are judged differently. The population judges livelihood energy by its amount, "more joules". The rulers judge hierarchical energy by its share, "a greater decimal share of total energy".

The paper names four paths that a society can follow:

- It is expanding when the share H and livelihood energy per head both rise.
- It is in crisis when H rises and livelihood energy falls.
- It is in decline when both fall.
- It is democratizing when H falls and livelihood energy rises.

On the passage into crisis: "as long as livelihood energy per capita is rising (Trajectory A), most subjects remain busy with their daily lives, paying little or no attention to expanding power, rising hierarchy and growing sabotage", but "when livelihood energy actually drops (Trajectory B1), the clash between wellbeing and hierarchical power comes to the fore".

The paper gives no way to measure either flow. It says that the split "is bound to be coloured by our political, ideological and theoretical disposition", that different observers will place the same society at different points, and that only the paths can be agreed on. It calls its own framework "too rudimentary to allow further analysis". It also explains why it does not make one unit the measure of everything. Of utility and of labour time it says that "the very idea that a conflictual society can be understood with a single universal measure is an invitation for trouble". This is why energy sets no price in the model.

Fix supplies measurements, across countries and across a century of the United States:

- "As energy use per capita increases: 1. The small firm employment share declines; 2. The large firm employment share increases; 3. The mean firm size increases; 4. The government employment share increases."
- He prints one formula, in a caption of his appendix: "The formula is Epc = 14.3 L^1.02, where Epc is energy per capita and L is mean firm size." Energy is in gigajoules per head per year.
- The sectors of United States industry lie on the same line, with energy measured for each worker, and they "extend (by two orders of magnitude) the trends found at the national level".
- The 2020 paper sums up his finding: "larger organizations are able to capture (and also tend to consume) more energy per capita than smaller ones".

Fix also gives a simple picture of a firm:

- "All firms are 'ideal' hierarchies with a single span of control." The span of control is the number of people in one rank divided by the number in the rank above.
- "All individuals in and above the third hierarchical level are considered 'managers'."
- The managers' part of a firm then rises with its size and approaches one divided by the square of the span.

Fix and the authors disagree about the reason for the link. Fix holds that large hierarchies are needed to capture more energy. The authors hold that hierarchy is sought for its own sake and is limited by the energy that can be had: "the size and height of hierarchical institutions are capped by their ability to capture energy".

### What the module does each year

In the steps below, "per head" means for each member of the working population, employed or not.

1. **It works out the energy of each firm.** The energy that one employee converts in a year is 14.3 gigajoules times the number of employees of the employee's firm raised to the power 1.02. The energy of a firm is that figure times its employees. A firm with more than 3,000 employees converts for each employee what a firm of 3,000 converts. The energy of the society is the sum over all firms. A person without work converts no energy in this count.
2. **It works out the managers' part of each firm.** Every firm is treated as a chain of command in which each rank holds 2.5 times the people of the rank above. The people in the third rank from the bottom and above are managers. Their part of the firm's employees follows from Fix's equations. It is zero in a firm of fewer than six employees, which is too small to have three ranks. It is 15 per cent in a firm of 100 and approaches 16 per cent in a very large firm.
3. **The managers' part of a firm's energy is hierarchical energy.**
4. **Resistance raises it.** The hierarchical energy of step 3 is multiplied by one plus the level of popular resistance. At full resistance a hierarchy needs twice the energy.
5. **Military jobs are added.** If the armed forces module (module 17) is on, the energy converted in military jobs is hierarchical energy too. A military job is counted as converting what the average employee converts. The part that steps 3 and 4 already counted is not counted twice.
6. **It works out the two flows.** Hierarchical energy is the sum of steps 3 to 5. Livelihood energy is all energy less hierarchical energy. The share H is hierarchical energy divided by all energy.
7. **It names the path.** The module compares the share H, livelihood energy per head and all energy per head with their values five years earlier. It names the path with the four names of the paper. Crisis has two forms: "tentative crisis" when all energy per head has risen and "full crisis" when it has fallen. Democratizing has the same two forms.
8. **A fall in livelihood energy feeds resistance.** When livelihood energy per head falls from one year to the next, the module publishes one half of the fall, as a fraction. The resistance module (module 8) adds that number to the year's rise in popular resistance.
9. **It reports** ten numbers, listed below. They are measured at the start of the year.

**An example.** A firm has 100 employees, and popular resistance stands at 0.3.

- Each employee converts 14.3 × 100^1.02 = 14.3 × 109.6 = 1,568 gigajoules a year. The firm converts 156,800.
- The firm has five ranks, and its managers are 15.1 per cent of its employees.
- Its hierarchical energy is 156,800 × 0.151 × 1.3 = 30,800 gigajoules, which is 19.7 per cent of its energy.
- In a firm of 3,000 or more, each employee converts 14.3 × 3,000^1.02 = 50,350 gigajoules.
- If livelihood energy per head falls by 10 per cent in one year, popular resistance rises by a further 0.05.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `coefficient` | 14.3 | Gigajoules for each employee in a year, in a firm of one | Fix 2017, the caption that prints "Epc = 14.3 L^1.02". Fix fitted the formula to the average size of firms in whole countries. The model applies it to each single firm, so it does not mean here what it means in the source, and it is a plain setting. |
| `exponent` | 1.02 | The power of the firm's size in the same formula | The same caption, with the same reservation |
| `largest_size` | 3,000 | The largest number of employees to which the formula is applied | A plain limit. It is this model's reading of Fix's statement that sector data reach two orders of magnitude beyond national data, and not a printed figure. |
| `span` | 2.5 | The people in one rank divided by the people in the rank above | This model's own choice. It is the middle of the 2 to 3 that Fix uses in his appendix. He prints no fitted value. |
| `managers_from` | 3 | The rank, counted from the bottom, from which people count as managers | Fix 2017: "in and above the third hierarchical level" |
| `containment` | 1.0 | The extra energy that a hierarchy needs at full popular resistance, as a multiple of what it needs with none | This model's own choice |
| `window` | 5 | The years over which the path is judged | This model's own choice |
| `grievance` | 0.5 | The rise in popular resistance for each unit of yearly fall in livelihood energy per head. With 0 the module only measures, and every other figure of a run is unchanged. | This model's own choice |
| `top` | 100 | How many firms count as dominant capital, which is the book's name for the largest firms | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `resistance`, the level of popular resistance, from the resistance module (module 8)
- `force_jobs`, the military jobs as a part of the working population, from the armed forces module, taken as 0 when that module is off
- each firm's employees and capitalization, and the size of the working population

It publishes ten numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `energy_grievance` | The number of step 8 | The resistance module (module 8) |
| `energy_total_joules` | All energy converted in the year, in joules | Nobody |
| `energy_per_head` | All energy, in gigajoules per head | Nobody |
| `energy_hierarchy_per_head` | Hierarchical energy, in gigajoules per head | Nobody |
| `energy_livelihood_per_head` | Livelihood energy, in gigajoules per head | Nobody |
| `energy_hierarchy_share` | The share H | Nobody |
| `energy_dominant_share` | The part of all energy that is converted inside the 100 largest firms | Nobody |
| `energy_dominant_hierarchy` | The part of all hierarchical energy that is used inside them | Nobody |
| `energy_trajectory` | The name of the path | Nobody |
| `energy_trajectory_code` | The same as a number: 0 not yet known, 1 expanding, 2 tentative crisis, 3 full crisis, 4 decline, 5 democratizing with more energy, 6 democratizing with less energy | Nobody |

The resistance module reads 0 for the grievance when this module is off.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- popular resistance 0.14 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: energy per head 16,207; hierarchical energy share 18.9 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply the frame and one formula.** They give the two flows, the share H, the four paths, the statement that command and the holding down of resistance use energy, Fix's printed formula, and his picture of a firm. Everything that turns these into numbers for single firms is this model's own.
- **Fix's formula is used for something he did not fit it to.** He estimated it on the average size of firms in whole countries. Two closer uses were tried. Applied to the average firm of the whole model, the formula made energy per head fall by more than half in sixty years, because the model founds many small firms and the average firm shrinks. Applied to the average firm of each industry, it made energy per head rise twentyfold without a limit on size, and it made energy fall whenever small firms were founded.
- **The level of energy is far too high and depends on a limit with no source.** In the default run energy per head is about 16,000 gigajoules over the last 20 years, about fifty times the US level of about 300. The self-employed and the businesses that are not corporations are not in the list of firms, so the firms are far larger than the firms in Fix's data.
- **Counting the managers' part of a firm's energy as hierarchical energy is this model's own choice.** Fix uses the managers' part of employment as a sign of hierarchy and does not turn it into energy.
- **The share H follows popular resistance and little else.** The managers' part is nearly the same for every firm above a few dozen employees. In the default run the share is 0.19 over the last 20 years.
- **The rule takes one observer's view.** The paper says that no view of what counts as hierarchical energy is the objective one.
- **The limit that the authors stress is not built.** Nothing holds a merger back for want of energy, because the sources give no rule for how much energy can be had. The opposite effect, in which too much hierarchy lowers the energy captured, appears only through unemployment.
- **Much of hierarchy is absent.** The list of firms holds no government agencies, so the government employment that Fix measures is missing, and so are the churches, schools, courts and police that the paper lists. The hierarchies that the paper places outside formal organisations, in markets and networks, are not counted.
- **Propaganda is not counted.** The module on the shaping of wants holds a money outlay for it. Turning money into joules would need a price of energy.
- **The energy lost in conversion is not kept apart.**
- **The rulers do not respond to the share H,** although the paper says that the share is what they judge by.
- **The name "democratizing" is given to years in which resistance only faded.** Nothing in the model has become more democratic in those years.
- **The grievance repeats in part what unemployment already adds to popular resistance.**

What should happen: during a merger wave, energy per head should rise, because the same employees sit in larger firms. The share H should hardly move during the wave, because firms of a hundred employees already have nearly the full managers' part. The 100 largest firms should come to convert most of the energy. The path should be named expanding. In a period of stagflation, unemployment should lower the energy captured, popular resistance should raise the energy that hierarchy needs, and the share H should rise while livelihood energy per head falls. The path should then be named a crisis, and the grievance of step 8 should add to popular resistance. When resistance fades after the period, the share H should fall and livelihood energy should recover. With the armed forces module on, military hiring should keep energy per head rising through a period, so that the path stays expanding while the share H rises further.

---

## 33. Externalisation

Name in the model: `externalisation`

### What it is about

What a firm does has consequences that somebody has to bear: injury at work, a fouled river, a changed climate. This module calls such a consequence a burden. A burden is on the books when the firm pays for it. It is off the books when somebody else bears it without payment. To externalise is to move a burden off the books. The module keeps a record of the burdens that are off the books, with the firm that moved each one and who bears it.

Think of a factory that tips its waste into a river. The factory saves the cost of treating the waste, and the town downstream pays with its health. If the town is weak, this can go on for years. If the town organises, or a court rules, or the dam of sludge finally bursts, the cost comes back to the factory.

A firm earns more while a burden is off its books. It earns less, and its owners trust it less, when the burden returns.

### What the theory says

DT Cochrane, "From Colonialism to Climate Change: The Power to Externalize" (2017). DT Cochrane, "Disobedient Things: The Deepwater Horizon Oil Spill and Accounting for Disaster" (*Valuation Studies*, 2020). Jeffrey Monaghan and DT Cochrane, "Fight to Win! Tools for Confronting Capital" (2012). The book, chapter 9 on climate change and discounting, chapter 12 on unemployment, chapter 13 under "Absorptiveness", and chapter 16 under "Cost cutting" and "Input prices". Cochrane works with the theory of Nitzan and Bichler. The book itself has no account of externalisation.

The 2017 source is a talk. Only its one-page abstract exists as text, and it is the whole of the written source:

> "The history of capitalism is a history of externalization. While benefits were tallied, costs were routinely excluded from accounts. In this presentation I examine the history of externalization as a power process. A history of brutality and destruction marketed as innovation and efficiency, externalization has been the shadowy counterpart to accumulation. From colonialism to climate change, I will describe how negative effects of economic activity are systematically imposed on vulnerable communities via the interconnected processes of production and accounting. Finally, I will consider how externalities have made their way back onto the books through uprisings, court rulings and environmental disasters."

The abstract makes four statements. Costs are kept out of the accounts. Keeping them out is an exercise of power. The costs fall on those who are least able to refuse them. The costs can come back by three routes.

Cochrane's paper on the oil spill of 2010 shows one return in detail:

- The costs of the disaster "would reduce expected earnings and could increase the risk to earnings".
- BP's capitalization, measured against the share index, fell until it was "just over half its pre-disaster value".
- The company then recovered "about 20 percent of its relative pre-disaster value" within twenty days.

The chapter by Monaghan and Cochrane describes a return by campaign:

- Nike "sought to boost earnings by pushing down costs". "It was hardly unique in this." But "its high profile led anti-sweatshop activists to focus their attention" on it.
- The company had gained on the largest firms by 13.5 per cent a year, and it then lost 28 per cent a year for three years.

The book says three things that bear on the subject:

- Owners watch "whether environmental policies raise the effective penalty for polluters". "Any regular effect on profit is instantly discounted into present value" (chapter 13).
- Capitalists "contribute to climate change, while on the other they cheerfully discount the boom in the doom" (chapter 9). The chapter shows that damage a hundred years away is worth almost nothing today at an ordinary rate of return.
- Cutting costs "helps dominant capital meet the average, not beat it", because "the benefits quickly tend to spill over to other firms" (chapter 16). Dominant capital is the book's name for the largest firms.

These sources give no rule for how much is moved off the books, onto whom, or how fast it returns. The fall of BP is their only figure.

### What the module does each year

The module measures a burden as a yearly amount for each employee of the firm, counted in wages. A burden of 0.01 costs its bearers one per cent of the wage for each of the firm's employees every year, and it adds the same amount to the firm's earnings.

1. **There are three bearers.** The first is the firm's own employees. The second is the communities around the firm, which means everybody else alive now. The third is later years, which means the people who will bear a consequence after it has built up.
2. **Each bearer has a weakness between 0 and 1.** Popular resistance is the model's number, between 0 and 1, for how strongly the population pushes back. The weakness of communities is one minus that number. The weakness of employees is the same number times unemployment divided by 10 per cent, and never more than the weakness of communities. The weakness of later years is always 1, because nobody speaks for them.
3. **Each firm has a power to move burdens.** It is the firm's concert, from 0 to 1: the part of its industry with which it acts, through a body that presses the state or alone (sabotage module, step 7). Every firm has 30 per cent of the full power whatever its concert. The other 70 per cent is in proportion to its concert. The sources say that burdens are "systematically imposed on vulnerable communities" as a power process (Cochrane, 2017) and give no measure of which firms can impose them; using concert is this model's own choice, because what a firm may leave off its books depends on what the state tolerates, and firms press the state through their bodies. No firm moves more because of its worth or its rank.
4. **Each firm moves burdens off its books.** Each year a firm adds to the burden on each bearer 0.15 per cent of the wage for each employee, times the weakness of the bearer, times the firm's power, times the room left under a limit. The limit is 1.5 per cent of the wage for each bearer. A firm that already has 1.2 per cent on one bearer has a fifth of the room left.
5. **Burdens on people return through resistance.** Each year a part of a firm's burdens on employees and on communities returns to its books. The part is 20 per cent times the level of popular resistance for a firm with no power beyond the 30 per cent that all have, and twice that for a firm with full power. This step represents uprisings, court rulings and campaigns, which pick out the prominent.
6. **Burdens on later years return through disasters.** The burden on later years builds up, year by year, into a stock for each firm. The stock is counted in years of the wage for each employee. Each year each firm has a chance of a disaster equal to 5 per cent times its stock, and never more than 5 per cent. The module decides by a random draw from its own supply of random numbers. A disaster puts the firm's whole burden on later years back on its books, multiplies its risk by 1.8, and empties its stock. The emptied stock falls on the communities in that year.
7. **The firm's earnings follow its burdens, and wage earners pay for two of the three.** For each employee, the firm gains the wage times the burdens it has off its books. The gain from burdens on employees and on communities is paid by wage earners, in money and in the same year: they meet the cost that the firm did not. The module proposes it as a payment from wage earners to firms, and the core enters it in an income named "burdens paid by wage earners". The gain from burdens on later years is paid by nobody now living. It is an entry in the firm's accounts, named "burdens off the books": the firm reports higher earnings, and no money changes hands. Both incomes are kept apart from the firm's markup, and the firm's price does not change. Returns cannot take more than half of a firm's earnings for each employee in one year.
8. **A return raises the firm's risk.** A return of step 5 raises the firm's risk by the fraction of its earnings that the return took away. Each year one fifth of the risk that this module has added to a firm fades.
9. **Burdens feed resistance.** The module adds up the burdens that employees and communities bear in the year, and the stock that disasters released, and divides by the working population. It publishes 0.3 times the result. The resistance module (module 8) adds that number to the year's rise in popular resistance. Burdens on later years add nothing until a disaster releases them.
10. **It reports** eleven numbers, listed below.

Nothing here comes from outside the model. The chance of a disaster is produced by what the firm itself has moved off its books. The returns of step 5 are produced by the resistance that the burdens themselves feed.

**An example.** The wage is 1. Popular resistance stands at 0.2 and unemployment at 5 per cent. A firm that acts with its whole industry has 10,000 employees and nothing off its books.

- The weakness of communities is 1 − 0.2 = 0.8. The weakness of employees is 0.8 × 5 ÷ 10 = 0.4. The weakness of later years is 1.
- The firm has full power. In the year it moves 0.0015 × 0.8 = 0.0012 onto communities, 0.0015 × 0.4 = 0.0006 onto its employees and 0.0015 onto later years.
- Its earnings rise by 0.0033 for each employee, which is 33 in all. Wage earners pay 18 of it. The other 15 is the burden on later years, which nobody pays.
- A very small firm has 30 per cent of that power and gains 0.001 for each employee.
- Some years later the large firm has 0.01 on communities. With resistance at 0.2, the part that returns is 0.2 × 0.2 × 2 = 8 per cent, which is 0.0008 for each employee.
- Its stock of burdens on later years has reached 0.4 years of the wage. Its chance of a disaster this year is 0.05 × 0.4 = 2 per cent. A disaster would multiply its risk by 1.8, so its capitalization would fall to 1 ÷ 1.8 = 0.56 of what it was.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `attempt` | 0.0015 | The burden that a firm with full power moves onto a fully weak bearer in a year, for each employee, as a part of the wage | This model's own choice |
| `ceiling` | 0.015 | The largest burden for each employee that one bearer can be made to carry, as a part of the wage | A plain limit with no source |
| `open_to_all` | 0.3 | The part of the power to move burdens that every firm has whatever its size | This model's own choice. Chapter 16, "Input prices", gives the direction: when large firms control input prices, "the benefits quickly tend to spill over to other firms". |
| `labour_helpless_at` | 0.10 | The unemployment at which employees cannot refuse a burden at all | This model's own choice |
| `return_rate` | 0.2 | The part of the burdens on employees and communities that returns in a year at full popular resistance, for a firm with no power beyond what all have | This model's own choice |
| `focus` | 1.0 | How much more returns from a firm with full power. 1 doubles it. | This model's own choice. The direction is from Monaghan and Cochrane on Nike. |
| `return_risk` | 1.0 | The rise in a firm's risk for each unit of the part of its earnings that a return takes away | This model's own choice |
| `hazard` | 0.05 | The yearly chance of a disaster for each unit of a firm's stock of burdens on later years | This model's own choice |
| `largest_chance` | 0.05 | The yearly chance of a disaster never exceeds this | A plain limit with no source |
| `strike_risk` | 1.8 | A disaster multiplies the firm's risk by this | This model's own choice. It lowers capitalization to about 0.55 of its level, after Cochrane's "just over half" for BP. That is the lowest point of one company after one disaster, and no source gives a general figure. |
| `calm` | 0.2 | The part of the risk added by this module that fades each year | This model's own choice. Cochrane reports a partial recovery within weeks. |
| `deepest_cut` | 0.5 | The largest part of a firm's earnings for each employee that returns can take away in one year | A plain limit with no source. It keeps earnings above zero. |
| `grievance` | 0.3 | The rise in popular resistance for each unit of burden borne by employees and communities, for each member of the working population, counted in wages | This model's own choice |
| `top` | 100 | For the readouts of the 100 largest firms only | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `resistance`, the level of popular resistance, from the resistance module (module 8)
- `unemployment`, which the core publishes
- the wage, the size of the working population, and each firm's employees, earnings and capitalization

It owns two incomes. Nobody in the model pays "burdens off the books", so the core adds it to all income when it works out the capitalist share, which is the earnings of all firms as a part of all income. Wage earners pay "burdens paid by wage earners", so it adds nothing to all income.

It publishes eleven numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `externalisation_grievance` | The number of step 9 | The resistance module (module 8) |
| `externalisation_burden_part` | All burdens off the books, in money, as a part of all earnings | Nobody |
| `externalisation_on_employees` | The burden that employees bear, for each employee, as a part of the wage | Nobody |
| `externalisation_on_communities` | The same for communities | Nobody |
| `externalisation_on_later_years` | The same for later years | Nobody |
| `externalisation_stock` | The stock of burdens on later years, for each employee, in years of the wage | Nobody |
| `externalisation_differential` | The burden for each employee of the 100 largest firms, divided by the average for all firms | Nobody |
| `externalisation_shifted` | The burden moved off the books in the year, for each employee, as a part of the wage | Nobody |
| `externalisation_returned` | The burden returned to the books in the year, in the same unit | Nobody |
| `externalisation_struck` | The number of firms struck by a disaster in the year | Nobody |
| `externalisation_struck_dominant` | The number of those among the 100 largest firms | Nobody |

The resistance module reads 0 for the grievance when this module is off.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 5.1 per cent against 4.7 per cent
- differential capitalization in the last year 96 against 162
- firms at the end 28,037 against 38,717
- firms that close in a year 4.0 per cent against 1.6 per cent
- capitalist share of income 11.7 per cent against 12.2 per cent
- largest 1 per cent's share of capitalization 40 per cent against 48 per cent
- depth 1.32 against 1.52
- breadth 60 against 85
- differential risk 0.92 against 0.87
- inflation 0.27 per cent a year against 0.12 per cent a year
- years of stagflation 18 against 13
- what firms keep of owners' income 31 per cent against 25 per cent

Its own figures, averaged over the last 20 years and the six seeds: burdens off the books 13.3 per cent; differential burden 1.44.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources supply the history of externalisation, the direction of each effect and the three routes of return.** Every rule that turns these into numbers is this model's own: the three bearers, the weakness of each, the measure of a firm's power, the yearly amount, the limit, the rate of return, the chance of a disaster, the fading of risk and the rate of the grievance.
- **Letting size count goes beyond the book.** The book says that cost cutting does not let the largest firms beat the average. Cochrane calls externalisation a power process. The rule lets size count for 70 per cent of the power to move burdens.
- **The fall after a disaster is taken from one case.** One company after one disaster is not a general figure.
- **The rule that a released stock falls on communities is this model's own choice.**
- **A buyer carries its own practice into what it buys.** In a merger the buyer keeps its own burden for each employee. A new firm starts with nothing off its books.
- **Colonialism is in the title of the talk and is not in the rule.** The model has one country, so there is no bearer abroad. Nike's move of jobs to low-wage countries is absent for the same reason.
- **Only the abstract of the talk was used.** The content of the talk itself was not available as text.
- **The rule does not say what a burden is made of.** It cannot tell a poisoned river from an unsafe mine.
- **That wage earners pay in money is this model's own choice.** Cochrane says that the burdens are "imposed on vulnerable communities" and does not say in what form they are borne. Here wage earners pay the same amount that the firm gains. No bearer loses health, land or employment in the model.
- **A burden that the state takes on is not told apart.** The book reports the view that the state "serves to absorb, temporarily or permanently, the bloating social cost of accumulation" (chapter 4, "The state imperative"). Here wage earners pay directly, and no tax is raised.
- **A disaster strikes one firm.** Cochrane shows that the halt to drilling after the spill lowered the value of other oil companies as well.
- **The gain from burdens on later years is paid by nobody.** Reading it as an entry in the accounts and not as money is this model's own choice. With the sales module on, owners cannot spend it.
- **The size of every effect follows from the limit of 1.5 per cent of the wage, which has no source.** In the default run burdens off the books are 13 per cent of all earnings over the last 20 years.
- **The burden on later years never falls for the economy as a whole.** A firm struck by a disaster is free to begin again the next year.
- **The standing resistance of quiet years is the grievance alone.** In the default run the grievance from burdens is 0.004 over the last 20 years, and popular resistance is the same with the module and without it.

What should happen: at the start no bearer resists, so every firm should move burdens off its books, and firms that act in concert should move more for each employee. The module should be credited with a small gain in differential capitalization, and the gain should shrink as the limit is approached. The burdens on employees and communities should raise popular resistance a little in quiet years, where the basic set of modules 1 to 10 alone leaves it near zero. Higher resistance should send burdens back to the books, and it should send more back from the largest firms, so the credit to the module should turn negative during a period of stagflation. The burden on later years should not return through resistance at all. It should build up and return only through disasters, which should become more frequent as the stock grows. A disaster in one of the 100 largest firms should cost that firm about half of its capitalization for a few years.

---

## 34. Ownership of nature

Name in the model: `nature`

### What it is about

A few industries in the model represent the industries that sell what is taken from nature, such as oil. The module holds no reserves, no barrels and no physical limit of any kind. It holds one number for each of these industries: how well its owners act together, from 0 to 1. This file calls that number the cohesion of the owners. The markup of a resource industry follows it and nothing else.

Think of oil in the 1970s. There was no less oil in the ground than before, and the price rose several times over. Wars in the Middle East made buyers fear a shortage and gave the sellers a reason to hold together. When the fear passed, the sellers fell out and the price sank.

The module starts no crisis. It turns a crisis that the largest firms have produced elsewhere in the model into a higher price for the owners of a natural resource.

### What the theory says

The book, chapter 16, the footnote on "peak commodities" and the section "The stagflation norm". Nitzan and Bichler, "Bringing Capital Accumulation Back In: The Weapondollar-Petrodollar Coalition" (1995), sections 4 and 5. Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapter 5. Bichler and Nitzan, "Still About Oil?" (*Real-World Economics Review*, 2015).

Ownership sets the price, and nature does not (the book's footnote):

- "Mother Nature does impose real limits, but natural limits do not determine prices. Ownership does. Recall that price implies restriction, and restriction presupposes ownership. This prerequisite means that natural limits can have no bearing on prices unless they are mediated through the power conferred by ownership."
- "The ozone layer, clean water and ocean fish stocks, to name a few obvious examples, are as physically limited as oil is. Yet having no owners to restrict their use and therefore no prices, they cannot be made 'scarce'."
- "By contrast, oil is tightly owned, mostly by governments of oil-producing countries and large petroleum companies. And it is the historical variations in the relative power of these owners - exercised mostly through the high politics of crisis and war - that explains why the price of oil varies so dramatically while its actual 'availability' does not".
- The footnote ends: "even when oil finally becomes nearly exhausted, there will be nothing to prevent its owners from giving it away for free if they so wished."

The evidence (the 1995 paper):

- The ratio of proven reserves to production "rose by a quarter" from the 1960s to the early 1990s, while "the real price of crude oil was three to four times higher than what it was in the 1960s", "an increase which must hence be ascribed to institutional factors". The real price is the price measured against other prices.
- The chart of inventories "does not betray any systematic relationship between 'scarcity' and price movement".

Few owners, and then many owners with a crisis (the 1995 paper):

- In the first period, which the paper calls the era of "free flow", a few large companies "all but completely dominated" the trade. Then "the growing number of independent producers exerted downward pressure on prices". "With a growing number of actors, counteracting this threat solely via corporate collusion became increasingly difficult".
- In the second period, the era of "limited flow", the number of players grew "from less than a dozen in the 1960s, to over 150 by the late 1970s", and yet "collective action was in fact more effective with hundreds of participants during the 1970s and 1980s, than with only a handful before the onset of the crisis".
- The paper's reason is that the price depends on "perceived scarcity", and that conflict in the Middle East supplied it. The build-up of arms "helped maintain prices even in the absence of tight producer coordination".
- "Despite the absence of any real shortage, the onset of these wars generated a crisis atmosphere which was sufficient to create a fear of shortage and cause prices to rise. Similarly, the diffusion of a 'crisis' - either at the end of a war, or when it became clear that its continuation posed no danger to the flow of oil - the price began to stagnate or fall."

The loss of cohesion (the 2002 book):

- In the 1980s "the OPEC front was no longer united", "rivalry prevailed instead of cooperation", and "the likelihood of restoring OPEC's earlier cohesion seemed remote". OPEC is the organisation of oil-exporting countries.
- The war between Iran and Iraq "forced both to stretch production to the limit", and "from a certain point onward" it "turned from a blessing to a curse".
- High prices also "induced greater energy efficiency, substitution to alternative sources, and further exploration and output by non-OPEC producers".
- Saudi Arabia cut its output from 9.8 million barrels a day in 1981 to 3.2 million in 1985 in order to hold the price.

The 2015 paper says that "the price of oil has little to do with the commodity's actual scarcity, however estimated", and that in the oil business "profits and incomes are 'all in the price'". It reports a correlation of 0.83 between the price of oil against other prices and the earnings of the oil companies against the earnings of all listed firms.

Chapter 16 of the book, "The stagflation norm", says that crises "enable a consensus to emerge within dominant capital", and lists "'peak commodities' in the late 2000s" among its "inflation-triggering crises". Dominant capital is the book's name for the largest firms.

These sources give directions and one figure that can be used, the "three to four times". They give no rule for cohesion and no rates.

### What the module does each year

1. **A setting names the resource industries.** By default they are the oil, gas, mining and petroleum-refining industries (`industries.RESOURCE_CODES`: BEA `211`, `212`, `213` and `324`), so a run of 30,000 firms (40 industries) holds `324` Petroleum and coal products and larger runs hold mining and support industries alongside it. Every firm in a named industry is an owner of the resource, and so is every firm that is later founded there.
2. **It measures how tightly each resource industry is owned.** The tightness is the part of the industry's employees who work for its seven largest firms. It rises when firms of the industry are bought up, and it falls when new firms enter.
3. **It reads the violence of the year.** Three other modules each publish a number between 0 and 1 for a kind of violence that the largest firms produce. The stagflation module (module 6) publishes how strongly prices are being raised together. The coalitions module publishes a level of conflict. Module 17 (war and the armed forces) publishes a level of force. The module takes the highest of the three.
4. **A rise in violence creates an atmosphere of crisis.** The atmosphere is a number between 0 and 1. When the violence rises from one year to the next, the atmosphere rises by the same amount. Every year the atmosphere loses 30 per cent of itself, whether the violence has ended or goes on. A crisis that continues without getting worse therefore stops frightening buyers and stops uniting sellers.
5. **It works out the cohesion of the owners.** The cohesion is the tightness of ownership, plus the atmosphere of crisis times the part that tight ownership leaves over. A few owners can act together without a crisis. Many owners can act together only while an atmosphere of crisis lasts.
6. **The markup follows the cohesion.** With no cohesion a resource industry sells at the normal markup of 0.10. With full cohesion it sells at a markup of 2.85, which makes its price 3.5 times the price at the normal markup. The markup that the owners aim at lies between the two in proportion to their cohesion. Each year each firm of the resource industry closes a quarter of the gap between its own priced markup and that aim (`per_firm_aim`), so no firm is pushed past the aim and every resource firm falls back when crisis diffuses. The module records the change as an amount in a part of the markup that it owns, named "resource premium", and the price follows the markup.
7. **Owners restrict the flow.** In a year when the markup rises, every firm of the industry gives up half a per cent of its employees for each per cent by which its price rises. No firm gives up more than half of its employees in one year.
8. **Ownership keeps others out.** The module publishes, for each industry, the part that is open to newcomers. It is one minus the cohesion in a resource industry and 1 in every other industry. The green-field module (module 3) founds fewer new firms there in proportion. The sabotage module (module 1) allows less of the extra hiring by small firms that a high markup would otherwise bring. When cohesion falls, the high markup draws newcomers, and the sabotage module's own rule then lowers the markup.
9. **It reports** eight numbers, listed below. They are measured at the start of the year.

**An example.** In a resource industry the seven largest firms employ 30 per cent of the employees. The markup of the industry is 0.90. There has been no crisis. This year the violence rises from 0.1 to 0.5.

- The atmosphere of crisis rises from 0 to 0.4.
- The cohesion is 0.30 + 0.4 × 0.70 = 0.58.
- The owners aim at a markup of 0.10 + 0.58 × (2.85 − 0.10) = 1.70.
- The markup closes a quarter of the gap: 0.90 + 0.25 × (1.70 − 0.90) = 1.10.
- With the wage at 1, the price rises from 1.90 to 2.10, which is 10.5 per cent. Every firm of the industry gives up 5.2 per cent of its employees.
- The part of the industry that is open to newcomers is 1 − 0.58 = 0.42.
- Next year the violence stays at 0.5. The atmosphere falls to 0.28 and the cohesion to 0.30 + 0.28 × 0.70 = 0.50, although the violence has not eased.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `industries` | none | BEA codes, names or indices of the resource industries. When none, `industries.RESOURCE_CODES` (`211`, `212`, `213` and `324`: oil and gas extraction, mining, mining support and petroleum refining) | This model's own choice, matching the extractive and petroleum industries of the BEA input-output table |
| `part` | 3 / 400 | Fallback part of all industries used only on hand-made test lists of firms that carry no industry table | This model's own choice |
| `core_owners` | 7 | The number of largest firms whose part of the industry measures tight ownership | A plain setting. Seven is the number of large oil companies that the 1995 paper names, the "Seven Sisters". That is the count of one historical group, and the paper does not give it as a measure. |
| `free_flow_markup` | 0.10 | The markup of a resource industry whose owners have no cohesion | This model's own choice. It is the normal markup of the sabotage module. |
| `price_multiple` | 3.5 | The price at full cohesion as a multiple of the price at the normal markup | A plain setting. The 1995 paper's "three to four times" compares the real price of crude oil in the late 1980s and early 1990s with the 1960s. That is one observation, and the paper does not give it as the price that full cohesion brings. The paper also reports an "eighteen-fold rise" of the money price from 1972 to 1982, so 3.5 is a low reading. |
| `speed` | 0.25 | The part of the gap between each resource firm's priced markup and the owners' aim that is closed in a year | This model's own choice |
| `per_firm_aim` | on | Move each resource firm's own priced markup toward `aim` (`MoveMarkup`); off is the comparison industry ratio | Bichler and Nitzan (2015): in the oil sector, profits and incomes are "all in the price" |
| `alarm` | 1.0 | The rise in the atmosphere of crisis for each unit of yearly rise in violence | This model's own choice |
| `diffusion` | 0.3 | The part of the atmosphere of crisis that is lost each year | This model's own choice |
| `volume_cost` | 0.5 | The employees given up for each unit of proportional price rise | This model's own choice. It is the figure the sabotage module uses. |
| `keep` | 0.5 | The smallest part of its employees that a firm keeps in one year of restriction | A plain limit with no source |
| `top` | 100 | How many firms count as dominant capital | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `stagflation_intensity` from the stagflation module (module 6)
- `conflict` from the coalitions module and `force` from module 17 (war and the armed forces), each taken as 0 when its module is off
- the wage, and each firm's employees, industry, markup, earnings, price and capitalization

It owns the markup part named "resource premium". This part multiplies with the other parts of a firm's markup, as "How markup components combine" describes.

It publishes nine numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `nature_open` | For each industry, the part that is open to newcomers, from step 8 | The green-field module (module 3) and the sabotage module (module 1) |
| `nature_cohesion` | The average cohesion of the owners of the resource industries | Nobody |
| `nature_tightness` | The average tightness of ownership | Nobody |
| `nature_atmosphere` | The atmosphere of crisis | Nobody |
| `nature_markup` | The markup of the resource industries taken together | Nobody |
| `nature_relative_price` | Their price divided by the average price of all firms | Nobody |
| `nature_differential_earnings` | Their earnings for each employee divided by the same for all firms | Nobody |
| `nature_share` | Their part of all capitalization | Nobody |
| `nature_top` | Their firms' part of the capitalization of the 100 largest firms | Nobody |

Both modules that read `nature_open` read 1 for every industry when this module is off.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 4.3 per cent against 4.7 per cent
- differential capitalization in the last year 204 against 162
- firms that close in a year 0.9 per cent against 1.6 per cent
- top 100's share of employees 25 per cent against 22 per cent
- largest 1 per cent's share of employees 30 per cent against 27 per cent
- largest 1 per cent's share of capitalization 56 per cent against 48 per cent
- breadth 101 against 85
- differential risk 0.89 against 0.87
- employees bought each year 1.17 per cent against 1.08 per cent
- popular resistance 0.17 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: tightness of resource ownership 0.786; relative price of resources 2.14; resources' share of capitalization 3.2 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources give the direction of every step and one figure.** Every number in the rule is this model's own or a plain setting.
- **The form of step 5 follows one of two statements.** The 1995 paper says in one place that a rapid price rise needs "a tight institutional framework" as well as an appearance of scarcity. In another place it says that crisis kept prices up without "tight producer coordination". The rule follows the second.
- **The atmosphere follows the yearly rise in violence and not its level.** The book gives no rule for this. It is based on the paper's words "onset" and "diffusion".
- **Governments are not among the owners.** The book names the governments of the producing countries first among the owners of oil. The model's list holds firms only, and it has no OPEC.
- **The owners do not start a conflict in this module.** The coalitions module lets them do so. The two modules have not been tested together.
- **The cycle in which oil income pays for arms imports is not modelled.**
- **Nobody pays more when the resource price rises.** The model records no purchases between firms. The 2002 book says that high oil prices "weaken profits in downstream operations", and this does not happen here. Neither the stagflation module nor the resistance module is told of the rise.
- **The power of the owners is measured only by their cohesion,** and not by their standing with governments.
- **Things that have no owner do not appear at all.** The book says that they "cannot be made 'scarce'".

What should happen: in quiet years the markup of the resource industries should stand a little above the normal markup, by an amount that depends on how tightly the industries are owned. When a period of stagflation or a conflict begins, the atmosphere of crisis should lift the cohesion of the owners, and the resource price should rise faster than other prices with no change in anything physical. When the violence stops rising, the atmosphere should fade within a few years, newcomers should enter, and the resource price should fall back even if the period continues. The earnings of the owners, measured against the earnings of all firms, should rise and fall with the price of the resource against other prices.

---

## 35. A second country

Name in the model: `second_country`

It runs by default and takes the place of module 4, the merger module. It applies the merger module's own rule once to each country. To run module 4 instead, with one country, add `--with mergers` to the command.

### What it is about

Without this module the model describes one country. This module marks off a tenth of the firms as a second, smaller country. At first no firm can be bought across the border between the two. The book calls such a ban capital controls. The small country has its own group of largest firms, which are five in number.

Think of South Africa or Israel before the 1990s. A handful of large groups could not buy companies abroad, so they bought up their own industries and then spread into every other industry at home. When they owned most of what there was to own, they pressed for the border to be opened. After that they bought abroad, and foreign owners bought at home.

The module produces the opening of the border by itself. Nobody enters a date.

### What the theory says

The book, chapter 14, Proposition 5. Chapter 15, "Breaking the envelope" and "Globalization", with the footnote on South Africa. Nitzan and Bichler, "Going Global: Differential Accumulation and the Great U-turn in South Africa and Israel" (2001), section 8. Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapters 2, 3, 4 and 6.

A country is one of the boundaries that the largest firms break through (chapter 15):

- Mergers push through "successive social 'envelopes' — from the industry, to the sector, to the nation-state, to the world as a whole". An envelope is the book's word for a boundary around the firms that a buyer can reach.
- When capital crosses a border, only the owner changes: "the only thing that happens is a reshuffle of ownership claims, in which foreign capitalists acquire an asset from (or sell one to) their domestic counterparts". "There is no cross-border flow of machines, structures, vehicles, technical know-how, or employees."
- The footnote on South Africa says what the largest firms do while a border is shut: "large companies were prevented from expanding overseas. With capital trapped at home, they gobbled up all available companies in their industries before acquiring companies in other sectors and becoming conglomerates". A conglomerate is a firm that owns businesses in many unrelated industries.

The largest firms of such a country are measured against their own country. The Israel book defines them as "the five largest corporate groups" and compares their profit with the average of the country. The book's name for the largest firms and their allies in government is dominant capital.

Why the controls existed and who had them lifted (the 2001 paper):

- "In both cases, therefore, capital controls were rooted in the underlying political regime".
- Dominant capital "after years of heightened differential accumulation, has grown 'too big' for their own economies". Differential accumulation is the book's name for growing faster than the average.
- Mergers at home were "feasible, but given the already high level of corporate concentration in the two countries, largely ineffective", and so "the only way to continue and accumulate differentially is to break the domestic 'envelope'".
- "If dominant capital were to expand beyond the country's border, capital movement had to be made free, which in turn suggests why the core groups in the two countries suddenly moved to support the new order."
- The opening runs both ways. The two countries "seem to also 'open out' to capital flight", while in Israel "foreign ownership had risen to 14.4 per cent of the Tel Aviv market" by 1998.

The Israel book adds two points. A merger between a firm of a large country and a firm of a small country "is likely to be not 'a merger of equals', but a takeover of the latter by the former". And "dominant capital based in a small market will tend to transnationalise much faster than one based in a large market".

These sources give no rule for when controls are lifted, and they give no rates.

### What the module does each year

The merger rule of module 4 lets each of a country's largest firms seek other firms to buy. A buyer seeks up to 15 per cent of its own employees a year, and less as the largest firms come to hold more of what they can reach. Resistance to mergers, which the model calls roadblocks, slows the buying. Module 4 describes the rule in full. In the steps below, "the five" are the five firms of the second country with the highest capitalization, and "the hundred" are the 100 firms of the first country with the highest capitalization.

In the steps below, "the hundred" and "the five" are each country's firms that belong to a body of their industry (sabotage module, step 8), and each firm buys as far as it acts in concert, as in module 4. They are not a count of the largest firms: no firm is in either group because of its rank. The readouts of the five and the hundred largest firms (`dk_second`, `second_top_share` and the like) still measure the largest firms by worth, after the fact.

1. **It keeps the two countries apart.** The firms of the last two of the twenty sectors form the second country. Every firm carries a country number, 1 or 2. A firm that is founded in an industry of the second country receives the number 2 in the following year.
2. **It applies the merger rule to each country.** In the first country the hundred are the buyers, with the first country's settings. In the second country the five are the buyers, with the second country's own settings and its own roadblocks. Neither group can reach a firm of the other country through this step.
3. **The second country has its own boundary between industries.** Each of the five can always buy inside its own industry. A single boundary, with an openness between 0 and 1, limits what it can buy in the rest of its country. It starts closed.
4. **The second country has its own roadblocks.** Each year they rise by three times the employees bought inside the second country and bought there by foreign owners, as a part of the second country's employees. They lose 8 per cent of themselves each year. They stay between 0 and 1.
5. **Pressure opens the boundary between industries first.** The pressure of the five is the part of what they can reach that they already hold, less one half, less the roadblocks. While it is above zero and the boundary between industries is not fully open, that boundary opens by 0.2 times the pressure each year. This is the five becoming conglomerates.
6. **Pressure then opens the border.** The border has an openness between 0 and 1. It starts at 0, which means full capital controls. Once the boundary between industries is fully open — and, when a domestic envelope module is active (`fresh_envelopes` on), once the first country's own national boundary (`perm_nation`) is also fully open, matching the industry → sector → nation → world sequence of chapter 15 — the same pressure of the five opens the border by 0.2 times the pressure each year. The hundred can press on the border too once `perm_nation` is fully open: their pressure is the part of their reach that they hold (blending domestic and reachable foreign unconcerted targets as `border_open` rises), less one half, less the second country's roadblocks. The border opens by 0.2 times the larger of the two pressures.
7. **Roadblocks can close what was opened.** When there is no pressure, and the second country's roadblocks exceed the part of their reach that the five hold by more than 0.3, the border closes. It closes each year by 0.2 times the amount beyond 0.3. If the border is already shut, the boundary between industries closes instead.
8. **Firms change owners across an open border.** While the border is open at all, the hundred buy small firms of the second country, and the five buy small firms of the first country. Each buyer seeks 15 per cent of its own employees, times the openness of the border, times the part of the other country's employees who work for firms still free to be bought, scaled by the first country's valuation confidence (`valuation`) and societal stagflation (`1 − depth_crowd × stagflation_intensity`). The roadblocks of both countries slow each purchase. An eruption, from the eruptions module, stops it. A firm that was bought in the year, or that bought in step 2, is not bought again, and a firm of the five that was bought cannot buy.
9. **One of the five may be swallowed whole.** Each year each of the five has a chance of 5 per cent, times the openness of the border and the same roadblock, eruption, valuation and stagflation factors, of being bought by one of the hundred that is larger than it.
10. **It tells the sabotage module who is strong where.** The module publishes, for each industry of the second country, the part of its employees who work for the five. The sabotage module (module 1) treats that part as held by the largest firms, so it keeps markups high there and bars entry, as it does for the hundred in the first country.
11. **It reports.** The module publishes differential capitalization for the first country, for the second country and for the two together. Differential capitalization is the average capitalization of a country's largest firms divided by the average of all its firms. It also publishes the numbers that the merger module would have published, so the other modules run as usual.
12. **It counts only the purchases the core makes.** The core makes no purchase in which the buyer or the target closes that year, and leaves it out of `firms_bought`. Each year the module reads last year's `firms_bought`. It takes the employees of each target the core left out off its counts of employees bought across the border, and off last year's rise in its roadblocks. So `bought_inward`, `bought_outward` and `second_roadblocks` count a purchase the core left out for one year only. They publish the corrected figure the next year.

**An example.** The border is shut and the boundary between industries is closed. The five hold 62 per cent of the employees they can reach, which are the employees of their own industries. In the year they buy firms with 1 per cent of their country's employees. The roadblocks stood at 0.05.

- The roadblocks become 0.05 + 3 × 0.01 − 0.08 × 0.05 = 0.076.
- The pressure of the five is 0.62 − 0.50 − 0.076 = 0.044.
- The boundary between industries opens by 0.2 × 0.044 = 0.009 in the year.
- Years later that boundary is fully open, and the same pressure opens the border by 0.009 a year.
- When the border is half open, each of the five has a chance of 0.5 × 5 = 2.5 per cent a year of being bought whole by a larger firm of the hundred.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `sectors` | 2 | How many of the twenty sectors, counted from the last, form the second country | This model's own choice. It makes the second country a tenth of the firms. |
| `top` | 5 | For the readouts only: how many of the second country's largest firms they measure | The Israel book: "the five largest corporate groups" |
| `base_rate` | 0.15 | The employees a buyer of the second country seeks each year, as a part of its own | This model's own choice. It is the figure of module 4. |
| `risk_cut` | 0.99 | The buyer's risk is multiplied by this after a merger | This model's own choice. It is the figure of module 4. |
| `counterforce` | 1.0 | How strongly the second country's roadblocks slow its mergers | This model's own choice. It is the figure of module 4. |
| `from_mergers` | 3.0 | The rise in the second country's roadblocks for each unit of employees bought there, as a part of its employees | This model's own choice. It is the figure of module 8. |
| `fade` | 0.08 | The part of those roadblocks that is lost each year | This model's own choice. It is the figure of module 8. |
| `threshold` | 0.5 | The part of its reach that a group of largest firms must hold before a boundary gives way | This model's own choice. It is the figure of module 9. |
| `speed` | 0.2 | The yearly movement of a boundary for each unit of pressure | This model's own choice. It is the figure of module 9. |
| `close_margin` | 0.3 | How far roadblocks must exceed the part held before a boundary closes | This model's own choice. It is the figure of module 9. |
| `start_permeability` | 0.0 | The openness of the border at the start. 0 is full capital controls. | This model's own choice |
| `takeover` | 0.05 | The yearly chance, at a fully open border, that one of the five is bought whole by a larger foreign firm | This model's own choice |
| `labour_shift` | 0.0 | A number added, in the second country only, to the level of unemployment at which wages keep pace with prices in the sabotage module. A positive number makes labour stronger there. | This model's own choice |
| `home` | the merger module with its own defaults | The merger settings of the first country | See module 4 |

### What it reads from other modules and what it gives them

It reads:

- `roadblocks`, the first country's roadblocks, from the resistance module (module 8)
- the openness of the first country's national boundary, which module 9 sets. Module 9 sets the boundaries between industries, sectors and countries.
- `merger_hype` from the hype module, taken as 1 when that module is off, and `eruption_stops_buying` from the eruptions module, taken as 0 when that module is off
- `cross_border_on`, `cross_border_inward` and `cross_border_outward` from the cross-border ownership module. When that module is on, it takes over the purchases of step 8.
- each firm's employees, industry and capitalization

It publishes 22 numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `merger_volume` | The employees bought in the year in both countries and across the border, as a part of all employees | The modules that read it from the merger module |
| `second_money_inward`, `second_money_outward` | What the hundred paid for firms of the second country in the year, and what the five paid for firms of the first, as the core books it | The currencies module, when the cross-border ownership module is off |
| `pool_open` | The part of their reach that the hundred do not yet hold | The same |
| `firms_bought` | Which firms were bought in the year, in either country or across the border, and by whom | The barriers module (module 25) |
| `second_country_held` | For each industry, the part of its employees who work for the five | The sabotage module (module 1) |
| `second_country_labour` | For each industry, the setting `labour_shift` in the second country and 0 elsewhere | The sabotage module (module 1) |
| `border_open` | The openness of the border | The cross-border ownership module |
| `second_roadblocks` | The second country's roadblocks | The cross-border ownership module |
| `bought_inward`, `bought_outward` | The employees bought across the border so far, into the second country and out of it, as a part of all employees | The currencies module |
| `second_conglomerate` | The openness of the boundary between industries in the second country | Nobody |
| `second_pool_open` | The part of their reach that the five do not yet hold | Nobody |
| `second_merger_volume` | The employees bought inside the second country in the year before, in the purchases the core made, as a part of its employees at the start of that year | Nobody |
| `dk_home`, `dk_second`, `dk_both` | Differential capitalization of the first country, of the second country, and of the two together | Nobody |
| `home_top_share`, `second_top_share` | The part of each country's employees who work for its largest firms | Nobody |
| `home_depth`, `second_depth` | The earnings for each employee of each country's largest firms, divided by the average of the country | Nobody |
| `second_firms` | The number of firms in the second country | Nobody |
| `second_part_of_employees` | The second country's part of all employees | Nobody |

The sabotage module reads 0 for both of its numbers when this module is off.

It also marks each firm of the five in the list of firms, as `second_country_group`: 1 for a firm that was one of the five at the start of the year, 0 for any other firm. A firm that buys another keeps its own mark. The sabotage module reads the mark when its setting `own_markups` is on.

### What it changes in the default run

It cannot be left out, because module 14 (`boundary_contest`) reads its `pool_open`. With module 4 in its place (`--with mergers`), no figure moves by more than the difference between seeds. The border stays shut in every seed, so the two countries act as one.

Its own figures, averaged over the last 20 years and the six seeds: opening of the border 0; second country's internal boundary 0.044; differential capitalization, second country 367.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources say who lifts the controls and why. They give no rule for when.** The whole form of steps 3 to 9 is this model's own. Every number is this model's own except the count of five.
- **The order of the boundaries is based on one footnote.** Conglomeration comes before the border because the South Africa footnote says so.
- **The second country is not a full country.** It has its own firms, its own largest firms, its own merger settings, its own roadblocks, its own border and its own strength of labour. It does not have its own wage, working population, unemployment, currency, choice between buying firms and raising prices (module 7), stagflation or popular resistance. Those are single numbers for both countries.
- **The other modules still choose their 100 largest firms from both countries together.**
- **The core counts every payment in one unit.** A purchase across the border by merger is not converted into the other currency.
- **Employees move when ownership does.** A firm has one industry, so the employees of a firm that is bought across the border are counted in the buyer's country afterwards. That contradicts the book's statement that employees do not move. Part of any fall in the second country's part of all employees comes from this fault in how the model counts employees.
- **The two levels of differential capitalization cannot be compared.** The second country's figure compares five firms with their country's average, and the first country's compares a hundred with theirs.
- **All mergers are credited to one name.** The module tags every merger "mergers", so the model's yearly division of the gain does not show the second country apart.
- **The border opens late in the run once domestic envelopes are exhausted.** Across the six 30,000-firm default seeds, `perm_sector` and `perm_nation` reach `1.00` first and `border_open` then rises to an average peak of `0.86` (`0.70` and `0.57` from 100,000 firms), activating cross-border ownership and currency flows in the later decades.

What should happen: with the border shut, the five should first buy up their own industries. They should then press on the boundary between industries and become conglomerates. They should come to employ a larger part of their small country than the hundred employ of the large one. When they hold most of their country, differential capitalization in the second country should stop rising, the border should give way, and ownership should then move in both directions. A second country that starts with an open border should lose its small firms to the hundred before a group of large firms of its own can form.

---

## 36. Cross-border ownership

Name in the model: `cross_border`

It runs together with the second country module, which marks off a tenth of the firms as a second, smaller country behind a border. Run without that module, this module draws the same border itself, around the firms of the last two of the twenty sectors, and treats the border as open.

### What it is about

When owners in one country buy a company in another, nothing travels except the title of ownership. The module lets the largest firms of each country buy firms on the other side of the border. A firm that is bought stays where it is, with its employees, its industry and its earnings. Only its owner changes.

Think of an investment group in New York that buys a brewery in Mexico. No vats, lorries or workers leave Mexico. The brewery's profit now belongs to owners in New York, and the brewery has a powerful owner behind it when it sets its prices.

The module also keeps count of how much ownership crosses the border each year, in each direction, and how much has built up.

### What the theory says

The book, chapter 15, the sections "Globalization", "Global production or global ownership?", "Net or gross?", "Capital flow and the creorder of global power" and "Foreign investment and differential accumulation". Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapter 6. Bichler and Nitzan, "New Imperialism or New Capitalism?" (2006).

Capital does not move from one country to another as a thing (chapter 15):

- "By definition, capital mobility is a purely pecuniary process. Usually, the only thing that happens is a reshuffle of ownership claims, in which foreign capitalists acquire an asset from (or sell one to) their domestic counterparts."
- "There is no cross-border flow of machines, structures, vehicles, technical know-how, or employees."
- What changes is power: "When ownership crosses a border, it alters the organization and institutions of power on both sides of that border."
- The question to ask is therefore who owns: "The key issue, therefore, is not the location of factories and employees, but of the capitalists."
- The foreign-owned part of all assets in the world rose "from 9 per cent to 26 per cent" between 1990 and 2006.

How the movement should be measured (chapter 15, "Net or gross?"):

- "Capitalist integration and globalization can move both ways, which means that the proper measure to use here is the gross flow — that is, the sum of inflow and outflow." The net flow is the difference between inflow and outflow.
- "The net and gross magnitudes are the same when capital goes only in one direction".
- For the seven largest economies in 2007, "the value of gross flows reached 82 per cent of green-field investment, compared to only 16 per cent" for net flows. Green-field investment is the book's name for buying new buildings and equipment and hiring, as opposed to buying what exists.
- A flow may ebb, but "the impact it has on the level of capital stocks tends to be cumulative".
- The 2006 paper gives the amount that had built up. Foreign assets were 20 per cent of world output in 1900, "a mere 5%" in 1945 and 92 per cent in 2000. The book says of the fall that "instability, depression, wars and capital controls hampered the movement of capital".

Who gains (chapter 15):

- The largest firms gain most, because "whereas exports augment the profits of small as well as large firms, the bulk of foreign earnings go to the largest corporations."
- For the same reason "free investment tends mostly to raise" differential accumulation. Differential accumulation is the book's name for growing faster than the average.
- Foreign operations came to supply "one third of the total" of the profit of United States corporations.
- The size of a foreign holding is "the present value of their expected future earnings", and "the level and pattern of these earnings reflect the control of business over industry".

The Israel book adds that when foreign owners were invited into Israel, "there was complete silence on what would prevent foreign owners from cooperating with their domestic counterparts".

These sources give no rule and no rate for how much is bought across a border in a year. They give no rule for when holdings are sold back.

### What the module does each year

In the steps below, "the hundred" are the 100 firms of the first country with the highest capitalization, and "the five" are the five firms of the second country with the highest capitalization. A firm that is owned from abroad cannot be one of its country's hundred or five. The book's name for the largest firms and their allies in government is dominant capital.

1. **It records who owns each firm.** Every firm carries a number: 1 if owners of its own country hold it, and 2 if firms of the other country that act in concert hold it. Every firm starts at 1, and so does every newly founded firm.
2. **It works out how open the border is.** It starts from the openness of the border that the second country module publishes, which runs from 0 for full capital controls to 1 for none. Without that module it uses 1. Resistance to mergers, which the model calls roadblocks, lowers the figure: the module multiplies it by one minus the roadblocks of the first country, and again by one minus the roadblocks of the second country. It also scales openness by economy-wide valuation confidence (`valuation`, 1.0) and `1 − depth_crowd × stagflation_intensity` (`depth_crowd`, 0.85), matching chapter 15's observation that instability and stagflationary crises hamper cross-border capital movement and trigger sell-backs (step 5). If the hype module is on, the figure is also multiplied by that module's mood for mergers. If the eruptions module reports an eruption, buying stops.
3. **The firms of each country buy in the other as far as they act in concert.** Each country's firms together seek firms whose employees add up to 2 per cent of their employees times their concert (sabotage module, step 7), times the openness from step 2, times the free part of the other country. The free part is the part of that country's employees who work for firms that are still locally owned and belong to no body of their industry. No firm buys across the border because of its rank. The module draws targets at random from those firms until the amount is reached. The last firm drawn usually does not fit whole. It is bought with a chance equal to the part of it that fits.
4. **A purchase changes the owner and nothing else.** The firm's number changes from 1 to 2. It keeps its employees, its industry, its price and its earnings. No firm is merged and no employee moves. The buying group pays for it in the same year: its worth at the start of the year times 1.45 (`premium`), in the group's own currency at the year's exchange rate. Each buying firm pays in proportion to its employees times its concert, from what it has, and lenders lend it the rest. A fund that held part of the firm is paid for its part, and the group then holds all of it.
5. **Foreign owners also sell back.** Each year each foreign-owned firm returns to local owners with a chance of 5 per cent, times one minus the openness from step 2. At a fully open border with no roadblocks nothing is sold back. The local owners pay the group the same price in their own currency, and the group's firms receive it in proportion to their employees. A foreign-owned firm also returns to local owners when a local firm buys it in a merger. The buyer then pays the owners from abroad.
6. **It tells the sabotage module where foreign owners are.** For each industry it publishes the part of the employees who work for foreign-owned firms. The sabotage module (module 1) adds that part to the part held by the largest firms. It therefore bars entry there and pulls the industry's markup toward its target for held industries, as it does where the hundred are strong.
7. **It takes over the second country module's purchases across the border.** That module would otherwise merge small firms across the border, which moves their employees into the buyer's country. With this module on it does not. It still raises its roadblocks by the employees of the firms that changed owners, and it still lets one of the five be bought whole by a larger foreign firm.
8. **It reports.** The list under "What it reads from other modules and what it gives them" shows every number.

**An example.** The module runs alone, so the border counts as open. The hundred employ 2,000,000 people. The first country's roadblocks stand at 0.2 and the second country has none. The second country has 3,000,000 employees, and 2,400,000 of them work for firms that are locally owned and are not among the five.

- The openness is 1 × (1 − 0.2) × (1 − 0) = 0.8.
- The free part of the second country is 2,400,000 ÷ 3,000,000 = 0.8.
- The hundred seek firms with 0.02 × 2,000,000 × 0.8 × 0.8 = 25,600 employees.
- Each firm they already hold abroad is sold back with a chance of 0.05 × (1 − 0.8) = 1 per cent.
- If they sell back firms with 600 employees, and the five buy nothing, the flow from the first country is 25,000 employees. The gross flow and the net flow are both 25,000, because ownership moved in one direction only.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `sectors` | 2 | How many of the twenty sectors, counted from the last, lie in the second country. It must match the same setting of the second country module. | This model's own choice, copied from the second country module |
| `top_home` | 100 | For the readouts only: how many of the first country's largest firms they measure | The book, chapter 14 |
| `top_second` | 5 | For the readouts only: how many of the second country's largest firms they measure | The Israel book: "the five largest corporate groups" |
| `rate` | 0.02 | The employees a group seeks across the border each year, as a part of its own, at a fully open border with everything still to buy | This model's own choice |
| `retreat` | 0.05 | The yearly chance that a foreign-owned firm is sold back when the border is fully shut | This model's own choice |
| `counterforce` | 1.0 | How strongly roadblocks slow buying across the border | This model's own choice. It is the figure of module 4. |
| `open_alone` | 1.0 | The openness of the border when the second country module is off | This model's own choice |
| `valuation` | 1.0 | Elasticity of cross-border openness to the opening customary discount rate divided by current `d × nrr` (capped at 2.0; `0` switches off) | Same as module 4 |
| `depth_crowd` | 0.85 | Share of cross-border openness crowded out at `stagflation_intensity = 1` (`0` switches off) | Same as module 4, and chapter 15 on crises hampering capital mobility |

### What it reads from other modules and what it gives them

It reads:

- `border_open` and `second_roadblocks` from the second country module. Without that module it uses the setting `open_alone` and 0.
- `roadblocks` from the resistance module (module 8)
- `new_hires`, the number of people newly hired in the year, from the green-field module (module 3)
- `merger_hype` from the hype module, taken as 1 when that module is off, and `eruption_stops_buying` from the eruptions module, taken as 0 when that module is off
- from the currencies module, a multiplier on what each group seeks (`currency_buying_1`, `currency_buying_2`) and an added chance of sale (`currency_flight_1`, `currency_flight_2`). They are 1 and 0 when that module is off.
- each firm's employees, industry, earnings and capitalization

It publishes 22 numbers. In the names, "home" means the first country and "second" the second.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `foreign_held` | For each industry, the part of its employees who work for foreign-owned firms | The sabotage module (module 1) |
| `cross_border_on` | 1 while this module is on | The second country module and the currencies module |
| `cross_border_inward`, `cross_border_outward` | The employees of the firms bought in the year in the second country and in the first, as a part of all employees | The second country module |
| `cb_flow_from_home`, `cb_flow_from_second` | The flow from each country: the employees of the firms its group bought across the border, less those it sold back or lost to local buyers, as a part of all employees | The currencies module |
| `cb_gross_flow`, `cb_net_flow` | The sum of the two flows and the difference between them, as a part of all employees | Nobody |
| `cb_gross_to_hiring`, `cb_net_to_hiring` | The same two, divided by the number of people newly hired in the year. New hiring is the model's stand-in for green-field investment. | Nobody |
| `cb_foreign_share` | The foreign-owned part of all capitalization | Nobody |
| `cb_foreign_share_home`, `cb_foreign_share_second` | The foreign-owned part of each country's capitalization | Nobody |
| `cb_foreign_earnings_home`, `cb_foreign_earnings_second` | The earnings of the firms a country's owners hold abroad, as a part of all the earnings of that country's owners | Nobody |
| `cb_foreign_earnings_top_home`, `cb_foreign_earnings_top_second` | The same earnings as a part of the earnings of the hundred, or of the five, with their holdings abroad | Nobody |
| `cb_dk_home`, `cb_dk_second` | Differential capitalization of the hundred, or of the five, against the locally owned firms of their country, without their holdings abroad. Differential capitalization is the average capitalization of the largest firms divided by the average of all. | Nobody |
| `cb_dk_home_with_foreign`, `cb_dk_second_with_foreign` | The same with their holdings abroad counted in | Nobody |
| `cb_open` | The openness worked out in step 2 | Nobody |
| `cb_money_into_second` | What the hundred paid for firms of the second country in the year, less what they received for firms sold back, in the first country's currency | The currencies module |
| `cb_money_into_home` | The same for the five in the first country, in the second country's currency | The currencies module |

The sabotage module reads 0 for `foreign_held` when this module is off, and the second country module reads 0 for its three numbers.

### What it changes in the default run

Leaving it out gives the same run in every seed. It acts only across an open border, and the border to the second country stays shut in every seed (module 35).

Its own figures, averaged over the last 20 years and the six seeds: foreign-owned capitalization 0.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources give definitions and directions. They give no rule and no rate.** Every number is this model's own except the hundred and the five. The rule for buying copies the second country module, which is itself this model's own choice.
- **Only the largest firms buy across the border.** The book says "the bulk of foreign earnings" go to the largest corporations, not all of them.
- **The rule for selling back is this model's own.** The book says that assets are sold back and that foreign holdings fell in the first half of the twentieth century. It gives no rule.
- **Roadblocks make foreign owners sell.** The chance of a sale depends on the openness from step 2, which roadblocks lower. Resistance to mergers in either country therefore makes foreign owners sell, even at a border with no capital controls. Nothing in the sources says so.
- **Step 6 is this model's own.** The sources say that foreign ownership changes power on both sides of the border. They do not say how markups respond.
- **The flows it reports are counted in employees.** The book counts them in money. The money that crossed the border is published as well, and the currencies module reads it.
- **The buying group's firms pay for what they buy abroad and receive none of its earnings,** because foreign earnings are added to no firm.
- **What a local buyer pays for a foreign-owned firm goes to the owners from abroad as one party.** It does not reach the group's firms or the count of money that crossed the border.
- **A firm is owned wholly at home or wholly abroad.** The purchase of a part of a firm cannot be shown.
- **Foreign earnings are not added to any firm.** The model's own differential capitalization therefore leaves them out, and only the two figures that this module reports with holdings abroad include them. Adding them to the buyer's earnings for each employee would not last, because the cost cutting module (module 5) pulls each firm's earnings for each employee back toward the level of its industry.
- **The merger modules do not know who owns a firm.** A local firm of the hundred or the five can buy a foreign-owned firm like any other. The flow counted for such a purchase is an estimate, the number of firms lost (leaving out foreign-owned firms that closed under the failure module) times the average size of the firms still held, and it is reported a year late. Firms that close in the same year are dropped from cross-border purchases and sell-backs.
- **Debt does not cross the border.** The core counts every payment in one unit, and only what the currencies module reads is converted.
- **Without the second country module the border has nothing behind it.** There are no capital controls and no second set of merger settings. The run then shows only what a change of owners does by itself.
- **Every change to the rest of the model comes through step 6.** With step 6 switched off, the model's own figures were identical to a run without the module. With it on, differential capitalization in 1950 was 1,406 against 1,564, and the capitalist share of income was 11.3 per cent against 12.2.

What should happen: buying across the border should be small while the largest firms are small, and should grow as they grow, because the amount they seek is a part of their own size. The foreign-owned part should build up over the years even when the yearly flow ebbs. The hundred should come to own a large part of the small country, and the five should own very little of the large one, so the gross flow and the net flow should be close to each other. Differential capitalization measured with holdings abroad should be higher than without them. Where foreign owners hold a large part of an industry, its markup should rise.

---

## 37. Currencies and devaluation

Name in the model: `currencies`

It needs owners who cross the border between the model's two countries, which the cross-border ownership module and the second country module provide. Without them it changes nothing.

### What it is about

The module gives the second, smaller country a currency of its own. The currency rises while foreign owners are buying firms in the country, and falls when they sell. A fall of a currency is called a devaluation.

Think of Thailand in 1997. Foreign investors had bought Thai shares for years, and the baht was strong. When the profits of Thai companies stopped keeping up with profits elsewhere, the investors sold and took their money out. The baht lost about half its value within months. Prices in the shops rose, wages did not, and Thai companies became cheap for anyone who held dollars.

In the model the foreign owners decide to sell by one test: whether earnings in the country are growing more slowly than earnings in the two countries together.

### What the theory says

The book, chapter 17, "The retreat of breadth"; chapter 15, "Globalization"; and chapter 9, a passage on prices as a way of ordering society. Jonathan Nitzan, "Asian Equities: Not for the Fainthearted" (*The BCA Emerging Markets Strategist*, February 1998), which the book cites as "Nitzan 1998a". Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapter 4. The book also cites a 1997 paper by Nitzan here, "The 'Asian Miracle': How Close to Maturity?". The module does not use it.

The book gives one short account of currencies (chapter 17). It has an order: earnings growth falls behind the world average, absentee owners sell, and the currency falls.

- The book says of the 1990s: "The rapid breadth expansion, particularly in the emerging markets of Asia, created a massive build-up of excess capacity and loosened the grip of business sabotage", "with disastrous consequences for profit margins". Breadth is the book's word for growing by employing more people. Business sabotage is its name for earning by holding production back.
- "The implications for differential accumulation were not lost on absentee investors, who began liquidating their holdings in peripheral regions where earnings growth fell short of the world average." Differential accumulation is the book's name for growing faster than the average.
- "The first victim was the Mexican peso circa 1994, followed in 1997 by the Thai baht and the rest of the Asian currencies. From there the centrifugal forces of excessive external breadth spread devaluation throughout the developing world."

Two more passages of the book:

- Chapter 15 says what a sale across a border is: "the only thing that happens is a reshuffle of ownership claims, in which foreign capitalists acquire an asset from (or sell one to) their domestic counterparts".
- Chapter 9 treats devaluation as an instrument of power: "What previously required military conquest can now be done through currency devaluation".

The 1998 paper was written for investors during the Asian crisis:

- It counts holdings in the owners' own currency: "the Asian asset class having lost over 50% in US$ terms since June 1997".
- It compares Asian "earnings per share" with "the world benchmark", and reports that "since 1996, Asian earnings per share were actually falling against a rising world trend".
- It calls the fallen markets "a short-term buying opportunity for investors who can stomach the risk".
- On what the fall does inside the countries: "a combination of mass layoffs, wage reductions and rising prices of basic necessities", which "could be an explosive social cocktail".
- On what it does to other countries: "devaluation cannot be a solution for all countries: it solves the problem in one country only by passing it to others".

The Israel book describes owners leaving a currency before it falls: "Investors, who expected an imminent exchange rate correction, naturally sold their stocks to buy dollars". It describes the plan that followed as "the standard IMF template of devaluation, tight monetary and fiscal policy and, of course, a significant wage erosion".

These sources give no rule for how far a currency moves when owners sell, and they give no rates.

### What the module does each year

The module keeps one number: the value of the second country's currency, counted in the first country's currency. It starts at 1. A value of 0.8 means the second country's currency buys a fifth less of the first country's than at the start. With two countries there is only one such number, so a fall of one currency is a rise of the other.

The module changes no firm. It works by publishing numbers that two other modules act on in the following year: the cross-border ownership module, which keeps track of who owns each firm, and the sabotage module (module 1), which sets markups. In the steps below, "the hundred" are the 100 largest firms of the first country and "the five" are the five largest of the second.

1. **It moves the currency as owners enter and leave.** It takes the money that the hundred paid for firms in the second country in the past year, less what they received for firms they sold back, counted in the second country's currency. It subtracts the same figure for the five in the first country. It divides the result by the worth of all firms in the second country. The cross-border ownership module publishes the money; without it, the second country module does. The currency rises by 2 per cent for each 1 per cent that results, and falls in the same way when the result is negative. Nothing else moves the currency. It cannot move by more than about 65 per cent up or 40 per cent down in one year.
2. **It measures earnings growth.** It works out earnings for each employee in the second country, in the first country, and in the two together. The second country's earnings are counted at the current value of its currency. It takes the yearly growth of each over the last three years. A country's shortfall is the growth of the two together less its own growth, or zero if its own growth is the higher.
3. **Foreign owners sell where earnings growth falls short.** Each foreign-owned firm in a country gets an added yearly chance of being sold back to local owners. The chance is ten times that country's shortfall, and never more than 50 per cent. The cross-border ownership module carries out the sales.
4. **A cheap currency draws buyers, and owners who are selling buy less.** The cross-border ownership module multiplies the employees that a group seeks across the border by a number from this module. For the hundred the number is 1 divided by the value of the second country's currency, and never more than 3. For the five it is the value of that currency itself, with the same limit. The number is then lowered in proportion to the added chance of sale from step 3. When that chance is at its limit of 50 per cent, the group buys nothing.
5. **A falling currency raises prices against wages.** The sabotage module adds an amount to the year's change in the markup of every industry of the second country. The amount is 0.1 times the fall of the currency, times the first country's part of all employees. It takes an amount from the markups of the first country: 0.1 times the fall, times the second country's part of all employees. A rise of the currency does the opposite.
6. **It reports.** It publishes the value of the currency, its change in the year, the two shortfalls and three figures counted in the first country's currency. The table under "What it reads from other modules and what it gives them" lists them.

**An example.** The second country has 10 per cent of all employees. In the past year the hundred bought, after sales, firms there with 0.1 per cent of all employees. The five bought nothing.

- The net entry of owners is 0.001 ÷ 0.10 = 0.01 of the second country's employees.
- The currency rises by 2 × 0.01 = 2 per cent, from 1.00 to 1.02.
- The markup of each industry of the second country changes by −0.1 × 0.02 × 0.9 = −0.0018. In the first country it changes by +0.1 × 0.02 × 0.1 = +0.0002.

Some years later, earnings for each employee in the two countries together are growing by 3 per cent a year, and in the second country by 1 per cent.

- The second country's shortfall is 0.03 − 0.01 = 0.02.
- Each foreign-owned firm there has an added chance of 10 × 0.02 = 20 per cent of being sold in the year.
- If the currency stands at 1.25, the hundred seek 1 ÷ 1.25 = 0.8 of what they would otherwise seek, times 1 − 0.2 ÷ 0.5 = 0.6. That is 0.48 of the usual amount.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `sectors` | 2 | How many of the twenty sectors, counted from the last, lie in the second country. It must match the same setting of the second country and cross-border ownership modules. | This model's own choice, copied from the second country module |
| `sensitivity` | 2.0 | The rise of the currency, in per cent, when owners from abroad buy firms with 1 per cent of the country's employees | This model's own choice |
| `max_move` | 0.5 | The largest change of the currency in one year, as a change of its logarithm. That is a rise of about 65 per cent or a fall of about 40 per cent. | A plain limit with no source |
| `window` | 3 | The number of years over which earnings growth is measured | This model's own choice |
| `flight_rate` | 10.0 | The added yearly chance that a foreign-owned firm is sold, for each unit of shortfall in yearly earnings growth | This model's own choice |
| `max_flight` | 0.5 | The largest added yearly chance of sale | A plain limit with no source |
| `cheapness` | 1.0 | How strongly a cheap currency raises buying from abroad. Buying is multiplied by 1 divided by the value of the currency, raised to this power. | This model's own choice |
| `max_buying` | 3.0 | The largest multiple by which a cheap currency can raise buying | A plain limit with no source |
| `pass_through` | 0.1 | The rise in a country's markups for each unit of fall of its currency, if the other country were nearly the whole world | This model's own choice |
| `top` | 100 | How many firms count as dominant capital in the figures the module reports. Dominant capital is the book's name for the largest firms and their allies in government. | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads:

- `cross_border_on`, `cb_flow_from_home` and `cb_flow_from_second` from the cross-border ownership module. The two flows are the net purchases of the hundred and of the five in the past year.
- who owns each firm, which the cross-border ownership module keeps track of
- `bought_inward` and `bought_outward` from the second country module. It uses these only when the cross-border ownership module is off.
- each firm's employees, industry, earnings and capitalization

It publishes 13 numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `currency_flight_1`, `currency_flight_2` | The added chance of sale from step 3, for firms held by the hundred in the second country and for firms held by the five in the first | The cross-border ownership module |
| `currency_buying_1`, `currency_buying_2` | The multiplier from step 4 on what the hundred seek and on what the five seek | The cross-border ownership module |
| `currency_markup` | For each industry, the amount from step 5 | The sabotage module (module 1) |
| `currency_second` | The value of the second country's currency | Nobody |
| `currency_change` | The year's change of that value, as a change of its logarithm | Nobody |
| `currency_inflow` | The net money paid for firms in the second country from step 1, as a part of the worth of its firms | Nobody |
| `currency_shortfall_second`, `currency_shortfall_home` | The shortfall of each country from step 2 | Nobody |
| `currency_dk_common` | Differential capitalization of the 100 largest firms of both countries together, with the second country's firms counted in the first country's currency. Differential capitalization is the average capitalization of the largest firms divided by the average of all. | Nobody |
| `currency_second_cap_part` | The second country's part of all capitalization, counted in the first country's currency | Nobody |
| `currency_holding_gain` | The year's gain or loss from the currency on firms held by the hundred in the second country, as a part of the capitalization of the hundred | Nobody |

The cross-border ownership module reads 0 for the two chances and 1 for the two multipliers when this module is off. The sabotage module reads 0.

### What it changes in the default run

Leaving it out gives the same run in every seed. It acts only when owners cross the border, and the border stays shut in every seed (module 35).

Its own figures, averaged over the last 20 years and the six seeds: value of the second currency 1.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The sources say who sells, where, and that the currency then falls. They give no rule and no rate.** Every number is this model's own.
- **Earnings growth is measured for each employee.** The 1998 paper uses earnings per share, and the model has no shares.
- **The currency moves in proportion to the net entry of owners.** That form is this model's own.
- **Step 4 is this model's own in form.** The 1998 paper names the buying opportunity and warns against it in the same sentence.
- **Step 5 gives a form to "wage reductions and rising prices of basic necessities".** Its weights represent how much each country buys from the other, which the model does not hold. Applying the step to a rise of the currency as well as to a fall is this model's own.
- **Three limits have no source:** the largest yearly move of the currency, the largest added chance of sale, and the largest multiple on buying.
- **Devaluation cannot spread.** There are two countries and one exchange rate, so the spread from one peripheral country to the next, which chapter 17 describes, cannot appear.
- **Debt does not cross the border.** The 1998 paper's point that a fallen currency makes foreign debt heavier cannot be shown.
- **Risk and unrest do not respond.** The paper says that risk rises after a fall, and this module changes no firm's risk. The paper says that unrest follows. The model has one number for popular resistance in both countries, and this module does not raise it.
- **Nobody defends the currency.** No government agency does so, and there are no reserves.
- **The model's own capitalization is not converted.** Only the three figures named in step 6 are counted in the first country's currency.
- **Money is converted only here.** The core counts every payment in one unit, so a payment across the border is converted only in what this module reads.
- **The collapse does not come from step 5.** It came in the same year with step 5 switched off.

What should happen: while the hundred are buying into the second country, its currency should rise. The rise itself counts as earnings growth for the foreign owners, because they count earnings in their own currency. A dearer currency should slow their buying. When the buying slows, the currency should stop rising, the country's earnings growth should fall below that of the two countries together, and the foreign owners should start to sell. Their sales should lower the currency, the lower currency should lower the earnings they count, and the selling should feed itself until little is left to sell. The cheap currency should then draw buyers back. A fall of the currency should raise markups and prices in the second country.

---

## 38. Governments as owners

Name in the model: `sovereign_funds`

### What it is about

Some governments own parts of companies through an investment fund of their own, called a sovereign wealth fund. The module adds one such fund. It asks what a government does differently once it owns part of the largest firms.

Norway's fund receives the state's income from oil and gas and holds a small part of thousands of companies. Singapore's and China's funds are built from government surpluses. Temasek, the Public Investment Fund of Saudi Arabia and Mubadala of Abu Dhabi hold large or controlling stakes in a few companies. The module can run the last two kinds. A fund fed by oil is not yet modelled.

The fund is a government agency with money of its own. Every payment to and from it has a payer and a receiver.

### What the theory says

The book, chapter 13, "The state of capital" and its section "Sovereign owners?"; chapter 14, "Differential accumulation"; chapter 12, a note on the price of oil.

- What came before the funds: "Traditionally, capitalist governments treated their foreign reserves as a buffer for securing imports and protecting the currency. Consequently, the extra money was usually 'parked' in liquid foreign government bonds."
- How the funds arose: "Massive shifts in the global distribution of income gave rise to a significant concentration of foreign currency assets — first in the hands of oil-producing countries, and more recently also in the coffers of Asian governments". "These piles of cash made the lure of capital too difficult to resist, as a result of which many governments started to invest their holdings through a new institution: the 'sovereign wealth fund'".
- What they buy: the book quotes an official of Abu Dhabi on "maximizing risk-adjusted returns, relative to well-established market indices; taking a long-term view; avoiding leverage; and investing in a well-diversified portfolio", with "minority stakes in companies that have included no control rights".
- What it means: "By setting up and managing sovereign wealth funds, governments are further integrating, if not locking themselves, into the larger architecture of capitalist power." And "it is not clear how their investment and divestment decisions would differ from the business-as-usual policies of ExxonMobil, Bechtel or Samsung".

Chapter 14 states the test that every owner faces: "the goal is not to maximize but to exceed, not to meet but to beat".

A note in chapter 12 says that the value of the funds of oil-producing governments "swells and contracts with the ups and downs of petroleum prices".

### How real funds work

- **Who owns them.** The Santiago Principles define a sovereign wealth fund as "owned by the general government" (International Forum of Sovereign Wealth Funds, "What is a SWF?").
- **Norway's money.** "The government's net cash flow from petroleum activities has been transferred to the fund each year" (Norwegian Petroleum, "Management of revenues").
- **Norway's spending.** The government spends "only its expected real return – currently estimated to 3 %" (the same page). The Ministry of Finance lowered the estimate from 4 to 3 per cent in 2017.
- **Norway's holdings.** The fund owns "almost 1.5 percent of all shares in the world's listed companies" (Norges Bank Investment Management, "About the fund"). Its benchmark has been 70 per cent equities since 2017 (Ministry of Finance).
- **Norway's limit.** "The equity portfolio may not be invested in more than 10 per cent of the voting shares in an individual company" (Norges Bank, Investment Mandate, last amended 6 February 2019, section 3.2, paragraph 10).
- **Controlling stakes.** Temasek's Singapore companies are ones "in which we typically hold a shareholding interest of at least 20%" (Temasek Review, "Strategy"). The Public Investment Fund holds 62 per cent of Saudi Telecom (stc annual report 2025). Mubadala held 77.05 per cent of GlobalFoundries on 31 March 2026 (Schedule 13G).

### What the module does each year

1. **It judges the fund on the past year.** The verdict is the growth in the value of the shares the fund held, less the growth of the average capitalization of all firms. New money is not counted as growth. A fund that grew by 5 per cent while the average grew by 8 per cent has failed.
2. **It pays the government.** The fund pays the government 3 per cent of its value, out of the money it holds at the start of the year. If it holds less, it pays what it holds, and the module reports the shortfall. It never borrows and never sells to pay.
3. **It buys shares with all the rest of that money.** It pays the owners of firms the capitalization of the parts it buys, as the funds of the owners module do. What it buys depends on the mandate (see below). It sells nothing.
4. **It receives money during the year.** It holds that money until it spends it the next year:
   - its part of each firm's payout to owners, which the sales module (module 11) pays it;
   - with the surplus as its source, the government's money to spare, up to what the fund can still invest.
5. **A fund that trails wears down roadblocks.** Roadblocks are the model's name for the obstacles that resistance puts in the way of mergers. The module averages the verdict over the last five years. If the average is below zero, it publishes a number: 0.3, times the part of the fund's assets held as shares at the start of the year, times how far the fund trails. A fund that trails by 5 per cent a year or more counts as trailing completely. The resistance module (module 8) lowers the roadblocks by that number times their level.

A firm that closes takes the fund's stake with it. When a firm the fund holds part of is bought, the core gives the fund shares in the buyer for its part (Ledger.add_stakes). The fund's stake in the merged firm is then its stakes in both firms, valued at their capitalization at the start of the year, over the worth of both. For example, a stake of 10 per cent in a buyer worth 900 and of 5 per cent in a target worth 100 become 9.5 per cent of the merged firm, worth 1,000.

**Where the money comes from** (`funded_by`):

- **"surplus"**, the default. When the government has money to spare in a year, it pays the fund the part `surplus_part` of it before it repays any debt. The money to spare is what the government holds from earlier years, plus the year's taxes and other receipts less its spending. Taxes that the debt module collects to repay the holders of the debt are left out. The government pays the fund only out of what it has left after its other payments, so it never pays more than it holds. It pays the fund no more than the fund can still invest: the room left under each firm's limit after the year's buying, valued at the firm's capitalization. The rest of the surplus repays debt as any surplus does. In a year with no surplus the fund gets nothing new.
- **"none"**. No new money comes in. The fund lives on what its shares pay.
- **An oil take** is not yet modelled, though oil firms (`industries.oil_firms`) are now separate from arms firms.

With any source, the fund can start with a part of every firm (`start_stake`, 0 by default).

**What it buys** (`mandate`):

- **"index"**, the default. The fund buys the same additional part of every firm, new firms included, so it spends on each in proportion to its capitalization. No stake passes 10 per cent (`stake_cap`). Money that finds no room is spent on the firms that still have room.
- **"strategic"**. The fund buys towards half of every firm (`strategic_stake`) in the named industries (`strategic_industries`, by code, name or index), the same additional part of each, and buys nothing else.

Money that finds no room because every firm the fund may buy is at its limit, the fund pays to the government in the same year. The government spends it or repays its debt, as it does with any money it receives. The fund keeps nothing idle: at a year end it holds only what it received in that year. The one exception is the price of a stake in a firm that closes in the year, which nobody receives. The fund keeps that money until the next year.

**Owners do not spend what the fund holds.** The fund's part of each firm's payout comes out of what owners lay out on goods, as what owners pay into funds does (sales module, module 11). The price it pays owners for shares is no income to them, so they do not spend it on goods either.

**What owners saved.** In the sales account, what owners had is less by the fund's part of the payout. The fund pays out all it holds the next year, to owners for shares or to the government, which repays owners or spends it. So the account counts the rise over the year in the money the fund holds as owners' saving, held for them by the fund (`held_for_owners_by_agencies`). Without it, `owners_saved` would be below 0 by that rise. The funds of the owners module hold no money at the end of a year, because they put all they have left into shares (module 18, step 7a).

**An example.** At the start of the year the fund holds 100 of money and shares worth 2,000. The firms it may buy are worth 50,000 and all have room.

- It pays the government 3 per cent of 2,000, which is 60. It has 40 left.
- It buys 40 ÷ 50,000 = 0.08 per cent more of every firm. The owners of a firm worth 500 receive 0.40.
- During the year its shares pay it 70, and the government has 30 to spare, which it pays the fund. The fund ends the year with 100.
- Owners paid the fund 70 and received 40 for shares. They buy 30 less than they would have.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `funded_by` | "surplus" | Where the money comes from: "surplus" or "none" | This model's own choice among the kinds of fund above |
| `surplus_part` | 0 | The part of the government's money to spare that it pays the fund, up to what the fund can invest | 0 as in the United States, which has no national fund and repays debt with a surplus: the surpluses of 1998 to 2001 cut the debt held by the public by $452.8 billion (Congressional Research Service, RS20645). With 0 the fund receives and holds nothing. 1 as in Chile and Singapore. Chile's Fiscal Responsibility Law of 2006 sends the effective fiscal surplus into the Pension Reserve Fund, up to 0.5 per cent of last year's GDP, and the rest into the Economic and Social Stabilization Fund (Ministry of Finance of Chile). In Singapore, budget surpluses add to the past reserves, invested by GIC, the Monetary Authority of Singapore and Temasek (Ministry of Finance of Singapore). A country with no fund, such as the United States, repays debt with a surplus, which is 0. |
| `start_stake` | 0 | The part of every firm the fund holds at the start, for which it pays nothing | This model's own choice |
| `mandate` | "index" | What the fund buys: "index" or "strategic" | This model's own choice |
| `stake_cap` | 0.10 | The largest part of any firm the index fund holds | Norway's limit of 10 per cent of the voting shares in one company (Norges Bank, Investment Mandate, section 3.2) |
| `strategic_stake` | 0.5 | The stake the strategic fund buys towards | This model's own choice. The stakes reported above run from 20 to 77 per cent. |
| `strategic_industries` | `("211", "212", "213", "324")` | BEA codes, names or indices of the industries the strategic fund buys | This model's own choice: `industries.RESOURCE_CODES`, the mining, oil and gas, and petroleum-refining industries |
| `pays_government` | 0.03 | The part of its value the fund pays the government each year | Norway's fiscal rule since 2017: spending follows the expected real return of 3 per cent |
| `judged_over` | 5 | The number of years over which the verdict is averaged | This model's own choice. It represents "taking a long-term view". |
| `full_shortfall` | 0.05 | A fund that trails the average by this much a year counts as trailing completely | This model's own choice |
| `relief` | 0.3 | The part of the roadblocks worn down in a year when all the fund's assets are shares and it trails completely. At 0 the module only reports. | This model's own choice |

### What it reads from other modules and what it gives them

It reads each firm's capitalization and earnings, the money the fund holds, and the core's record of last year's transfers. The sales module pays it its part of each firm's payout.

It publishes these numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `sovereign_relief` | The number from step 5 | The resistance module (module 8). It reads 0 when this module is off. |
| `sovereign_verdict` | The verdict on the past year | Nobody |
| `sovereign_part` | The fund as a part of all capitalization | Nobody |
| `sovereign_stake_top` | The fund's part of the 100 largest firms. No rule uses it. | Nobody |
| `sovereign_dk` | The fund's value divided by the average capitalization of a firm | Nobody |
| `sovereign_rank` | The rank the fund would have if it were a firm | Nobody |
| `sovereign_money` | The money the fund held at the start of the year, as a part of all capitalization | Nobody |
| `sovereign_dependence` | The part of the fund's assets held as shares at the start of the year | Nobody |
| `sovereign_income_from_shares` | The part of last year's receipts that its shares paid | Nobody |
| `sovereign_received` | What the fund received last year, as a part of all income | Nobody |
| `sovereign_paid_government` | What the fund pays the government this year, as a part of all income | Nobody |
| `sovereign_shortfall` | What it could not pay the government, as a part of all income | Nobody |
| `sovereign_unspent` | Money that found no shares because every firm it may buy is at its limit, which the fund pays the government, as a part of all income | Nobody |

### What it changes in the default run

By default (`surplus_part` 0) the fund receives nothing and holds nothing, so it wears down no roadblocks. In the default run from 30,000 firms over 60 years, seeds 0 to 5, unemployment over the last 20 years is 4.9 per cent and 673 firms close a year, against 4.9 per cent and 667 with the earlier version of this module, whose reserve received money that nobody paid. Without that money nothing reaches the resistance module, which is the only difference: the earlier module with `relief` at 0 gives the same run, to the last digit, in seed 0.

With `surplus_part` at 1 (seed 0), the fund holds 9.1 per cent of all capitalization in year 60. Over the last 20 years it pays the government 0.41 per cent of all income a year. At a year end it holds at most 1.6 per cent of a year's income. Unemployment over the last 20 years is 5.0 per cent, against 4.8 per cent by default, and 809 firms close a year, against 679. Differential capitalization in year 60 is 97, against 134.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The surplus is paid in the year it arises.** The government repays its debt with any surplus in the same year, so it never holds money to pay the fund later.
- **A government that pays its surplus into the fund repays no debt with it.** With `surplus_part` at 1, only the taxes collected to repay the holders reduce the debt.
- **Money the fund cannot invest may not return to spending.** The fund pays it to the government the next year. In a year with a surplus the government repays debt with it, and owners do not spend repayments.
- **A merger does not count the premium in the fund's stake.** The core gives the fund shares worth its part of the price, premium included. The stake in the merged firm counts the two firms at their capitalization.
- **The fund buys from the owners of firms as a class.** It pays them in full for the parts it takes. A firm that closes in the same year takes the part with it.
- **There is no oil take yet.** Oil firms (`industries.oil_firms`) are separate from arms firms, so a future version can fund the agency from oil receipts.
- **The fund's buying does not raise the price of shares.**
- **There is one government agency.** The funds of different governments cannot be judged against each other.
- **The fund does not cross a border** when the second country module is on.
- **This module and the module on who owns the firms do not know of each other.**
- **Without the sales module the fund receives nothing from its shares.** No other module works out a payout.
- **Step 5 as a whole is this model's own.** The book says that the decisions of such an owner would not differ from business as usual. It does not name roadblocks or any other act of government.
- **The fund is judged against the average of all firms.** The index fund is nearly the same thing as the list of firms, so it could not be judged against that list.

---

## 39. Synchronisation of regimes

Name in the model: `synchronisation`

It only measures. A run with it gives exactly the figures of a run without it.

### What it is about

The book says that the largest firms beat the average in two main ways, which it calls regimes. In a breadth regime they grow by buying other firms. In a depth regime they raise prices faster than others while unemployment is high, which the book calls stagflation. The book says that the two regimes take turns, and that over the last century the turns came to fall in the same years in every sector and every country.

The module measures whether that happens in a run. Suppose mergers in steel, banking and retail all surge in the same years and all dry up in the same years. Then the sectors are in step, and the module reports a figure near 1. If each sector has its surges in different years, it reports a figure near 0.

The figure is a correlation. A correlation of 1 means that two series rise and fall together. A correlation of 0 means that they are unrelated. A correlation of minus 1 means that one rises when the other falls.

### What the theory says

The book, chapter 14, "Spread, integration, oscillation"; chapter 17, "Amalgamation versus stagflation", with Figure 17.1, its notes and an endnote. Nitzan and Bichler, *The Global Political Economy of Israel* (2002), chapter 2. Bichler and Nitzan, "Francis' Buy-to-Build Estimates for Britain and the United States" (2013).

Chapter 14 names three features of differential accumulation, which is the book's name for growing faster than the average. They are its spread, its integration and its alternating regimes.

- Integration means that the buying and selling of capital "transcends its original industry, sector and, finally, home country, resulting in a progressive convergence of accumulation benchmarks across these different universes". A benchmark is the average that owners measure themselves against.
- "The first two processes work to reinforce one another; and their unfolding makes the breadth–depth cycles ever more interdependent and synchronized across sectors and societies."

Chapter 17 gives the history:

- Differential accumulation "first became important in certain sectors in the United States and Europe".
- But "the spread was very uneven; and so, despite high capital mobility, initially the cyclical regimes in different sectors and countries were disjoined and out of step with one another".
- "It was only later — with the gradual proliferation and deepening of business principles and the ideology of discounting, with the progressive breaking of sectoral envelopes, and with the growing globalization of ownership — that differential accumulation became the compass of modern capitalism", and only then that "breadth and depth grew more stylized and inversely synchronized". An envelope is the book's word for a boundary around the firms that a buyer can reach.

The book measures this for the United States taken whole:

- An endnote says: "the 30-year moving correlation between the stagflation and amalgamation indices in Figure 17.1 (with the latter index expressed as a natural log and measured as a deviation from its time trend) tightened almost to the fullest: it changed from a positive 0.06 in 1927 (virtually no correlation) to a negative 0.95 in 2007 (a nearly perfect inverse correlation)".
- The amalgamation index is the money spent on mergers divided by the money spent on new buildings and equipment.
- The stagflation index is "the average of: (1) the standardized deviations from the average rate of unemployment; and (2) the standardized deviation from the average rate of inflation". A standardized deviation is the distance of a reading from the average of its series, counted in the usual size of that series' swings.
- Both "are shown as 5-year moving averages".

For countries the sources offer two charts:

- The 2013 paper finds that the indices of Britain and the United States move together. It says that this "corroborate[s] our suggestion that, over time, the global spread of differential accumulation helps synchronize the breadth-depth cycles across different countries".
- The Israel book says that Israel's "cycle of breadth and depth was initially out of step with the rest of the world", and describes a "gradual shift from divergence to convergence".

These sources give no measure of how closely the regimes of different sectors move together.

### What the module does each year

A module sees the list of firms only as it stood at the start of the year, so everything below describes the year before.

1. **It finds the firms that were bought.** It gives every firm a serial number. A firm that was in the list a year ago and is gone now was bought in a merger, because no module removes firms in any other way. The module counts that firm's employees as merger volume of the sector the firm was in.
2. **It records two numbers for each of the twenty sectors.** The first is the employees of the firms bought, as a part of the sector's employees. The second is the rise in the sector's price level, which is the average price of its firms weighted by their employees. When the second country module is on, it records the same two numbers for each country.
3. **It records the book's two indices for the whole economy.** The amalgamation index is the employees of the firms bought, divided by the number of people newly hired. The stagflation index is the average of standardized unemployment and standardized inflation.
4. **It smooths every series.** Each reading becomes the average of the last five years. Each correlation is then taken over the last thirty smoothed readings. Until thirty exist, which takes 35 years, the module publishes blanks.
5. **It publishes seven correlations and shares.** The table under "What it reads from other modules and what it gives them" lists them.

**An example.** A sector has 50,000 employees. In the year, firms with 500 employees are bought there, and the sector's price level rises from 2.00 to 2.06.

- The sector's merger volume is 500 ÷ 50,000 = 0.01.
- Its price rise is 3 per cent.
- The module does this for all twenty sectors every year, and smooths each series over five years.
- Thirty-five years into the run it can compare sectors. If the smoothed merger volumes of two sectors rise and fall in the same years, their correlation is near 1. The module reports the average of that figure over all 190 pairs of sectors.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `window` | 30 | The number of years over which each correlation is taken | The book, chapter 17, the note on Figure 17.1: "the 30-year moving correlation between the stagflation and amalgamation indices" |
| `smooth` | 5 | The number of years averaged before correlating | The book, Figure 17.1: "5-year moving averages" |
| `least_index` | 0.0001 | The smallest amalgamation index that is used. The module takes the logarithm of the index, which a ratio of zero does not have. | A plain limit with no source |

### What it reads from other modules and what it gives them

It reads:

- `merger_volume`, the employees of the firms bought in the year as a part of all employees, from the merger module (module 4)
- `new_hires`, the number of people newly hired, from the green-field module (module 3)
- `unemployment`, which the core publishes
- the country number that the second country module gives each firm
- each firm's employees, sector and price

It publishes eight numbers. No module reads any of them.

| Name in the code | What it is |
|---|---|
| `sync_mergers_sectors` | The average correlation between the merger volumes of every pair of sectors |
| `sync_prices_sectors` | The average correlation between the price rises of every pair of sectors |
| `sync_inverse_sectors` | The average, over sectors, of the correlation between a sector's own merger volume and its own price rise. The book's alternation of regimes would show as a figure near minus 1. |
| `sync_sectors_merging` | The part of the sectors in which any firm was bought during the thirty years |
| `sync_breadth_depth` | The book's own measure for the whole economy: the correlation between the stagflation index and the logarithm of the amalgamation index, after the trend of that logarithm has been taken out |
| `sync_mergers_countries` | The correlation between the merger volumes of the two countries. It is blank without the second country module. |
| `sync_prices_countries` | The correlation between the price rises of the two countries. It is blank without the second country module. |
| `sync_years` | The number of years recorded so far |

### What it changes in the default run

Leaving it out gives the same run in every seed. It is a readout.

Its own figures, averaged over the last 20 years and the six seeds: merger synchronisation across sectors 0.564; price synchronisation across sectors 0.746.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The book applies its measure to one country taken whole.** The window of thirty years, the smoothing over five years, the two indices and the use of a correlation are the book's. Applying a correlation to pairs of sectors and to two countries is this model's own.
- **A sector's price rise is used as its depth.** The book's depth regime is stagflation, which includes unemployment, and the model has no unemployment by sector.
- **A merger is counted in the sector of the firm that was bought,** not of the buyer. That is this model's own choice.
- **The amalgamation index is counted in employees,** as elsewhere in the model. The book counts money.
- **The trend is taken inside each window of thirty years.** The book takes it over the whole century.
- **The module does not measure integration.** It cannot measure the convergence of benchmarks, because the model has one normal rate of return and one average for all sectors. It cannot measure how far ownership is spread across sectors, because a firm has one industry. The nearest thing is the openness of the sector boundary, which module 9 sets. Module 9 sets the boundaries between industries, sectors and countries..
- **The model cannot show sectors that start out of step.** A run starts with twenty sectors that are alike, one wage, one level of unemployment and one choice between buying firms and raising prices (module 7) for the whole economy. Price rises therefore move together in all sectors from the first year, and every sector starts its first wave of mergers in the same year. The cause lies in the starting position and not in this module.
- **A firm founded in the second country is counted in the first country for its first year.**

What should happen: if the theory holds inside the model, the correlation between the sectors' merger volumes should start high, drift down as chance makes the first wave run out at different dates in different sectors, and rise again when the sector boundary opens. The book's own measure for the whole economy should move toward minus 1. With the second country behind a shut border, the two countries should move together only as far as the single wage and the single choice between buying firms and raising prices make them.

---

## 40. The power index and systemic fear

Name in the model: `fear`

Alone it only measures, and the run gives exactly the figures of a run without it. Together with the hype module (module 19) it also changes how owners price firms.

### What it is about

The module measures two things that Bichler and Nitzan define. The first is the power index: the price of shares in the largest firms divided by the wage. It says how far owners stand above the people who work for them. The second is systemic fear: owners' fear that the whole order which makes them rich might break down.

The authors argue that the two go together. Think of a share market that has climbed for years while wages stood still. Owners have never been so far above everyone else, and this makes them nervous. They stop trusting forecasts of profits ten years ahead, and price each company on the profit it reports this year.

The module measures both things in a run. With the hype module on, it also makes owners behave in that way when the power index stands far above its own past average.

### What the theory says

Shimshon Bichler and Jonathan Nitzan, "A CasP Model of the Stock Market" (2016), sections 5.1, 5.3, 6.1, 6.2, 6.5 and 6.6. Bichler and Nitzan, "Systemic Fear, Modern Finance and the Future of Capitalism" (2010), for an earlier way of measuring fear.

The power index (the 2016 paper):

- It is defined "as the ratio between the S&P 500 price index and the average wage rate, normalized with its historical mean=100". The S&P 500 is an index of the share prices of 500 large United States corporations.
- The authors say that they "compare not overall purchasing power and income services, but merely prices".
- The two prices "represent a conflict: the clash between those who own the capitalized means of power and those who are controlled by them".
- The wage rate is used "not as a measure of productivity or wellbeing, but as a benchmark against which to gauge the differential power of owners".

Why the index returns toward its average, and where it stops:

- The paper says that "it is easier for capitalists to augment their power when the power index is at one or two standard deviations below its average ... than when the index is one or two standard deviations above it". A standard deviation is the usual size of the swings of a series around its average.
- "It is this changing intensity of resistance ... that makes our power index mean reverting".
- On the limit, the paper says that "it seems that two standard deviations above the mean is the historical asymptote, or limit, of capitalized equity power in the United States".
- It follows that "when capitalized power approaches its asymptotes, capitalists have good reason to fear their very own power".

Systemic fear:

- It is "an apprehension that the current mode of power might crumble".
- It is known by what owners do. Owners "effectively negate and abandon their core ritual of forward-looking capitalization; and we can know the degree to which they negate this ritual by the extent to which their asset pricing comes to depend on current rather than future earnings".
- The systemic fear index is computed by "(1) computing the 12-month trailing correlation between price and EPS (earnings per share) of the S&P 500 index; (2) calculating the ten-year trailing average of the 12-month moving correlation". A correlation is a number between minus 1 and 1 that says how closely two series move together.
- The index runs "from a Pearson coefficient of 0 (or less), which indicates that forward-looking capitalists do not fear for their system, to a Pearson coefficient of +1".
- The 2010 paper had instead correlated "the annual rates of change of equity prices and current earnings per share".

How the two are tied:

- The 2016 paper reports that the two indices move together, with a correlation of 0.83 over 132 years: "the greater the capitalized power of equity owners relative to the underlying population, the greater their systemic fear and therefore the greater their reliance on current earnings when pricing their stocks".
- The reason it gives: when the profit share and "the level of hype are already high and income volatility and the normal rate of return already low", then "increasing it further ... becomes harder and harder", and "since the future is too bleak to rely on, this reassurance can come only from current profit".

These sources give the two definitions, one figure for the limit and the direction of the tie. They give no rule that turns the distance of the power index from its average into a degree of fear.

### What the module does each year

A module sees the list of firms only as it stood at the start of the year, so every reading describes the year before. Dominant capital here is every firm weighted by its concert: the part of its industry with which it acts, through a body or alone (sabotage module, step 7). The power index feeds the hype module, so it must not rest on a rank or a count of firms.

1. **It works out the power index.** The model has no shares. The module takes the price of a share to be the capitalization of all firms divided by their employees, each firm weighted by its concert. The power index is that price divided by the wage.
2. **It compares the index with its own past.** It keeps every yearly reading since the start of the run. It publishes the index with the average of those readings set to 100. It also works out the distance of this year's reading from the average, counted in standard deviations. It uses the logarithms of the readings for this. Until thirty readings exist, the distance is published as 0.
3. **It marks the limit.** The limit is two standard deviations above the average. The module publishes the gap between the index and the limit, and counts the years in which the index stood at or above it.
4. **It measures the fear index.** It records the share price from step 1 and the earnings for each employee, weighted in the same way. The fear index is the correlation, over the last ten years, between the yearly change of that price and the yearly change of those earnings. A reading near 1 means that capitalization followed current earnings. A reading near 0 means that it did not.
5. **It publishes a degree of fear between 0 and 1.** The degree is 0 when the power index is at or below its average. It rises in a straight line with the distance from step 2, and it is 1 at the limit.
6. **The hype module acts on that degree.** The hype module moves each firm's multiple every year. The multiple is the earnings that owners expect divided by the earnings that have arrived. With this module on, the hype module multiplies every such movement, up or down, by one minus the degree of fear. At the limit the multiples stand still, so owners price each firm on its current earnings alone.

**An example.** Weighted by concert, firms have a capitalization of 50,000,000 and employ 1,000,000 people. The wage is 1.

- The price of a share is 50,000,000 ÷ 1,000,000 = 50, and the power index is 50 ÷ 1 = 50.
- The readings of the run so far put this year's index 1.2 standard deviations above their average.
- The degree of fear is 1.2 ÷ 2 = 0.6.
- The hype module had worked out that a firm's multiple should rise by 0.05 this year. It now raises it by 0.05 × (1 − 0.6) = 0.02.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `ceiling` | 2.0 | How many standard deviations above its average the power index meets its limit. Fear is complete there. | A plain setting. The 2016 paper says "it seems" that this level is "the historical asymptote" of the index in the United States. The module uses the figure for something else: the level at which fear is complete, for an index of the model's own, measured against the history of the run. |
| `calm` | 0.0 | The distance from the average, in standard deviations, at or below which there is no fear | This model's own choice |
| `least_years` | 30 | The number of readings needed before the average and the standard deviation are used | This model's own choice |
| `window` | 10 | The number of years over which price and current earnings are correlated | The 2016 paper averages over ten years. Its use on yearly changes is this model's own. |
| `link` | 1.0 | The part of the degree of fear that is passed to the hype module. At 0 the module only measures. | This model's own choice |
| `top` | 100 | Kept so that old settings still load; no rule or readout uses it | |

### What it reads from other modules and what it gives them

It reads each firm's employees, earnings and capitalization, and the wage. It reads nothing that another module publishes.

It publishes seven numbers.

| Name in the code | What it is | Who reads it |
|---|---|---|
| `power_fear` | The degree of fear from step 5, times the setting `link` | The hype module. It reads 0 when this module is off. |
| `power_index` | The power index from step 1 | Nobody |
| `power_index_100` | The power index with the average of the run so far set to 100 | Nobody |
| `power_distance` | The distance of the index from its average, in standard deviations | Nobody |
| `power_ceiling_gap` | The limit less that distance. It is blank until thirty readings exist. | Nobody |
| `power_years_at_ceiling` | The number of years so far in which the index stood at or above the limit | Nobody |
| `fear_index` | The fear index from step 4. It is blank until ten years of changes exist. | Nobody |

The hype module also reads a number named `systemic_fear`, which the eruptions module publishes. The two numbers are separate and have different names.

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- unemployment over the last 20 years 4.9 per cent against 4.7 per cent
- firms at the end 35,073 against 38,717
- firms that close in a year 2.2 per cent against 1.6 per cent
- markup of the top 100 0.216 against 0.230
- breadth 77 against 85

Its own figures, averaged over the last 20 years and the six seeds: fear index 0.851; years at the ceiling 0.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The paper supplies the measures and no rule.** The ratio of share prices to the wage, the average set to 100, the two standard deviations and the ten years come from the paper. Steps 5 and 6 are this model's own: no fear at or below the average, a straight line, and complete fear at the limit.
- **The share price is a stand-in.** Taking the capitalization of the top 100 for each of their employees as the price of a share is this model's own.
- **The module knows only the run so far.** The authors look back over 132 years of US data. Early in a run the index has hardly varied, so a slow steady rise can be read as standing at the limit. Waiting for thirty readings was meant to prevent this. With ten readings it happened in trials, and with 300,000 firms it happens with thirty as well (see below).
- **The fear index is measured differently from the paper's.** The model has no months. The module correlates yearly changes over ten years, where the 2016 paper correlates monthly levels over twelve months and averages ten years of those.
- **Holding the multiple still is this model's own.** The paper says that pricing comes to depend on current earnings. It does not say that forecasters stop correcting their forecasts.
- **Resistance is not told.** The paper says that resistance is what turns the index back from its limit. This module tells the resistance module nothing, so only what the model already contains turns the index back.
- **Only hype is tied to the index.** The paper also names the profit share, risk and the normal rate of return as things that become harder to move near the limit.

What should happen: without the hype module the run should be unchanged, and the fear index should stand near 1 in every year. With the hype module on and `link` at 0, the fear index should be well below 1, because multiples then move apart from current earnings. With `link` at 1, the fear index should be higher in the years when the power index stands above its average. The power index should reach its limit in a period of stagflation, because a period raises earnings for each employee faster than the wage.

---

## 41. Capitalization against buildings and equipment

Name in the model: `plant`

It only measures. No module reads its numbers, and a run with it gives exactly the figures of a run without it.

### What it is about

Most economists say that a firm is worth, in the end, what its factories and machines are worth. The book disagrees. The module keeps a rough running total, in money, of the buildings and equipment that hiring has paid for. Each year it compares the capitalization of all firms with that total.

Think of a company whose buildings and machines would cost 1 billion to buy again, and whose shares and debts are priced at 3 billion. Economists call the ratio of the two, here 3, Tobin's Q. If capitalization mirrored the value of buildings and equipment, the ratio would be 1 and would stay there.

The running total cannot change a run. In the model, as in the book, a firm's capitalization comes from its earnings, its hype and its risk, and from nothing else.

### What the theory says

The book, chapter 10, the sections "Tobin's Q: adding intangibles", "Boom and bust: adding irrationality" and "The gods must be crazy", with Figures 10.2, 10.3 and 10.4 and an endnote on series adjusted for prices; chapter 12, a passage on book value; chapter 15, the section "Tobin's Q" with Figure 15.3, and the last note of the Data Appendix.

The measure and its level (chapter 10):

- Figure 10.2 "takes the market value of all outstanding corporate stocks and bonds and divides it by the current replacement cost of corporate fixed assets (plant and equipment)". The replacement cost is what the buildings and equipment would cost to buy again at today's prices.
- If capitalization mirrored the value of buildings and equipment, the ratio "should have been 1".
- In fact "the historical mean value of the series is not 1, but 1.24", and "over the past 75 years it has oscillated between a low of 0.6 and a high of 2.8".
- The book finds no reason for the level: "the question remains as to why Tobin's Q should average 1.24, rather than 1.01 or 20".

How the two grow (chapter 10, Figure 10.4):

- Both growth rates are "smoothed as 10-year moving averages".
- "The gyrations of capitalization, instead of amplifying those of 'real' assets, move in exactly the opposite direction."
- These are "very long-term waves of roughly 30-year duration", and "whenever the growth rate of 'real' assets decelerates, the growth rate of capitalization accelerates, and vice versa".
- The book gives the dates: "during the 1940s and 1970s, when the dollar value of 'real assets' expanded the fastest, capitalists saw their capitalization growth dwindle".

Why buildings and equipment cannot be counted as a quantity:

- The book holds that "a collection of capital goods cannot have a definite physical quantity".
- The book makes the comparison only by assuming, for the sake of argument, "that the material quantity of capital goods (whether that quantity 'exists' or not) can be measured by their prices".
- Chapter 12: "on the company books, physical assets are recorded not at current market value, but at cost", and "the very cost of producing plant and equipment is already a manifestation of systemic conflict and struggle".

Building and buying (chapter 15):

- The book defines building: "we use the term 'green-field investment' to denote the purchase of newly produced plant and equipment. The production of these items is distinct from the process of accumulation."
- In a merger "no new capacity is created".
- The ratio rises and falls together with the ratio of buying to building, so "Tobin's Q turns from a cause to a consequence: it goes up when investors happen to buy and down when they decide to build".

The conclusion of chapter 10: "For the capitalist, the real thing is the nominal capitalization of future earnings. This capitalization is not 'connected' to reality; it is the reality."

The book gives the measure, three figures for its level, the ten-year smoothing and the length of the waves. It gives no rule for how much equipment a new employee needs, for how equipment wears out, or for the size of the opposite movement.

### What the module does each year

The module keeps the running total as one sum for the whole economy. In the steps below, the price level is the average price of all firms, weighted by their employees. A module sees the list of firms only as it stood at the start of the year, so every reading describes the start of the year.

1. **In the first year it sets the total.** The total equals the capitalization of all firms. The module divides it by the number of employees and by the price level. The result is the cost of equipment for one employee in first-year prices. It stays fixed for the whole run.
2. **Each later year it adds equipment for the people hired.** It counts the people newly hired in every industry that grew in the year before. The equipment bought for them costs their number, times the cost for one employee, times the price level. A merger builds nothing, so it adds nothing.
3. **Equipment wears out.** Each year 5 per cent of the equipment wears out. The module replaces the worn equipment of people who are still employed, at today's prices. Equipment whose employees were dismissed wears out and is not replaced.
4. **It keeps the total in two ways.** The total at current cost is revalued every year by the rise in the price level, which is what the book's "current replacement cost" does. The total at cost adds each year's building and replacement at the prices paid and never revalues them, as a company's own books do.
5. **It reports.** It publishes the capitalization of all firms divided by each total, the two growth rates, and how closely they move together. The table under "What it reads from other modules and what it gives them" lists the numbers.

**An example.** In the first year all firms together have a capitalization of 5,000,000 and 1,000,000 employees, and the price level is 1.

- The total is 5,000,000, and equipment for one employee costs 5.
- In the second year 20,000 people are hired in the industries that grew, and the price level is 1.04. New equipment costs 20,000 × 5 × 1.04 = 104,000.
- The total at current cost is first revalued to 5,000,000 × 1.04 = 5,200,000. Of that, 5 per cent wears out, which is 260,000. All of it belongs to people still employed, so all of it is replaced.
- The total at current cost becomes 5,200,000 − 260,000 + 260,000 + 104,000 = 5,304,000.
- The total at cost is not revalued. It becomes 5,000,000 − 250,000 + 260,000 + 104,000 = 5,114,000.
- If capitalization is now 5,600,000, the ratio is 5,600,000 ÷ 5,304,000 = 1.06 at current cost and 1.10 at cost.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `start_ratio` | 1.0 | Capitalization divided by the total in the first year | This model's own choice. The book says the ratio would be 1 if capitalization mirrored buildings and equipment. |
| `wear` | 0.05 | The part of the equipment that wears out each year | This model's own choice |
| `smooth` | 10 | The number of years over which each growth rate is averaged | The book, Figure 10.4: "10-year moving averages" |
| `window` | 30 | The number of years over which each correlation is taken | This model's own choice. The book says its waves are "of roughly 30-year duration". |
| `smooth_ratio` | 5 | The number of years over which the ratio and the ratio of buying to building are averaged before they are compared | The book, Figure 15.3, which shows 5-year moving averages |

### What it reads from other modules and what it gives them

It reads:

- `industry_growth`, the growth in employment of each industry in the year before, and `new_hires`, the number of people newly hired, both from the green-field module (module 3)
- `merger_volume`, the employees of the firms bought in the year as a part of all employees, from the merger module (module 4)
- each firm's employees, industry, price and capitalization

It publishes thirteen numbers. No module reads any of them.

| Name in the code | What it is |
|---|---|
| `plant_ratio` | The capitalization of all firms divided by the total at current cost. This is the ratio of the book's Figure 10.2. |
| `plant_ratio_at_cost` | The capitalization of all firms divided by the total at cost |
| `plant_ratio_mean`, `plant_ratio_low`, `plant_ratio_high` | The average, the lowest and the highest value of `plant_ratio` so far |
| `plant_record`, `plant_record_at_cost` | The two totals |
| `plant_built` | The equipment bought and replaced in the year |
| `plant_idle` | The part of the total at current cost that has no employee |
| `plant_growth_capitalization`, `plant_growth_record` | The yearly growth of capitalization and of the total at current cost, each averaged over the last ten years, as in Figure 10.4 |
| `plant_growth_correlation` | The correlation between those two averaged growth rates over the last thirty years. A correlation of 1 means that two series rise and fall together, and minus 1 means that one rises when the other falls. The book's finding would show as a figure near minus 1. |
| `plant_buy_build_correlation` | The correlation, over the last thirty years, between `plant_ratio` and the employees of firms bought divided by the people newly hired, both averaged over five years, as in Figure 15.3 |

### What it changes in the default run

Leaving it out gives the same run in every seed. It is a readout.

Its own figures, averaged over the last 20 years and the six seeds: capitalization against equipment 1.88.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The book gives the measure and no rule for the running total.** The ratio, the current-cost basis and the two smoothings are the book's. Everything else is this model's own.
- **The starting ratio of 1 is a convention.** The book says the level of the ratio has no explanation. Only the movement of the ratio in a run carries meaning.
- **The total is a count of people hired, stated in money.** The book denies that equipment has a material quantity. The model counts employees and nothing else, so the module gives every employee the same fixed cost of equipment.
- **Equipment is priced at the average price of all firms.** That is this model's own choice.
- **The rate of wear is this model's own,** and so is replacing worn equipment only where employees remain.
- **Hiring is counted industry by industry,** so dismissals in one industry do not cancel building in another. The module adds new equipment for every hire, even when idle equipment stands elsewhere.
- **The capitalization of all firms takes the place of the book's "stocks and bonds".** The debt module (module 2) divides a firm's earnings into interest and profit, so the capitalization of a firm already covers both.
- **The correlation and its thirty years are this model's own.** The book shows a chart and reports no figure.
- **The total is one sum for the whole economy.** A total kept firm by firm would lose the equipment of every firm that is bought. The module therefore cannot show the book's comparison of Microsoft with General Motors, and it cannot report the ratio for the largest firms alone.
- **Some hiring is not counted as building:** people hired by module 17 (war and the armed forces), and people who arrive through the privatisation module.
- **Three modules did not bring the opposite movement.** With the module for the normal rate of return added, the ratio swung between 0.66 and 5.02 and the correlation stayed between 0.43 and 0.97. With the hype and risk shaping modules added, it stayed between 0.45 and 0.72.

What should happen: the ratio should leave 1 and not return to it, because nothing in the model ties capitalization to equipment. The book's opposite movement is not expected from the basic set of modules. That set holds the normal rate of return fixed and hype at 1, so the model has little that could lower capitalization while prices rise. The opposite movement might appear with the modules for the normal rate of return, for hype and for risk.

---

## 42. Other measures of concentration

Name in the model: `concentration_measures`

It only measures. No module reads its numbers, and a run with it gives exactly the figures of a run without it. The table that `full.py` prints has no column for them. To print them every five years, run the module's own file: `python modules/concentration_measures.py 60000 119`, where the numbers are the number of firms at the start, the number of years and, if you add a third, the seed.

The core reports the Gini and Herfindahl-Hirschman indices of capitalization, earnings and employees every year as well, with the same formulas, in every run (see "What the core reports about the spread of firms"). This module adds the comparison of those indices with the top 100's share and with differential capitalization.

### What it is about

There are several ways to say how unequal firms are in size, and they can disagree. The module measures the same list of firms in four ways each year, so that you can watch the measures move apart.

Think of a country where the 100 largest firms hold 40 per cent of everything. Then 100,000 small shops open. The share of the 100 falls a little, because the total has grown. But each of the 100 is now larger against the typical firm than before, because the typical firm has become smaller. One measure says the giants lost ground. Another says they gained.

The book argues that the second measure is the one that shows power. That measure is the model's main result, differential capitalization.

### What the theory says

The book, chapter 14, the sections "Dominant capital", "Aggregate concentration" and "Differential measures", with Equation (1), Table 14.1 and Figures 14.1 and 14.2; chapter 15, a remark that new firms are smaller than the average, and a passage on the limit of merger.

Two measures use every firm. The Gini index is 0 when all firms are equal and close to 1 when one firm holds everything. The Herfindahl-Hirschman index adds up the square of every firm's share of the total. The book names both and sets them aside:

- "The most elegant solution is to not delineate it all, and instead use an integral index such as Gini or Herfindahl-Hirschman (HH). The advantage of these indices is that they take into account the entire distributional pattern of companies, so there is no need to set an arbitrary cut-off point. But integral indices also have two important deficiencies: they require detailed data that often do not exist, and they are difficult to reconcile intuitively with the binary notion of differential accumulation." Differential accumulation is the book's name for growing faster than the average.

The book then uses the hundred largest firms. Its first measure is their share of the total, which it calls aggregate concentration:

- It is "the per cent share of the top 100 firms ranked by market capitalization in the relevant corporate universe".
- "In the early 1950s, the top 100 firms accounted for 40 per cent of all market capitalization. By the early 2000s their share was 60 per cent". Their share of profit rose from 23 to 53 per cent.

The book shows what this share is made of. Let s be the average size of one of the largest firms, n their fixed number, S the average size of all firms and N the number of all firms. Equation (1) says that the share equals (s ÷ S) times (n ÷ N).

- The book says that "over time these two ratios tend to trend in opposite directions. Whereas (s/S) tends to increase as large firms grow bigger while small firms do not, (n/N) tends to fall since the number of dominant-capital firms remains fixed while the overall number of firms keeps rising. In many instances, the rise in N is so fast that the aggregate concentration ratio ends up moving sideways or even down." Dominant capital is the book's name for the largest firms and their allies in government.
- The fall is misleading: "an increase in the number of small firms causes aggregate concentration to decline — yet that very increase fractures the sector even further, causing the relative power of dominant capital to rise".
- "The relevant measure of power, therefore, is not aggregate but disaggregate. What we need to compare are not the totals, but the 'typical' units that make up those totals — i.e. the relevant (s/S) in Equation (1)."

That ratio, s ÷ S, is the differential measure. The book reports that it rose from "nearly 7" to "around 35" for capitalization against listed firms, and from 1,667 to 31,325 for profit against all firms.

Chapter 15 describes the opposite limit, in which large firms can only buy each other and "dominant capital has grown so big it is the average".

The book gives the share of the top hundred and the differential measure exactly. It gives no formula, no figure and no chart for the Gini index or the Herfindahl-Hirschman index. It describes the case in which the share falls while the differential measure rises. It does not describe a case in which the share rises while the differential measure falls.

### What the module does each year

In the steps below, "the top 100" are the 100 firms with the highest capitalization, ranked afresh each year. The same 100 are used for every measure. A module sees the list of firms only as it stood at the start of the year, so every reading describes the start of the year.

1. **It works out the share of the top 100.** The share is their total divided by the total of all firms. The module works it out for capitalization, for earnings and for employees.
2. **It works out the differential measure.** This is the average of the top 100 divided by the average of all firms. The module works it out for capitalization and for earnings.
3. **It works out the number ratio.** This is 100 divided by the number of all firms. By the book's Equation (1), the share always equals the differential measure times the number ratio.
4. **It splits the year's change in the share into two parts.** It publishes the change over the year in the logarithm of the share, of the differential measure and of the number ratio. The first always equals the sum of the other two. A change in a logarithm is close to the percentage change divided by 100.
5. **It works out the Gini index** over all firms, for capitalization and for earnings.
6. **It works out the Herfindahl-Hirschman index** over all firms, for capitalization and for earnings. It also publishes 1 divided by the index. That is the number of equal firms that would give the same index.
7. **It counts the years in which measures parted.** It counts the years so far in which the share of capitalization fell while differential capitalization rose, which is the case the book describes. It counts the years in which the share rose while differential capitalization fell. It also counts the years in which the top 100's share of employees and differential capitalization moved in opposite directions.

The module uses no random numbers.

**An example.** There are 300,000 firms, and the top 100 hold 2 per cent of all capitalization.

- The number ratio is 100 ÷ 300,000 = 0.00033.
- The differential measure is 0.02 ÷ 0.00033 = 60. A typical top-100 firm is worth 60 times a typical firm.
- A year later there are 330,000 firms, and the differential measure has risen to 63.
- The share is now 63 × 100 ÷ 330,000 = 1.91 per cent. It has fallen although the differential measure rose.
- In logarithms, the differential measure changed by +0.049 and the number ratio by −0.095. The share changed by their sum, −0.046.
- The module adds one to its count of years in which the share fell while the differential measure rose.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `top` | 100 | How many firms count as the largest | The book, chapter 14 |

### What it reads from other modules and what it gives them

It reads each firm's employees, earnings and capitalization. It reads nothing that another module publishes.

It publishes eighteen numbers. No module reads any of them.

| Name in the code | What it is |
|---|---|
| `conc_firms` | The number of firms |
| `conc_number_ratio` | 100 divided by the number of firms |
| `conc_share_cap`, `conc_share_earnings`, `conc_share_employees` | The top 100's share of all capitalization, of all earnings and of all employees |
| `conc_diff_cap`, `conc_diff_earnings` | The differential measure for capitalization and for earnings |
| `conc_gini_cap`, `conc_gini_earnings` | The Gini index for capitalization and for earnings |
| `conc_hh_cap`, `conc_hh_earnings` | The Herfindahl-Hirschman index for capitalization and for earnings |
| `conc_hh_equal_firms` | 1 divided by the Herfindahl-Hirschman index for capitalization |
| `conc_change_share`, `conc_change_diff`, `conc_change_number` | The year's change in the logarithm of the share of capitalization, of the differential measure and of the number ratio |
| `conc_years_share_down_diff_up` | The years so far in which the share of capitalization fell while the differential measure rose |
| `conc_years_share_up_diff_down` | The years so far in which the share rose while the differential measure fell |
| `conc_years_apart_employees` | The years so far in which the share of employees and differential capitalization moved in opposite directions |

### What it changes in the default run

Leaving it out gives the same run in every seed. It is a readout.

Its own figures, averaged over the last 20 years and the six seeds: Gini index of capitalization 0.835; equal firms equivalent 353.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **The book supplies two of the four measures.** The share of the top hundred, the differential measure, the ranking by capitalization and Equation (1) are the book's. The formulas for the Gini index and the Herfindahl-Hirschman index are the usual ones. The book names the indices and does not write them out.
- **The two indices are applied to the whole economy, across all industries.** The Herfindahl-Hirschman index is commonly used inside one market. The book speaks of "the entire distributional pattern of companies", so the module uses all firms.
- **Four things are this model's own:** the number of equal firms, the share of employees, which the book does not chart, and the three counts of years.
- **The module cannot say what the theory makes of the two indices.** The book says they are hard to reconcile with differential accumulation and does not say how. The module shows how they move in the model.
- **The share of employees is not the share in Equation (1).** The table that `full.py` prints shows the top 100's share of employees. That share and differential capitalization can part for a reason that Equation (1) does not cover: capitalization also depends on earnings for each employee and on risk.

What should happen: during the wave of mergers all four measures should rise together, because mergers enlarge the largest firms and the number of firms grows slowly. When many small firms are founded, the book's case should appear: the number ratio falls quickly, the share of the top 100 falls, and the differential measure rises. The Herfindahl-Hirschman index should hardly notice the new firms, because the square of a very small share is close to nothing.

---

## 43. Counter-cyclical government spending

Name in the model: `slump_spending`

### What it is about

Without this module, fiscal stabilization during downturns is purely automatic: statutory tax revenues decline with income while unemployment benefit outlays rise. This module adds discretionary counter-cyclical government spending: high unemployment paired with popular resistance presses the government to expand purchases from firms, while budget deficits create pressure to scale that stimulus back.

For example, when unemployment reaches 12 per cent (roughly a 7.4 per cent shortfall below 95 per cent employment) and popular resistance stands at 0.5, the government adds about 0.6 per cent of total income to its discretionary purchases that year.

### What the theory says

- *Capital as Power* (2009), Chapter 17, note on the political business cycle (citing Kalecki): liberal governments "know how to achieve full employment and defuse the business cycle — but are unable to do so politically. Torn between their need to maintain their popular legitimacy on the one hand and to protect the capitalist class on the other, their policies often end up contributing to the business cycle rather than alleviating it." Steps 2 and 3 below represent those two opposing pressures.
- Bichler and Nitzan, "Can Capitalists Afford Recovery?" (2014), "Fiscal Policy": post-2008 deficit spending was "based mostly on tax cuts and automatic stabilizers" and "hastily reversed ... not because their economies were finally booming or because the economists had come up with some new theoretical insight, but because of the public debt."
- Sandy Brian Hager, *Public Debt, Inequality, and Power* (2016), Chapters 1 and 6: debt-financed full-employment policy faces opposition from big business and major bondholders, whose interests favour austerity and spending cuts.
- Frances Fox Piven and Richard A. Cloward, *Regulating the Poor: The Functions of Public Welfare* (1971) and *Poor People's Movements* (1977), tested quantitatively by Larry W. Isaac and William R. Kelly, "Racial Insurgency, the State, and Welfare Expansion: Local and National Level Evidence from the Postwar United States" (*American Journal of Sociology*, 1981, vol. 86, no. 6, pages 1348–1386): unemployment alone does not compel relief and civilian spending; collective insurgency, strikes and disruption press governments to expand spending to restore legitimacy, while spending is wound back once disruption subsides. Jacopo Ponticelli and Hans-Joachim Voth, "Austerity and Anarchy: Budget Cuts and Social Unrest in Europe, 1919–2008" (*Journal of Comparative Economics*, 2020, vol. 48, no. 1, pages 1–19), show across a century of European budgets that expenditure cuts directly provoke riots, general strikes and demonstrations.

The book provides no formula or parameter values; the module's parameters are calibrated to US fiscal legislation:

- **Legislated outlay response.** Auerbach and Yagan ("Robust Fiscal Stabilization", *Brookings Papers on Economic Activity*, 2024, Table 2 and Appendix Table A-1) regress Congress's half-yearly legislated changes in 5-year-average federal primary outlays (as a share of potential output, 1984–2024 excluding the first pandemic law) on the prior-quarter output gap and CBO projected surplus. Legislated outlays rose by 0.082 of potential output per half-year (SE 0.050) per unit of output gap (`respond = 0.16` per year) and by 0.016 per half-year (SE 0.034) per unit of projected surplus, so deficits trimmed outlays (`withdraw = 0.03` per year). Sub-periods differed sharply: in 1984–2003 deficits cut outlays as fast as gaps raised them (`0.086` and `0.081` per half-year, SE `0.021`), whereas in 2004–2024 neither response was statistically distinguishable from zero (`-0.042` and `0.063`).
- **Premature fiscal tightening and non-binding targets.** US federal deficits shrank from 5.1 to 0.1 per cent of output in 1936–1938 as unemployment rose from 16.9 to 19.0 per cent, and from 8.6 to 2.4 per cent of output in 2010–2015 while unemployment remained between 9.6 and 5.3 per cent (OMB and BLS). Neither the Employment Act of 1946 nor the Humphrey-Hawkins Act of 1978 enforced a binding unemployment target, so this module spends in response to pressure rather than steering toward a fixed unemployment target.

### What the module does each year

1. **Employment gap (`gap`).** Measures how far last year's employment fell short of employment at `usual_unemployment` (5 per cent): `max(u - 0.05, 0) ÷ 0.95` (0 at or below 5 per cent unemployment; `7 ÷ 95 ≈ 0.074` at 12 per cent). Because firm output is proportional to employment, this also measures the output gap.
2. **Stimulus added (`slump_spending_pressed`).** Counter-cyclical spending (as a share of total private income) increases by `respond × gap × resistance`.
3. **Stimulus withdrawn (`slump_spending_withdrawn`).** Counter-cyclical spending is cut by `withdraw × deficit`, where `deficit` is last year's statutory budget shortfall (before debt principal repayments and privatisation proceeds) divided by total income. Budget surpluses add no stimulus here; instead, the debt module cuts statutory tax rates after surpluses.
4. **Programme expiry.** Each year `1 ÷ lasts` (one fifth by default) of prior stimulus expires as multi-year spending bills sunset. Deficit pushback cannot exceed remaining stimulus, so `slump_spending` never turns negative.
5. **Deficit financing and purchases.** Owners lend the full stimulus amount to the government (`lend_to_government`), adding to public debt and triggering the debt module's post-deficit statutory tax adjustments and recovery repayment pressure. Government stimulus agencies (`"government stimulus agencies"`) spend the entire transfer on firm output in the same year.

**Example.** Suppose prior stimulus stood at 1.00 per cent of total income, and last year had 12 per cent unemployment (`gap ≈ 0.074`), `resistance = 0.5`, and a 5 per cent budget deficit. Expiring one fifth leaves `0.80%`; popular resistance adds `0.16 × 0.074 × 0.5 ≈ 0.59%`; and deficit pushback trims `0.03 × 0.05 = 0.15%`, bringing active stimulus to `1.24%` of total income.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `respond` | 0.16 | Yearly stimulus added (share of total income) per unit of employment gap at full resistance; `0` disables the module | Auerbach and Yagan (2024, Appendix Table A-1, 1984–2024 excluding H2 2020): `0.082` per half-year (`0.16` per year; sub-periods `0.13` to `0.16`). Scaling by `resistance` is this model's choice. |
| `withdraw` | 0.03 | Yearly stimulus cut (share of total income) per unit of prior-year deficit share | Auerbach and Yagan (2024, same table): `0.016` per half-year (`0.03` per year; sub-periods `-0.08` to `0.17`), using realized prior-year shortfall in place of projected surplus. |
| `lasts` | 5 | Average duration in years before stimulus programmes expire | Five-year legislative window of Auerbach and Yagan (2024) |
| `usual_unemployment` | 0.05 | Baseline unemployment rate above which an employment gap opens | Matches the resistance module's baseline unemployment rate |

### What it reads from other modules and what it gives them

It reads `unemployment` and `government` from the core, and `resistance` from module 8.

It registers one purchasing party (`"government stimulus agencies"`), records a government-to-agency transfer spent on firm output in the same year alongside matching owner lending to the government, and publishes three scalar figures (read by no other module):

| Name in the code | What it is |
|---|---|
| `slump_spending` | Active counter-cyclical government purchases as a share of total income |
| `slump_spending_pressed` | Yearly stimulus added from unemployment and popular resistance, as a share of total income |
| `slump_spending_withdrawn` | Yearly stimulus cut from last year's budget deficit, as a share of total income |

### What it changes in the default run

Leaving the module out changes no headline figure by more than cross-seed variation; over the last 20 years across seeds 0 to 5, active stimulus (`slump_spending`) averages 0.03 per cent of income.

See "What each module changes in the default run" near the start of this file for the measurement protocol.

### What is known to be wrong or untested

- **Scaling by `resistance` dampens the empirical response.** Because `resistance` rarely approaches 1, effective stimulus is weaker than the average congressional response estimated in US data.
- **Fixed parameters ignore historical regime shifts** between strong deficit pushback (`withdraw ≈ 0.17` in 1984–2003, under which automatic slump deficits wipe out new stimulus) and near-zero responsiveness after 2004.
- **Only general goods purchases are modelled.** Cash bailouts, tax cuts on owners, military procurement, and household stimulus cheques are omitted here (cash transfers to wage earners live in module 44, `redistribution`).
- **Geometric decay (`1 ÷ lasts`) and lagged realized deficits** approximate Auerbach and Yagan's 5-year legislated averages and CBO surplus projections.
- **Interaction with public hiring.** When emergency public hiring in `privatisation` is active, unemployment stays near 5 per cent and `slump_spending` barely fires (across 50 random module subsets at 30,000 firms, median unemployment change is 0, with the largest drops — from ~30% to ~22% — occurring in subsets without `privatisation`). With public hiring disabled (`privatisation.build = 0`, seed 0), stimulus activates once unemployment passes 5 per cent, reaching 2.2 per cent of income by year 60 and trimming peak unemployment slightly, though total government borrowing per point of high unemployment (`0.46–0.58%` of income) remains below the post-1948 US federal figure (`1.6%` of output in years with `u ≥ 7%`, OMB).

Expected behaviour: when a downturn pushes unemployment above 5 per cent alongside rising popular resistance, deficit-financed government purchases expand, cushioning demand and widening the deficit, then sunset within a few years once employment recovers; when resistance is weak, downturns trigger little discretionary stimulus.

---

## 44. Redistribution

Name in the model: `redistribution`

### What it is about

Popular resistance wins a law that taxes firms' earnings and pays what it collects to wage earners. Owners press to weaken the law. The law stays in force after resistance fades, until owners have weakened it.

For example, with the law at half strength, firms pay 13 per cent of their earnings under it, and the government pays all of it to wage earners in the same year.

The rule for the law is kept in its own file, `modules/laws.py`, so that other modules can use it for other laws. Each law publishes its strength as a number other modules can read.

### What the theory says

- Chapter 12, "The differential underpinnings of universal sabotage". The means of differential accumulation include "patent and copyright laws, industrial policies, financial regulations, preferential tax treatment, legal monopolies, labour legislation". A law is one of the instruments of power, so owners press against a law that takes from them.
- Chapter 12, "The direction of industry". California mandated cleaner cars, and the owners of the automobile and oil companies "invested in an orchestrated attempt to defeat the California bill. When the regulation was finally overturned, every specimen of the EV1 was recalled and literally shredded." A law stays until owners have it overturned.
- Chapter 4, "The culturalists: from criticism to postism": "Since the 1970s, the public autonomy of the welfare state, limited as it was to begin with, has been significantly diminished." Chapter 17, "Postscript, January 2009": dominant capital "had imposed its own private 'regulation' while undermining public institutions of welfare and government".
- Chapter 13, "Government capitalized": "it is hard to think of a single aspect of modern government that does not bear on the distribution of income in general and of capitalist income in particular".
- Sandy Brian Hager, *Public Debt, Inequality, and Power* (2016), chapter 4, "Fiscal Conflict". Social spending cuts "will be difficult to enact", and "Cuts to social programs ... are likely to encounter resistance". Austerity is "an ideal fiscal strategy for powerful interests", because spending cuts "relieve some of the pressures for tax hikes, which would fall more heavily on the incomes of the dominant owners of the public debt".

The book gives no rule and no figure. The figures come from US data.

- **How fast a law moves.** The top rate of the federal income tax is one law whose strength US data give year by year: the part of the highest incomes that the law takes (Internal Revenue Service, Statistics of Income, Historical Table 23; `data/federal_tax_rates.csv`, 1929 to 2017). Across the 77 peacetime intervals from 1930 to 2017 (leaving out the Second World War, the Korean War and the 1968–1969 Vietnam surcharge), the average yearly gain in the top individual rate as a share of what was not yet law was 0.017 (0.022 across all 93 peacetime years from 1914 to 2018; in the five Great Depression years 1931 to 1936 alone it reached 0.225). Dividing 0.017 by typical peacetime resistance of about 0.35 gives `win = 0.05` at full resistance. From 1963 to 1988 the top rate fell from 91 to 28 per cent, by 0.046 of itself a year, and in `data/federal_tax_rates.csv` the excess of the corporate rate over the wage rate fell from 24.4 points in 1950 to 9.9 points in 1970 (0.045 a year) and below 0 by 1978. Dividing 0.046 by typical peacetime `in_concert × (1 − resistance)` (`0.7 × 0.6 ≈ 0.42`) gives `erode = 0.11` at full concert and zero resistance.
- **How large the tax is.** In the 1950s federal taxes on corporate income took 40.9 per cent of corporate profits before tax. Federal personal taxes and contributions for social insurance took 17.4 per cent of the compensation of employees (Bureau of Economic Analysis, national accounts). So owners' earnings paid 0.236 more than wages. The top rate of the income tax then averaged 0.905. Reading 0.236 as the law at a strength of 0.905 gives 0.26 at full strength. By decade the excess was 0.24 in the 1940s, 0.15 in the 1960s and 0.02 in the 1970s. From the 1980s it was below 0: wages paid the higher rate.

### What the module does each year

1. **Resistance wins.** Last year's popular resistance wins `win` times its own level of what is not yet law.
2. **Owners take away.** Owners take away `erode` times last year's concerted share (`in_concert`, from how far firms act together through industry bodies and concentrated industry shares; Bombardini and Trebbi 2009) times the part of resistance that is gone (one minus resistance) of what is law. When resistance falls to nothing, the law loses only what owners take away.
3. **The tax.** Firms pay `full_rate` times the strength of the law of their earnings. Wages pay nothing to this tax. A firm with no earnings pays nothing.
4. **Wage earners are paid.** The government pays wage earners all that the tax asks, in the same year. So the law leaves the government's one account as it was. What a firm that closes in the year does not pay, the core has owners lend, as for every tax.

Wage earners spend all they receive (module 11), and owners spend only a part of their earnings. So the law moves spending from owners to wage earners, as well as income.

Neither step 1 nor step 2 can take the strength above 1 or below 0 while `win` and `erode` are at most 1, so nothing holds it there.

**An example.** Last year resistance was 0.3 and concerted share 0.7, and the law stood at 0.5. Resistance wins 0.05 × 0.3 × 0.5 = 0.0075. Owners take away 0.11 × 0.7 × 0.7 × 0.5, about 0.027. The law now stands at about 0.481, and firms pay 0.26 × 0.481, about 12.5 per cent, of their earnings under it.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `full_rate` | 0.26 | The part of firms' earnings taken at full strength. 0 switches the module off. | United States federal accounts of the 1950s: taxes on corporate profits less taxes on compensation, 0.236, over the top rate of the income tax, 0.905 |
| `win` | 0.05 | The part of what is not yet law that resistance wins in a year, at full resistance | Peacetime yearly gains in the top rate of the US federal income tax, 1930 to 2017 (`data/federal_tax_rates.csv`, leaving out wars), 0.017 a year, divided by typical peacetime resistance of about 0.35 (0.225 a year in 1931 to 1936 alone) |
| `erode` | 0.11 | The part of what is law that owners take away in a year, at full concert and no resistance left | Fall of the top US individual rate from 91 to 28 per cent over 1963 to 1988, 0.046 a year as a part (matching the 0.045 yearly fall of the corporate-over-wage excess over 1950 to 1970), divided by typical peacetime `in_concert × (1 − resistance)` (`~0.42`) |
| `by_concert` | on | Owners weaken the law by `in_concert` (industry bodies and share); off, use `cohesion` (stagflationary price collusion) | Bombardini and Trebbi (2009) and *Capital as Power* chapter 12 (orchestrated repeal of California's EV1 mandate); `cohesion` already multiplies by `1 − resistance` and shrinks in low-unemployment booms when the 1964 and 1986 tax cuts passed |
| `strength` | 0 | The strength of the law in the first year. The 1950 start sets it to 0.94 and the present start to 0 | The stated start has no resistance, so no law. A historical start divides how much more of corporate profits than of the compensation of employees the federal government took in tax by `full_rate`: 0.244 ÷ 0.26 in 1950. In 2013 to 2017 wages paid 13.6 points more than profits, so there is no such law (`data/federal_tax_rates.csv`) |

### What it reads from other modules and what it gives them

It reads `resistance` from the resistance module (module 8) and `in_concert` from the sabotage module (module 1; or `cohesion` from modules 7 and 15 when `by_concert` is off).

It records two transfers: from firms to the government, and from the government to wage earners, of the same amount.

It publishes three numbers. No module reads them.

| Name in the code | What it is |
|---|---|
| `redistribution_law` | The strength of the law, from 0 to 1 |
| `redistribution_rate` | The part of firms' earnings that the law takes |
| `redistribution_paid` | What the law pays wage earners, as a part of all income |

### What it changes in the default run

Left out of the default run from 30,000 firms over 60 years, seeds 0 to 5, it changes these figures. Each gives the average without the module, then with it:

- differential capitalization in the last year 191 against 162
- firms at the end 42,583 against 38,717
- firms that close in a year 1.1 per cent against 1.6 per cent
- capitalist share of income 14.8 per cent against 12.2 per cent
- average markup 0.147 against 0.140
- markup of the top 100 0.248 against 0.230
- largest 1 per cent's share of employees 28 per cent against 27 per cent
- largest 1 per cent's share of capitalization 54 per cent against 48 per cent
- depth 1.76 against 1.52
- differential risk 0.93 against 0.87
- differential hype 1.13 against 1.09
- what firms keep of owners' income 27 per cent against 25 per cent
- openness of the national boundary 0.39 against 0.25
- popular resistance 0.23 against 0.18

Its own figures, averaged over the last 20 years and the six seeds: strength of the law of redistribution 0.647; transfers to wage earners 2.4 per cent.

"What each module changes in the default run", near the start of this file, says how these figures were measured.

### What is known to be wrong or untested

- **Paces normalized by peacetime resistance and concert.** US data give what the law did, not the resistance and concerted share behind it; `win = 0.05` and `erode = 0.11` divide the 1930–2017 peacetime gains and 1963–1988 statutory cuts by typical peacetime resistance (`~0.35`) and `in_concert × (1 − resistance)` (`~0.42`). Under those paces, a law starting at 0.94 in the 1950 start erodes to 0.20–0.35 over 60 years (a fall of about two thirds, matching the 91 to 28 per cent drop in the US top rate from 1963 to 1988), and builds from 0 to 0.18–0.31 in the stated start while surging higher during severe slumps.
- **Several readings are this model's own choices.** The book gives no rule for the forms of steps 1 and 2. Reading the top rate of the income tax as the strength of this law is also this model's choice, and so is paying all of the excess to wage earners: US data give what owners paid beyond wage earners, and not who received it.
- **The size of the tax is rough.** Personal taxes fall on owners' dividends and interest as well as on wages, so the excess of the 1950s is too small. The corporate tax is not the only tax owners pay.
- **The law cannot fall below 0.** From the 1980s wages paid the higher rate in US data. In the model the debt module has owners cut the rates on earnings in other taxes faster than on wages, which covers part of that.
- **Two readings of the law give different starts.** A start sets the law from the rate it takes, the excess of the tax on profits over the tax on wages. Read as the top rate of the income tax, the law would start at 0.84 in 1950 and at 0.37 for the present. The two readings agree for the 1950s and part from the 1970s on, when the top rate stayed high and the excess fell below 0.
- **Start from 1950.** The 1950 start keeps the stated markup, so the law begins at 0.94 on a lower initial capitalist share, then erodes to 0.20–0.35 by year 60 (`u20` 6.4 to 8.5 per cent across seeds 0 to 3).
- **What is missing.** The tax is on firms' earnings, not on owners' other income. The law pays all wage earners alike. Pay to people out of work, pensions and health care are separate programmes, and only the first is in the model (module 11).

- **It ends the slump that remains in the run with every module on.** With every module on, from 30,000 firms, unemployment over the last 20 of 60 years is 3.3 to 4.0 per cent over six seeds, against 3.4 to 4.1 without the module. With public hiring in the privatisation module switched off (`build` 0), it is 4.0 and 4.3 per cent (seeds 0 and 1), against 9.2 and 10.6. The worst year is 5.2 per cent, against 16.3 and 17.0. The cause of the slump is still there: firms pay for equipment only for new jobs. But wage earners now spend what owners would have kept, so goods do not go unsold. In seed 0, unsold goods over years 50 to 60 are 0.3 per cent of what firms priced, against 18.4 per cent without the module. From 300,000 firms, unemployment over the last 20 years is 4.2 and 4.0 per cent, against 5.8 and 5.3.
- **Owners' share of income falls.** Over the last 20 years the capitalist share is 0.13 over six seeds, against 0.15 without the module. By year 60 the law takes 0.17 of firms' earnings and pays wage earners 2.7 per cent of all income. From 300,000 firms the law is weaker, 0.55 at year 60, and the share is 0.13 against 0.14.
- **More firms close, but still far too few.** About 0.04 per cent of firms close in a year, against 0.01 without the module and 8.9 per cent of US employer firms.
- **Across mixes of modules.** In 100 random mixes (30,000 firms, seed 0), the median change in unemployment over the last 20 years is 0. Seventeen mixes change by more than 1 point. The largest falls are from 16.7 to 5.4, 10.5 to 4.0 and 19.5 to 14.7 per cent, and the largest rise is from 15.0 to 16.1. No mix stopped.

What should happen: when resistance is high for some years, the law should grow, and it should stay after resistance falls. When owners act together and resistance is low, they should weaken it within a few decades, as from 1963 to 1988 in US data.

---

## 45. Demographics, retirement and Social Security

Name in the model: `ages`

### What it is about

Without this module, everyone in the model is of working age and the labour force grows at a fixed exogenous rate. This module tracks single-year age cohorts from 20 to 100, distinguishing working-age adults (ages 20–64) — who supply the labour force, earn wages, and fund pensions and Social Security — from retirees (ages 65 and over), who receive Social Security benefits and private pension payouts and spend all receipts on consumption.

### What the theory says

*Capital as Power* (2009), Chapter 14 ("Differential accumulation and dominant capital"), distinguishes corporate control from wage earners' retirement claims: household "savings and pensions" are assets intended for consumption that "give their owners little or no control over other people". Social Security is modelled accordingly as a statutory pay-as-you-go claim by retirees on current wages rather than ownership of capital; funded occupational and private pensions that hold corporate shares are tracked separately in the owners module (module 18).

### What the module does each year

1. **Ageing, mortality, and retirement.** Survivors advance one year in age after age-specific mortality (`data/ages.csv`), with survivors aged 100 and over remaining in the 100+ bracket. Survivors turning 65 move from the working-age population into retirement.
2. **Cohort entry and net migration.** New 20-year-olds enter each year as a fixed fraction (`come_of_age`) of the labour force, and net working-age immigration (`migration`) is added evenly across ages 20–44.
3. **Demographic workforce growth.** Cohort entry, migration, mortality, and retirement determine `ages_natural_increase`, the annual demographic growth rate of the working-age population. When the proletarianization module (module 26) is active, it adds newly proletarianized workers on top of `ages_natural_increase`; otherwise, this module sets `workforce_growth` directly. At the start of each step, the 20–64 cohorts are rescaled to remain aligned with any workforce changes made by other modules.
4. **Pay-as-you-go Social Security.** Each retiree receives `benefit × wage` per year, funded in the same year by a payroll tax on taxable wages (`Transfer` from `WAGE_EARNERS` to `RETIRED`). No trust fund is held, as the US Social Security trust fund holds non-marketable intragovernmental Treasury securities. Unemployment benefits (sales module) and funded pension payouts (owners module) are accounted separately.
5. **Consumption and unemployment.** Retirees (`RETIRED`) hold no cash balances and spend all receipts on consumer goods (sales module). Unemployment continues to be measured over the working population.

### Settings

The model's working population corresponds to the US civilian labour force (`CLF16OV`, BLS), with labour-force participation among ages 20–64 held constant at its year-2000 ratio. Single-year population counts come from US Census Bureau 1 July resident estimates (2000–2009 intercensal estimates and Vintage 2019 for 2010–2020), stored alongside mortality rates in `data/ages.csv`.

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| Initial age cohorts | `data/ages.csv` | Population at each single year of age from 20 to 100 per unit of labour force | US Census, 2000 (with the 85+ bracket disaggregated across ages 85–100 using the 2010 age profile) |
| Mortality schedule | `data/ages.csv` | Annual probability of death at each age from 20 to 100 | SSA 2019 period life table (2022 Trustees Report), averaged across men and women using 2019 Census weights |
| `come_of_age` | 0.0282 | Annual inflow of 20-year-olds relative to the labour force | 19-year-old population divided by civilian labour force, 2000–2019 mean |
| `migration` | 0.0039 | Annual net working-age immigration (ages 20–44) relative to the labour force | Implied annual net migration among ages 20–64 relative to the labour force, 2000–2019 mean |
| `benefit` | 0.307 | Annual Social Security benefit per retiree as a share of the average wage | BEA Social Security benefits to persons (`W823RC1`) per resident aged 65+, divided by BEA wages per full-time equivalent employee (Table 6.6), 2010–2019 mean (includes disability benefits) |

### What it reads from other modules and what it gives them

It reads `workforce` and `wage` from `L.shared` (and checks whether `proletarianization_rate` is present in `L.accounts`).

During `register()`, it creates the `RETIRED` party and initializes `retired` and `retired_death` so the owners module (module 18) can size initial pension liabilities consistently. Each year it publishes seven numbers:

| Name in the code | What it is | Who reads it |
|---|---|---|
| `retired` | Number of retirees (aged 65+) at the start of the year, in workforce units | Owners module (module 18) |
| `retired_ratio` | Ratio of retirees (65+) to the working population | Nobody |
| `retiring_part` | Share of the working-age population turning 65 this year | Owners module (module 18) |
| `retired_death` | Average annual mortality rate among retirees | Owners module (module 18) |
| `ages_natural_increase` | Annual demographic growth rate of the working-age population | Proletarianization module (module 26) |
| `social_security_rate` | Payroll tax rate on taxable wages funding this year's Social Security benefits | Nobody |
| `social_security_paid` | Total Social Security benefits paid as a share of the private wage bill | Nobody |

### What it changes in the default run

In US data, residents aged 65 and over rose from 0.246 of the civilian labour force in 2000 to 0.263 in 2010 and 0.331 in 2019. Driven by demographic rates alone from the 2000 age profile, the simulated ratio passes through 0.263 in year 10 and 0.318 in year 19 before settling near 0.38; in the default run, ongoing inflows from `proletarianization` expand the working-age base and keep the ratio lower. Because wage earners and retirees both spend their disposable income within the year, the pay-as-you-go Social Security transfer is demand-neutral on its own.

### What is known to be wrong or untested

- **Fixed participation rate:** labour-force participation within ages 20–64 stays at its year-2000 ratio.
- **Exogenous cohort entry:** ages under 20 are not modelled dynamically, so large generations do not produce echo cohorts twenty years later.
- **Static mortality:** 2019 age-specific death rates are held constant across the entire run.
- **Pure consumption by retirees:** retirees neither work, borrow, nor save.
- **Disability benefits folded into `benefit`:** BEA `W823RC1` includes disability payments to working-age recipients alongside retirement benefits.

---

## 46. Orthodox measures of the economy

Name in the model: `orthodox`

It only measures. No module reads its numbers, and a run with it gives the exact figures of a run without it. To print its table every five years, run `python modules/orthodox.py 30000 60 0`.

### What it is about

Mainstream economics describes an economy through totals and averages: gross domestic product (GDP), "real" growth after dividing by a price index, output per worker, total factor productivity, the trade-off between inflation and unemployment, the velocity of money and benchmark policy interest rates.

The model uses none of these in its rules. No firm in the model makes physical units, maximizes utility or prices from marginal cost. Placing the standard orthodox gauges over a run lets a reader see how textbook indicators behave — and where their assumptions break down — inside an economy driven by capitalization, markups, mergers and strategic sabotage.

### What the theory says

The module pairs standard definitions from neoclassical and Keynesian macroeconomics with the critique in *Capital as Power* (2009):

- **National accounts and real GDP.** Following Simon Kuznets (1934) and the US National Income and Product Accounts, final expenditure is $Y = C + I + G$: private consumption, gross private fixed investment, and government purchases and public payroll, divided by a price index to obtain "real GDP". Chapter 8 of *Capital as Power* ("Accumulation of what?") argues that outside competitive equilibrium qualitatively changing goods have no common physical unit, so statements about "real GDP" mix pricing power with production.
- **Solow growth accounting and total factor productivity.** John Bates Clark (*The Distribution of Wealth*, 1899) treated capital and labour as physical factors paid their marginal products, and Robert Solow (1957) split real output growth into factor-share-weighted growth of capital and labour plus a residual called "technical change" or total factor productivity (TFP). Chapter 5 ("Neoclassical parables") notes the circularity identified in the Cambridge capital controversy and quotes Moses Abramovitz calling the residual "a measure of ignorance". Because the model has no technology variable, every move of TFP here comes from markups, unsold goods, hierarchy pay and idle equipment.
- **The Phillips curve, Okun's law and the natural rate of unemployment.** A. W. Phillips (1958) and Milton Friedman (1968) framed inflation around an inverse short-run trade-off with unemployment and a "natural rate of unemployment", while Arthur Okun (1962) linked rising unemployment to output falling below "potential". Chapter 12 ("The normal rate of return and the natural rate of unemployment") argues that average historical unemployment is the footprint of business-as-usual industrial sabotage, and Chapter 16 ("Depth") shows that dominant capital raises prices *during* stagnation, flipping the Phillips correlation positive in stagflation waves.
- **Velocity of money, real interest rates and the Taylor rule.** Irving Fisher (1911, 1930) wrote the equation of exchange $MV = PY$ and the real rate $r = i - \pi$, while John Taylor (1993) benchmarked central-bank policy as $i_{\text{Taylor}} = r^* + \pi + 0.5(\pi - \pi^*) + 0.5\,\text{gap}$. In this model the normal rate of return (`nrr`) either stays fixed or, with `policy_rate` on, follows lagged employment growth rather than steering inflation.

### What the module does each year

Every reading describes the year just settled at the start of each step (from step 2 onward), so the sales account, public payroll, paid-for equipment and firm prices all refer to the same year.

1. **It adds up nominal and real GDP ($Y = C + I + G$).** With the `sales` module on, consumption $C$ is spending by wage earners, retired people and owners on consumer goods; gross investment $I$ is paid-for new equipment plus replacement of worn equipment; and government spending $G$ is government purchases from firms plus the pay of public employees. Private business value added $Y_{\text{bus}}$ leaves out public payroll. Dividing $Y$ and $Y_{\text{bus}}$ by that year's employee-weighted price level $P$ gives real GDP and real private output. Real GDP, output per worker ($Q_{\text{bus}} \div L$) and the real wage (average firm pay divided by $P$) are each set to 100 in the first year measured. Without the `sales` module, firms sell all they offer, and the $C$, $I$ and $G$ shares are left blank.
2. **It runs Solow growth accounting.** Paid-for equipment $K$ comes from `capacity` (both job equipment and cost-cutting equipment), or from a fallback running total when `capacity` is off. Using the two-year average capitalist share $\bar{\alpha}$, yearly log growth of real private output splits into $\bar{\alpha}\,\Delta \ln K$ (capital contribution), $(1 - \bar{\alpha})\,\Delta \ln L$ (labour contribution), and $\Delta \ln A$ (the Solow residual), which sum to real private output growth. Cumulative TFP starts at 100.
3. **It computes natural unemployment, the output gap, and Phillips and Okun statistics.** The natural rate $u^*$ is the trailing mean of unemployment over up to `window` years. Once `least_years` readings exist, trend log TFP is taken from a straight line fitted to the trailing `window` years, giving the Cobb-Douglas output gap $(1 - \alpha)\ln((1 - u) \div (1 - u^*)) + (\ln A - \ln A^*)$, along with the trailing correlation between inflation and unemployment (Phillips curve), the trailing correlation and slope of real GDP growth on changes in unemployment (Okun's law), and the misery index $u + \pi$.
4. **It computes real rates, the Taylor rule and velocity.** With yearly log inflation $\pi$, the real interest rate is $\text{nrr} - \pi$, the Taylor-rule rate follows Taylor (1993), and when `sales` carries money balances, money stock $M$ is all deposits held by firms, wage earners, non-bank owners and government buyers, with velocity $Y \div M$.

**An example.** Private consumption is 160,000, gross equipment spending is 20,000 and government purchases and public pay are 20,000, so nominal GDP is 200,000 ($C/Y = 80\%$, $I/Y = 10\%$, $G/Y = 10\%$). Over the next year real private output grows by 2.0 per cent, paid-for equipment grows by 3.0 per cent, firm employment grows by 1.0 per cent and the average capitalist share $\bar{\alpha}$ is 0.10. Capital's Solow contribution is $0.10 \times 3.0\% = 0.30\%$, labour's is $0.90 \times 1.0\% = 0.90\%$, and the remaining $0.80\%$ is booked to the Solow residual.

### Settings

| Name in the code | Default | What it means | Where the figure comes from |
|---|---|---|---|
| `window` | 20 | Years in the trailing window for natural unemployment, trend TFP, Phillips correlation and Okun regressions | No source; this model's own choice |
| `least_years` | 10 | Readings required before reporting correlations, the output gap and the Taylor rule | No source; this model's own choice |
| `wear` | 0.08 | Yearly wear of idle equipment when the `capacity` module is switched off | BEA private nonresidential fixed assets, 1951 to 2019 (same as `capacity`) |
| `taylor_real_rate` | 0.02 | Equilibrium real interest rate $r^*$ in the Taylor rule | Taylor (1993) |
| `taylor_target_inflation` | 0.02 | Target inflation rate $\pi^*$ in the Taylor rule | Taylor (1993) |
| `taylor_inflation_weight` | 0.5 | Weight on inflation above target in the Taylor rule | Taylor (1993) |
| `taylor_output_weight` | 0.5 | Weight on the output gap in the Taylor rule | Taylor (1993) |

### What it reads from other modules and what it gives them

It declares `unemployment` and `capital_share` from the core, and when active in the run it also inspects `sales_account`, `money_stocks_on`, `transfers`, `new_hires` and the equipment attributes of `capacity`.

It publishes twenty-five numbers for display in the workbench under "+ Add a chart". No module reads any of them:

| Name in the code | What it is |
|---|---|
| `orth_nominal_gdp`, `orth_real_gdp`, `orth_real_gdp_growth` | Nominal GDP ($C + I + G$), real GDP (first year = 100) and yearly log real GDP growth |
| `orth_consumption_share`, `orth_investment_share`, `orth_government_share` | Shares of $C$, $I$ and $G$ in nominal GDP |
| `orth_labour_productivity`, `orth_real_wage` | Real private output per worker and real average firm pay (each 100 in the first year) |
| `orth_tfp`, `orth_tfp_growth`, `orth_capital_contrib`, `orth_labour_contrib`, `orth_capital_per_worker` | Cumulative Solow TFP (first year = 100), yearly Solow residual, capital and labour growth contributions, and equipment per worker |
| `orth_natural_unemployment`, `orth_unemployment_gap`, `orth_output_gap` | Trailing average unemployment, unemployment minus that average, and Cobb-Douglas output gap |
| `orth_phillips_corr`, `orth_okun_corr`, `orth_okun_slope`, `orth_misery_index` | Trailing Phillips correlation, Okun correlation and slope, and unemployment plus inflation |
| `orth_real_rate`, `orth_taylor_rate`, `orth_taylor_gap` | Ex-post real interest rate, Taylor-rule benchmark rate, and `nrr` minus the Taylor rate |
| `orth_money_stock`, `orth_money_velocity` | Total deposit balances and income velocity of money ($Y \div M$) |

### What it changes in the default run

Leaving it out gives the same run in every year and every seed. It is a readout.

### What is known to be wrong or untested

- **Deflation uses a single firm price index.** All expenditure components, including public payroll, are deflated by the employee-weighted price level of firms rather than separate consumption, investment and government deflators.
- **No net exports ($NX = 0$).** The second-country and cross-border modules track cross-border ownership and profit rather than shipments of goods across borders.
- **Trailing filters replace full-sample filters.** Official statistical offices often smooth potential output and NAIRU with two-sided filters such as Hodrick-Prescott that look into future years; here every figure uses only past and current years of the run.
