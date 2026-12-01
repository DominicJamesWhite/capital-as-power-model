"""A law that popular resistance wins and owners press to weaken. This file holds no module: a module
that writes something into law keeps one Law and publishes its strength.

THE RULE IN PLAIN WORDS

A law has a strength from 0 to 1: the part of what resistance presses for that is written into law.
At 0 there is no such law. At 1 all of it is law.

  1. Winning. Each year popular resistance wins `win` times its own level of what is not yet law.
     With resistance at 0.3, a law at 0.5 and `win` at 0.05, the law gains 0.05 × 0.3 × 0.5, which
     is 0.0075.
  2. Weakening. Each year owners take away `erode` times their concerted share times the part of
     resistance that is gone (one minus resistance) of what is law. With concerted share at 0.7,
     the same resistance and law, and `erode` at 0.11, the law loses 0.11 × 0.7 × 0.7 × 0.5, about
     0.027.
  3. A law stays in force after resistance fades. When resistance falls to nothing, the law does
     not fall with it: it loses only what owners take away, at `erode` times their concerted share
     a year. With concerted share at 0.7 and no resistance left, half of a law is gone after about
     9 years; with peacetime resistance around 0.35, a law starting at 0.94 falls by about two
     thirds over 60 years.

The two parts use last year's resistance and concerted share, as other modules published them.
Neither part can take the strength above 1 or below 0 while `win` and `erode` are at most 1, so
nothing holds it there.

WHAT IT IS BASED ON

  - Capital as Power, chapter 12, "The differential underpinnings of universal sabotage". The means
    of differential accumulation include "patent and copyright laws, industrial policies, financial
    regulations, preferential tax treatment, legal monopolies, labour legislation". A law is one of
    the instruments that power uses, so owners press against a law that takes from them.
  - The same chapter, "The direction of industry". California mandated cleaner cars, and the owners
    of the automobile and oil companies "invested in an orchestrated attempt to defeat the
    California bill. When the regulation was finally overturned, every specimen of the EV1 was
    recalled and literally shredded." A law stays until owners acting in concert have it overturned.
  - Chapter 4, "The culturalists: from criticism to postism": "Since the 1970s, the public autonomy
    of the welfare state, limited as it was to begin with, has been significantly diminished."
    Chapter 17, "Postscript, January 2009": dominant capital "had imposed its own private
    'regulation' while undermining public institutions of welfare and government".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 4, "Fiscal Conflict".
    Social spending cuts "will be difficult to enact", and "Cuts to social programs ... are likely
    to encounter resistance". Part 2 has the resistance that is left slow the owners down.
  - Matilde Bombardini and Francesco Trebbi, "Votes or Money? Theory and Evidence from the US
    Congress" / "How Do Politicians Set Lobbying Rules? Together or Alone" (NBER Working Paper
    14771, 2009): firms lobby together through industry trade associations when interests align and
    individually when their market shares are large, matching `in_concert`.

THE PACES

The top rate of the United States federal income tax (Internal Revenue Service, Statistics of
Income, Historical Table 23, 1913 to 2018) and the excess of the federal corporate tax rate over
the tax rate on employee compensation (`data/federal_tax_rates.csv`, 1929 to 2017) give year-by-year
US data on statutory and effective redistribution:

  - `win`, 0.05 a year at full resistance. Across the 77 peacetime intervals from 1930 to 2017 in
    US data (leaving out the Second World War, the Korean War and the 1968-1969 Vietnam surcharge),
    the average yearly gain in the top individual rate as a share of what was not yet law was 0.017
    (0.022 across all 93 peacetime years from 1914 to 2018; in the five Great Depression years 1931
    to 1936 alone it reached 0.225). Dividing 0.017 by typical peacetime resistance of about 0.35
    gives 0.05 at full resistance.
  - `erode`, 0.11 a year at full concert and no resistance left. From 1963 to 1988 the top rate of
    the individual income tax fell from 91 to 28 per cent, by 0.046 a year as a part (0.047 in
    logarithms), and in `data/federal_tax_rates.csv` the excess of the corporate rate over the wage
    rate fell from 24.4 points in 1950 to 9.9 points in 1970 (0.045 a year) and below zero by 1978.
    Those cuts took place while firms acted in concert across roughly 0.7 of employment and
    peacetime resistance stood near 0.4 (`0.7 × 0.6 ≈ 0.42`). Dividing 0.046 by 0.42 gives 0.11 at
    full concert and zero resistance, so that under ordinary postwar concert and resistance a high
    starting law falls by about two thirds over a run.

WHAT HAS NO SOURCE

The form of both parts is this model's own: winning in proportion to resistance and to what is not
yet law, and weakening in proportion to concerted share, to the resistance that is gone and to what
is law. Dividing the observed US paces by typical peacetime resistance and concert is also a
modelling choice.
"""


class Law:
    """One law: its strength, and the rule that moves it each year."""

    def __init__(self, win=0.05, erode=0.11, strength=0.0):
        self.win = win              # part of what is not yet law that resistance wins in a year, at full resistance (US peacetime top tax rate gains 1930-2017, 0.017/yr, over typical resistance ~0.35)
        self.erode = erode          # part of what is law that owners take away in a year, at full concert and no resistance left (US top tax rate fall 1963-1988, 0.046/yr, over typical concert × (1 - resistance) ~0.42)
        self.strength = strength    # the part of what resistance presses for that is law, from 0 to 1

    def step(self, resistance, cohesion):
        """Move the law by last year's popular resistance and owners' concerted power, and return
        the new strength."""
        s, r, c = self.strength, float(resistance), float(cohesion)
        won = self.win * r * (1.0 - s)                     # part 1
        taken = self.erode * c * (1.0 - r) * s             # part 2
        self.strength = s + won - taken
        return self.strength
