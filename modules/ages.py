"""Module 45: people by age, retired people, and Social Security.

THE RULE IN PLAIN WORDS

Without this module everybody in the model is of working age, and the working population grows at a
rate typed in. This module counts people at each age from 20 to 100. People of 20 to 64 are of working
age; people of 65 and over are retired.

  - People of working age are the working population of the model. They work or are out of work, earn
    the wage and pay into pensions and Social Security.
  - Retired people are a party that receives Social Security and pensions and spends all it receives,
    as wage earners spend all they have. It holds no money.

  1. Each year everybody who survives is a year older. At each age a part dies, at the death rate of
     that age. People of 100 stay at 100.
  2. People reach 20 at a fixed part of the working population, and people of working age come from
     abroad, spread evenly over the ages 20 to 44, at another fixed part.
  3. People who turn 65 retire.
  4. The working population grows as the people of working age do. The module publishes the growth.
     The proletarianization module adds to it the people it draws into wage work. Without that module,
     this module sets the growth itself. The people of working age follow the working population when
     other modules move it.
  5. Social Security is paid as you go. Each retired person receives a part of the wage. Wage earners
     pay for it in the same year, by a tax on wages set each year to what the benefits cost. The
     government collects the tax and pays it out in the same year, so the core records one payment,
     from wage earners to retired people. There is no trust fund: the US one holds only special
     Treasury securities.
  6. Unemployment is measured on the people of working age, as before.

The ratio of retired people to the working population is a result. Pay to people out of work (the
sales module) is separate from Social Security and from the pensions of the owners module.

WHAT IT IS BASED ON

The working population of the model stands for the civilian labour force (Bureau of Labor Statistics,
CLF16OV), and people of each age are counted against it, as US people are counted against the US labour
force. The labour force is taken to be a fixed part of the people of 20 to 64, the part of 2000.
Populations by single year of age are the Census Bureau's resident population estimates for 1 July: the
intercensal estimates for 2000 to 2009 (us-est00int-alldata.csv) and Vintage 2019 for 2010 to 2020
(nc-est2019-alldata-r-file01.csv to file22.csv). The file data/ages.csv holds the start and the death
rates.

  - The start: people at each age in 2000, against the labour force. The intercensal file counts people
    of 85 and over together; they are spread over 85 to 100 by the shape of those ages in 2010. People
    of 65 and over were 0.246 of the labour force in 2000, 0.263 in 2010 and 0.331 in 2019. A run that
    starts in 2000 passes through 0.263 in year 10 and 0.318 in year 19, as the large generation born
    after 1945 retires.
  - Death rates: the Social Security Administration's period life table for 2019, as used in the 2022
    Trustees Report (read from the copy of 1 October 2022 in the Internet Archive, because ssa.gov refused
    the download). It gives the chance of dying within a year at each age for men and women; the rate at
    each age is their average, weighted by the Census count of men and women of that age in 2019.
  - `come_of_age`, 0.0282: people aged 19, who reach 20 the next year, against the labour force,
    averaged over 2000 to 2019 (0.0289 in 2000, 0.0265 in 2019).
  - `migration`, 0.0039: the change of people aged 20 to 64 over a year, less those who reached 20,
    plus those who turned 65 and those who died at the 2019 death rates, against the labour force,
    2000 to 2019. It is people of working age who came from abroad less those who left.
  - `benefit`, 0.307: Social Security benefits for each person of 65 and over, as a part of the wage
    and salary of a full-time employee. Benefits are the national accounts' Social Security benefits
    to persons (BEA, W823RC1), divided by the Census count of people of 65 and over and by wages and
    salaries per full-time equivalent employee in domestic industries (BEA table 6.6). Average of 2010
    to 2019; 0.32 in 2010 and 0.29 in 2019. The benefits include disability benefits paid to people
    of working age, and some retired workers are under 65, so the figure is a rough one.

In terms of power: Social Security is a claim that wage earners won on the wages of the next
generation, through the government, and not a holding of shares. Capital as Power, chapter 14,
"Differential accumulation and dominant capital": "assets that they intend to use - primarily
savings and pensions", which "give their owners little or no control over other people".

WHAT IS LEFT OUT

  - The labour force is a fixed part of the people of working age.
  - People under 20 are not counted: they join at 20 at a fixed rate, so a large generation does not
    have children of its own in the model.
  - Death rates are those of 2019 for the whole run.
  - Retired people do not work, borrow or save. They spend all they receive.
"""
import csv
from pathlib import Path
import numpy as np
from core import Set, Publish, Transfer, WAGE_EARNERS, RETIRED

AGES = Path(__file__).resolve().parent.parent / "data" / "ages.csv"
FIRST, RETIRE_AT = 20, 65        # the youngest age counted, and the age at which people retire


