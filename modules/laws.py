"""A law that popular resistance wins and owners press to weaken. This file holds no module: a module
that writes something into law keeps one Law and publishes its strength.

THE RULE IN PLAIN WORDS

A law has a strength from 0 to 1: the part of what resistance presses for that is written into law.
At 0 there is no such law. At 1 all of it is law.

  1. Winning. Each year popular resistance wins `win` times its own level of what is not yet law.
     With resistance at 0.2, a law at 0.5 and `win` at 0.25, the law gains 0.25 × 0.2 × 0.5, which
     is 0.025.
  2. Weakening. Each year owners take away `erode` times their cohesion times the part of
     resistance that is gone (one minus resistance) of what is law. With cohesion at 0.3, the same
     resistance and law, and `erode` at 0.047, the law loses 0.047 × 0.3 × 0.8 × 0.5, about 0.006.
  3. A law stays in force after resistance fades. When resistance falls to nothing, the law does
     not fall with it: it loses only what owners take away, at `erode` times their cohesion a year.
     With cohesion at 0.3, half of a law is gone after about 50 years.

The two parts use last year's resistance and cohesion, as other modules published them. Neither
part can take the strength above 1 or below 0 while `win` and `erode` are at most 1, so nothing
holds it there.

WHAT IT IS BASED ON

  - Capital as Power, chapter 12, "The differential underpinnings of universal sabotage". The means
    of differential accumulation include "patent and copyright laws, industrial policies, financial
    regulations, preferential tax treatment, legal monopolies, labour legislation". A law is one of
    the instruments that power uses, so owners press against a law that takes from them.
  - The same chapter, "The direction of industry". California mandated cleaner cars, and the owners
    of the automobile and oil companies "invested in an orchestrated attempt to defeat the
    California bill. When the regulation was finally overturned, every specimen of the EV1 was
    recalled and literally shredded." A law stays until owners have it overturned.
  - Chapter 4, "The culturalists: from criticism to postism": "Since the 1970s, the public autonomy
    of the welfare state, limited as it was to begin with, has been significantly diminished."
    Chapter 17, "Postscript, January 2009": dominant capital "had imposed its own private
    'regulation' while undermining public institutions of welfare and government".
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 4, "Fiscal Conflict".
    Social spending cuts "will be difficult to enact", and "Cuts to social programs ... are likely
    to encounter resistance". Part 2 has the resistance that is left slow the owners down.

THE PACES

The top rate of the United States federal income tax is one law whose strength US data give
year by year: the part of the highest incomes that the law takes (Internal Revenue Service,
Statistics of Income, Historical Table 23, 1913 to 2018).

  - `win`, 0.25 a year. From 1931 to 1936 the top rate rose from 25 to 79 per cent. What was not
    yet law fell from 0.75 to 0.21, by 0.25 a year in logarithms. The rule takes a part each year,
    and the part that gives the same fall is 0.225. So the default of 0.25 has no source as a
    yearly part. The rise of 1932 answered a deficit as well as
    resistance, so the figure may be too high. From 1931 to 1944, with the war, it is 0.19 in
    logarithms and 0.18 as a part.
  - `erode`, 0.047 a year. From 1963 to 1988 the top rate fell from 91 to 28 per cent, by 0.047 a
    year in logarithms, 0.046 as a part. So the default of 0.047 has no source as a yearly part.
    The top rate of the corporate income tax fell from 52 per cent in 1963 to 34 in 1988, by 0.017
    a year (Tax Foundation, from the same Internal Revenue Service tables). So US data give 0.017
    to 0.046 as a part.

The data give what the law did, not the resistance and the cohesion behind it. Reading each pace
as the pace at full resistance or at full cohesion and no resistance left has no source. It makes
the rule slower than the data whenever resistance and cohesion are below 1.

WHAT HAS NO SOURCE

The form of both parts is this model's own: winning in proportion to resistance and to what is not yet
law, and weakening in proportion to cohesion, to the resistance that is gone and to what is law.
"""


class Law:
    """One law: its strength, and the rule that moves it each year."""

    def __init__(self, win=0.25, erode=0.047, strength=0.0):
        self.win = win              # part of what is not yet law that resistance wins in a year, at full resistance. Unsourced: the top rate of the US federal income tax, 1931 to 1936, gives 0.25 in logarithms and 0.225 as a part
        self.erode = erode          # part of what is law that owners take away in a year, at full cohesion and no resistance left. Unsourced: the same tax, 1963 to 1988, gives 0.047 in logarithms and 0.046 as a part
        self.strength = strength    # the part of what resistance presses for that is law, from 0 to 1

    def step(self, resistance, cohesion):
        """Move the law by last year's popular resistance and cohesion of the top 100, and return
        the new strength."""
        s, r, c = self.strength, float(resistance), float(cohesion)
        won = self.win * r * (1.0 - s)                     # part 1
        taken = self.erode * c * (1.0 - r) * s             # part 2
        self.strength = s + won - taken
        return self.strength
