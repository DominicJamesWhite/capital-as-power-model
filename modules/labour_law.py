"""Module 48: labour and union law, labour-board enforcement, strike immunities and statutory wage floors.

THE RULE IN PLAIN WORDS

Without this module, employees in the organised-labour module (`modules/labour.py`) organise and strike
under one unchanging set of rules in every era: a run starting from 3 per cent union density in 1900
organises at full post-Wagner speed before any labour statute exists, a run starting from 1950 rebounds
above 20 per cent union density instead of rolling back toward 10 per cent, a run starting from the
present surges from 10 per cent back above 25 per cent as if the 1935 Wagner Act were still unweakened,
and no statutory minimum-wage floor constrains low-paying firms in `modules/hierarchy.py`.

This module adds contested labour and union law (`Law` in `modules/laws.py`, `shield = 0`) and its
administrative enforcement:

  1. The statute (`labour_law`). Popular legislative pressure (`law_forces` in `modules/laws.py`),
     reinforced by major strike waves (`strike_push` times `strike_activity / strike_wave`), wins labour
     and union statutes (`win = 0.05`, from 0 to 1) such as the National Labor Relations Act (Wagner Act,
     1935) and Fair Labor Standards Act (1938) in the United States, or the Trade Union and Labour
     Relations Act (1974) and Employment Protection Act (1975) in the United Kingdom. Once won, the
     statute stays in force after popular resistance subsides and erodes only as concerted business
     lobbying, cross-border capital mobility and stagflationary business mobilisation wear it down
     (`erode = 0.11`, `shield = 0`, the standard unshielded rollback pace of `modules/laws.py`: the
     Taft-Hartley Act of 1947, Landrum-Griffin Act of 1959, state right-to-work laws under Taft-Hartley
     §14(b), erosion of the non-indexed federal minimum wage after 1968, and the UK Employment Acts of
     1980, 1982 and 1988 and Trade Union Act of 1984).
  2. Labour-board control and strike-replacement stance (`labour_board_stance`). How far the written
     statute protects workplace organising and strikes also depends on who controls administrative
     enforcement (such as the National Labor Relations Board and executive policy toward permanent strike
     replacements). Once a statute exists (`labour_law >= 0.05`), when owners' political pressure exceeds
     popular legislative defence by more than `shift_margin` (0.20), administrative control shifts in one
     step (`captured = True`):
       - organising protection drops from `1.0` to `captured_organising_stance` (0.50, matching both the
         50 per cent five-year drop in NLRB election organising after right-to-work laws in Ellwood and
         Fine 1983 and the drop in Freeman and Pelletier's 1989 UK organising subindex from 10 in 1979 to
         5 in 1982);
       - strike protection drops from `1.0` to `captured_strike_stance` (0.25, matching the collapse in
         US strike participation per union member after the August 1981 PATCO permanent-replacement turn
         in `data/strikes.csv` and the drop in Freeman and Pelletier's UK strike-immunities score from 5
         to 1–2 under the 1980–1988 Acts).
     Board stance returns to `1.0` in one step when popular labour push exceeds owners' pressure by
     `shift_margin`.
  3. Workplace organising and derecognition (`labour_organising_law`, `labour_derecognition`). Effective
     organising protection is `eff_org = labour_law * org_stance`. As Freeman and Pelletier (1989, page
     8) and Millward and Stevens (1986) show, labour law moves union density mainly through the flow of
     newly organised workplaces rather than by derecognising existing unions. The `labour` module
     multiplies its yearly organising rate by
     `unprotected_organise + (protected_organise - unprotected_organise) * eff_org` (from `0.30` with no
     statutory protection — when recognition strikes face injunctions and summary dismissal — up to
     `1.80` under full Wagner/EPA protection) and adds `hostile_fade * (1 - eff_org)` (`0.005` at zero
     protection, `0` at full protection) to yearly union attrition for minor derecognition and
     right-to-work free-riding.
  4. Legal immunities for strikes (`labour_strike_law`). Effective strike immunity is
     `eff_strike = labour_law * strike_stance`. The `labour` module multiplies strike militancy by
     `unprotected_strikes + (1 - unprotected_strikes) * eff_strike` (from `0.25` when secondary boycotts
     are barred and strikers face permanent replacement up to `1.0` under full statutory strike immunity).
  5. Statutory wage floor (`labour_wage_floor`). The Fair Labor Standards Act (1938) enacted a federal
     minimum wage alongside a 40-hour standard workweek. Where straight-time wages sit above the floor,
     employers largely offset overtime-hours mandates by adjusting straight-time hourly pay, and the model
     tracks headcount employees rather than hours per worker (Trejo 1991; Costa 2000). Where the minimum
     wage binds at the bottom of the pay distribution, it compresses lower-tail pay inequality (DiNardo,
     Fortin and Lemieux 1996; Lee 1999; Autor, Manning and Smith 2016). The module publishes
     `labour_wage_floor = full_wage_floor * labour_law` (with `full_wage_floor = 0.56` of average pay across
     all ranks, giving `0.45` in 1950 — ~55 per cent of bottom-rank production pay, matching the January
     1950 `$0.75 / $1.34` and 1968 `$1.60 / $3.02` FLSA peak — and eroding to `0.20` in the present start,
     ~24 per cent of production pay). The `hierarchy` module lifts bottom-rank pay in low-paying firms up
     to `labour_wage_floor` of the average wage while keeping average pay across all employees equal to the
     wage.

With `active=False`, the module publishes neutral multipliers (`1.0` on organising and strikes, `0.0` on
derecognition and the wage floor), giving exact parity with runs that leave the module out.

WHAT IT IS BASED ON

  - Capital as Power (2009), chapter 12 ("The differential underpinnings of universal sabotage", naming
    "labour legislation" among institutional levers of differential power), chapter 13 (class conflict
    embedded in state law) and chapter 16 ("The politics of inflation", distributive outcomes of inflation
    conditioned on the changing institutional strength of organised labour).
  - Jordan Brennan, "Rising Corporate Concentration, Declining Trade Union Power, and the Growing Income
    Gap" (Levy Economics Institute, 2016): US union density below 3 per cent in 1900, surging from 7 per
    cent in 1933 to 29 per cent of employed (34.8 per cent of wage and salary workers in
    `data/union_membership.csv`) by 1954 under the 1935 Wagner Act, eroding slowly after the 1947
    Taft-Hartley Act to 23–24 per cent by 1979, and falling sharply after the 1981 Reagan/PATCO turn to
    10 per cent (`data/union_membership.csv`, `data/strikes.csv`).
  - Henry S. Farber, Daniel Herbst, Ilyana Kuziemko and Suresh Naidu, "Unions and Inequality Over the
    Twentieth Century: New Evidence from Survey Data" (NBER Working Paper 24587, 2018; Quarterly Journal
    of Economics, 2021): pre-1935 recognition strikes largely failed without legal protection, whereas the
    1935 Wagner Act (upheld 1937) and WWII National War Labor Board permanently lifted union density (from
    8.5 per cent of employed in 1935 to 18.2 per cent in 1938 in `data/union_membership.csv`), while
    cross-state right-to-work variation alone has a weaker and disputed effect.
  - Disputed range on right-to-work laws: David T. Ellwood and Glenn A. Fine, "The Impact of Right-to-Work
    Laws on Union Organizing" (NBER Working Paper 1116, 1983; Journal of Political Economy, 1987), find
    that state right-to-work laws cut newly organised workers in NLRB elections by roughly 50 per cent for
    five years and 25 per cent in years six to ten (lowering steady-state union stock by 5 to 10 per cent);
    Nicole Fortin, Thomas Lemieux and Neil Lloyd, "Right-to-Work Laws, Unionization, and Wage Setting"
    (NBER Working Paper 30098, 2022), estimate a 1.5 to 1.85 percentage-point drop in unionization overall
    (4.0 points in high-union industries) across post-2011 adopters; Farber et al. (2018, 2021) find no
    robust cross-state IV effect. The module treats partial rollback within this range rather than fixing
    everything on right-to-work alone.
  - Richard Freeman and Jeffrey Pelletier, "The Impact of Industrial Relations Legislation on British
    Union Density" (NBER Working Paper 3167, 1989; British Journal of Industrial Relations, 1990), and
    John Pencavel, "The Surprising Retreat of Union Britain" (2004): on a 4–20 statutory index split into
    organising rights (2–10) and bargaining/strike immunities (2–10), UK labour law rose from 9 in
    1941–1945 to 20 in 1976–1979 and fell to 7 by 1988 under the 1980–1988 Acts, accounting for 9.4
    percentage points of density loss over 1980–1986 (1.0 to 1.7 points a year; UK union membership fell
    from 13.21 million in 1979 to 7.80 million in 1997, UK Certification Officer series).
  - Anna Stansbury and Lawrence H. Summers, "The Declining Worker Power Hypothesis" (Brookings Papers on
    Economic Activity, 2020), John DiNardo, Nicole M. Fortin and Thomas Lemieux (Econometrica, 1996),
    David S. Lee (Quarterly Journal of Economics, 1999), David H. Autor, Alan Manning and Christopher L.
    Smith (AEJ: Applied Economics, 2016), Stephen J. Trejo (American Economic Review, 1991), and Dora L.
    Costa (Industrial and Labor Relations Review, 2000) on declining institutional worker power, the
    post-1968 erosion of the federal minimum wage, and FLSA hours regulation.

WHAT HAS NO SOURCE

The functional form of the linear organising and strike multipliers (`unprotected_organise = 0.30`,
`protected_organise = 1.80`, `hostile_fade = 0.005`, `unprotected_strikes = 0.25`), the strike-wave push
weight `strike_push = 0.25`, and the state-control hysteresis threshold `shift_margin = 0.20` are
modelling choices made for this simulation.
"""
import numpy as np
from core import Publish
from modules.laws import Law, LAW_READS, law_forces


