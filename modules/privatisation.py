"""Module 24: privatisation.

THE RULE IN PLAIN WORDS

Without this module dominant capital (the 100 largest firms) has two ways to add employees:
hiring and buying other firms. This module adds a third. It keeps a count of public employees:
people who work for government agencies and for no firm. Dominant capital takes over some of
them when it is able to act together. Popular resistance stops the takeover and adds public
employees.

  1. Public employees. The module keeps their number outside the list of firms. No firm earns
     anything from them. They are not part of the working population that the list of firms
     counts, which is the people who work for firms or look for work with them. At the start
     of a run public employees are a fixed part of that working population. Each year their
     number grows at the rate the working population grows.
  2. How far the largest firms can take over public services. With `in_breadth` on, the
     module places privatisation inside periods of growth by merger rather than stagflation:
     it multiplies how far firms act together through industry bodies (`in_concert`), the
     openness of the takeover pool (`pool_open`, which is high during merger waves and falls
     as breadth dries up before stagflation begins), one minus merger roadblocks, the breadth
     regime factor `max(0, 1 - depth_crowd * stagflation_intensity)`, and one minus the
     defence (`defend` times popular resistance, capped at 1). When breadth dries up, when
     stagflation is active, or when popular resistance reaches `1 / defend`, the largest firms
     take over nothing. With `in_breadth` off, the opening is cohesion times one minus the
     defence.
  3. The takeover. Dominant capital plans to take over, in the following year, a fixed part
     of regular public employees (`privatise_relief` off, so temporary emergency work-relief jobs
     are not converted into permanent private contracts) times the figure from part 2. The plan is
     limited to a part of the employees that the 100 largest firms already have. The module
     publishes the plan.
  4. Carrying out the plan. In the following year the planned number of employees leaves
     public employment and joins the 100 largest firms, each in proportion to the employees it
     already has. Each of those firms keeps its earnings per employee and its price. The
     services were not sold before and are sold at a markup afterwards. The green-field module
     adds the same number of people to the working population of the list of firms, because
     the people come with their jobs. It sets the same number aside before it lets other firms
     hire.
  4a. The price. Dominant capital pays for what it takes over, and pays less than its worth.
     The worth is the capitalization that the takeover adds to the 100 largest firms: their
     capitalization times the employees taken over, divided by the employees they had. The
     price is a set part of the worth. Each of the 100 largest firms pays the government the
     price of what it takes over, in the same year. The price is not income to anybody: the
     owners of the buying firms pay it out of their earnings of the year, as they pay a loan,
     and the firms' earnings do not fall. The government repays the holders of its debt with
     it in the same year, in proportion to what each holds. It then owes less interest. The
     module publishes the price as the proceeds of the year. With the part set to 0 the
     services are given away. With 1 they are sold at their full worth.
  5. No new capacity. The takeover does not count as growth of capacity in any industry. The
     sabotage module wears markups down where capacity grows faster than the working
     population, and that part of its rule does not see the takeover.
  6. Public hiring under resistance. While popular resistance is above zero, government agencies
     plan to hire, in the following year, a part of the people who are out of work. The part
     is a fixed rate times the level of popular resistance. Those people leave the working
     population of the list of firms and become public employees. The module counts them
     separately from other public employees.
  6a. Public jobs won in a slump end as firms hire again and as temporary relief placements turn
     over. The people without work at firms are those out of work and those in these public jobs,
     measured as a share of all working people when `relief_lasts` is above 0. When that share
     falls from one year to the next, the public jobs fall by the same proportion raised to a set
     power (`release`, 1.14); in addition, `1 / relief_lasts` (one eighth by default, matching the
     8-year 1935 to 1943 span of the US WPA, CCC and NYA programmes in Darby 1976) of temporary
     relief placements expire each year. The larger of those two reductions leaves public
     employment the following year and rejoins the working population of the list of firms. These
     public jobs do not grow with the working population.
  7. Readouts. The module publishes:
       - public employees as a part of all working people
       - how far the largest firms can take over public services
       - the planned takeover and the planned public hiring, as parts of the working population
       - the part of the top 100's employees that came from public employment
  8. Who pays public employees. A public employee is paid `public_pay` times the average pay
     of firms' employees, and one in a public job won in a slump `relief_pay` times it. The
     government pays it to wage earners. A tax pays for it. Its rates are set in law in the first
     year, to cover that year's pay:
       - a rate on every firm's earnings
       - a rate on wages, `wage_tax` times the rate on earnings
     Public employees pay the taxes on wages on their pay, as other employees do. So this tax and
     every other tax on wages is charged on the wage bill of firms and on the pay of public
     employees. The module publishes that pay as a part of the wage bill, and the taxes read it
     the next year. A firm cannot pay more than it earns. After the first year the debt module
     moves the rates after a surplus or a deficit. Owners lend the government what the tax does
     not cover, and the government repays them when it brings in more. With public employees at 5
     per cent of the working population, the rate starts a little under 5 per cent. The module
     publishes the rate on earnings.
  9. Services taken over are still paid for. Government agencies go on buying the services
     that dominant capital took over, from the firms that run them. Each year they pay the
     wage of the employees who came from public employment, grown with the working population.
     The same tax pays for it. So the takeover moves spending from public pay to purchases and
     leaves the tax with no surplus. The module records the employees each firm took over. The
     sales module has government agencies buy from each firm in proportion to them. A firm that
     buys such a firm takes over its part.

Everything in the rule comes from inside the model. Concert comes from the sabotage module,
mergers from the merger module, stagflation intensity from module 7 (or module 15), and
resistance from the resistance module.

WHAT IT IS BASED ON

  - Capital as Power, chapter 17, "The role of the Middle East" (the passage on the breadth
    phase that began in the late 1980s). "The ideological demise of public ownership and the
    'mixed economy' opened the door for privatization of state assets and government
    services, which, from the viewpoint of dominant capital, was tantamount to green-field
    investment." "Together, the combination of expansion into less developed countries,
    privatization and corporate amalgamation helped sustain a powerful breadth drive for large
    Western corporations despite the lacklustre growth of their 'parent' countries." Parts 3
    and 4 are based on this: the takeover adds employees to dominant capital, as hiring does.
  - The footnote to that passage. Government expenditures "have risen from 14 per cent of GDP
    in the 1960s to 17 per cent in the 1980s, and remained more or less at that level since
    then". "The privatization of such services - including transportation, water,
    infrastructure, education and security - typically takes the form of giving/selling them
    to dominant capital, which in turn contributes to differential accumulation in a manner
    similar to green-field investment." Part 4 gives the whole takeover to the 100 largest
    firms because of the words "to dominant capital".
  - Bichler and Nitzan, The Global Political Economy of Israel (2002), chapter 6. "The second
    pole was privatisation. Part of this involved the sale of government-owned enterprises,
    but there was a much bigger prize here, namely the privatisation of government itself."
    "Much of this activity could be turned over to private hands; and since these usually
    ended up being the largest firms, the effect was tantamount to boosting differential
    accumulation through external breadth." The same book says that state assets went to
    large donors "at bargain prices", that the group of state-owned firms "functioned more as
    a storage facility for privatisation targets, than as an accumulation-driven
    organisation", and that in privatisation the thing that let "money make money" "was often
    having the right political friends". Part 1 (public employees who earn nothing for any firm
    and wait to be taken over) and the low price of part 4a are based on these sentences. The
    same chapter says of one sale that the buyer "ended up getting it for a song", of another
    that workers "never saw a cent of the proceeds", and of a later plan that the state "would
    plow some of the privatisation proceeds" into a fund. So the proceeds go to the
    government. The literature gives no figure for the price.
  - Capital as Power, chapter 9. "Capitalization ... privatized and priced more and more
    social activities." Part 4 lets the services carry a markup once a firm holds them.
  - Chapter 15, "Green-field". Green-field growth (growth by building new capacity and hiring)
    "is no panacea for dominant capital", because new capacity threatens prices. Chapter 14
    defines external breadth as "building new capacity and hiring new employees faster than
    the average". Privatisation hires without building. Part 5 is based on that difference,
    and it is an interpretation.
  - Chapter 4. "Since the 1970s, the public autonomy of the welfare state, limited as it was
    to begin with, has been significantly diminished. Large chunks of the public domain have
    been privatized and handed over to the capitalists", with "little to prevent" it once
    opposition had been neutralised. Chapter 5: "once communism collapsed in the late 1980s,
    government officials and politicians around the world seemed all too eager to dismantle
    their own welfare states". Part 2 is based on these: the largest firms can take over more
    when opposition is weak.
  - Chapter 5. "Large governments have become integral if not necessary to the process of
    capital accumulation", and the public sector "remained subservient to ... the interests
    of its large capitalists". Chapter 13 treats corporations and government agencies as parts
    of one mode of power. So public employees are not opponents of dominant capital. They are
    a part of the same order that has not yet been capitalized.
  - Bichler and Nitzan, "Regimes of Differential Accumulation" (2001), conclusion. "The global
    pool of takeover targets - including the privatization of state-owned firms and public
    services - remains vast." Nitzan and Bichler, "New Imperialism or New Capitalism?" (2006):
    "policy practice has increasingly tilted in favor of amalgamation - via deregulation ...,
    privatization, subsidies, and tax incentives".

RULES MADE FOR THIS MODEL

The literature says who receives privatised services, that receiving them works like
green-field growth, and that privatisation opened up when the ideology of public ownership
collapsed. It gives no rule and no rate. Every number below is this model's own choice:

  - Public employees start at 5 per cent of the working population. The book's figure of 14
    to 17 per cent of gross domestic product is for the world from the 1960s. It is a figure
    to compare with.
  - How far the largest firms can take over public services (`in_breadth` on) is their
    concert, times the open takeover reach (`pool_open`), times one minus roadblocks, times
    `max(0, 1 - depth_crowd * stagflation_intensity)`, times one minus popular resistance.
    With `in_breadth` off, it is cohesion times one minus twice the resistance.
  - The part of public employees that can be taken in a year, and the limit on a year's
    takeover.
  - Each of the 100 largest firms gets a part in proportion to its employees.
  - All of part 6. The literature says that the welfare state was built after the Great
    Depression and does not say what built it. Chapter 5, "Public management", says that
    "public-sector salaries were kept low" and that the maxim for the public sector in
    periods of "belt tightening" was "if in doubt, minimize". Part 6 lets public employment
    grow from inside the model, and its rate can be set to zero.
  - Public employees grow with the working population.

The sizes in parts 6 and 6a come from the US emergency work programmes of the 1930s (the Civil
Works Administration, the work relief of the Federal Emergency Relief Administration, the Works
Progress Administration, the Civilian Conservation Corps and the National Youth
Administration). Darby, "Three-and-a-half million U.S. employees have been mislaid" (Journal of
Political Economy, 1976), tables 1 and 2, counts them each year from 1933 to 1943.

  - The rate of part 6, 0.16: emergency workers rose from 0.47 million in 1933 to 2.48 million
    in 1934. The rise of 2.0 million is 0.16 of the 12.4 million out of work in 1933. It is the
    fastest build-up in US data. Applying it at full popular resistance, and less at lower
    resistance, is this model's own choice.
  - The power of part 6a, 1.14: from 1936 to 1942 the people without regular work fell from
    9.03 to 2.66 million, and emergency workers from 3.65 to 0.91 million. The logarithm of the
    second fall is 1.14 times the logarithm of the first. Single years where the number fell
    give 0.64 to 2.6. The programmes were cut in 1937 and ended in 1943, when 1.9 per cent of
    the labour force was out of work.
  - What the module produces, to compare with US data: emergency workers were between 0.34
    and 0.40 of all people without regular work in each year from 1936 to 1942. The module
    publishes the same part as `public_relief_part`.

The US has not used public employment in this way since 1945. Government payrolls were 13 to
19 per cent of nonfarm employment from 1939 to 2019 (Bureau of Labor Statistics). They fell by
about 0.7 million from 2010 to 2013, while unemployment was still high.

Part 8. The book says that a government bond capitalizes "the power of government to tax"
(chapter 13). It gives no rule for who pays the tax for public services. The three figures of
part 8 come from US data:

  - `public_pay`, 1.04: wages and salaries for each full-time equivalent employee of government
    against those of private industries, 1948 to 2025 (Bureau of Economic Analysis, national
    accounts table 6.6). It is the average of the yearly ratios, which range from 0.93 in 1953 to
    1.13 in 2009. The figure leaves out pensions and other benefits.
  - `relief_pay`, 0.46: the annual wage of an emergency worker against the average annual
    earnings for each full-time employee in all industries, 1934 to 1940 (Darby 1976, table 1).
    The yearly figures range from 41 to 50 per cent. Darby says the jobs were "substantially
    full-time (24 to 40 hours per week)".
  - `wage_tax`, 1: federal taxes on labour income against those on capital income, 1951 to 2017,
    with personal income tax shared between the two by the incomes it is charged on (national
    accounts tables 1.12, 2.1 and 3.2). The yearly ratios have a median of 1.00 and an average of
    0.94, and range from 0.45 in the early 1950s to 1.47 in 2009.

The rate on wages in those accounts is charged on all pay, public pay among it. That is why
public employees pay the taxes on wages here. Setting the rates in law by the first year's pay
has no source.

Part 9 is based on the note in chapter 17 that carries the passage on privatisation:
government expenditures "haven't fallen. They have risen from 14 per cent of GDP in the 1960s
to 17 per cent in the 1980s, and remained more or less at that level since then", while
services were given or sold to dominant capital. Paying the wage, and not the price, is this
model's own choice.

In part 4a, `price_part` (0.75) comes from Steven L. Jones, William L. Megginson, Robert C.
Nash and Jeffry M. Netter, "Share Issue Privatizations as Financial Means to Political and
Economic Ends" (Journal of Financial Economics, 1999, 53(2), 217-253): across 630 share-issue
privatisations in 59 countries from June 1977 to July 1997, initial privatisation offerings had
a mean initial market return (underpricing) of 34.1 per cent (median 12.4 per cent; seasoned
offerings 9.4 per cent), so the offer price paid to the government averaged `1 / 1.341 = 0.75`
of immediate private market worth (median `0.89`). In direct corporate auctions of 236 Mexican
state-owned enterprises from 1983 to 1992, Florencio Lopez-de-Silanes ("Determinants of
Privatization Prices", Quarterly Journal of Economics, 1997, 112(4), 965-1025) finds net
proceeds to the government averaging 0.54 per dollar of enterprise assets (0.81 gross before
prior restructuring costs). Both studies measure sales of whole state-owned enterprises; no
cross-country series measures the price paid against private capitalization when ongoing public
services are contracted out to dominant firms. Using the proceeds to repay the holders of the
public debt is this model's own choice.

WHAT IS MISSING

  - Government agencies pay the firms the wage of the employees taken over, and not the price.
    Other buyers pay the markup on those employees, as with every markup in the model.
  - The model does not sell state-owned firms as whole firms. It only moves employees.
  - Public employees have no industries. Privatised employees take the industry of the firm
    that receives them.
  - Privatisation provokes no resistance of its own. This follows the book's remark that the
    population is "impartial to breadth", and may be too kind.
"""
import numpy as np
from core import Scale, Publish, SetAttribute, Transfer, concert_of, acts_in_concert, lend_to_government, WAGE_EARNERS, GOVERNMENT


