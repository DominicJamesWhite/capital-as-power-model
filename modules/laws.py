"""A law that popular resistance wins and owners press to weaken. This file holds no module: a module
that writes something into law keeps one Law, calls `law_forces(L)` for the two sides' legislative
strength, and publishes the law's strength.

THE RULE IN PLAIN WORDS

A law has a strength from 0 to 1: the part of what popular resistance presses for that is written into
law. At 0 there is no such law. At 1 all of it is law.

  1. Winning. Each year popular legislative pressure (`popular_win`) wins `win` times its own level of
     what is not yet law. With popular pressure at 0.3, a law at 0.5 and `win` at 0.05, the law gains
     0.05 × 0.3 × 0.5, which is 0.0075.
  2. Weakening. Each year owners' political pressure (`owners_press`) takes away `erode` times its own
     level, times the part of popular legislative defence (`popular_defend`) that is absent, times one
     minus any broad constituency `shield`, of what is law. With owners' pressure at 0.7, popular
     defence at 0.3, no shield, the law at 0.5 and `erode` at 0.11, the law loses
     0.11 × 0.7 × 0.7 × 0.5, about 0.027.
  3. A law stays in force after resistance fades. When popular resistance falls to nothing, the law
     does not fall with it: it loses only what owners take away. Laws that rest on broad voter and
     vendor constituencies (such as universal retirement pensions and health care, `shield > 0`) resist
     rollback even after resistance fades, whereas laws whose burden falls directly on capital (taxes
     on capital, antitrust and labour law, `shield = 0`) erode as owners' concerted pressure outlasts
     organised labour.
  4. What gives each side legislative force (`law_forces`). Unorganised anger at inflation and
     unemployment (`resistance`) is not by itself legislative power:
       - Popular legislative backing scales `resistance` by how far employees are organised in unions
         (`labour_organisation` against `union_full`, 0.30, the 1950–1954 US peak of 30.4 per cent in
         `data/union_membership.csv`), above a baseline `unorganised_voice` (0.25) that allows
         pre-union movements to win laws (such as the 1890 Sherman Act) and rises to 1 during an open
         popular `eruption`. When the `labour` module is off, raw `resistance` acts in full.
       - Owners' political pressure combines three channels in `[0, 1]` (unlike `cohesion` in modules
         7 and 15, which averages about 0.11 and vanishes outside stagflation bouts):
           a. Business lobbying and concerted organisation: the larger of `in_concert` and
              `members_part` from the industry bodies that firms join and fund (`sabotage` module).
           b. Capital moving abroad (`use_exit` on): cross-border capital mobility, the larger of
              `border_open` (`second_country` module) and foreign equity ownership `cb_foreign_share`
              (`cross_border` module) against `exit_full` (0.20), weighted by `exit_weight` (0.5).
           c. Inflationary crisis mobilisation: during stagflation (`stagflation_intensity`), corporate
              political mobilisation intensifies (`inflation_push`, 0.5) to press for tax cuts and
              deregulation.

Neither part can take the strength above 1 or below 0 while `win` and `erode` are at most 1, so
nothing holds it there.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 12, "The differential underpinnings of universal sabotage": the
    means of differential accumulation include "patent and copyright laws, industrial policies,
    financial regulations, preferential tax treatment, legal monopolies, labour legislation". Chapter
    12, "The direction of industry": automobile and oil owners "invested in an orchestrated attempt to
    defeat the California bill. When the regulation was finally overturned, every specimen of the EV1
    was recalled and literally shredded." A law stays until owners acting in concert overturn it.
  - Chapter 4 ("Since the 1970s, the public autonomy of the welfare state, limited as it was to begin
    with, has been significantly diminished") and chapter 17 ("dominant capital ... had imposed its
    own private 'regulation' while undermining public institutions of welfare and government").
  - Sandy Brian Hager, Public Debt, Inequality, and Power (2016), chapter 4, "Fiscal Conflict": social
    spending cuts "are likely to encounter resistance", while austerity and regressive tax shifts
    relieve pressure for taxes on dominant owners.
  - Business lobbying and stagflationary mobilisation: Matilde Bombardini and Francesco Trebbi (NBER
    Working Paper 14771, 2009; Journal of the European Economic Association, 2012) and William R. Kerr,
    William F. Lincoln and Prachi Mishra (NBER Working Paper 17577, 2011) show that firms lobby
    together through industry associations and individually by size. Federal Election Commission
    records show corporate political action committees surging from 89 in 1974 to 1,206 in 1980 during
    the 1970s stagflation wave just before the 1978 and 1981 tax and regulatory rollbacks; David Vogel,
    Fluctuating Fortunes: The Political Power of Business in America (1989), chapters 6 to 8, documents
    how inflation and stagnation mobilised corporate lobbying rather than weakening it.
  - Capital moving abroad: Michael P. Devereux, Ben Lockwood and Michela Redoano, "Do countries compete
    over corporate tax rates?" (Journal of Public Economics, 2008), and Dani Rodrik, Has Globalization
    Gone Too Far? (1997), show that capital-account openness drives statutory corporate tax cuts;
    Nitzan and Bichler, "Going Global" (2001) and Capital as Power chapter 15 ("Globalization") treat
    cross-border capital decontrols as shifting domestic institutional power toward dominant capital.
  - Organised labour as legislative counterweight: Walter Korpi, The Democratic Class Struggle (1983),
    Jacob S. Hacker and Paul Pierson, Winner-Take-All Politics (2010), Bruce Western and Jake Rosenfeld
    (American Sociological Review, 2011) and Jordan Brennan (2016) trace both the 1930s–1940s statutory
    expansion and the post-1970s rollback of capital taxes and labour protections to the rise (to ~30
    per cent of US employees in 1950–1954) and decline (to 10 per cent) of organised labour.

THE PACES

Two independent US primary series give the yearly gains and rollback rates of redistribution without
relying on the statutory top individual rate alone:

  1. Piketty, Saez and Zucman, "Distributional National Accounts: Methods and Estimates for the United
     States" (Quarterly Journal of Economics, 2018; 2022 tables TB1, TC1b, TG2 and TG2b, in
     `data/redistribution.csv`, 1913 to 2019):
       - Taxes paid less cash transfers received by the top 1 per cent, as a share of top-1 per cent
         pre-tax income, rose from 0.061 in 1913 to 0.336 at its 1943 peak (averaging 0.295 across the
         1950s and 0.280 in 1969), then fell to 0.120 by 1988 — a geometric fall of 0.0435 a year over
         1969 to 1988.
       - The excess of the top 1 per cent's effective tax rate over the bottom 90 per cent's, excluding
         payroll taxes, fell from 28.4 points in 1950 and 23.4 points in 1970 to 11.5 points in 1988 —
         a geometric fall of 0.0386 a year over 1970 to 1988 (and from 25.6 points to 1.8 points with
         payroll taxes included).
  2. Bureau of Economic Analysis national accounts and Internal Revenue Service tables
     (`data/federal_tax_rates.csv`, 1929 to 2017):
       - Excluding federal social-insurance payroll taxes (`FRSI`), the excess of the federal corporate
         profits tax rate over the federal personal tax rate on employee compensation fell from 27.7
         points in 1950 (27.6 points across the 1950s) to 17.2 points in 1970, 2.6 points in 1981 and
         -1.3 points in 2013 to 2017.
       - The top statutory individual rate rose at an average peacetime gain of 0.017 of what was not
         yet law across 1930 to 2017 (0.038 in Piketty-Saez-Zucman net top-1 per cent cash
         redistribution across peacetime years 1914 to 2019), and fell from 91 to 28 per cent over
         1963 to 1988 (0.046 a year).

Dividing the peacetime yearly gain (~0.017) by typical peacetime popular legislative push (~0.35) gives
`win = 0.05` at full resistance and union backing. Dividing the observed 1969–1988 rollback pace
(0.039 to 0.046 a year across all three series) by typical postwar `owners_press × (1 - popular_defend)`
(~0.40) gives `erode = 0.11` at full owners' pressure and zero defence.

WHAT HAS NO SOURCE

The functional form of `Law.step` and the weights in `law_forces` (`unorganised_voice = 0.25`,
`exit_weight = 0.5`, `inflation_push = 0.5`) are modelling choices made for this simulation.
"""
import numpy as np

