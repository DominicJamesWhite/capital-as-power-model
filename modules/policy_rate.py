"""Module 22: the normal rate of return following employment.

THE RULE IN PLAIN WORDS

The normal rate of return is the rate that owners use to turn expected earnings into
capitalization. Without this module it is one fixed number. This module moves it. The module
is a rule for what government agencies do. The book treats them as parts of the same mode of
power as corporations. Every input to the rule comes from inside the model. The hiring that
other modules produce gives the growth of employment, and popular resistance brings about
the change of policy (part 2).

  1. The starting rate. The module takes the normal rate of return in the list of firms at
     the start of a run as the starting rate. Until part 2 happens, the module leaves the
     rate alone.
  2. The change of policy. In the first year in which popular resistance
     is above a set level, government agencies start a policy of leaning against the
     growth of employment. They never give it up. The strength of the policy grows in equal yearly steps
     and is complete after 20 years.
  3. The rate follows employment and inflation. Each year the module takes the yearly growth of
     employment averaged over 10 years, as that average stood 5 years earlier, and subtracts
     the growth of the working population. It also takes the continuous-compounded rise in the
     average price of all firms over the last `inflation_window` (5) years (`ln(P_t / P_{t-w}) / w`
     with `log_inflation` on, so symmetric price bounces leave no upward bias). The target rate is
     the starting rate plus the employment difference times `slope`, plus the trailing inflation rate
     times `inflation_slope` (0.74), both multiplied by the strength of the policy, kept between
     `lowest` (1 per cent) and `highest` (14 per cent, matching the 13.91 per cent 1981 peak of annual
     US 10-year Treasury yields). With `rate_window` (10) above 1, the normal rate of return is the
     trailing `rate_window`-year average of that target yield, matching the 10-year moving average of
     bond yields in Bichler and Nitzan's 2016 workbook (`casp_model_2016.xlsx`, column AV2). So slower
     growth of employment leads, 5 years later, to a lower normal rate of return, while sustained
     inflation pushes the rate up and disinflation brings it back down.
  4. The rate changes hiring. The sabotage module has a markup at which small firms neither
     grow nor cut back. This module publishes a number that multiplies that markup. The
     number is 1 at the starting rate. If the rate is above the starting rate by some
     proportion, the number rises above 1 by a set part of that proportion. It falls below 1
     in the same way. So a higher rate makes small firms hire less, and a lower rate makes
     them hire more. This is the only change to another module, and the number is 1 when
     this module is off.
  5. Readouts. The module publishes:
       - the rate
       - the strength of the policy
       - the lagged growth of employment that the rate follows
       - the number in part 4
       - the power index: the average capitalization of the 100 largest firms divided by
         the wage
       - the same power index worked out at the starting rate

The module changes the list of firms only by setting the shared number "nrr". Every firm's
capitalization is divided by the same normal rate of return, so the change raises or lowers
all capitalization in one proportion. Differential capitalization is a ratio of two
capitalizations, so part 3 does not change it. Only part 4 can change differential
capitalization, breadth and depth.

WHAT IT IS BASED ON

  - Capital as Power, chapter 12, "The normal rate of return and the natural rate of
    unemployment". "The normal rate of return of course is a fuzzy magnitude, a convention
    that varies among business owners and over time." The book speaks of "the ever-fluctuating
    capitalist normal rate of return". "Government deliberations and decisions are constantly
    under the long shadow of the bond market, and even central bankers, who ostensibly
    'determine' the short-term 'risk-free' rate of interest, in fact take their cue from the
    'market'." The aggregate consequence of differential sabotage is "a natural rate of
    unemployment on the one hand and a corresponding normal rate of return on the other".
    Part 1 is based on the word "convention", and part 3 on the pairing of the two rates.
  - Chapter 12, "Business as usual". The owner of a firm is told: "produce only if you expect
    to earn at least the normal rate of return. Otherwise, shut down." "This unwillingness to
    produce for less than some conventional rate of return is the very manifestation of
    industrial sabotage." Control is exercised "by making industrial activity conditional on
    earning a normal rate of return". Part 4 is based on these sentences.
  - Chapter 13, "Government capitalized". "The government bond market has become the heart of
    modern finance. It provides the biggest and most liquid security market; it offers a
    vehicle for both fiscal and monetary policy; and it reflects, through its benchmark yield,
    the universal normal rate of return." So the module treats the yield on government
    bonds and the normal rate of return as one number.
  - Chapter 14. "The normal rate of return is common to dominant capital and the average and
    therefore drops from the ratio."
  - Bichler and Nitzan, "A CasP Model of the Stock Market" (2016), sections 7.2 to 7.5 and 8,
    Figures 11 and 12. "From a power perspective, employment growth is an inverse proxy of
    strategic sabotage." "Until the middle of the twentieth century, there was little or no
    connection between the two series (Pearson coefficient of -0.12). But from the early 1960s
    onward, employment growth has been a nearly perfect five-year leading predictor for
    interest rates: the lower the rate of growth of employment (and therefore the greater the
    strategic sabotage), the lower the subsequent rate of interest (with a Pearson correlation
    of +0.89). And since lower interest rates boost capitalization, you can clearly see how
    strategic sabotage worked to fuel capitalized power." Part 3 puts this relation into the
    model. On the change of policy: the bear market of the 1930s "was
    ultimately resolved by creordering the entire mode of power. The chief hallmark of this
    creordering was the rise of the Keynesian welfare-warfare state. And one of the key
    pillars of Keynesianism was discretionary countercyclical economic policy". "After 1939,
    though, capitalists started to expect government policy to mitigate the cycle"; "they
    expected higher employment growth to bring about tighter money, higher interest rates
    and therefore lower capitalization. This expectation took a bit to materialize, but as
    Figure 12 shows, eventually it became self-fulfilling." Part 2 is based on this. On the
    place of government: "the government is not some sort of exogenous distortion or an
    external alley but an integral component of the capitalization of power and the
    regulation of strategic sabotage". On hiring: "The consequence of tighter policy may be
    lower employment growth and lower profit here and now". The conclusion names "a CasP
    policy cycle - the idea that government policy, insofar as it caters to the imperative
    of capitalized power, favours low employment growth in order to enable low rates of
    interest", and says that lower growth of employment "enabled looser monetary policy and
    lower interest rates, thus helping to reduce the normal rate of return".

RULES MADE FOR THIS MODEL

The literature gives a correlation and a lead of 5 years. It gives no rule and no slope.
  - The lag of 5 years comes from the 2016 paper, Figure 12, which plots "the annual rate of
    growth of employment (lagged 5 years)" against the yield on ten-year government bonds.
  - The average of 10 years is this model's own choice. Figure 12 does not average employment
    growth. The paper averages it over ten years only in Figure 11, against the power index.
  - The direction of the slope comes from the paper: "the lower the rate of growth of
    employment (and therefore the greater the strategic sabotage), the lower the subsequent
    rate of interest". The size of the slope has no source. The book and the 2016 paper give
    no figure for how far the rate moves, and no relation from which the model could work
    one out. So the slope is a plain setting. Its default is 1: one point of the rate for
    one point of employment growth. The value 1 is the simplest one, and it makes no claim
    about any country or period. No setting of the model is fitted to US data.
  - The 20 years in part 2 are the time from 1939 to "the early 1960s". The equal yearly
    steps are this model's own choice.
  - The paper says the mode of power was re-ordered after the crisis of the 1930s. It does
    not say what causes such a re-ordering. Tying it to popular resistance, the level of
    0.3, and never giving up the policy are this model's own choices.
  - Measuring the growth of employment against the growth of the working population is this
    model's own choice. The paper does not say what the growth of employment is measured
    against.
  - Using the rate at the start of the run as the starting point is this model's own choice.
  - The lowest rate of 1 per cent has no source and exists because capitalization is divided by
    the rate, so the rate must stay above 0. The highest rate of 14 per cent (`highest = 0.14`,
    `0.20` legacy) matches the 13.91 per cent 1981 peak of annual US ten-year Treasury yields
    (`GS10.csv`, 1953 to 2026). Smoothing the target yield over `rate_window = 10` years (`1`
    disables smoothing) matches the 10-year moving average of government bond yields in
    `casp_model_2016.xlsx` (`AV2`).
  - The form of part 4 and its strength of one quarter are this model's own choices. The
    book says that activity depends on the normal rate of return, and the paper says that
    tighter policy may lower employment growth. Neither gives a rule.
  - Until the change of policy, the module holds the rate fixed. The paper
    reports "little or no connection" in that period, and the book calls the rate
    "ever-fluctuating", so a fixed rate is a simplification.

WHAT IS MISSING

  - The module has one rate. Chapter 13 says that each type of instrument had "its own
    'benchmark' and 'normal rate of return'".
  - The bond market does not appear as a set of holders who push the rate. The rule states
    the outcome and leaves out the contest.
  - The paper finds that the power index moved with employment growth before 1939 and
    against it afterwards. That is an outcome to look for, and the module does not build it
    in.
  - The paper's link from sabotage to systemic fear is not in this module.
  - Module 2 (debt) works out the government's debt as a fixed interest payment divided by
    the normal rate of return. So a lower rate makes that debt larger without changing the
    interest paid on it.

INFLATION AND THE BENCHMARK YIELD (settings inflation_slope, inflation_window)

  - Chapter 16, "Capitalization risk": "hype, risk and the normal rate of return. These
    particles are also affected by inflation - though sometimes in ways that dominant capital
    doesn't find attractive."
  - Chapter 16, "Policy autonomy and the capitalist creorder": when the economy turns
    stagflationary, "Policy is 'tightened', presumably in order to rein in inflation; but the
    consequence tends to be the exact opposite: the pace of growth slows, heightening the
    crisis that dominant capital needs in order to keep inflation going."
  - Empirical relation in US data (`sources/bn_archives/papers/us_policy_episodes/GS10.csv`,
    `CPIAUCNS.csv` and `sources/bn_archives/casp_model_2016.xlsx`, 1955 to 2015, n = 61):
    regressing the ten-year Treasury yield (`GS10`) jointly on the 5-year-lagged 10-year
    employment growth rate (Figure 12 of the 2016 paper) and trailing 5-year consumer price
    inflation (`inflation_window = 5`) raises R^2 from 0.60 to 0.81 and gives an inflation
    slope of `0.74` (t = 7.8; univariate slope 1.02, r = +0.87, matching the rise of `GS10`
    from 4.28 per cent in 1965 to 13.91 per cent in 1981 and its fall to 5.64 per cent in
    1999). Setting `inflation_slope = 0.0` switches the inflation response off.
"""
import numpy as np
from core import Set, Publish, top_positions


