"""Module 45: people by age, retired people, and Social Security.

THE RULE IN PLAIN WORDS

Without this module everybody in the model is of working age, and the working population grows at a
rate typed in. This module counts people in four age groups: 20 to 44 and 45 to 64, who are of working
age, and 65 to 79 and 80 and over, who are retired.

  - People of working age are the working population of the model. They work or are out of work, earn
    the wage and pay into pensions and Social Security.
  - Retired people are a party that receives Social Security and pensions and spends all it receives,
    as wage earners spend all they have. It holds no money.

  1. Each year people reach 20 and join the first group, and people of working age come from abroad
     or leave. Each is a part of the working population.
  2. In each of the first three groups, a part equal to one over the width of the group in years
     moves up to the next group: a 25th of the people of 20 to 44, a 20th of the people of 45 to 64
     (they retire), and a 15th of the people of 65 to 79.
  3. In each group a part dies each year, at the group's own death rate.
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
CLF16OV), and each group is counted against it, as US people are counted against the US labour force.
Populations by single year of age are the Census Bureau's resident population estimates for 1 July:
the intercensal estimates for 2000 to 2009 (us-est00int-alldata.csv) and Vintage 2019 for 2010 to 2020
(nc-est2019-alldata-r-file01.csv to file22.csv). The period is 2000 to 2019, the two decades before 2020.

  - `come_of_age`, 0.0282: people aged 19, who reach 20 the next year, against the labour force,
    averaged over 2000 to 2019 (0.0289 in 2000, 0.0265 in 2019).
  - `migration`, 0.0039: the change of people aged 20 to 64 over a year, less those who reached 20,
    plus those who turned 65 and those who died, against the labour force, 2000 to 2019. It is people
    of working age who came from abroad less those who left.
  - `death_20`, `death_45`, `death_65`, `death_80`: 0.00148, 0.0064, 0.0218 and 0.0994. The Social
    Security Administration's period life table for 2019, as used in the 2022 Trustees Report (read
    from the copy of 1 October 2022 in the Internet Archive, because ssa.gov refused the download),
    gives the chance of dying within a year at each age for men and women. Each group's rate is that
    chance weighted by the Census count of men and women at each age of the group in 2019.
  - The widths, 25, 20 and 15 years, are the widths of the groups. A group whose people were spread
    evenly over its ages would send a part one over its width up each year. US people are not spread
    evenly, because of the large generation born after 1945, so this rule leaves out the waves that
    generations make. It is chosen because it does not build the ages of one period into the model.
  - `start_20` to `start_80`: 0.730, 0.438, 0.181 and 0.065, the people in each group against the
    labour force in 2000. The people of 65 and over were 0.246 of the labour force in 2000, 0.263 in
    2010 and 0.331 in 2019; a run's ratio is set beside these.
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

  - The labour force is a fixed part of the people of working age, the part of 2000.
  - People under 20 are not counted; they join at 20 at a fixed rate.
  - Retired people do not work, borrow or save. They spend all they receive.
  - Death rates are those of one year, and people move up their groups as if spread evenly over its ages.
"""
import numpy as np
from core import Set, Publish, Transfer, WAGE_EARNERS, RETIRED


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

    def __init__(self, come_of_age=0.0282, migration=0.0039, death_20=0.00148, death_45=0.0064, death_65=0.02177,
                 death_80=0.09941, start_20=0.730, start_45=0.438, start_65=0.181, start_80=0.065, benefit=0.307):
        self.come_of_age = come_of_age    # people who reach 20 in a year, against the labour force (Census, 2000 to 2019)
        self.migration = migration        # people of 20 to 64 who come from abroad, less those who leave, against the labour force (Census, 2000 to 2019)
        self.deaths = (death_20, death_45, death_65, death_80)   # death rates of the four groups (SSA period life table for 2019)
        self.widths = (25.0, 20.0, 15.0)  # the years in each of the first three groups: a part 1/width moves up each year
        self.groups = [start_20, start_45, start_65, start_80]   # people in each group against the labour force at the start (Census and BLS, 2000)
        self.benefit = benefit            # Social Security for each retired person, as a part of the wage (BEA and Census, 2010 to 2019)
        self.part = None                  # the labour force against the people of 20 to 64, fixed at the start

    def retired(self):
        return self.groups[2] + self.groups[3]

    def death_of_retired(self):
        R = self.retired()
        return (self.deaths[2] * self.groups[2] + self.deaths[3] * self.groups[3]) / R if R > 0 else self.deaths[2]

    def step_groups(self):
        """One year of the flows between the groups. Returns the growth of the people of working age."""
        y, o, r, s = self.groups
        d, w = self.deaths, self.widths
        working = y + o
        y1 = y + (self.come_of_age + self.migration) * self.part * working - y / w[0] - d[0] * y
        o1 = o + y / w[0] - o / w[1] - d[1] * o
        r1 = r + o / w[1] - r / w[2] - d[2] * r
        s1 = s + r / w[2] - d[3] * s
        self.groups = [y1, o1, r1, s1]
        return (y1 + o1) / working - 1.0

    def register(self, L):
        # Before any module starts, so that every module's start reads the same retired people (the owners module
        # sizes the pensions owed at the start from them). The groups are counted in units of the working population.
        L.add_party(RETIRED)
        W = L.shared["workforce"]
        self.part = 1.0 / (self.groups[0] + self.groups[1])
        self.groups = [g * W for g in self.groups]
        L.accounts.update(retired=self.retired(), retired_death=self.death_of_retired())

    def coming_growth(self):
        """The growth of the people of working age that this year's flows would bring, without making them."""
        kept = list(self.groups)
        growth = self.step_groups()
        self.groups = kept
        return growth

    def start(self, L):
        y, o = self.groups[0], self.groups[1]
        return {"retired": self.retired(), "retired_ratio": self.retired() / L.shared["workforce"],
                "retiring_part": o / self.widths[1] / (y + o), "retired_death": self.death_of_retired(),
                "ages_natural_increase": self.coming_growth(), "social_security_rate": 0.0, "social_security_paid": 0.0}

    def propose(self, L, rng):
        W, wage = L.shared["workforce"], L.shared["wage"]
        # the people of working age follow the working population, which other modules also move (people drawn into wage work)
        working = self.groups[0] + self.groups[1]
        if working > 0:
            scale = W / (self.part * working)
            self.groups[0] *= scale
            self.groups[1] *= scale
        y, o = self.groups[0], self.groups[1]
        R = self.retired()                                # retired people at the start of the year
        retiring = o / self.widths[1] / (y + o)           # the part of the people of working age who retire this year
        death = self.death_of_retired()
        # part 3: Social Security for this year's retired people, paid by a tax on wages in the same year
        pay = self.benefit * wage * R
        taxed = L.wages_taxed()
        wages = L.wage_bill()
        changes = []
        if pay > 0:
            changes.append(Transfer("Social Security", payer=WAGE_EARNERS, receiver=RETIRED, source=self.name, amount=float(pay)))
        # part 1: the year's flows between the groups
        growth = self.step_groups()
        out = {"retired": R, "retired_ratio": R / W if W > 0 else 0.0, "retiring_part": retiring, "retired_death": death,
               "ages_natural_increase": growth,
               "social_security_rate": pay / taxed if taxed > 0 else 0.0,
               "social_security_paid": pay / wages if wages > 0 else 0.0}
        changes += [Publish(k, float(v), self.name) for k, v in out.items()]
        # part 2: without the proletarianization module, this module sets the growth of the working population
        if "proletarianization_rate" not in L.accounts:
            changes.append(Set("workforce_growth", float(growth), self.name))
        return changes