LAW_READS = ("resistance", "in_concert", "members_part", "labour_organisation",
             "border_open", "cb_foreign_share", "stagflation_intensity", "eruption")


def law_forces(L, union_full=0.30, unorganised_voice=0.25, exit_full=0.20,
               exit_weight=0.5, inflation_push=0.5, use_exit=True):
    """Return `(popular_win, owners_press, popular_defend)` in `[0, 1]` from the ledger's published
    accounts: popular resistance backed by union organisation (or eruption), against concerted business
    lobbying reinforced by cross-border capital mobility and stagflationary political mobilisation."""
    A = L.accounts
    r = float(np.clip(A.get("resistance", 0.0), 0.0, 1.0))
    if "labour_organisation" in A:
        org = float(np.clip(A["labour_organisation"] / max(union_full, 1e-6), 0.0, 1.0))
        backing = unorganised_voice + (1.0 - unorganised_voice) * org
        if "eruption" in A:
            backing = max(backing, float(np.clip(A["eruption"], 0.0, 1.0)))
    else:
        backing = 1.0
    popular = float(np.clip(r * backing, 0.0, 1.0))

    lobby = float(np.clip(max(float(A.get("in_concert", 0.0)), float(A.get("members_part", 0.0))), 0.0, 1.0))
    press = lobby
    if use_exit:
        border = float(np.clip(A.get("border_open", 0.0), 0.0, 1.0))
        foreign = float(np.clip(float(A.get("cb_foreign_share", 0.0)) / max(exit_full, 1e-6), 0.0, 1.0))
        capital_exit = max(border, foreign)
        press = press + (1.0 - press) * exit_weight * capital_exit
    stag = float(np.clip(A.get("stagflation_intensity", 0.0), 0.0, 1.0))
    press = press + (1.0 - press) * inflation_push * stag
    owners = float(np.clip(press, 0.0, 1.0))
    return popular, owners, popular