def takers(L):
    """Each firm's weight in a takeover of public services: for a firm that acts in concert (a member of its industry's
    body, core.acts_in_concert), its employees times its concert (core.concert_of), the part of its industry with which
    it acts; 0 for a firm alone. The firms that take over public services are those fused with government organs through
    the bodies that press the state; no firm takes them over because of its rank. The capacity module reads the same
    weights for the equipment that arrives with the employees."""
    return np.where(acts_in_concert(L), L.n * concert_of(L), 0.0)
from modules.debt import PROCEEDS

TAX = "tax for public employment"       # what each firm pays, for each employee; the core (the part of the code in core.py that keeps the list of firms and does the bookkeeping) sets it
TAX_EARNINGS = "tax on earnings for public employment"
TAX_WAGES = "tax on wages for public employment"
PAY = "pay of public employees"
LENT = "lent to the government for public employment"   # below 0 in a year, repaid by it
SERVICES = "government agencies buying services taken over"   # a party that spends all it receives, in the same year, on what firms sell
PURCHASES = "purchases of services taken over"
PRICE = "price of the public services taken over"   # paid by the firms that take them over to the government
# An attribute: the public employees each firm took over, in all years. The sales module has government agencies buy
# the services from these firms, each in proportion to this number.
TAKEN = "services taken over"


