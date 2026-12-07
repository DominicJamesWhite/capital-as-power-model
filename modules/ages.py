"""Module 45: demographics, retirement and Social Security.

HOW THE MODULE WORKS

Without this module, the entire population is of working age and the labour force grows at a
fixed exogenous rate. This module tracks single-year age cohorts from 20 to 100, separating
working-age adults (ages 20–64) from retirees (ages 65 and over).

  - Working-age adults (20–64) supply the model's labour force: they are employed or unemployed,
    earn wages, and contribute to pension funds and Social Security.
  - Retirees (65+) form a separate household party (`RETIRED`) that receives Social Security
    benefits and private pension payouts and spends all receipts on consumption in the same year,
    carrying no cash balances.

Each year:

  1. Ageing and mortality. Survivors advance one year in age after age-specific mortality
     (`death_2019`), with survivors aged 100 and over remaining in the 100+ bracket.
  2. Cohort entry and migration. New 20-year-olds enter as a fixed ratio (`come_of_age`) to the
     labour force, and net working-age immigration (`migration`) enters evenly across ages 20–44.
  3. Retirement. Survivors turning 65 move from the working-age cohorts into retirement.
  4. Workforce growth alignment. Cohort ageing, entry, migration, mortality, and retirement
     determine the demographic growth rate of the working-age population
     (`ages_natural_increase`). When the proletarianization module is active, it adds newly
     proletarianized workers on top of this rate; otherwise, this module updates
     `workforce_growth` directly. At the start of each step, the 20–64 cohorts are scaled to stay
     consistent with any workforce changes made by other modules.
  5. Pay-as-you-go Social Security. Each retiree receives `benefit * wage` per year, funded in
     the same year by a payroll tax on taxable wages (`Transfer` from `WAGE_EARNERS` to
     `RETIRED`). No separate trust fund is modelled, as the US trust fund holds non-marketable
     intragovernmental Treasury securities. Unemployment benefits (sales module) and funded
     occupational pensions (owners module) are accounted separately.
  6. Unemployment continues to be measured over the working population.

THEORETICAL AND EMPIRICAL BASIS

  - Capital as Power (2009), Chapter 14 ("Differential accumulation and dominant capital"):
    wage earners' retirement claims ("savings and pensions") are assets intended for consumption
    that "give their owners little or no control over other people", distinct from corporate
    control. Social Security here is a statutory pay-as-you-go claim on current wages rather than
    capital ownership.
  - Population and mortality (`data/ages.csv`):
      - Initial age profile (`people_2000`): US Census Bureau resident population on 1 July 2000
        by single year of age (intercensal estimates 2000–2009 and Vintage 2019 for 2010–2020),
        divided by the civilian labour force (`CLF16OV`, BLS), with the 85+ group disaggregated
        across ages 85–100 using the 2010 age profile. Labour-force participation among ages
        20–64 (`self.part`) is held constant at its year-2000 ratio. Starting from 2000, the 65+
        to labour-force ratio rises from 0.246 to 0.263 in year 10 (data: 0.263 in 2010) and
        0.318 in year 19 (data: 0.331 in 2019) as the post-1945 cohort retires.
      - Mortality (`death_2019`): 2019 SSA period life table (2022 Trustees Report), averaged
        across men and women using 2019 Census population weights.
      - `come_of_age = 0.0282`: 19-year-olds relative to the labour force, 2000–2019 mean.
      - `migration = 0.0039`: implied annual net working-age migration relative to the labour
        force, 2000–2019 mean.
      - `benefit = 0.307`: BEA Social Security benefits to persons (`W823RC1`) per resident aged
        65+, divided by BEA wages and salaries per full-time equivalent employee (Table 6.6),
        2010–2019 mean.

LIMITATIONS

  - Labour-force participation within ages 20–64 is fixed at its year-2000 ratio.
  - Ages under 20 are not tracked dynamically, so cohort booms do not echo into subsequent
    birth cohorts.
  - Age-specific mortality rates remain fixed at 2019 levels throughout a run.
  - Retirees neither work, borrow, nor save, and disability benefits paid to working-age
    recipients are folded into `benefit`.
"""
import csv
from pathlib import Path
import numpy as np
from core import Set, Publish, Transfer, WAGE_EARNERS, RETIRED

AGES = Path(__file__).resolve().parent.parent / "data" / "ages.csv"
FIRST, RETIRE_AT = 20, 65        # youngest tracked age and retirement age