class Law:
    """One law: its strength, and the rule that moves it each year."""

    def __init__(self, win=0.05, erode=0.11, strength=0.0, shield=0.0):
        self.win = win              # part of what is not yet law that popular pressure wins in a year, at full push (US peacetime gains 1930-2017, 0.017/yr, over typical push ~0.35)
        self.erode = erode          # part of what is law that owners take away in a year, at full pressure and no defence (US 1969-1988 PSZ and statutory rollback ~0.044/yr over ~0.40)
        self.strength = strength    # the part of what resistance presses for that is law, from 0 to 1
        self.shield = shield        # broad voter/vendor constituency protection against rollback (0 for taxes on capital, antitrust and labour law; > 0 for universal benefits)

    def step(self, resistance, cohesion, defence=None):
        """Move the law by last year's popular push, owners' pressure and popular defence, and return
        the new strength."""
        s = float(self.strength)
        r = float(np.clip(resistance, 0.0, 1.0))
        c = float(np.clip(cohesion, 0.0, 1.0))
        d = r if defence is None else float(np.clip(defence, 0.0, 1.0))
        sh = float(np.clip(self.shield, 0.0, 1.0))
        won = self.win * r * (1.0 - s)                             # part 1
        taken = self.erode * c * (1.0 - d) * (1.0 - sh) * s        # part 2
        self.strength = float(np.clip(s + won - taken, 0.0, 1.0))
        return self.strength
