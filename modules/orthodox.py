r"""Module 46: orthodox measures of the economy. It only measures, and changes nothing.

Each year the module translates the model's accounts into the main gauges of orthodox and
neoclassical macroeconomics: gross domestic product (Y = C + I + G) and its deflated "real"
counterpart, Solow growth accounting and total factor productivity, the Phillips curve, Okun's
law, the natural rate of unemployment and the output gap, and the quantity-theory velocity of
money, the real interest rate and the Taylor rule. No module reads what it publishes, and it
adds no component, transfer or firm attribute, so a run with this module gives the exact
figures of the run without it.

To print the table of orthodox measures, run from the folder that holds full.py:
    python modules/orthodox.py [firms] [years] [seed]

SOURCE

Orthodox and neoclassical definitions:
  - Simon Kuznets, National Income, 1929-1932 (1934), and Bureau of Economic Analysis, Concepts
    and Methods of the U.S. National Income and Product Accounts, for expenditure GDP
    (Y = C + I + G) and price deflation.
  - John Bates Clark, The Distribution of Wealth (1899), and Robert M. Solow, "Technical Change
    and the Aggregate Production Function", Review of Economics and Statistics 39 (3), 1957,
    pp. 312-320, for the aggregate production function, marginal-productivity factor shares and
    the Solow residual ("total factor productivity").
  - A. W. Phillips, "The Relation between Unemployment and the Rate of Change of Money Wage
    Rates in the United Kingdom, 1861-1957", Economica 25 (100), 1958, pp. 283-299, and Milton
    Friedman, "The Role of Monetary Policy", American Economic Review 58 (1), 1968, pp. 1-17,
    for the Phillips trade-off and the natural rate of unemployment.
  - Arthur M. Okun, "Potential GNP: Its Measurement and Significance", Proceedings of the
    Business and Economic Statistics Section of the American Statistical Association, 1962,
    pp. 98-104, and Congressional Budget Office, Estimating Potential Output (Shackleton 2018),
    for Okun's law, potential output and the misery index.
  - Irving Fisher, The Purchasing Power of Money (1911) and The Theory of Interest (1930), for
    the equation of exchange (MV = PY) and the real rate of interest.
  - John B. Taylor, "Discretion versus Policy Rules in Practice", Carnegie-Rochester Conference
    Series on Public Policy 39, 1993, pp. 195-214, for the policy interest-rate rule.

Critique in Capital as Power (2009):
  - Chapter 5, "Neoclassical parables", on Clark's production function, the Cambridge capital
    controversy, circularity in measuring physical capital by money value, and Solow's residual
    (Abramovitz 1956: 10, a "measure of ignorance").
  - Chapter 8, "Accumulation of what?", on why deflating money spending by a price index cannot
    recover a physical quantity of output or capital ("statements such as 'real GDP has grown by
    2.3 per cent' ... have no clear meaning").
  - Chapter 12, "The normal rate of return and the natural rate of unemployment", on how
    business-as-usual industrial sabotage produces average unemployment that textbooks rename
    "the natural rate of unemployment".
  - Chapter 16, "Depth", on the classical dichotomy, the neutrality of money (MV = PQ), and why
    inflation in practice arrives with stagnation ("stagflation") and redistributes income toward
    owners and large firms rather than trading off smoothly against unemployment.
  - Bichler and Nitzan, "A CasP Model of the Stock Market" (2016), sections 7-8, on interest
    rates following lagged employment growth rather than steering inflation toward a target.

WHAT THE LITERATURE SAYS

  - National accounts and real GDP. Mainstream macroeconomics sums final spending on consumer
    goods (C), gross private fixed investment (I) and government consumption and investment (G,
    comprising government purchases from business and the compensation of public employees), and
    divides nominal GDP by a price index P to obtain "real GDP" and "output per worker". Chapter
    8 of Capital as Power argues that outside competitive equilibrium there is no unit in which
    qualitatively different goods can be added, so deflated totals reflect pricing and power as
    much as production. In this model no firm makes physical units at all: each firm has only
    employees, pay, costs and a markup.
  - Solow growth accounting. Solow (1957) splits the log growth of private real output into
    capital's share times the log growth of real equipment, labour's share times the log growth
    of employees, and a residual labelled "technical change" or total factor productivity (TFP).
    Chapter 5 notes that taking income shares as marginal products assumes perfect competition
    and a measurable stock of physical capital. In the model no variable represents technology;
    movements in the Solow residual come from markups, unsold goods, hierarchy pay and idle
    equipment.
  - Phillips curve, Okun's law and the natural rate. Phillips (1958) and Samuelson-Solow (1960)
    posited an inverse relation between inflation and unemployment; Friedman (1968) anchored it
    at a "natural rate of unemployment". Okun (1962) linked rises in unemployment to shortfalls
    of real output below "potential". Chapters 12 and 16 argue that average unemployment is the
    footprint of strategic sabotage and that dominant capital raises prices during crises, so
    inflation and unemployment often rise together, turning the Phillips correlation positive.
  - Money velocity, real rates and the Taylor rule. Fisher's identity MV = PY defines the
    income velocity of money V = PY / M, and Fisher's real interest rate subtracts inflation
    from the nominal rate. Taylor (1993) benchmarks central-bank policy as
        i_Taylor = r* + pi + 0.5 * (pi - pi*) + 0.5 * output_gap,
    with r* = 0.02 and pi* = 0.02. In the model the benchmark yield ("nrr") either stays fixed
    or, with the policy-rate module on, follows lagged employment growth rather than inflation.

RULE

  Every reading describes the year just settled at the start of each step (step 2 onward), so
  that the sales account, transfers, paid-for equipment and firm prices all refer to the same
  year.

  1. Nominal and real GDP (Y = C + I + G). With the sales module on, private consumption C is
     what wage earners and retired people bought plus what owners spent on consumer goods
     (bought_by_owners less new equipment). Gross private investment I is paid-for new equipment
     plus replacement of worn equipment. Government spending G is what government agencies
     bought from firms plus the pay of public employees. Nominal GDP is Y = C + I + G, and
     private business value added is Y_bus = C + I + bought_by_government. Without the sales
     module, firms sell all they offer, so Y_bus is the wage bill plus priced markup earnings,
     and the C, I and G shares are left blank. Dividing Y and Y_bus by that year's employee-
     weighted price level P gives real GDP Q and real private output Q_bus, indexed to 100 in
     the first year measured. Output per worker is Q_bus / L and the real wage is average firm
     pay divided by P, both indexed to 100 in the first year measured.
  2. Solow growth accounting. Private equipment K is the paid-for equipment for jobs and for
     cost cuts from the capacity module (or, when the capacity module is off, a running total
     that starts at first-year employees, adds new hires and wears out at `wear`). With the
     Tornqvist average capital share a_bar = 0.5 * (alpha_t + alpha_{t-1}),
         d ln Q_bus = a_bar * d ln K + (1 - a_bar) * d ln L + d ln A.
     The three parts sum to real private output growth in every year. Cumulative TFP sets A to
     100 in the first year measured.
  3. Natural unemployment, output gap, Phillips curve and Okun's law. The natural rate of
     unemployment u* is the trailing mean of unemployment over up to `window` years (following
     Chapter 12's observation that orthodox practice takes historical average unemployment as
     the natural rate). Once `least_years` readings exist, trend log TFP is estimated by a
     straight line fitted over the last `window` readings (no future readings are used), and the
     Cobb-Douglas output gap is
         output_gap = (1 - alpha) * ln((1 - u) / (1 - u*)) + (ln A - ln A*).
     Over the trailing `window` years (once `least_years` exist), the module also reports the
     Pearson correlation between inflation and unemployment (Phillips curve), the correlation
     and OLS slope of real GDP growth on the yearly change in unemployment (Okun's law), and the
     misery index u + pi.
  4. Real rate, Taylor rule and velocity. Yearly inflation pi is ln(P_t / P_{t-1}). The ex-post
     real interest rate is nrr - pi. Once the output gap is available, the Taylor-rule rate is
         i_Taylor = taylor_real_rate + pi
                    + taylor_inflation_weight * (pi - taylor_target_inflation)
                    + taylor_output_weight * output_gap,
     and the Taylor gap is nrr - i_Taylor. When the sales module keeps stocks of money, the
     money stock M is the sum of deposits held by firms, non-bank owners, wage earners and
     government buyers, and velocity is Y / M.

RULES MADE FOR THIS MODEL

  The expenditure identity Y = C + I + G, Tornqvist-Solow growth accounting, Fisher's velocity
  and real interest rate, Okun's difference regression and Taylor's (1993) weights are standard.
  These choices adapt them to the model:
    - deflating all final spending, including public payroll, by the employee-weighted price
      level of firms;
    - excluding general government payroll from Solow growth accounting (matching Solow 1957,
      who restricted his series to the private nonfarm business sector because government output
      is imputed from wages with no market markup);
    - estimating the natural rate of unemployment as a trailing `window`-year mean and trend TFP
      by a trailing `window`-year linear fit, so no reading ever uses future years;
    - taking the model's normal rate of return ("nrr") as the benchmark nominal interest rate
      compared against the Taylor rule;
    - counting all private and government-buyer deposit balances in the sales account as M.

WHAT IS MISSING

  The model has no physical quantities, no household utility function, no central bank that sets
  rates by a Taylor rule, and no foreign trade account in goods (the second-country and cross-
  border modules move ownership of firms and earnings rather than imports and exports, so net
  exports NX are 0). Every orthodox figure here is a lens placed over money flows generated by
  power and sabotage.
"""
import os
import sys
import numpy as np
if __name__ == "__main__":     # run as a script: make the model folder importable before reading core
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import Publish
from modules.capacity import plant_held, cuts_held