def read_ages():
    """People of each age from 20 to 100 in 2000, against the labour force, and the death rate at each age."""
    with open(AGES, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return (np.array([float(r["people_2000"]) for r in rows]), np.array([float(r["death_2019"]) for r in rows]))


class Ages:
    name = "ages"
    reads = ()
    supplies = ("retired", "retired_ratio", "retiring_part", "retired_death", "ages_natural_increase", "social_security_rate",
                "social_security_paid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "retired_ratio": ("Retired people against the working population", "times", "People of 65 and over against the working population."),
        "ages_natural_increase": ("Natural growth of the working population", "rate", "Growth of the people of working age from coming of age, migration, deaths and retirement."),
        "social_security_rate": ("Rate of the Social Security tax", "share", "The tax on wages that pays this year's Social Security benefits."),
        "social_security_paid": ("Social Security paid", "share", "Social Security paid to retired people, as a part of the wage bill."),
    }

    def __init__(self, come_of_age=0.0282, migration=0.0039, benefit=0.307):
        self.come_of_age = come_of_age    # people who reach 20 in a year, against the labour force (Census, 2000 to 2019)
        self.migration = migration        # people of 20 to 64 who come from abroad less those who leave, against the labour force (Census, 2000 to 2019)
        self.benefit = benefit            # Social Security for each retired person, as a part of the wage (BEA and Census, 2010 to 2019)
        self.people, self.death = read_ages()   # people at each age from 20 to 100 (Census, 2000), and death rates (SSA, 2019)
        self.part = None                  # the labour force against the people of 20 to 64, fixed at the start

    def working(self):
        return float(self.people[:RETIRE_AT - FIRST].sum())

    def retired(self):
        return float(self.people[RETIRE_AT - FIRST:].sum())

    def death_of_retired(self):
        old = self.people[RETIRE_AT - FIRST:]
        return float((old * self.death[RETIRE_AT - FIRST:]).sum() / old.sum()) if old.sum() > 0 else 0.0

    def step_people(self, people):
        """One year: everybody who survives is a year older, people reach 20, and people of 20 to 44 come from abroad.
        Returns the people of each age a year later."""
        survive = people * (1.0 - self.death)
        out = np.zeros_like(people)
        out[1:] = survive[:-1]
        out[-1] += survive[-1]                         # 100 and over stay at 100
        working = float(people[:RETIRE_AT - FIRST].sum())
        out[0] += self.come_of_age * self.part * working
        out[:25] += self.migration * self.part * working / 25.0
        return out

    def register(self, L):
        # Before any module starts, so that every module's start reads the same retired people (the owners module
        # sizes the pensions owed at the start from them). People are counted in units of the working population.
        L.add_party(RETIRED)
        self.part = 1.0 / float(self.people[:RETIRE_AT - FIRST].sum())
        self.people = self.people * L.shared["workforce"]       # people of each age, in the units of the working population
        L.accounts.update(retired=self.retired(), retired_death=self.death_of_retired())

    def start(self, L):
        working = self.working()
        nxt = self.step_people(self.people)
        return {"retired": self.retired(), "retired_ratio": self.retired() / L.shared["workforce"],
                "retiring_part": float(self.people[RETIRE_AT - FIRST - 1] / working), "retired_death": self.death_of_retired(),
                "ages_natural_increase": float(nxt[:RETIRE_AT - FIRST].sum()) / working - 1.0,
                "social_security_rate": 0.0, "social_security_paid": 0.0}

    def propose(self, L, rng):
        W, wage = L.shared["workforce"], L.shared["wage"]
        # the people of working age follow the working population, which other modules also move (people drawn into wage work)
        working = self.working()
        if working > 0:
            self.people[:RETIRE_AT - FIRST] *= W / (self.part * working)
            working = self.working()
        R = self.retired()                                # retired people at the start of the year
        retiring = float(self.people[RETIRE_AT - FIRST - 1] * (1.0 - self.death[RETIRE_AT - FIRST - 1])) / working
        death = self.death_of_retired()
        # Social Security for this year's retired people, paid by a tax on wages in the same year
        pay = self.benefit * wage * R
        taxed = L.wages_taxed()
        wages = L.wage_bill()
        changes = []
        if pay > 0:
            changes.append(Transfer("Social Security", payer=WAGE_EARNERS, receiver=RETIRED, source=self.name, amount=float(pay)))
        # the year's flows
        self.people = self.step_people(self.people)
        growth = self.working() / working - 1.0
        out = {"retired": R, "retired_ratio": R / W if W > 0 else 0.0, "retiring_part": retiring, "retired_death": death,
               "ages_natural_increase": growth,
               "social_security_rate": pay / taxed if taxed > 0 else 0.0,
               "social_security_paid": pay / wages if wages > 0 else 0.0}
        changes += [Publish(k, float(v), self.name) for k, v in out.items()]
        # without the proletarianization module, this module sets the growth of the working population
        if "proletarianization_rate" not in L.accounts:
            changes.append(Set("workforce_growth", float(growth), self.name))
        return changes
