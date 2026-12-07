# A model of capital as power

This is a computer simulation of an economy, built on the theory of capital as power by Jonathan Nitzan and Shimshon Bichler.

You can use it to see what each part of the theory does. You can replace a part or leave it out, run the simulation again, and compare the results.

It is unfinished. It does not predict anything, and it does not yet reproduce history. See "What works and what does not" below.

## The theory in brief

Most economics says that capital is a stock of useful things, such as machines, and that profit is a reward for producing.

Nitzan and Bichler say capital is something else. It is the price that owners put on a firm's expected future earnings. They argue that those earnings depend on power: the ability of owners to shape society so that income flows to them.

Three ideas from the theory matter most here.

- **Owners try to beat the average.** A large firm does not aim for the highest possible profit. It aims to grow faster than everyone else. The theory calls this differential accumulation.
- **Earnings often come from holding back.** A firm can earn more by keeping prices high and limiting what is produced. The theory calls this strategic sabotage.
- **There are a few main ways to beat the average.** Large firms can buy other firms. They can raise prices faster than others. They can also hire faster or cut costs faster, though the theory says these rarely work for long.

The theory is set out in *Capital as Power: A Study of Order and Creorder* (2009). The authors make it free to read at [bnarchives.net](https://bnarchives.net).

This project is independent. The authors of the theory have not reviewed or endorsed it.

The model was built with Claude.

## Terms from the theory

The model uses these terms from the book.

- **Capitalization**: the price owners put on a firm's expected future earnings.
- **Hype**: how far owners' expectations of earnings run ahead of the earnings.
- **Risk**: how uncertain owners think those earnings are.
- **Normal rate of return**: the return owners expect from an ordinary investment, such as 5 per cent a year.
- **Dominant capital**: the largest firms and the government agencies allied with them. The model measures it after the fact by the 100 largest firms. In its rules, no firm gains anything from its rank: a firm acts with others as far as it belongs to a body of its industry, which it joins and pays for.
- **Differential accumulation**: the largest firms growing faster than the average firm.
- **Differential capitalization**: the average capitalization of the 100 largest firms divided by the average capitalization of all firms.
- **Strategic sabotage**: earning more by keeping prices high and holding back what is produced.
- **Green-field growth**: growing by hiring new employees.
- **Amalgamation**: growing by buying other firms.
- **Regime**: the main way the largest firms beat the average for a time. In a breadth regime they buy other firms. In a depth regime they raise prices.
- **Stagflation**: prices rising while unemployment also rises. In the theory, large firms raise prices faster than others during it.

## How the model works

### Firms

The model holds a list of firms. A run usually starts with 300,000 of them. Their sizes are drawn from the Census table of US employer firms in 1978, so 9 in 10 have fewer than 20 employees and the largest 1 per cent employ about 55 per cent of employees.

The model records four numbers for each firm:

- how many people it employs
- how much it earns for each employee in a year
- hype: how far owners' expectations run ahead of earnings
- risk: how uncertain owners think those earnings are

From these it works out what the firm is worth to its owners. The theory calls this the firm's capitalization.

> capitalization = employees × earnings per employee × hype ÷ (risk × normal rate of return)

For example, take a firm with 1,000 employees that earns 2 for each of them. Hype and risk are both 1, and the normal rate of return is 5 per cent. The firm's capitalization is 1,000 × 2 × 1 ÷ (1 × 0.05) = 40,000.

The formula comes from the book.

A firm in the model is an owner of earnings, and nothing more. The model does not record what a firm makes. When one firm buys another, the two become one firm. The buyer pays the bought firm's owners its worth plus a premium of 45 per cent, the average paid for US listed firms, and borrows what it lacks. Every sale of a firm, a part of a firm or shares is paid for in this way, with a payer and a receiver. After many mergers, a single firm in the model may be what you would call a group of companies.

Each firm pays its employees an average that depends on its size, the organisation of its industry and what it earns per employee. A larger firm has more ranks of command, and each rank is paid more than the one below, as in Blair Fix's model of hierarchy. A firm of 100,000 employees pays about 1.6 times what a firm of one employee pays. Organised employees are paid 1.16 times others of the same rank, as in US surveys from 1936 to 2016, and a firm whose value added per employee is 10 per cent higher pays about 0.7 per cent more across its ranks, as in matched worker-firm studies. The model's wage is the average pay of all employees of firms. A firm's pay is part of its cost, and its markup is added on top.

Each firm sells to its own buyers. Every industry sells to consumers, to firms that buy equipment and to the government in a fixed mix, taken from the US input-output tables. For example, an industry that makes machinery sells mostly equipment, so it loses most when firms build less. Within an industry, a firm whose price rises against its rivals' loses buyers to them. When buyers spend less than firms offer, each firm loses what its own buyers did not buy.

Debts are kept separately. Each firm owes its own debt. The government's debt is what its holders lent it and were not repaid. Each firm holds its own part, and so do households and holders outside the list of firms, who are given their parts of the first year's debt. The government repays each holder, and pays it interest, by what it holds. Firms in finance industries, such as banks and insurers, lend to households. Each holds its own part of household debt and receives the interest on it. Household debt is also one running total. Every loan to a firm has a holder. A third of each loan, 0.325, is held outside the list of firms, by holders abroad, pension funds, households and the government, as in US data for 2019. The rest is held by the firm's own lender, a finance firm drawn by its lending capacity. A lender funds nine tenths of its loans by borrowing from households and outside holders, and pays them interest out of what its borrowers pay it. Each firm pays the interest on each loan to its holder; what it cannot pay, the holder lends it. When a firm closes its holders are charged the loss. A lender that lost money lends less the next year.

At the end of each year the core checks that the books balance. What each holder holds of the government's debt must match what it lent, less what was repaid, and the debt that the debt module reports must be what all holders hold. Each party's money must match what it received and paid. Every sale must be paid in full, except a fund's purchase of shares with the money it has left at the end of the year, and the payer must pay what the receivers receive. Household debt is checked only against what its module publishes as lent, repaid and written off. No money moves when households borrow or repay, but the sales module still counts what they borrow less what they repay as spending by wage earners. Firms' own debt is checked loan by loan: every loan must have a holder, the loans must come to what each firm owes, and the losses charged to holders must come to the debt written off. If a check fails, the core stops the run and names the module and the gap.

### The main result

The main number the model reports is differential capitalization.

It is the average capitalization of the 100 largest firms, divided by the average capitalization of all firms. If the answer is 500, a typical top-100 firm is worth 500 times a typical firm.

When this number rises, the largest firms are beating the average. When it falls, they are losing ground.

The figure grows with the number of firms by arithmetic alone: it is the top 100's part of all capitalization times the number of firms divided by 100, and breadth is the top 100's part of all employees times the same. Compare it only between runs with the same number of firms. Alongside the re-ranked top 100, `full.py` also prints differential capitalization for the 100 largest firms of 10 years earlier (`dk_10y`), without re-ranking. The model also reports measures over all firms that do not pick out 100 of them: the Gini index, the Herfindahl-Hirschman index, and the parts held by the largest 1 and 0.1 per cent of firms, each for capitalization, earnings and employees.

The model also reports unemployment, prices, and the share of all income that goes to owners.

### Modules

The list of firms does nothing by itself. Every change comes from a module.

Each module describes one way that power is used. Every module runs in every run. The model is all of them working together.

Modules are kept separate so that each one can be replaced by a better version. They are not meant to be left out. A module run without the others can give results that mean nothing. For example, the sales module with only the ten modules below gives about 18 per cent unemployment, because nobody in that run borrows.

These ten make up the basic set, the smallest group of modules that runs by itself:

| Module | What it does |
|---|---|
| Sabotage | Sets how much each firm adds to its wage costs when it sets a price. Firms in industries that a few large firms control add more. |
| Green-field growth | Firms hire new workers, and new small firms are founded. |
| Mergers | Large firms buy other firms. |
| Cost cutting | Firms lower their costs. Rivals copy them, so the gain does not last. |
| Stagflation | Large firms raise prices faster than small ones. Unemployment and risk rise with prices. |
| Buying firms or raising prices | Decides whether large firms lean towards mergers or towards raising prices. |
| Resistance | Wage earners and others push back when prices, unemployment or mergers go too far. |
| Boundaries | Opens the boundaries between industries, sectors and countries, so that large firms can buy firms beyond them. |
| Debt | Records lending. |
| Failure | Each firm carries a debt. Lenders lend a firm what it cannot pay, but close or restructure it once it has owed more than it is worth for three years — for a middle-sized borrower, once its annual interest exceeds its pre-interest earnings times its expected-earnings multiple divided by its risk — and its employees lose their jobs if it closes. Small firms pay lenders higher rates than large ones. Owners shut a firm down once its return to them has fallen short of the normal rate of return, and of the return of all firms together, for five years in a row. |

About 30 more modules cover things such as what can be sold, public debt, organised labour, advertising, patents, war, a law that taxes owners and pays wage earners, and a second country. `registry.py` lists every module in the order in which they run, and `modules.md` describes each one.

In a full run, three of these ten are replaced by fuller versions. Only one module for each job runs:

| Job | Runs by default | Can run in its place |
|---|---|---|
| Buying other firms | Second country: the merger rule, applied to each of two countries | Mergers, with one country |
| Choosing between buying firms and raising prices | The version that waits for a consensus among the firms that act in concert | The basic set's version, and two others |
| Opening and closing boundaries | Opening and closing merger boundaries (`boundary_contest`) | The basic set's boundary module (`envelope`) |

Each default is the one closer to the book. `modules.md` says why, under "Which modules run".

The tests in `checks.py` use the basic set. It has no government, no account of what can be sold and no household debt, so its results are not the model's results.

You can replace any module with a different version. The theory describes relations between people, and there is often more than one reasonable way to write such a relation as a rule.

### Rules the model follows

- **Nothing comes from outside.** Nobody types in a crisis or a war. If a crisis happens in a run, the modules produced it.
- **Government is not a separate actor.** The theory treats governments and corporations as parts of one system of power. The model does the same.
- **The model can fail.** The theory says that large firms do not always win. A model in which they always won would be wrong.
- **The model does not use the usual building blocks of economics.** There is no "utility", no labour theory of value and no balance that the economy returns to.

## Run it

You need Python 3 and the `numpy` package.

Run the model for 60 years, starting with 30,000 firms:

```
python full.py 30000 60
```

The three numbers you can give are the number of firms, the number of years and a seed for the random numbers. If you leave them out, the model runs 300,000 firms for 119 years. From 300,000 firms, 60 years take about 13 minutes, and 119 years take longer. From 30,000 firms, 60 years take under a minute.

Run a module in place of another by naming it. For example, run `envelope`, the basic set's boundary module, in place of `boundary_contest`:

```
python full.py 30000 60 0 --with envelope
```

Leave a module out by name, for example to see a run in which no firm fails:

```
python full.py 30000 60 0 --without failure
```

Run the basic set alone, or with some modules added:

```
python full.py 30000 60 0 --basic
python full.py 30000 60 0 --basic --with sales
```

Start from the conditions of the United States in 1950, or in the last five years of data:

```
python full.py 30000 60 0 --start 1950
python full.py 30000 60 0 --start present
```

Such a run takes its opening state from the data: unemployment, union membership, firm sizes and ages, the capitalist share of income, the debts of firms, households and the government and who holds them, taxes, public employees, military spending, the boundaries that are open, price over earnings, the part of pay and of shares held by the top 1 per cent, and the years of history that some modules average over. Every later year is made by the modules. The run prints its opening state and first-year flows beside every series in `data/`, marking which figures the start sets and which are results. The default start, `stated`, uses conditions the model states for itself and counts its years from 0. Add `--draws` to give each seed the conditions of one year of US data picked at random, so that a result can be shown for several draws. `modules.md` says more under "The starting position".

Small runs are faster. A run has as many industries as give each about the 1,189 firms of the median US industry, and at least 40, grouped into their real two-digit NAICS sectors (`industries.py`), so a firm's share of its industry is the same at any number of firms. From fewer than about 50,000 firms a run has 40 industries, with fewer firms in each. Differential capitalization still grows with the number of firms by arithmetic, because the top 100 are a bigger part of a smaller run.

At the end, a run prints comparisons with US data over its last 20 years: for example, what the government borrows of owners' income (against 26 per cent in US data from 1960 to 2019) or how many new firms survive five years (against 47 per cent). `scorecard.py` lists each comparison, its source, and whether a setting measured from the same data already builds part of the figure in. Add an entry there and it appears in every run and in the workbench.

Last, a run prints the numbers each module publishes, such as the openness of the border or the part of employees in a union. It gives each number for the last year and as an average over the last 20 years. `modules.md` says under "What each module changes in the default run" what changes when each module is left out.

Compare runs over whole cycles (such as 20-year averages) and across several seeds (`0`, `1`, `2`, ...) rather than in a single year on one seed. A small change to any setting can shift the timing of a merger wave or a period of stagflation by several years, so a single year can show a large difference that is only timing.

Check that the bookkeeping is correct:

```
python checks.py
```

## Use the workbench

The workbench is a page in your web browser for testing and extending the model. It answers one question: what did my change do?

- Each experiment has a baseline run, and every other run in it is shown against that baseline.
- A run can change a setting, replace a module with another version, or switch a module off to test what it adds.
- A scorecard shows how close each run comes to US data.

```
python workbench/server.py
```

The page opens at http://127.0.0.1:8765. It runs on your own computer and sends nothing anywhere. `workbench/README.md` has more.

## What works and what does not

What works:

- The bookkeeping is exact. The model can say how much of any year's change came from each module.
- Every module runs together with the others for 60 years, from 30,000 or 300,000 firms, without the checks in `core.py` stopping the run. `core.py` keeps the list of firms and does the bookkeeping.
- The basic set produces waves of mergers, periods of rising prices with unemployment, and resistance, without anyone entering them by hand.

What does not work yet:

- **Unemployment is higher than in US data.** With every module on, unemployment over the last 20 of 60 years is 9.2 to 14.1 per cent from 30,000 firms (six seeds, 11.8 on average), and 7.8 and 11.0 per cent from 100,000 firms (seeds 0 and 1). US unemployment was typically 5.7 per cent. Firms with about two thirds of employees belong to the bodies of their industries. US industry codes covered nearly 80 per cent of private employees in 1934, when acting together on prices was allowed. Members raise their prices and hire no faster than others. Without bodies, unemployment is 2.3 and 2.9 per cent (seeds 0 and 1). The model has no law against cartels (#82). In the worst years unemployment reaches 15 to 20 per cent. Firms buy equipment mostly for new jobs, and they hire about as fast as natural population increase plus people drawn into wage work (`hiring_growth`). That pace slows as fewer people are left outside wage employment. Firms then build less, and goods go unsold. Two things hold the slumps down:
  - public hiring in the privatisation module, which takes people out of work into public employment while popular resistance lasts. These public jobs end as firms hire again, at the pace of the US emergency work programmes of the 1930s.
  - a law that popular resistance wins, which taxes firms' earnings and pays wage earners (module 44, `redistribution`). Wage earners spend what owners would have kept, so goods sell.

  Counted with the people in these public jobs as out of work, the default run gives 16.7 to 22.5 per cent. In runs from firms of similar size, with public hiring and the law both off, unemployment was 7.3 per cent with both seeds 0 and 1. In US data the top rate of the income tax fell by two thirds from 1963 to 1988.

  Each firm, wage earners and non-bank owners carry stocks of money from year to year, and bank loans create deposits while cash repayments extinguish them. Each firm decides for itself what it pays out, what it keeps and what equipment it buys, while non-bank owners save 0.15 of their payouts. A firm whose order of equipment is larger than its income pays out less, its bank lender creates the bank share of its equipment loan as deposits (rationed and priced with a spread when borrowers on the lender's book fall short of interest), and non-bank owners supply the rest out of the money they hold. The government borrows 0.20 to 0.41 of owners' income, against 0.26 in US data, and firms keep 0.23 to 0.28, against 0.24. `modules.md` says more under the sales, capacity, privatisation and redistribution modules.
- **The sales module with too few others.** With the basic set and the `sales` module alone, a slump leaves about a fifth of people out of work for decades, and with `proletarianization` as well, about a sixth, although very few firms close. The government's debt can grow far beyond a year's income in such a run. `modules.md` says more.
- **Too few firms are founded and too few fail.** With every module, 3.0 to 10.9 per cent of firms are founded and 4.1 to 10.5 per cent close in a year over the last 20 years (6.1 per cent over all 60), against 8 to 14 and 8.9 per cent of US employer firms, while 51.9 to 76.9 per cent of new firms survive five years (69.2 on average, against 47.3 per cent in US data). Firms with fewer than 20 employees are 0.89 of firms at the start, as in US data, and 0.82 to 0.87 over the last 20 years, against 0.88 to 0.90. The largest 1 per cent of firms employ 0.54 to 0.77 of employees, against 0.54 to 0.61 in US data. Firms that fall behind their industry's methods or fail to sell enough to cover their costs make genuine operating losses (17.3 per cent of surviving firms on average, with the weakest 1 per cent earning −26.7 per cent of sales), and owners cover shortfalls up to 17.9 per cent of assets a year in new shares while lenders advance the rest. Over the last 20 years, 2.6 to 7.3 per cent of firms at least 10 years old earn less than their interest for three years in a row (3.8 per cent on average; 6.3 per cent on the basic set), inside Banerjee and Hofmann's historical range of 2 to 12 per cent for listed firms, though fewer stay in that state from one year to the next than in listed data.
- **Power, not rank, makes the lead.** No rule gives a firm anything for its rank by worth or for being among a count of firms. Firms act together through bodies of their industries that they join and pay for, and most rules read how far a firm acts in concert: the part of its industry with which it sets its price. Each year a body is the largest one in which every member gains, so a body that broke up forms again. From the Census sizes the 4 largest firms of an industry hold 0.65 to 0.72 of it over the last 20 years, against 0.33 to 0.35 in US data. A test marks 100 firms picked at random at the start (`python full.py 30000 60 0 --privileges random`); its figures in `modules.md` were measured from firms of similar size. `modules.md` says what replaced each rule under "How firms gain power in the model", and what bodies do under "How many firms act together, and what it does".
- **Some results contradict the theory.** For example, the theory says mergers and price rises take turns. In the model they do not yet do so clearly.
- **Some numbers have no source.** Many settings are this model's own choices, with no source. `modules.md` says which settings come from the literature and which do not.
- **History.** A run from 1950 or from the present takes only its opening state and the years before it from the data. It does not yet reproduce what came after: in the present start, unemployment rises from 4.6 per cent to about 11 per cent within six years. The 1950 start draws firm sizes from the 1949 Social Security Administration employer table and firm ages from 1988, the first Census year in which ages up to 10 are uncensored. `modules.md` says more under "The historical starts".

## What is in this folder

| File or folder | What it is |
|---|---|
| `core.py` | The list of firms and the bookkeeping. |
| `industries.py` | The table of BEA industries, NAICS sectors, buyer mixes, finance industries, oil firms and arms firms. |
| `modules/` | One file for each module. |
| `registry.py` | The names of every module, in the order in which they run, the modules that can run in place of them, and the basic set. |
| `full.py` | Runs the model. |
| `starts.py` | The three starts: stated, 1950 and present. |
| `scorecard.py` | The tests of a run against US data, with their sources. |
| `stage2.py` | Runs only three modules: sabotage, green-field growth and mergers. |
| `checks.py` | Tests of the bookkeeping. |
| `modules.md` | What each module does, and the passage in the book it is based on. |
| `workbench/` | A page in your web browser for running the model and comparing runs. |
| `data/` | Published US series. The 1950 and present starts read them, and the scorecard compares runs with them. `data/README.md` lists the sources. |

## How to contribute

You can report a fault, suggest a change or send a pull request on GitHub.

### Add or replace a module

A module is one Python file in `modules/` that holds one class. Look at `modules/costcutting.py` for a short example.

1. Give the class a `name`.
2. List the numbers it uses from other modules in `reads`, and the numbers it publishes in `supplies`.
3. Put every setting in the class's `__init__`, with a default value.
4. Write a `propose` method. Each year it looks at the firms and returns a list of the changes it wants. The module never changes a firm directly.
5. Optionally, name the numbers it publishes in `figures`. For each number in `supplies`, give a label, a unit and one sentence that says what it measures. The unit is one of `share`, `rate`, `times`, `index` or `number`. The workbench uses these to name and scale charts, and lists them under "Add a chart" before anyone has run the module. Look at `modules/labour.py` for an example.
6. Add the module to `registry.py`: to `MODULES` if it does a job no other module does, so that it runs by default, or to `REPLACEMENTS` if it does the job of a module already there.
7. Describe the module in `modules.md`.
8. Make the module's light and dark images for the workbench with `python workbench/make_images.py` (needs `Pillow`), which saves `<name>.png` and `<name>-dark.png` in `workbench/static/module_images/`.

### Replace a module with your own

A replacement does the same job as a module that is already there, in its own way.

1. Write the new module as above. Give it a new `name`.
2. Make it publish the same numbers as the module it replaces, under the same names. Other modules read those numbers, so they must still be there.
3. Name the module it replaces in `replaces`, by that module's own `name`. For example, `modules/envelope.py` has `replaces = ("boundary contest",)`. Then only one of the two runs.
4. Add it to `REPLACEMENTS` in `registry.py`, for example `REPLACEMENTS["my_envelope"] = ("modules.my_envelope", "MyEnvelope")`.
5. Run it in place of the other with `python full.py 30000 60 0 --with my_envelope`, and compare the result with a run of `python full.py 30000 60 0`.

If your version is closer to the book or to the evidence than the default, it can become the default. Move it to `MODULES` and the old module to `REPLACEMENTS`.

### What a module must do

- **Base it on the literature where you can.** Say which passage each rule comes from. If a rule is your own, say so.
- **Make every number a setting.** Say whether it comes from a source or is your own choice.
- **Do not add limits to make a run behave.** If a number runs away, something in the model should hold it back, as something does in the world.
- **Keep to the rules under "Rules the model follows".**
- **Run `python checks.py`.** Every check must pass.

### Writing

Write for a reader who is curious and new to the project. Use everyday words, give an example, and explain each term from the theory the first time you use it.

## Licence

You may use, change and share this model for any purpose that is not commercial. Commercial use is not allowed.

The full terms are in `LICENSE.md`: the PolyForm Noncommercial License 1.0.0.

Required Notice: Copyright Dominic White (https://github.com/DominicJamesWhite/capital-as-power-model)