def read_ages(cohort="people_2000"):
    """Load age cohorts (ages 20–100, per unit of labour force) for `cohort` and 2019 mortality rates."""
    with open(AGES, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return (np.array([float(r[cohort]) for r in rows]), np.array([float(r["death_2019"]) for r in rows]))


class Ages:
    name = "ages"
    reads = ()
    supplies = ("retired", "retired_ratio", "retiring_part", "retired_death", "ages_natural_increase", "social_security_rate",
                "social_security_paid")
    figures = {
        "retired_ratio": ("Retiree-to-workforce ratio", "times", "Population aged 65 and over divided by the working population (labour force)."),
        "ages_natural_increase": ("Demographic workforce growth", "rate", "Annual growth rate of the working-age population from cohort entry, net migration, mortality and retirement."),
        "social_security_rate": ("Social Security tax rate", "share", "Payroll tax rate on taxable wages required to fund the year's Social Security benefits."),
        "social_security_paid": ("Social Security benefits", "share", "Total Social Security benefits paid to retirees, as a share of the private wage bill."),
    }

    def __init__(self, come_of_age=0.0282, migration=0.0039, benefit=0.307, cohort="people_2000"):
        self.come_of_age = come_of_age    # annual inflow of 20-year-olds as a ratio to the labour force (US Census, 2000–2019)
        self.migration = migration        # annual net working-age immigration (ages 20–44) as a ratio to the labour force (US Census, 2000–2019)
        self.benefit = benefit            # annual Social Security benefit per retiree as a share of the average wage (BEA and Census, 2010–2019)
        self.cohort = cohort              # column of data/ages.csv holding the opening age distribution (people_2000, people_1950 or people_2023)
        self.people, self.death = read_ages(cohort)
        self.part = None                  # labour-force participation ratio (labour force divided by population aged 20–64), fixed from opening cohort

    def set_cohort(self, cohort):
        self.cohort = cohort
        self.people, self.death = read_ages(cohort)
        self.part = None

    def working(self):
        return float(self.people[:RETIRE_AT - FIRST].sum())

    def retired(self):
        return float(self.people[RETIRE_AT - FIRST:].sum())

    def death_of_retired(self):
        retired_cohorts = self.people[RETIRE_AT - FIRST:]
        total = retired_cohorts.sum()
        return float((retired_cohorts * self.death[RETIRE_AT - FIRST:]).sum() / total) if total > 0 else 0.0

    def step_people(self, people):
        """Advance cohorts by one year: apply mortality, age survivors, and add new 20-year-olds and ages 20–44 migrants."""
        survivors = people * (1.0 - self.death)
        aged = np.zeros_like(people)
        aged[1:] = survivors[:-1]
        aged[-1] += survivors[-1]                          # survivors aged 100+ remain in the top bracket
        labour_force = self.part * float(people[:RETIRE_AT - FIRST].sum())
        aged[0] += self.come_of_age * labour_force
        aged[:25] += self.migration * labour_force / 25.0
        return aged

    def register(self, L):
        # Runs before module start() methods so modules such as owners can size initial pension liabilities from `retired`
        L.add_party(RETIRED)
        self.part = 1.0 / float(self.people[:RETIRE_AT - FIRST].sum())
        self.people = self.people * L.shared["workforce"]
        L.accounts.update(retired=self.retired(), retired_death=self.death_of_retired())

    def start(self, L):
        working = self.working()
        next_cohorts = self.step_people(self.people)
        return {
            "retired": self.retired(),
            "retired_ratio": self.retired() / L.shared["workforce"],
            "retiring_part": float(self.people[RETIRE_AT - FIRST - 1] / working),
            "retired_death": self.death_of_retired(),
            "ages_natural_increase": float(next_cohorts[:RETIRE_AT - FIRST].sum()) / working - 1.0,
            "social_security_rate": 0.0,
            "social_security_paid": 0.0,
        }

    def propose(self, L, rng):
        workforce, wage = L.shared["workforce"], L.shared["wage"]

        # Rescale working-age cohorts to match any workforce change applied by other modules (such as proletarianization)
        working = self.working()
        if working > 0:
            self.people[:RETIRE_AT - FIRST] *= workforce / (self.part * working)
            working = self.working()

        retired_count = self.retired()
        retiring_share = float(self.people[RETIRE_AT - FIRST - 1] * (1.0 - self.death[RETIRE_AT - FIRST - 1])) / working
        retired_mortality = self.death_of_retired()

        # Pay-as-you-go Social Security transfer from current wage earners to retirees
        benefits = self.benefit * wage * retired_count
        taxable_wages = L.wages_taxed()
        wage_bill = L.wage_bill()
        changes = []
        if benefits > 0:
            changes.append(Transfer("Social Security", payer=WAGE_EARNERS, receiver=RETIRED, source=self.name, amount=float(benefits)))

        # Advance cohorts by one year and publish demographic and Social Security readouts
        self.people = self.step_people(self.people)
        natural_growth = self.working() / working - 1.0
        readouts = {
            "retired": retired_count,
            "retired_ratio": retired_count / workforce if workforce > 0 else 0.0,
            "retiring_part": retiring_share,
            "retired_death": retired_mortality,
            "ages_natural_increase": natural_growth,
            "social_security_rate": benefits / taxable_wages if taxable_wages > 0 else 0.0,
            "social_security_paid": benefits / wage_bill if wage_bill > 0 else 0.0,
        }
        changes += [Publish(k, float(v), self.name) for k, v in readouts.items()]

        # Set workforce growth directly when proletarianization is not active
        if "proletarianization_rate" not in L.accounts:
            changes.append(Set("workforce_growth", float(natural_growth), self.name))
        return changes