class PolicyRate:
    name = "policy_rate"
    reads = ("resistance",)
    supplies = ("policy_rate", "policy_rate_force", "policy_rate_employment_growth",
                "policy_rate_markup", "policy_rate_power_index", "policy_rate_power_index_customary")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "policy_rate": ("Policy rate", "rate", ""),
        "policy_rate_force": ("Strength of the policy", "index", ""),
        "policy_rate_employment_growth": ("Lagged growth of employment", "rate", "The growth of employment that the rate follows."),
        "policy_rate_markup": ("Markup factor from the rate", "times", "Multiplies the markup."),
        "policy_rate_power_index": ("Power index", "times", "Average capitalization of the top 100 divided by the wage."),
        "policy_rate_power_index_customary": ("Power index at the starting rate", "times", "Average capitalization of the top 100 divided by the wage, worked out at the starting rate."),
    }

    def __init__(self, slope=1.0, lag=5, window=10, established_at=0.3, materialize=20,
                 hiring=0.25, lowest=0.01, highest=0.14, top=100,
                 inflation_slope=0.74, inflation_window=5, log_inflation=True, rate_window=10,
                 start_established=False, start_force=0.0):
        self.start_established = bool(start_established)  # True when counter-cyclical rate policy is already active at the start
        self.start_force = float(start_force)             # opening strength of rate policy, from 0 to 1
        self._seed_history = None
        self.slope = slope                    # points of the normal rate of return per point of employment growth. A plain setting with no source: the 2016 paper gives the direction and no size. The default of 1 is the simplest value and comes from no data
        self.lag = lag                        # years by which the rate follows employment growth (2016 paper, Figure 12: five)
        self.window = window                  # years over which employment growth is averaged (casp_model_2016.xlsx AW2: 10-year trailing average, lagged 5 years)
        self.established_at = established_at  # level of popular resistance at which government agencies start the policy of leaning against employment growth (this model's own choice)
        self.materialize = materialize        # years from the change of policy until the policy has its full strength. The value is this model's own choice: 20 years is the time from 1939 to the early 1960s in the 2016 paper's account of the US, which is one episode, and the paper gives no general length
        self.hiring = hiring                  # proportional change in the markup at which small firms neither grow nor cut back, per unit of proportional change in the rate (this model's own choice)
        self.lowest = lowest                  # the normal rate of return cannot fall below this (a plain setting with no source)
        self.highest = highest                # the normal rate of return cannot rise above this (0.14 matches the 13.91 per cent 1981 peak of annual US GS10 over 1953-2026)
        self.top = top
        self.inflation_slope = inflation_slope    # points of the normal rate of return per point of trailing price inflation once policy is active (US GS10 on lagged employment growth and 5-year CPI inflation, 1955-2015: 0.74; 0 switches off)
        self.inflation_window = inflation_window  # years over which yearly price inflation is averaged (5; matches the multi-year persistence of bond inflation expectations in 1965-1984)
        self.log_inflation = log_inflation        # True: measure trailing inflation as ln(P_t / P_{t-w}) / w so price bounces have zero Jensen bias; False: mean of annual ratios
        self.rate_window = int(rate_window)       # trailing years over which the benchmark yield is smoothed (10 in casp_model_2016.xlsx AV2; 1 disables smoothing)
        self.customary = None                 # the starting rate: the rate in the list of firms at the start of the run
        self.force = 0.0                      # strength of the policy: 0 before the change of policy, 1 when the policy is complete
        self.established = False
        self.last_employment = None
        self.last_price = None
        self.growth = []                      # yearly growth of employment, oldest first
        self.inflations = []                  # yearly rise in the average price of all firms (when log_inflation is False)
        self.prices = []                      # price level readings over the inflation window (when log_inflation is True)
        self.targets = []                     # recent target yields for benchmark smoothing (casp_model_2016.xlsx AV2)

    def power_index(self, L, nrr):
        K = L.cap() * L.shared["nrr"] / nrr
        return float(K[top_positions(K, np.arange(len(L)), self.top)].mean() / L.shared["wage"])

    def start(self, L):
        self.customary = L.shared["nrr"]
        self.established = bool(self.start_established or self.start_force > 0.0)
        self.force = float(np.clip(self.start_force, 0.0, 1.0))
        if self._seed_history:
            emp0 = float(L.n.sum())
            p0 = float((L.p * L.n).sum() / emp0) if emp0 > 0 else 1.0
            self.growth = [float(x) for x in self._seed_history.get("growth", ())][-(self.lag + self.window):]
            rel_p = [float(x) for x in self._seed_history.get("rel_prices", ())][-(self.inflation_window + 1):]
            if rel_p and rel_p[-1] > 0:
                # Keep the pre-start CPI trajectory scaled to opening p0; leave the last year to be appended in step 1 or include up to t-1
                self.prices = [x * (p0 / rel_p[-1]) for x in rel_p[:-1]]
                self.last_price = self.prices[-1] if self.prices else None
            self.inflations = [float(x) for x in self._seed_history.get("inflations", ())][-(self.inflation_window - 1):]
            if self.rate_window > 1 and self._seed_history.get("targets"):
                self.targets = [float(np.clip(x, self.lowest, self.highest))
                                for x in self._seed_history["targets"][-(self.rate_window - 1):]]
        past = self.growth[:-self.lag] if self.lag else self.growth
        lagged0 = float(np.mean(past)) if past else L.shared["hiring_growth"]
        index = self.power_index(L, self.customary)
        return {"policy_rate": self.customary, "policy_rate_force": self.force,
                "policy_rate_employment_growth": lagged0, "policy_rate_markup": 1.0,
                "policy_rate_power_index": index, "policy_rate_power_index_customary": index}

    def propose(self, L, rng):
        A = L.accounts
        employment = float(L.n.sum())
        if self.last_employment is not None:
            self.growth.append(employment / self.last_employment - 1.0)
        self.last_employment = employment
        self.growth = self.growth[-(self.lag + self.window):]

        if self.inflation_slope != 0.0:
            price = float((L.p * L.n).sum() / employment) if employment > 0 else 1.0
            if self.log_inflation:
                if price > 0.0:
                    self.prices.append(price)
                    self.prices = self.prices[-(self.inflation_window + 1):]
                inf_avg = (float(np.log(self.prices[-1] / self.prices[0]) / (len(self.prices) - 1))
                           if len(self.prices) >= 2 and self.prices[0] > 0.0 else 0.0)
            else:
                if self.last_price is not None and self.last_price > 0:
                    self.inflations.append(price / self.last_price - 1.0)
                    self.inflations = self.inflations[-self.inflation_window:]
                self.last_price = price
                inf_avg = float(np.mean(self.inflations)) if self.inflations else 0.0
        else:
            inf_avg = 0.0

        # part 2: the change of policy, brought about by popular resistance
        if not self.established and A["resistance"] > self.established_at:
            self.established = True
        if self.established:
            self.force = min(1.0, self.force + 1.0 / self.materialize)

        # part 3: the rate follows the growth of employment of five years earlier and trailing price inflation
        usual = L.shared["hiring_growth"]
        past = self.growth[:-self.lag] if self.lag else self.growth
        lagged = float(np.mean(past)) if past else usual
        target = float(np.clip(self.customary + self.slope * self.force * (lagged - usual)
                               + self.inflation_slope * self.force * inf_avg,
                               self.lowest, self.highest))
        if self.rate_window > 1:
            if not self.targets:
                self.targets = [self.customary] * (self.rate_window - 1)
            self.targets.append(target)
            self.targets = self.targets[-self.rate_window:]
            rate = float(np.clip(np.mean(self.targets), self.lowest, self.highest))
        else:
            rate = target

        # part 4: activity is conditional on earning the normal rate of return
        markup = max(0.0, 1.0 + self.hiring * (rate / self.customary - 1.0))

        return [Set("nrr", rate, self.name),
                Publish("policy_rate", rate, self.name),
                Publish("policy_rate_force", self.force, self.name),
                Publish("policy_rate_employment_growth", lagged, self.name),
                Publish("policy_rate_markup", markup, self.name),
                Publish("policy_rate_power_index", self.power_index(L, L.shared["nrr"]), self.name),
                Publish("policy_rate_power_index_customary", self.power_index(L, self.customary), self.name)]