class LabourLaw:
    name = "labour_law"
    reads = LAW_READS + ("strike_activity",)
    optional_reads = reads
    supplies = ("labour_law", "labour_board_stance", "labour_organising_law", "labour_derecognition",
                "labour_strike_law", "labour_wage_floor",
                "labour_law_owners_press", "labour_law_popular_push")
    figures = {
        "labour_law": ("Strength of labour and union law", "index",
                       "The part of union-recognition, strike-immunity and wage-floor statute written into law, from 0 to 1."),
        "labour_board_stance": ("Labour-board enforcement stance", "index",
                                "Administrative enforcement of organising protections (1 under protective board stance, captured_organising_stance when business captures the board)."),
        "labour_organising_law": ("Legal multiplier on union organising", "times",
                                  "Multiplier on the yearly rate at which unorganised employees form unions under the labour law and board stance in force."),
        "labour_derecognition": ("Legal union attrition and derecognition", "rate",
                                 "Extra yearly erosion of union membership from employer derecognition and right-to-work free-riding when labour protection is weak."),
        "labour_strike_law": ("Legal strike protection", "index",
                              "Multiplier on strike militancy from statutory strike immunities and protection against permanent strike replacements, from unprotected_strikes to 1."),
        "labour_wage_floor": ("Statutory minimum-wage floor", "share",
                              "Binding bottom-rank pay floor as a part of the economy-wide average wage."),
        "labour_law_owners_press": ("Owners' pressure against labour law", "index",
                                    "Combined corporate lobbying, cross-border capital exit and stagflation mobilisation pressing to roll back labour law, from 0 to 1."),
        "labour_law_popular_push": ("Popular and strike pressure for labour law", "index",
                                    "Popular legislative pressure reinforced by strike waves pressing to win and defend labour law, from 0 to 1."),
    }

    def __init__(self, win=0.05, erode=0.11, strength=0.0, strike_push=0.25, strike_wave=0.03,
                 captured=False, captured_organising_stance=0.50, captured_strike_stance=0.25,
                 shift_margin=0.20, unprotected_organise=0.30, protected_organise=1.80,
                 hostile_fade=0.005, unprotected_strikes=0.25, full_wage_floor=0.56, active=True):
        self.law = Law(win=win, erode=erode, strength=strength, shield=0.0)
        self.strike_push = strike_push                        # weight on major strike waves alongside `law_forces` in winning labour law
        self.strike_wave = strike_wave                        # share of all employees on strike in a peak national strike wave (~3% in 1949-1952 BLS data)
        self.captured = bool(captured)                        # True when business pressure has captured the labour board and strike-replacement policy
        self.captured_organising_stance = captured_organising_stance  # organising enforcement when captured (Ellwood and Fine 1983: -50%; Freeman and Pelletier 1989: 5/10)
        self.captured_strike_stance = captured_strike_stance  # strike-immunity stance when captured (post-1981 PATCO / Thatcher 1980-1984 drop)
        self.shift_margin = shift_margin                      # political-pressure lead needed to flip administrative board stance in one step
        self.unprotected_organise = unprotected_organise      # organising multiplier at zero statutory protection (pre-Wagner recognition-strike baseline)
        self.protected_organise = protected_organise          # organising multiplier at full uncaptured Wagner / Employment Protection Act strength
        self.hostile_fade = hostile_fade                      # extra annual union attrition/derecognition at zero protection
        self.unprotected_strikes = unprotected_strikes        # strike-propensity multiplier when strikers lack immunities and face permanent replacement
        self.full_wage_floor = full_wage_floor                # statutory bottom-rank wage floor as a multiple of mean pay at full law strength (FLSA 1950-1968 peak)
        self.active = bool(active)

    @property
    def win(self):
        return self.law.win

    @win.setter
    def win(self, value):
        self.law.win = value

    @property
    def erode(self):
        return self.law.erode

    @erode.setter
    def erode(self, value):
        self.law.erode = value

    @property
    def strength(self):
        return self.law.strength

    @strength.setter
    def strength(self, value):
        self.law.strength = value

    def _effects(self, s):
        if not self.active:
            return 1.0, 1.0, 0.0, 1.0, 0.0
        org_stance = self.captured_organising_stance if (self.captured and s >= 0.05) else (1.0 if s >= 0.05 else 0.0)
        strike_stance = self.captured_strike_stance if (self.captured and s >= 0.05) else (1.0 if s >= 0.05 else 0.0)
        eff_org = float(np.clip(s * (self.captured_organising_stance if self.captured else 1.0), 0.0, 1.0))
        eff_strike = float(np.clip(s * (self.captured_strike_stance if self.captured else 1.0), 0.0, 1.0))
        org_mult = float(self.unprotected_organise + (self.protected_organise - self.unprotected_organise) * eff_org)
        derec = float(self.hostile_fade * (1.0 - eff_org))
        strike_mult = float(self.unprotected_strikes + (1.0 - self.unprotected_strikes) * eff_strike)
        floor = float(np.clip(self.full_wage_floor * s, 0.0, 0.90))
        _ = strike_stance
        return float(org_stance), org_mult, derec, strike_mult, floor

    def start(self, L):
        s = float(self.law.strength)
        stance, org_mult, derec, strike_mult, floor = self._effects(s)
        return {
            "labour_law": s,
            "labour_board_stance": stance,
            "labour_organising_law": org_mult,
            "labour_derecognition": derec,
            "labour_strike_law": strike_mult,
            "labour_wage_floor": floor,
            "labour_law_owners_press": 0.0,
            "labour_law_popular_push": 0.0,
        }

    def propose(self, L, rng):
        A = L.accounts
        pop_win, owners_power, pop_def = law_forces(L, use_exit=True)
        strikes = float(np.clip(float(A.get("strike_activity", 0.0)) / max(self.strike_wave, 1e-6), 0.0, 1.0))
        labour_push = float(np.clip(pop_win + (1.0 - pop_win) * self.strike_push * strikes, 0.0, 1.0))
        s = self.law.step(labour_push, owners_power, defence=pop_def)
        if s >= 0.05:
            if (owners_power - pop_def) > self.shift_margin:
                self.captured = True
            elif (labour_push - owners_power) > self.shift_margin:
                self.captured = False
        stance, org_mult, derec, strike_mult, floor = self._effects(s)
        return [
            Publish("labour_law", s, self.name),
            Publish("labour_board_stance", stance, self.name),
            Publish("labour_organising_law", org_mult, self.name),
            Publish("labour_derecognition", derec, self.name),
            Publish("labour_strike_law", strike_mult, self.name),
            Publish("labour_wage_floor", floor, self.name),
            Publish("labour_law_owners_press", owners_power, self.name),
            Publish("labour_law_popular_push", labour_push, self.name),
        ]