NOTHING = float("nan")         # published while a reading cannot yet be computed
PUBLIC_PAY = "pay of public employees"

KEYS = (
    "orth_nominal_gdp", "orth_real_gdp", "orth_real_gdp_growth",
    "orth_consumption_share", "orth_investment_share", "orth_government_share",
    "orth_labour_productivity", "orth_real_wage",
    "orth_tfp", "orth_tfp_growth", "orth_capital_contrib", "orth_labour_contrib", "orth_capital_per_worker",
    "orth_natural_unemployment", "orth_unemployment_gap", "orth_output_gap",
    "orth_phillips_corr", "orth_okun_corr", "orth_okun_slope", "orth_misery_index",
    "orth_real_rate", "orth_taylor_rate", "orth_taylor_gap",
    "orth_money_stock", "orth_money_velocity",
)


def _corr(x, y):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if x.size < 2 or x.std() < 1e-14 or y.std() < 1e-14:
        return NOTHING
    return float(np.corrcoef(x, y)[0, 1])


def _slope(x, y):
    """OLS slope of y on x, or NOTHING when x does not vary."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    vx = float(((x - x.mean()) ** 2).sum())
    if x.size < 2 or vx < 1e-24:
        return NOTHING
    return float(((x - x.mean()) * (y - y.mean())).sum() / vx)


def _trend_gap(series, window):
    """Residual of the latest value from a straight line fitted to the last `window` values."""
    w = np.asarray(series[-window:], dtype=float)
    t = np.arange(w.size, dtype=float)
    fit = np.polyval(np.polyfit(t, w, 1), t[-1])
    return float(w[-1] - fit)


class Orthodox:
    name = "orthodox"
    reads = ("unemployment", "capital_share")
    supplies = KEYS
    figures = {                   # what the workbench calls each published number: label, unit, note
        "orth_nominal_gdp": ("Nominal GDP", "number", "Final spending on consumer goods, equipment and public employment (C + I + G), in money."),
        "orth_real_gdp": ("Real GDP (first year = 100)", "number", "Nominal GDP divided by the price level, set to 100 in the first year measured."),
        "orth_real_gdp_growth": ("Real GDP growth", "rate", "Yearly change in real GDP, on a log scale."),
        "orth_consumption_share": ("Consumption share of GDP", "share", "Private consumption by wage earners and owners (C) as a part of nominal GDP."),
        "orth_investment_share": ("Investment share of GDP", "share", "Gross private spending on new and replacement equipment (I) as a part of nominal GDP."),
        "orth_government_share": ("Government share of GDP", "share", "Government purchases from firms and public payroll (G) as a part of nominal GDP."),
        "orth_labour_productivity": ("Output per worker (first year = 100)", "number", "Real private output divided by firm employees, set to 100 in the first year measured."),
        "orth_real_wage": ("Real wage (first year = 100)", "number", "Average pay per firm employee divided by the price level, set to 100 in the first year measured."),
        "orth_tfp": ("Total factor productivity (first year = 100)", "number", "Cumulative Solow residual from private output, equipment and employees, set to 100 in the first year measured."),
        "orth_tfp_growth": ("Solow residual (TFP growth)", "rate", "Real private output growth less the income-share-weighted growth of equipment and employees."),
        "orth_capital_contrib": ("Capital contribution to growth", "rate", "Capitalist share of income times the yearly growth of equipment."),
        "orth_labour_contrib": ("Labour contribution to growth", "rate", "Labour share of income times the yearly growth of firm employees."),
        "orth_capital_per_worker": ("Equipment per worker (first year = 100)", "number", "Paid-for equipment divided by firm employees, set to 100 in the first year measured."),
        "orth_natural_unemployment": ("Natural rate of unemployment (NAIRU)", "share", "Trailing average of unemployment over the window."),
        "orth_unemployment_gap": ("Unemployment gap", "share", "Unemployment minus the trailing natural rate."),
        "orth_output_gap": ("Output gap", "share", "Log deviation of real private output from Cobb-Douglas potential output at the natural unemployment rate and trend TFP."),
        "orth_phillips_corr": ("Phillips curve correlation", "number", "Trailing correlation between inflation and unemployment; orthodox theory expects a negative sign."),
        "orth_okun_corr": ("Okun's law correlation", "number", "Trailing correlation between yearly changes in unemployment and real GDP growth."),
        "orth_okun_slope": ("Okun's law slope", "number", "Trailing slope of real GDP growth on the yearly change in unemployment."),
        "orth_misery_index": ("Misery index", "share", "Unemployment rate plus the yearly inflation rate."),
        "orth_real_rate": ("Real interest rate", "rate", "Normal rate of return minus the yearly inflation rate."),
        "orth_taylor_rate": ("Taylor-rule interest rate", "rate", "Policy rate prescribed by Taylor (1993) from inflation and the output gap."),
        "orth_taylor_gap": ("Actual rate minus Taylor rule", "rate", "Normal rate of return minus the Taylor-rule rate."),
        "orth_money_stock": ("Money stock", "number", "Total deposits held by firms, wage earners, non-bank owners and government buyers, in money."),
        "orth_money_velocity": ("Velocity of money", "times", "Nominal GDP divided by the money stock (MV = PY)."),
    }

    def __init__(self, window=20, least_years=10, wear=0.08, taylor_real_rate=0.02,
                 taylor_target_inflation=0.02, taylor_inflation_weight=0.5, taylor_output_weight=0.5):
        self.window = window                                    # years over which Phillips and Okun relations, the natural rate of unemployment and trend TFP are measured (this model's own choice)
        self.least_years = least_years                          # readings needed before correlations and trend output gaps are reported (this model's own choice)
        self.wear = wear                                        # yearly wear of equipment when the capacity module is off (US fixed assets, 1951 to 2019)
        self.taylor_real_rate = taylor_real_rate                # equilibrium real interest rate in the Taylor rule (Taylor 1993: 2 per cent)
        self.taylor_target_inflation = taylor_target_inflation  # target inflation rate in the Taylor rule (Taylor 1993: 2 per cent)
        self.taylor_inflation_weight = taylor_inflation_weight  # weight on inflation above target in the Taylor rule (Taylor 1993: 0.5)
        self.taylor_output_weight = taylor_output_weight        # weight on the output gap in the Taylor rule (Taylor 1993: 0.5)
        self.prev_ledger = None                                 # last step's firm snapshot, aligned with the sales account settled at the end of last step
        self.prev_year = None                                   # previous settled year's real quantities and shares, for growth rates and Solow accounting
        self.base = None                                        # first settled year's real GDP, output per worker, real wage and equipment per worker
        self.fallback_k = None                                  # running equipment stock used only when the capacity module is off
        self.ln_tfp = 0.0
        self.u_hist, self.pi_hist, self.du_hist, self.gy_hist, self.lntfp_hist = [], [], [], [], []
        self.rows = []
        self._seed_history = None

    def start(self, L):
        if self._seed_history:
            self.u_hist = [float(x) for x in self._seed_history.get("u", ())]
            self.pi_hist = [float(x) for x in self._seed_history.get("pi", ())]
            self.du_hist = [float(x) for x in self._seed_history.get("du", ())]
            self.gy_hist = [float(x) for x in self._seed_history.get("gy", ())]
            dtfp = [float(x) for x in self._seed_history.get("dtfp", ())]
            if dtfp:
                # Accumulate historical log TFP so lntfp_hist ends at 0.0 right before year 1
                cum = np.cumsum(dtfp)
                self.lntfp_hist = [float(x - cum[-1]) for x in cum]
                self.ln_tfp = 0.0
        return {k: NOTHING for k in KEYS}

    @staticmethod
    def _snapshot(L):
        emp = float(L.n.sum())
        wage = float(L.shared["wage"])
        wage_bill = float(L.wage_bill())
        price = float((L.p * L.n).sum() / max(emp, 1e-300))
        offered_va = wage_bill + float((L.n * wage * L.markup()).sum())
        return {
            "emp": emp,
            "wage": wage,
            "wage_bill": wage_bill,
            "pay_per_worker": wage_bill / max(emp, 1e-300),
            "price": price,
            "u": float(1.0 - emp / L.shared["workforce"]),
            "alpha": float(L.accounts["capital_share"]),
            "rate": float(L.shared["nrr"]),
            "offered_va": offered_va,
        }

    def _equipment(self, L, prev_emp):
        held, cuts = plant_held(L), cuts_held(L)
        if held is not None:
            return float(held.sum()) + (0.0 if cuts is None else float(cuts.sum()))
        if self.fallback_k is None:
            self.fallback_k = prev_emp
        else:
            hires = max(float(np.sum(L.accounts.get("new_hires", 0.0))), 0.0)
            in_use = min(self.fallback_k, prev_emp)
            idle = max(self.fallback_k - in_use, 0.0)
            self.fallback_k = in_use + idle * (1.0 - self.wear) + hires
        return float(self.fallback_k)

    def propose(self, L, rng):
        A = L.accounts
        now = self._snapshot(L)
        out = {k: NOTHING for k in KEYS}

        if self.prev_ledger is None:
            self.prev_ledger = now
            return [Publish(k, v, self.name) for k, v in out.items()]

        b = self.prev_ledger
        self.prev_ledger = now

        # Part 1: expenditure GDP (Y = C + I + G) and deflated series for the year just settled (`b`).
        sa = A.get("sales_account") or {}
        pub_pay = float((A.get("transfers") or {}).get(PUBLIC_PAY, {}).get("paid", 0.0))
        has_sales = bool(sa)
        if has_sales:
            plant = min(float(sa["building"]), float(sa["bought_by_owners"]))
            c_nom = float(sa["bought_by_wage_earners"]) + max(float(sa["bought_by_owners"]) - plant, 0.0)
            i_nom = plant + float(sa["replacement"])
            g_firms = float(sa["bought_by_government"])
            g_nom = g_firms + pub_pay
            y_bus_nom = c_nom + i_nom + g_firms
            y_nom = c_nom + i_nom + g_nom
        else:
            c_nom = i_nom = g_nom = NOTHING
            y_bus_nom = b["offered_va"]
            y_nom = y_bus_nom + pub_pay

        price = max(b["price"], 1e-300)
        emp = max(b["emp"], 1e-300)
        q_gdp = y_nom / price
        q_bus = max(y_bus_nom / price, 1e-300)
        prod = q_bus / emp
        real_wage = b["pay_per_worker"] / price
        equip = max(self._equipment(L, emp), 1e-300)
        cap_per_worker = equip / emp

        if self.base is None:
            self.base = {"q_gdp": max(q_gdp, 1e-300), "prod": max(prod, 1e-300),
                         "real_wage": max(real_wage, 1e-300), "cap_per_worker": max(cap_per_worker, 1e-300)}

        out["orth_nominal_gdp"] = float(y_nom)
        out["orth_real_gdp"] = float(100.0 * q_gdp / self.base["q_gdp"])
        out["orth_labour_productivity"] = float(100.0 * prod / self.base["prod"])
        out["orth_real_wage"] = float(100.0 * real_wage / self.base["real_wage"])
        out["orth_capital_per_worker"] = float(100.0 * cap_per_worker / self.base["cap_per_worker"])
        if has_sales and y_nom > 0:
            out["orth_consumption_share"] = float(c_nom / y_nom)
            out["orth_investment_share"] = float(i_nom / y_nom)
            out["orth_government_share"] = float(g_nom / y_nom)

        # Part 2: Solow growth accounting and inflation from the previous settled year (`prev_year`).
        u, alpha, rate = b["u"], b["alpha"], b["rate"]
        self.u_hist.append(u)
        nairu = float(np.mean(self.u_hist[-self.window:]))
        out["orth_natural_unemployment"] = nairu
        out["orth_unemployment_gap"] = float(u - nairu)

        py = self.prev_year
        if py is not None:
            gy = float(np.log(max(q_gdp, 1e-300) / max(py["q_gdp"], 1e-300)))
            g_bus = float(np.log(q_bus / py["q_bus"]))
            gk = float(np.log(equip / py["equip"]))
            gl = float(np.log(emp / py["emp"]))
            a_bar = 0.5 * (alpha + py["alpha"])
            cap_c = a_bar * gk
            lab_c = (1.0 - a_bar) * gl
            tfp_g = g_bus - cap_c - lab_c
            self.ln_tfp += tfp_g
            pi = float(np.log(price / py["price"]))
            du = float(u - py["u"])

            out["orth_real_gdp_growth"] = gy
            out["orth_capital_contrib"] = float(cap_c)
            out["orth_labour_contrib"] = float(lab_c)
            out["orth_tfp_growth"] = float(tfp_g)
            out["orth_misery_index"] = float(u + pi)
            out["orth_real_rate"] = float(rate - pi)

            self.pi_hist.append(pi)
            self.du_hist.append(du)
            self.gy_hist.append(gy)
        else:
            pi = NOTHING

        out["orth_tfp"] = float(100.0 * np.exp(self.ln_tfp))
        self.lntfp_hist.append(self.ln_tfp)

        # Part 3: output gap, Phillips curve, Okun's law and Taylor rule once enough readings exist.
        if len(self.lntfp_hist) >= self.least_years:
            tfp_gap = _trend_gap(self.lntfp_hist, self.window)
            emp_ratio = max(1.0 - u, 1e-6) / max(1.0 - nairu, 1e-6)
            gap = float((1.0 - alpha) * np.log(emp_ratio) + tfp_gap)
            out["orth_output_gap"] = gap
            if pi == pi:
                taylor = float(self.taylor_real_rate + pi
                               + self.taylor_inflation_weight * (pi - self.taylor_target_inflation)
                               + self.taylor_output_weight * gap)
                out["orth_taylor_rate"] = taylor
                out["orth_taylor_gap"] = float(rate - taylor)

        if len(self.pi_hist) >= self.least_years:
            k = min(len(self.pi_hist), self.window)
            out["orth_phillips_corr"] = _corr(self.pi_hist[-k:], self.u_hist[-k:])
            out["orth_okun_corr"] = _corr(self.du_hist[-k:], self.gy_hist[-k:])
            out["orth_okun_slope"] = _slope(self.du_hist[-k:], self.gy_hist[-k:])

        # Part 4: money stock and velocity (MV = PY) when the sales module carries money balances.
        if has_sales and float(A.get("money_stocks_on", 0.0)) > 0:
            money = (float(sa.get("firms_money", 0.0)) + float(sa.get("owners_money", 0.0))
                     + float(sa.get("wage_earners_money", 0.0)) + float(sa.get("kept_for_next_year", 0.0)))
            if money > 0:
                out["orth_money_stock"] = money
                out["orth_money_velocity"] = float(y_nom / money)

        self.prev_year = {"q_gdp": q_gdp, "q_bus": q_bus, "equip": equip, "emp": emp,
                          "alpha": alpha, "price": price, "u": u}
        self.rows.append((out, b["u"]))
        return [Publish(k, v, self.name) for k, v in out.items()]


if __name__ == "__main__":
    # Prints the orthodox measures every five years for a run of every module.
    import full
    argv = [int(a) for a in sys.argv[1:]]
    count, years, seed = (argv + [30_000, 60, 0][len(argv):])[:3]
    mods = full.all_modules()
    readout = next((m for m in mods if isinstance(m, Orthodox)), None)
    if readout is None:
        readout = Orthodox()
        mods.append(readout)
    full.run(count, years, seed, modules=mods, quiet=True)
    every = 5
    fmt = lambda v, p="6.2f": ("     -" if v is None or v != v else format(v, p))
    pct = lambda v: ("     -" if v is None or v != v else f"{v * 100:>5.1f}%")
    print("Each line describes the settled year before the step. Real GDP, output per worker, real wage,")
    print("TFP and equipment per worker equal 100 in the first year measured.")
    print("year  realGDP   g_GDP    C/Y    I/Y    G/Y  out/wk  real_w     TFP   d_TFP   u_gap out_gap  phil_r  okun_b   r_real  taylor    vel")
    for i in range(0, len(readout.rows), every):
        r, _ = readout.rows[i]
        yr = full.START + i
        print(f"{yr:>4}  {fmt(r['orth_real_gdp'], '7.1f')}  {pct(r['orth_real_gdp_growth'])} "
              f"{pct(r['orth_consumption_share'])} {pct(r['orth_investment_share'])} {pct(r['orth_government_share'])} "
              f"{fmt(r['orth_labour_productivity'], '7.1f')} {fmt(r['orth_real_wage'], '7.1f')} "
              f"{fmt(r['orth_tfp'], '7.1f')}  {pct(r['orth_tfp_growth'])} "
              f"{pct(r['orth_unemployment_gap'])} {pct(r['orth_output_gap'])} "
              f" {fmt(r['orth_phillips_corr'], '+6.2f')}  {fmt(r['orth_okun_slope'], '+6.2f')} "
              f" {pct(r['orth_real_rate'])}  {pct(r['orth_taylor_rate'])} {fmt(r['orth_money_velocity'], '6.2f')}")