class Privatisation:
    name = "privatisation"
    reads = ("cohesion", "resistance", "in_concert", "stagflation_intensity", "pool_open", "roadblocks")
    optional_reads = ("in_concert", "stagflation_intensity", "pool_open", "roadblocks")
    supplies = ("privatisation_jobs", "public_workforce_change", "public_pool", "privatisation_door",
                "privatisation_rate", "public_hiring_rate", "public_release_rate", "public_relief_part", "privatised_part_of_top",
                "privatisation_proceeds", "public_pay_tax", "public_pay_part", "services_bought")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "privatisation_jobs": ("Public jobs taken over", "number", "Takeover planned for the year, in employees."),
        "public_workforce_change": ("Change in public employment", "number", "Planned takeover less planned public hiring plus planned return to firms, in employees."),
        "public_release_rate": ("Return from public jobs", "rate", "People planned to leave public jobs won in a slump and look for work at firms, as a part of the working population."),
        "public_relief_part": ("Public jobs won in a slump", "share", "People in public jobs won in a slump, as a part of everyone without work at firms (US 1936 to 1942: 0.34 to 0.40)."),
        "public_pool": ("Public employment", "share", "Public employees as a part of all working people."),
        "privatisation_door": ("Room to take over public services", "index", "How far firms acting in concert can take over public services during a merger drive."),
        "privatisation_rate": ("Privatisation rate", "rate", "Planned takeover as a part of the working population."),
        "public_hiring_rate": ("Public hiring rate", "rate", "Planned public hiring as a part of the working population."),
        'privatised_part_of_top': ('Top 100 employees from privatisation', 'share', "Part of the top 100's employees who came from public employment."),
        'privatisation_proceeds': ('Privatisation proceeds', 'number', "What the top 100 were asked to pay the government for the year's takeover, in money."),
        "public_pay_tax": ("Tax for public employment", "share", "The rate charged on earnings to pay public employees. The rate on wages starts at `wage_tax` times it."),
        "public_pay_part": ("Pay of public employees", "share", "What public employees are paid in the year, as a part of the wage bill of firms. Taxes on wages are charged on it too. 0 with pay_taxed off."),
        "services_bought": ("Services taken over, bought by government", "share", "What government agencies pay for the services that the top 100 took over, as a part of the wage bill."),
    }

    def __init__(self, start_part=0.05, absorb=0.3, defend=1.0, max_growth=0.25, build=0.16, release=1.14,
                 floor=0.0, price_part=0.75, go_on_buying=True, top=100, public_pay=1.04, relief_pay=0.46, wage_tax=1.0,
                 on_average_pay=True, pay_taxed=True, privatise_relief=False, relief_lasts=8.0,
                 in_breadth=True, depth_crowd=2.0):
        self.public_pay = public_pay    # pay of a public employee, as a part of the average pay of firms' employees. 1.04: wages and salaries for each
                                        # full-time equivalent employee of US government against private industries, 1948 to 2025, average of the
                                        # yearly ratios (BEA, NIPA table 6.6, lines "Government" and "Private industries"); the years range from 0.93 to 1.13
        self.relief_pay = relief_pay    # pay of a public job won in a slump (part 6), as a part of the average pay of firms' employees. 0.46: annual
                                        # wage of US emergency workers against average annual earnings for each full-time employee in all industries,
                                        # 1934 to 1940, average of the yearly ratios (Darby 1976, table 1: 41 to 50 per cent)
        self.on_average_pay = on_average_pay  # public pay is a part of the average pay of firms' employees (True) or of the wage (False)
        self.pay_taxed = pay_taxed      # public employees pay the taxes on wages on their pay (True); False: they pay none
        self.wage_tax = wage_tax        # the rate on wages, as a part of the rate on earnings, when the rate is set in law. 1: US federal taxes on labour
                                        # income against those on capital income, 1951 to 2017, median of the yearly ratios (NIPA tables 1.12, 2.1 and 3.2,
                                        # with personal income tax shared by income; average 0.94, range 0.45 to 1.47)
        self.start_part = start_part    # public employees at the start, as a part of the working population that the list of firms counts
        self.absorb = absorb            # part of public employees that dominant capital takes over in a year when nothing stops it
        self.defend = defend            # how much each unit of popular resistance cuts what the largest firms can take over
        self.max_growth = max_growth    # the most that one year's takeover may add to the employees of the hundred largest firms, as a part of those employees
        self.build = build              # part of the people out of work that government agencies hire in a year at full popular resistance; 0 switches public hiring off.
                                        # 0.16: the US emergency work programmes of 1933 to 1934 (Darby 1976, table 1 and 2): 2.0 million more emergency
                                        # workers in 1934 than in 1933, against 12.4 million out of work in 1933. Applying it at full resistance is this model's own choice
        self.release = release          # how fast public jobs won in a slump shrink as the people without work at firms fall: the jobs fall by that number's
                                        # proportion raised to this power. 1.14: US emergency workers against everyone without regular work, 1936 to 1942
                                        # (Darby 1976, table 2: 3.65 to 0.91 million, against 9.03 to 2.66 million); single years 0.64 to 2.6. 0 switches it off
        self.privatise_relief = privatise_relief  # False: only regular public services can be privatised; True: slump relief jobs are also privatised
        self.relief_lasts = relief_lasts          # average duration in years of temporary slump public placements (8.0 matches the 8-year 1935-1943 span of the WPA/CCC/NYA programmes in Darby 1976, Table 2); 0 disables turnover
        self.relief = 0.0               # the public employees hired from the people out of work, in employees
        self.planned_release = 0.0      # return to firms planned last year for this year, in employees
        self.last_jobless = 0.0         # last year's people without work at firms: out of work, or in public jobs won in a slump
        self.relief_part = 0.0
        self.floor = floor              # unemployment cannot fall below this (the same figure as in the green-field module)
        self.price_part = price_part    # part of the worth of a takeover paid to the government. 0.75: offer price over immediate market worth across
                                        # initial share-issue privatisations in 59 countries, 1977-1997 (1 / 1.341 at 34.1% mean initial return; median
                                        # 0.89; Jones, Megginson, Netter and Nash 1999; 0.54 net price to assets in Lopez-de-Silanes 1997)
        self.go_on_buying = go_on_buying  # True: government agencies go on buying the services taken over, at the wage of the employees who came with them (chapter 17, note: "government expenditures haven't fallen"); False: the government stops paying for them
        self.in_breadth = in_breadth    # True: takeovers follow breadth-by-merger conditions (`in_concert * pool_open * (1 - roadblocks) * (1 - depth_crowd * stagflation_intensity)`); False: legacy `cohesion` door
        self.depth_crowd = depth_crowd  # how fast stagflation intensity closes the breadth takeover door (2.0 shuts it by intensity 0.5)
        self.top = top
        self.proceeds = 0.0             # what dominant capital paid for this year's takeover, in money
        self.pool = 0.0                 # public employees, in employees
        self.planned_take = 0.0         # takeover planned last year for this year, in employees
        self.planned_build = 0.0        # public hiring planned last year for this year, in employees
        self.taken = 0.0                # employees of the top 100 who came from public employment (grows with the working population)
        self.door = 0.0
        self.rate = 0.0                 # the tax for the pay of public employees, as a part of earnings; set in law once, then changed only as the debt module orders
        self.in_law = False             # whether the rate has been set
        self.bought_part = 0.0          # what government agencies paid for the services taken over, as a part of the wage bill
        self.wage_rate = 0.0            # the rate on wages: `wage_tax` times the rate on earnings when set, then changed as the debt module orders
        self.pay_part = 0.0             # what public employees are paid in the year, as a part of the wage bill of firms
        self._opening_tax_cover = 1.0

    def readouts(self, L, held):
        W = L.shared["workforce"]
        out = {"privatisation_jobs": self.planned_take,                                  # read by the green-field module
               "public_workforce_change": self.planned_take - self.planned_build + self.planned_release,   # read by the green-field module
               "public_pool": self.pool / (self.pool + W),                               # public employees as a part of all working people
               "privatisation_door": self.door,
               "privatisation_rate": self.planned_take / W,
               "public_hiring_rate": self.planned_build / W,
               "public_release_rate": self.planned_release / W,
               "public_relief_part": self.relief_part,
               "privatised_part_of_top": min(1.0, self.taken / held) if held > 0 else 0.0,
               "privatisation_proceeds": self.proceeds,                                  # what the top 100 were asked to pay the government for the takeover
               "public_pay_tax": self.rate,
               "public_pay_part": self.pay_part,
               "services_bought": self.bought_part}
        return [Publish(key, float(value), self.name) for key, value in out.items()]

    def start(self, L):
        # The core records what each firm pays in tax for public employment in this component.
        L.add_component(TAX, self.name, kind="income", transfers=True)
        if self.go_on_buying:
            L.add_attribute(TAKEN, 0.0, 0.0, adds=True, owner=self.name)
            L.add_party(SERVICES, buys=True, orders=TAKEN)
        self.pool = self.start_part * L.shared["workforce"]                              # part 1
        return {c.key: c.value for c in self.readouts(L, float(takers(L).sum()))}

    def propose(self, L, rng):
        A = L.accounts
        W, g = L.shared["workforce"], L.shared["hiring_growth"]
        K = L.cap()
        weight = takers(L)
        employed, held = L.n.sum(), float(weight.sum())
        changes = []

        # Part 4: carry out the takeover planned and published last year.
        regular_avail = self.pool if self.privatise_relief else max(self.pool - self.relief, 0.0)
        take, built, released = min(self.planned_take, regular_avail), self.planned_build, self.planned_release
        if take > 0 and held > 0:
            share = take * weight / held                 # each firm's part of the takeover, in employees
            changes.append(Scale("employees", 1 + share / np.maximum(L.n, 1e-300), self.name))
            if self.go_on_buying:              # part 9: government agencies go on buying these services from the firms that took them
                taken = L.extra[TAKEN].copy()
                taken += share
                changes.append(SetAttribute(TAKEN, taken, self.name))
        else:
            take = 0.0
        # Part 4a: the price is a part of the capitalization that the takeover adds to the firms that take it over. Each
        # pays for what it takes over, and the government repays the holders of its debt with it in the same year.
        price = np.zeros(len(L))
        if take > 0 and held > 0:
            price = self.price_part * np.maximum(K, 0.0) * (take * weight / held) / np.maximum(L.n, 1e-300)
        self.proceeds = float(price.sum())
        if self.proceeds > 0:
            changes.append(Transfer(PRICE, payer=price, receiver=GOVERNMENT, source=self.name, price=True))
            changes += lend_to_government(PROCEEDS, -self.proceeds, L, GOVERNMENT, self.name)
        share = (self.relief / self.pool if self.pool > 0 else 0.0) if self.privatise_relief else 0.0
        if self.release > 0 or self.relief_lasts > 0:         # parts 1, 4, 6 and 6a: public jobs won in a slump do not grow with the working population
            if self.relief_lasts > 0 or not self.privatise_relief:
                regular = max(self.pool - self.relief, 0.0) * (1 + g) - take * (1 - share)
                self.relief = max(self.relief - take * share - released, 0.0) + built
                self.pool = max(regular, 0.0) + self.relief
            else:
                regular = (self.pool - self.relief) * (1 + g) - take * (1 - share)
                self.relief = max(self.relief - take * share - released, 0.0) + built
                self.pool = regular + self.relief
        else:                                                 # parts 1, 4 and 6
            self.pool = self.pool * (1 + g) - take + built
            self.relief = self.relief * (1 + g) - take * share + built
        taken_g = L.shared["workforce_growth"] if self.relief_lasts > 0 else g
        self.taken = max(self.taken * (1 + taken_g) + take, 0.0) if self.relief_lasts > 0 else self.taken * (1 + taken_g) + take
        if self.relief_lasts > 0:
            max_reg = max(1.25 * self.start_part * W - self.taken, 0.0)
            regular = min(max(self.pool - self.relief, 0.0), max_reg)
            self.pool = regular + self.relief

        # Part 2: how far the largest firms can take over public services.
        resistance = float(np.clip(A["resistance"], 0.0, 1.0))
        if self.in_breadth:
            concert = float(np.clip(A.get("in_concert", A["cohesion"]), 0.0, 1.0))
            reach_open = float(np.clip(A.get("pool_open", 1.0), 0.0, 1.0))
            roadblocks = float(np.clip(A.get("roadblocks", 0.0), 0.0, 1.0))
            si = float(np.clip(A.get("stagflation_intensity", 0.0), 0.0, 1.0))
            breadth_fit = max(0.0, 1.0 - self.depth_crowd * si)
            self.door = concert * reach_open * (1.0 - roadblocks) * breadth_fit * (1.0 - min(1.0, self.defend * resistance))
        else:
            cohesion = float(np.clip(A["cohesion"], 0.0, 1.0))
            self.door = cohesion * (1 - min(1.0, self.defend * resistance))

        # Part 3: the plan for next year's takeover.
        target_pool = self.pool if self.privatise_relief else max(self.pool - self.relief, 0.0)
        self.planned_take = float(min(self.absorb * self.door * target_pool, self.max_growth * held))

        # Part 6: the plan for next year's public hiring, from the people out of work.
        idle = W * (1 - self.floor) - employed - built - A.get("force_hires", 0.0)
        self.planned_build = float(self.build * resistance * max(idle, 0.0))

        # Part 6a: public jobs won in a slump shrink as firms hire again and turn over at `1 / relief_lasts`.
        jobless = W - employed - take + self.relief
        total_wf = W + self.pool
        jobless_measure = (jobless / total_wf if total_wf > 0 else 0.0) if self.relief_lasts > 0 else jobless
        left = self.relief - (self.planned_take * (self.relief / self.pool if self.pool > 0 else 0.0) if self.privatise_relief else 0.0)
        left = max(left, 0.0)
        cyc_release = 0.0
        if self.release > 0 and 0 < jobless_measure < self.last_jobless:
            cyc_release = float(left * (1 - (jobless_measure / self.last_jobless) ** self.release))
        exp_release = float(left / self.relief_lasts) if self.relief_lasts > 0 else 0.0
        self.planned_release = min(left, max(cyc_release, exp_release))
        self.last_jobless = float(jobless_measure)
        self.relief_part = float(self.relief / jobless) if jobless > 0 else 0.0

        # Part 8: the pay of public employees and the tax that pays it. A public employee is paid `public_pay` times the
        # average pay of firms' employees, and one in a public job won in a slump `relief_pay` times it. The rate on
        # earnings is charged on each firm's earnings before this tax, and the rate on wages on the pay of firms' employees
        # and of public employees (the part of it that this module published last year). The government pays the pay
        # to wage earners.
        wages = L.wage_bill()
        average = wages / L.n.sum() if self.on_average_pay and L.n.sum() > 0 else L.shared["wage"]
        if self.public_pay == self.relief_pay:
            pay = self.pool * average * self.public_pay
        else:
            pay = average * (self.public_pay * max(self.pool - self.relief, 0.0) + self.relief_pay * self.relief)
        self.pay_part = float(pay / wages) if wages > 0 and self.pay_taxed else 0.0
        taxed_pay = L.wages_taxed()
        # Government agencies go on buying the services that the top 100 took over, from the firms that run
        # them, at the wage of the employees who came with them: spending does not fall with privatisation.
        wage = L.shared["wage"]
        bought = self.taken * wage if self.go_on_buying else 0.0
        self.bought_part = float(bought / wages) if wages > 0 else 0.0
        base = np.maximum(L.earnings() - L.n * L.components[TAX], 0.0)
        # The rates are set in law in the first year with public pay, to cover that year's pay.
        # Owners lend the difference between the pay and the tax at those rates, or are repaid it.
        # Once in law, the rates change as the debt module orders after a surplus or a deficit.
        if self.in_law:
            self.rate *= L.accounts.get("tax_kept_earnings", 1.0)
            self.wage_rate *= L.accounts.get("tax_kept_wages", 1.0)
        if not self.in_law and pay > 0:
            self.rate, self.in_law = float(self._opening_tax_cover * pay / (self.wage_tax * taxed_pay + base.sum())), True
            self.wage_rate = self.rate * self.wage_tax
        if self.in_law:
            taxed = (self.rate * base.sum(), self.wage_rate * taxed_pay)
            tax = self.rate * (taxed_pay + base.sum()) if self.wage_rate == self.rate else sum(taxed)
            changes += [Transfer(TAX_EARNINGS, payer=self.rate * base, receiver=GOVERNMENT, source=self.name,
                                 tax_rate=self.rate),
                        Transfer(TAX_WAGES, payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name,
                                 amount=self.wage_rate * taxed_pay)]
            changes += lend_to_government(LENT, float(pay + bought - tax), L, GOVERNMENT, self.name, taxed,
                                          (base.sum(), taxed_pay))
            if pay > 0:
                changes.append(Transfer(PAY, payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=pay))
            if bought > 0:
                changes.append(Transfer(PURCHASES, payer=GOVERNMENT, receiver=SERVICES, source=self.name, amount=bought))
        return changes + self.readouts(L, held + take)
