"""Module 45: people of working age and retired people, and Social Security.

THE RULE IN PLAIN WORDS

Without this module everybody in the model is of working age, and the working population grows at a
rate typed in. This module splits people into two groups:

  - people of working age: the working population of the model, who work or are out of work, earn
    the wage and pay into pensions and Social Security;
  - retired people: a party that receives Social Security and pensions and spends all it receives, as
    wage earners spend all they have. It holds no money.

  1. Each year people come of working age, people of working age retire, and retired people die. Each
     flow is a fixed part of a group: coming of age and retiring are parts of the people of working
     age, and deaths are a part of the retired people. A fourth flow, other changes at working age
     (people who come from abroad, less people of working age who die), is also a part of the people
     of working age.
  2. The working population grows by the people who come of age and the other changes, less the
     people who retire. The module publishes this natural increase. The proletarianization module
     adds to it the people it draws into wage work. Without that module, this module sets the growth
     of the working population itself.
  3. Social Security is paid as you go. Each retired person receives a part of the wage. Wage earners
     pay for it in the same year, by a tax on wages set each year to what the benefits cost. The
     government collects the tax and pays it out in the same year, so the core records one payment,
     from wage earners to retired people. There is no trust fund: the US one holds only special
     Treasury securities.
  4. Unemployment is measured on the people of working age, as before.

Pay to people out of work (the sales module) is separate from Social Security and from pensions, and
so are the pensions of the owners module.

WHAT IT IS BASED ON

The figures are for the United States, 2010 to 2019, the last full decade before 2020. The working
population of the model is the civilian labour force (Bureau of Labor Statistics, CLF16OV), and the
retired people are people of 65 and over. The populations by single year of age are the Census
Bureau's resident population estimates for 1 July of each year, Vintage 2019
(nc-est2019-alldata-r-file01.csv to file22.csv).

  - `come_of_age`, 0.0265: people aged 15, who come of working age the next year, against the labour
    force. Average of 2010 to 2019.
  - `retire`, 0.0223: people aged 64, who turn 65 the next year, against the labour force.
  - `other_change`, -0.0002: the change of people aged 16 to 64 over the year, less those who came of
    age and plus those who turned 65, against the labour force. It is people who came from abroad less
    people of working age who died.
  - `death`, 0.0424: people of 65 and over at the start of a year, plus those who turned 65 in it,
    less people of 65 and over a year later, against people of 65 and over. It is deaths net of the
    migration of older people. The Social Security period life tables give death rates by single age;
    they were not read, so the rate is measured from the Census counts instead.
  - `start_ratio`, 0.263: people of 65 and over against the labour force in 2010 (40.5 million against
    153.9 million). It was 0.331 in 2019. The ratio in a run is a result.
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

  - Everybody of working age is in the labour force. People of working age outside it are not
    counted, apart from the people outside wage work of the proletarianization module.
  - Retired people do not work, borrow or save. They spend all they receive.
  - The rates are fixed for the whole run. US rates change with the ages of past generations.
  - There are no finer age groups.
"""
import numpy as np
from core import Set, Publish, Transfer, WAGE_EARNERS, RETIRED


class Ages:
    name = "ages"
    reads = ()
    supplies = ("retired", "retired_ratio", "retiring_part", "retired_death", "ages_natural_increase", "social_security_rate",
                "social_security_paid")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "retired_ratio": ("Retired people against people of working age", "times", "People of 65 and over against the working population."),
        "ages_natural_increase": ("Natural growth of the working population", "rate", "People who come of working age and other changes, less people who retire, as a part of the working population."),
        "social_security_rate": ("Rate of the Social Security tax", "share", "The tax on wages that pays this year's Social Security benefits."),
        "social_security_paid": ("Social Security paid", "share", "Social Security paid to retired people, as a part of the wage bill."),
    }

    def __init__(self, come_of_age=0.0265, retire=0.0223, other_change=-0.0002, death=0.0424, start_ratio=0.263,
                 benefit=0.307):
        self.come_of_age = come_of_age    # people who come of working age in a year, as a part of the working population (Census, 2010 to 2019)
        self.retire = retire              # people who retire in a year, as a part of the working population (Census, 2010 to 2019)
        self.other_change = other_change  # people who come from abroad less people of working age who die, as a part of it (Census)
        self.death = death                # retired people who die in a year, as a part of them (Census, net of their migration)
        self.start_ratio = start_ratio    # retired people against the working population at the start (Census and BLS, 2010)
        self.benefit = benefit            # Social Security for each retired person, as a part of the wage (BEA and Census, 2010 to 2019)
        self.retired = 0.0                # retired people, in the same units as the working population

    def natural(self):
        return self.come_of_age + self.other_change - self.retire

    def register(self, L):
        # Before any module starts, so that every module's start reads the same retired people (the owners module
        # sizes the pensions owed at the start from them).
        L.add_party(RETIRED)
        self.retired = self.start_ratio * L.shared["workforce"]
        L.accounts.update(retired=self.retired, retired_death=self.death)

    def start(self, L):
        return {"retired": self.retired, "retired_ratio": self.start_ratio, "retiring_part": self.retire, "retired_death": self.death,
                "ages_natural_increase": self.natural(), "social_security_rate": 0.0, "social_security_paid": 0.0}

    def propose(self, L, rng):
        W, wage = L.shared["workforce"], L.shared["wage"]
        R = self.retired                                   # retired people at the start of the year
        # part 3: Social Security for this year's retired people, paid by a tax on wages in the same year
        pay = self.benefit * wage * R
        taxed = L.wages_taxed()
        wages = L.wage_bill()
        changes = []
        if pay > 0:
            changes.append(Transfer("Social Security", payer=WAGE_EARNERS, receiver=RETIRED, source=self.name, amount=float(pay)))
        # part 1: the year's flows. Those who retire this year join the retired people at the end of the year.
        self.retired = R + self.retire * W - self.death * R
        out = {"retired": R, "retired_ratio": R / W if W > 0 else 0.0, "retiring_part": self.retire, "retired_death": self.death,
               "ages_natural_increase": self.natural(),
               "social_security_rate": pay / taxed if taxed > 0 else 0.0,
               "social_security_paid": pay / wages if wages > 0 else 0.0}
        changes += [Publish(k, float(v), self.name) for k, v in out.items()]
        # part 2: without the proletarianization module, this module sets the growth of the working population
        if "proletarianization_rate" not in L.accounts:
            changes.append(Set("workforce_growth", float(self.natural()), self.name))
        return changes
