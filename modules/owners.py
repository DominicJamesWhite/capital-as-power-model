"""Module 18: who owns the firms, and the pension and owners' funds.

THE RULE IN PLAIN WORDS

The model keeps a list of firms. Without this module the list says nothing about who owns
them. This module gives every firm one more number: the part of the firm that its own large
owners hold directly. Three kinds of fund hold the rest. A fund is a party that holds money and
shares. The module changes no price, earnings per employee, employment or capitalization. It
moves money into and out of the funds, and shares between the funds and the direct owners.

  1. The listed firms are the largest by capitalization: 1 firm in every 500, and never fewer
     than the top 100. Funds buy only listed firms. A new firm is held wholly by its owners.
  2. At the start each pension fund holds what US private plans of its kind held against the wage
     bill, in shares (directly and through mutual funds) and in the public debt, as they held it; it
     holds no money. Its part of the public debt comes out of what firms hold of it, so the debt keeps
     its size, and the public debt module pays it interest. Owners' funds hold the part of all
     firms' worth that US mutual funds held of all US corporate equities. Each fund's shares are the
     same part of every firm.
  3. Each year the direct owners of a listed firm offer for sale a fixed part of what they hold
     above a controlling block. They never sell the controlling block.
  4. Defined benefit pension funds. Wage earners and firms pay in a part of the wage bill. The
     fund pays each retired person a pension that is a part of the wage. Firms make up a
     shortfall as the US minimum funding rule asks: each year a seventh of what the fund lacks to
     cover the pensions it owes to people already retired. Firms pay their part in proportion to
     their wage bill times the part of US workers who have such a plan in establishments of their
     size, because defined benefit plans are sponsored mostly by large employers.
  5. Defined contribution accounts. Wage earners pay in a part of the wage bill while they work.
     The module keeps two pools: the accounts of people of working age and the accounts of
     retired people. Each year the part of the working pool that belongs to the people who retire
     (the ages module) moves to the retired pool. Both pools are drawn at the rate that US plans paid
     out against their holdings: retired people spend what they draw, and so do people of working
     age, who draw when they leave a job.
  6. Owners' funds, such as mutual funds, are owners' funds for accumulation. Each year owners pay
     in a part of what the fund holds, and take out another part; the two are set against each
     other, and only the difference is paid. It is a price: the money is no income, and owners do
     not spend it on goods.
  7. Every fund pays out first with the money it holds and what wage earners and firms pay in.
     Owners pay last in the year, out of the money they received in it for firms and shares they
     sold (core.py), so what they pay a fund is money it has the next year. A fund that lacks money
     pays out less this year and sells shares to the direct owners for the rest; owners who lack the
     money pay for those shares with other shares, which the fund holds the next year. When more comes in
     than goes out, it buys shares on offer from the direct owners. When more goes out, it sells
     shares to the direct owners. Each purchase and sale is paid as a sale in the core's record.
     Money that finds no shares stays with the fund, which does not spend it. A defined benefit
     fund that has sold all its shares and still cannot pay its pensions is made up by firms in
     the same year. The other funds then pay out less.
  8. Insiders (hype module) trade the shares of dominant capital with the owners' funds. Each
     year the module moves into direct holdings the part of the insiders' position, as the hype
     module last recorded it, that has not moved yet, within the controlling block and the whole
     firm. Insiders pay the owners' funds for what they buy, and the funds pay insiders for what
     they sell, out of the money each holds; what neither can pay waits.
  9. In a merger, the buyer's pattern of ownership covers the whole merged firm. The buyer pays
     for the bought firm (core.py). Each fund is paid for its part of the bought firm.
 10. The shares a pension fund holds give power to its managers, not to the wage earners whose pay
     it holds. The model does not build their voting. Pensions are deferred pay, held for use.
 11. The module traces each firm's capitalization and earnings to its direct owners or to the
     funds, and from there to two groups of households, the richest 1 per cent and everyone else.
 12. It publishes the readouts listed in `figures`, measured at the start of the year.

Ownership does not change what firms decide. This follows the literature (see chapter 13
below). The money in and out of the funds does change what is bought: what wage earners pay into
pensions they do not spend until it comes back to retired people.

THE FIGURES

The rates are for the United States. Each is a setting. The pension figures are for private plans:
firms in the model are private employers. Public employees (privatisation module) are paid by the
government, and their pensions belong with the government; the model does not keep them.

The private plans' flows are from the Department of Labor, Private Pension Plan Bulletin, Abstract of
2022 Form 5500 Annual Reports (September 2024), Table A1 (all plans) and Table C8 (plans with 100 or
more participants). The private wage bill of 2022 is BEA wages and salaries per full-time employee of
private industries ($77,540, table 6.6) times the employed labour force (BLS) times the private part of
payroll employment (0.849, BLS, 2018): $10.4 trillion.

  - `db_in`, 0.0077: what private defined benefit plans took in, $80.1 billion, against the wage bill.
  - `db_firms_part`, 0.970: the part of it that employers paid, $69.2 billion of $71.3 billion in plans
    with 100 or more participants.
  - `db_pension`, 0.0645: the pension for each retired person, as a part of the wage. Private defined
    benefit plans paid $287.4 billion in 2022, against 57.5 million people of 65 and over (Census) and
    the wage of a full-time employee of private industries.
  - `db_access`, 0.06, 0.13 and 0.36: the parts of private workers who had a defined benefit plan in
    establishments of under 100, 100 to 499, and 500 or more workers (BLS, Employee Benefits in the United
    States, March 2025). The model counts firms, not establishments.
  - `db_years`, 7: the years over which firms make up a shortfall. The Pension Protection Act of 2006 has
    a plan's sponsor pay off a funding shortfall over seven years. The shortfall here is what the fund
    lacks to pay the pensions of people already retired, valued at the normal rate of return and the
    death rate of retired people; the rights of people still at work are left out.
  - `dc_in`, 0.0613: what private defined contribution plans took in from employers and participants,
    against the wage bill. All plans took in $710.9 billion in 2022, of which rollovers from other plans
    were about a tenth (Table C8: $558.7 billion of $621.4 billion in large plans came from employers,
    participants and gifts in kind). Rollovers move money between accounts and are left out.
  - `dc_draw`, 0.0886: what private defined contribution plans paid out, $716.0 billion, against their
    holdings of $8.08 trillion. It counts benefits paid to people who left a job or retired, including
    money rolled over into individual retirement accounts, which the model treats as spent. Individual
    retirement accounts are not in the model.
  - `dc_start_retired`: the part of the accounts that belongs to retired people at the start. No
    source was found. It is set to retired people's part of all people of 20 and over at the start.
  - `start_db`, 0.280, and `start_dc`, 0.776: what private defined benefit and defined contribution plans
    held at the end of 2022 ($2.92 trillion and $8.08 trillion), against the wage bill.
  - `db_shares`, 0.352, and `dc_shares`, 0.770: the parts of those holdings in corporate equities and
    mutual fund shares at the end of 2019 (Federal Reserve, Financial Accounts of the United States,
    release of 11 September 2026, tables L.118.b and L.118.c: 0.253 and 0.099 of private defined benefit
    plans' assets, and 0.243 and 0.527 of private defined contribution plans').
  - `db_bonds`, 0.111, and `dc_bonds`, 0.036: the parts in Treasury and agency securities (the same
    tables: 0.074 and 0.037, and 0.024 and 0.013). These start as holdings of the public debt. Corporate
    bonds (0.186 and 0.026) and other assets have no counterpart that a fund could hold in the model,
    and are left out.
  - `of_in`, 0.265, and `of_out`, 0.261: what owners pay into owners' funds and take out of them in a
    year, each as a part of what the funds held at the end of the year before. They are new sales
    and regular redemptions of US long-term mutual funds against total net assets, averaged over
    2010 to 2019 (Investment Company Institute, 2026 Fact Book, data tables 17, 22 and 24). The net
    flow over those years was 0.3 per cent of holdings a year; in a run it is a result.
  - `start_of`, 0.128: what mutual funds held of all US corporate equities in the second quarter of
    2025 (0.167, Financial Accounts, table L.224), less the mutual fund shares that private defined
    contribution plans held ($3.85 trillion of $98.2 trillion at the end of 2022), which are counted
    with those plans.

The flows in and out are results to set against the data. In 2022 private defined benefit plans paid
out $207 billion more than they took in, and defined contribution plans about $5 billion more. The share
of firms' worth held through funds is also a result: pension funds and mutual funds held 0.26 of US
corporate equities at the end of 2024 and 0.39 at the end of 2010 (Financial Accounts, table L.224).

WHAT IT IS BASED ON

  - Capital as Power, chapter 12, "The absentee ownership of power". "Modern capitalists have
    become investors of 'funds', absentee owners of pecuniary wealth with no direct
    industrial dealings." "Currently, roughly half of all capitalist assets are owned
    indirectly through institutional investors such as pension and mutual funds, hedge and
    sovereign funds, insurance companies, banks and corporations. The ultimate owners of
    these assets, whether big or small, exercise little voice in the management of the
    underlying production processes. For the most part, they merely buy and sell shares of
    these assets and collect the flow of dividends. Often, their diversification is so
    extensive that they don't know exactly what they own." The chapter adds that "many of
    the largest direct investors" are "equally removed from any industrial dealings" and
    spend their energies on "cutting and pasting assets through endless deals of divestment
    and merger". Parts 1 to 7 are based on this passage. Its "roughly half" is the figure to
    compare with the readout owners_indirect.
  - Chapter 14, "The universe of owners". There are "two types of assets: those that are held
    for use and those that are held for accumulation. The vast majority of owners hold the
    first type", which includes "primarily savings and pensions". "The aggregate magnitude of
    these assets could be substantial, but their individual size tends to be small. Most
    importantly, these assets give their owners little or no control over other people."
    "A small minority of owners holds the second type of assets", which "give their owners
    direct and indirect control over other people". The same section says: "we focus not on
    individual owners, but on groups of owners". The pension funds of parts 4 and 5, held for
    use, the owners' funds of part 6, held for accumulation, and the two groups of households in
    part 11 are based on this.
  - Chapter 13, "Owners and technocrats". "The separation of ownership from control was never
    much more than a 'pseudofact'." "It is not the engineers and bureaucrats, but the
    capitalists who are in the driver seat." "And whether the capitalists are absent or
    present, the logic of their mega-machine seems to enforce this accumulation on society
    with increasing mechanical exactitude." The controlling block in part 3 is based on the
    first two sentences. The third is why ownership does not change what firms do.
  - Chapter 13, "Sovereign owners?". By setting up sovereign wealth funds "governments are
    further integrating, if not locking themselves, into the larger architecture of
    capitalist power". The module treats government funds like other funds.
  - Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013), Table 2. The richest
    1 per cent of US households held 61.5 per cent of corporate stocks in 1922, 76 per cent
    in 1953 and 51.3 per cent in 2010. They held 8 per cent of pension assets in 1922 and
    15.3 per cent in 2010. Hager uses the richest 1 per cent to represent the owning class.
  - Sandy Brian Hager, "Corporate Ownership of the Public Debt" (2015). "Pensions funds, for
    their part, are indeed widely owned, with the top percentile of US households owning only
    15 percent of their total assets in 2010 (up from eight percent in 1983). The ownership of
    mutual funds, however, is heavily concentrated, with the top percentile owning 47 percent
    of their total assets in 2010 (up from 40 percent in 1983)."
  - Joseph Baines and Sandy Brian Hager, "From Passive Owners to Planet Savers? Asset
    Managers, Carbon Majors and the Limits of Sustainable Finance" (2022).
    "The Big
    Three own more than 20 percent of shares in the average S&P 500 company". "With dispersed
    shareholding, effective control can be exercised with stakes as low as five percent", and
    Maurice Zeitlin showed "that control can be exercised effectively with as little as five
    to 10 percent ownership stakes". Index funds "have a reputation for passively following
    broad market indices". The paper finds that the three largest managers "much more often
    than not oppose rather than support" shareholder resolutions on the environment. Two
    rules are based on this paper: the controlling block of 10 per cent in parts 3 and 8,
    and buying in proportion to what is on offer among the largest firms.

RULES MADE FOR THIS MODEL

The literature says who the owners are and how much they hold at certain dates. It gives no rule
for how ownership passes from direct owners to funds. These are this model's own choices, with no
source:
  - 1 firm in 500 is listed, and funds hold only listed firms
  - direct owners offer 5 per cent a year of what they hold above the block
  - funds pay and are paid the worth of the shares, with no premium
  - each fund's part of every listed firm is the same: the funds' holdings are one mix
  - a fund buys only with money it held at the start of the year or that wage earners and owners
    paid in during it, because what firms pay may fall short
  - the start part of the defined contribution accounts held by retired people
  - each fund's shares are the same part of every firm
  - insiders trade with the owners' funds only

WHAT IS MISSING

  - Each kind of fund is one total, so the module cannot show 3 managers holding a fifth of every
    large firm, and it builds no voting by fund managers.
  - Funds receive no part of what firms pay out on the shares they hold.
  - The pensions of public employees and individual retirement accounts are left out.
  - People of working age who take money out of their accounts early are left out.
  - Banks, insurance companies and corporations that hold other corporations are left out, and so
    are exchange-traded funds.
  - The module does not trace who owns the corporate debt or the government's debt.
  - The richest 1 per cent also receive salaries, and the module counts those as wages.
"""
import numpy as np
from core import Scale, SetAttribute, Publish, Transfer, top_positions, WAGE_EARNERS, OWNERS, RETIRED, HELD
from modules.greenfield import census_new_firms

ATTRIBUTE = "held_directly"     # the part of a firm that its own large owners hold directly
INSIDER = "held directly by insiders"   # the part of a firm that insiders' trades have moved into direct holdings
DB = "defined benefit pension funds"    # parties that hold money and shares
DC = "defined contribution accounts"
OF = "owners' funds"
FUNDS = (DB, DC, OF)
INSIDERS = "insiders"           # the party of the hype module
BOOK = "hype_insider_book"      # the hype module's record: one plus the part of a firm that insiders hold beyond their usual part
FIRMS_PAY = "pension contributions by firms"   # the component that records what firms pay into defined benefit funds


class Owners:
    name = "owners"
    reads = ()
    supplies = ("owners_indirect", "owners_indirect_top", "owners_wide", "owners_income_direct",
                "owners_income_wage_funds", "owners_income_profit_funds", "owners_top_percent_cap",
                "owners_top_percent_income", "owners_reach", "owners_placed", "owners_fund_money",
                "owners_pension_net", "owners_funds_net", "owners_pension_in", "owners_pension_out",
                "owners_insider_shift", "owners_db_funded", "owners_given_back")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "owners_indirect": ("Held through funds", "share", "Part of all capitalization held through funds."),
        'owners_indirect_top': ('Top 100 held through funds', 'share', "Part of the top 100's capitalization held through funds."),
        "owners_wide": ("Fund holdings of pension funds", "share", "Part of the funds' shares held by pension funds and accounts."),
        "owners_income_direct": ("Earnings to direct owners", "share", "Part of all capitalist earnings that goes to direct owners."),
        "owners_income_wage_funds": ("Earnings to pension funds", "share", "Part of all capitalist earnings that goes to pension funds and accounts."),
        "owners_income_profit_funds": ("Earnings to owners' funds", "share", "Part of all capitalist earnings that goes to owners' funds."),
        "owners_top_percent_cap": ("Capitalization owned by the richest 1%", "share", "Part of all capitalization that the richest 1% own in the end."),
        "owners_top_percent_income": ("Income to the richest 1% as owners", "share", "Part of all income that reaches the richest 1% as owners."),
        "owners_reach": ("Employees in fund-controlled firms", "share", "Part of all employees in firms where funds together hold a controlling block."),
        'owners_placed': ('Fund money placed', 'share', "Part of what the funds could buy with that found shares on offer."),
        'owners_fund_money': ('Money held by funds', 'share', "Money that the funds hold, as a part of all capitalization."),
        "owners_pension_net": ("Net flow into pension funds", "share", "What wage earners and firms pay into pension funds and accounts, less what they pay retired people, as a part of all income."),
        "owners_funds_net": ("Net flow into owners' funds", "share", "What owners pay into owners' funds less what they take out, as a part of all income."),
        "owners_pension_in": ("Paid into pension funds", "share", "As a part of all income."),
        "owners_pension_out": ("Paid out by pension funds", "share", "As a part of all income."),
        "owners_insider_shift": ("Moved into direct holdings by insiders", "share", "Running sum of the yearly parts of all capitalization that insiders' trades moved from the owners' funds into direct holdings."),
        "owners_db_funded": ("Defined benefit funding", "times", "What defined benefit funds hold against the pensions they owe to people already retired."),
    }

    def __init__(self, listed_one_in=500, sell_rate=0.05, control_block=0.10, db_in=0.0077, db_firms_part=0.970,
                 db_pension=0.0645, db_years=7.0, dc_in=0.0613, dc_draw=0.0886, dc_start_retired=None, of_in=0.265,
                 of_out=0.261, start_db=0.280, db_shares=0.352, db_bonds=0.111, start_dc=0.776, dc_shares=0.770,
                 dc_bonds=0.036, start_of=0.128,
                 db_access=(0.06, 0.13, 0.36), rich_direct=0.513, rich_wage_funds=0.153, rich_profit_funds=0.47, top=100):
        self.db_access = db_access           # part of private workers with a defined benefit plan in establishments of under 100, 100 to 499 and 500 or more workers (BLS, March 2025)
        self.census_per_firm = census_new_firms()[2]   # employees of the average US firm, 1978 to 2023 (Census), as the green-field module uses it
        self.listed_one_in = listed_one_in   # 1 firm in this many is listed and can be held by funds (never fewer than the top 100)
        self.sell_rate = sell_rate           # part of their holding above the controlling block that direct owners of a listed firm offer each year
        self.control_block = control_block   # the block that direct owners never sell; 10 per cent is the upper figure Baines and Hager report from Zeitlin
        self.db_in = db_in                   # what defined benefit funds take in, as a part of the wage bill (private plans, Form 5500, 2022)
        self.db_firms_part = db_firms_part   # the part of it that employers pay (private plans, Form 5500, 2022)
        self.db_pension = db_pension         # the pension for each retired person, as a part of the wage (private plans, Form 5500, 2022)
        self.db_years = db_years             # years over which firms make up a shortfall (Pension Protection Act of 2006)
        self.dc_in = dc_in                   # what wage earners pay into accounts, as a part of the wage bill (private plans, Form 5500, 2022)
        self.dc_draw = dc_draw               # part of both pools drawn in a year: what private plans paid out against their holdings (Form 5500, 2022)
        self.dc_start_retired = dc_start_retired   # part of the accounts held by retired people at the start (no source; None: their part of all people)
        self.of_in = of_in                   # what owners pay into owners' funds, as a part of their holdings (ICI, 2010 to 2019)
        self.of_out = of_out                 # what owners take out, as a part of their holdings (ICI, 2010 to 2019)
        # what each pension fund holds at the start, as a part of the wage bill (Form 5500, 2022): the part of it in shares,
        # directly or through mutual funds, and the part in US government and agency debt (Financial Accounts, 2019). The
        # rest, mostly corporate bonds, has no counterpart in the model and is left out. Funds start with no money.
        self.start_wage_shares = {DB: start_db * db_shares, DC: start_dc * dc_shares}
        self.start_wage_bonds = {DB: start_db * db_bonds, DC: start_dc * dc_bonds}
        self.start_parts = {DB: 0.0, DC: 0.0, OF: start_of}
        self.rich_direct = rich_direct              # part of directly held shares that the richest 1 per cent own (Hager 2013, Table 2, corporate stocks, 2010); holding it fixed is this model's own choice
        self.rich_wage_funds = rich_wage_funds      # part of pension assets that the richest 1 per cent own (Hager 2013, Table 2, 2010)
        self.rich_profit_funds = rich_profit_funds  # part of mutual fund assets that the richest 1 per cent own (Hager 2015, for 2010)
        self.top = top
        self.mix = {f: 0.0 for f in FUNDS}   # each fund's part of the shares that funds hold
        self.dc_retired = 0.0                # the part of the accounts that belongs to retired people
        self.shift = 0.0                     # running sum of what insiders' trades moved into direct holdings
        self.expected = None                 # the money each fund would hold now from its own payments of last year

    def listed(self, L, K):
        return top_positions(K, np.arange(len(L)), max(self.top, len(L) // self.listed_one_in))

    def measure(self, L):
        """The readouts, from the list of firms as it stands."""
        K, E, n, d = L.cap(), L.earnings(), L.n, L.extra[ATTRIBUTE]
        top = top_positions(K, np.arange(len(L)), self.top)
        through = 1.0 - d                                    # part of each firm held through funds
        wide = self.mix[DB] + self.mix[DC]
        rich = d * self.rich_direct + through * (wide * self.rich_wage_funds + self.mix[OF] * self.rich_profit_funds)
        income = E.sum() + L.wage_bill()
        e_through = float((through * E).sum() / E.sum())
        return {"owners_indirect": float((through * K).sum() / K.sum()),
                "owners_indirect_top": float((through[top] * K[top]).sum() / K[top].sum()),
                "owners_wide": float(wide),
                "owners_income_direct": 1.0 - e_through,
                "owners_income_wage_funds": e_through * wide,
                "owners_income_profit_funds": e_through * self.mix[OF],
                "owners_top_percent_cap": float((rich * K).sum() / K.sum()),
                "owners_top_percent_income": float((rich * E).sum() / income),
                "owners_reach": float(n[through >= self.control_block - 1e-12].sum() / n.sum())}

    def start(self, L):
        K = L.cap()
        # part 2: the funds' holdings at the start, the same part of every firm, and the pension funds' money
        bill = L.wage_bill()
        for f, v in self.start_wage_shares.items():
            self.start_parts[f] = v * bill / K.sum() if K.sum() > 0 else 0.0
        d = np.full(len(L), 1.0 - sum(self.start_parts.values()))
        L.add_attribute(ATTRIBUTE, d, 1.0)       # a new firm is wholly held by its own owners
        L.add_attribute(INSIDER, 0.0, 0.0, owner=self.name)
        total = sum(self.start_parts.values())
        self.mix = {f: (v / total if total > 0 else 0.0) for f, v in self.start_parts.items()}
        for party in FUNDS:
            L.add_party(party, holds=True)
        # the pension funds' part of the public debt: the core takes it from what firms hold, so the debt keeps its size
        if HELD in L.extra and L.extra[HELD].sum() > 0:
            L.hand_public_debt({f: v * bill / float(L.extra[HELD].sum()) for f, v in self.start_wage_bonds.items()})
        L.add_stakes(self.name, self.stakes)
        L.add_component(FIRMS_PAY, self.name, kind="income", transfers=True)
        R, W = float(L.accounts.get("retired", 0.0)), L.shared["workforce"]
        self.dc_retired = R / (R + W) if self.dc_start_retired is None else self.dc_start_retired
        out = self.measure(L)
        out.update(owners_placed=0.0, owners_fund_money=0.0, owners_pension_net=0.0, owners_funds_net=0.0,
                   owners_pension_in=0.0, owners_pension_out=0.0, owners_insider_shift=0.0, owners_db_funded=1.0,
                   owners_given_back=0.0)
        return out

    def stakes(self, L):
        """The part of each firm that each fund holds, for the core to pay them when a firm is sold."""
        through = np.clip(1.0 - L.extra[ATTRIBUTE], 0.0, 1.0)
        return {f: through * self.mix[f] for f in FUNDS}

    def propose(self, L, rng):
        A = L.accounts
        K, E, d = L.cap(), L.earnings(), L.extra[ATTRIBUTE]
        count, wage = len(L), L.shared["wage"]
        bill = L.wage_bill()
        by_firm = L.n * wage * (L.own_pay() if L.pays_own() else 1.0)    # each firm's wage bill
        # the firms that sponsor defined benefit plans: each firm's wage bill times the part of US workers with such a
        # plan in establishments of its size, its employees counted as the green-field module counts Census employees
        census = L.n / (L.shared["workforce"] / max(len(L), 1) / self.census_per_firm)
        sponsors = by_firm * np.where(census >= 500, self.db_access[2], np.where(census >= 100, self.db_access[1], self.db_access[0]))
        out = self.measure(L)
        income = float(E.sum() + bill)
        R = float(A.get("retired", 0.0))
        # shares that owners gave a fund last year in place of the money they lacked: the fund holds them now
        back = {f: 0.0 for f in FUNDS}
        for e in A.get("exchanges", []):
            if e["payer"] == OWNERS and e["receiver"] in back:
                back[e["receiver"]] += float(e["value"])
        d = d.copy()
        given = 0.0
        if sum(back.values()) > 0:
            listed_now = self.listed(L, K)
            room = float((np.maximum(d[listed_now] - self.control_block, 0.0) * K[listed_now]).sum())
            given = min(sum(back.values()), room)
            if room > 0:
                d[listed_now] -= np.maximum(d[listed_now] - self.control_block, 0.0) * (given / room)
        through = 1.0 - d
        held = float((through * K).sum())
        old = {f: self.mix[f] * float(((1.0 - L.extra[ATTRIBUTE]) * K).sum()) for f in FUNDS}
        total_back = sum(back.values())
        shares = {f: old[f] + (held - sum(old.values())) * (back[f] / total_back if total_back > 0 else 0.0) for f in FUNDS}
        cash = {f: max(float(L.holds.get(f, 0.0)), 0.0) for f in FUNDS}
        bonds = {f: max(float(L.public_debt_of_parties.get(f, 0.0)), 0.0) for f in FUNDS}
        value = {f: shares[f] + cash[f] + bonds[f] for f in FUNDS}
        pays, firm_pay = [], 0.0

        # part 4: defined benefit funds
        in_wages = self.db_in * bill * (1.0 - self.db_firms_part)
        in_firms = self.db_in * bill * self.db_firms_part
        pension = self.db_pension * wage * R
        years = 1.0 / (float(A.get("retired_death", 0.0424)) + L.shared["nrr"])   # what a pension of 1 a year is worth
        owed = pension * years
        funding = max(owed - value[DB], 0.0) / self.db_years
        # part 5: defined contribution accounts; those who retire take their part of the working pool with them. Both
        # pools are drawn at the measured rate: retired people draw from theirs, and people of working age from theirs.
        dc_in = self.dc_in * bill
        retired_pool = self.dc_retired * value[DC]
        retired_pool += (value[DC] - retired_pool) * float(A.get("retiring_part", 0.0))
        draw = self.dc_draw * value[DC]
        # part 6: owners' funds. What owners pay in and take out in a year is set against each other: the fund is paid the
        # difference, or pays it.
        of_in, of_out = self.of_in * value[OF], self.of_out * value[OF]
        of_net = of_in - of_out

        # part 7: each fund pays out with the money it holds and what wage earners pay in. Owners pay last in the year
        # (core.py), so what they pay a fund is money it has the next year.
        certain = {DB: in_wages, DC: dc_in, OF: 0.0}
        paid_out = {DB: pension, DC: draw, OF: max(-of_net, 0.0)}
        sell, spare = {}, {}
        for f in FUNDS:
            need = paid_out[f] - cash[f] - certain[f]
            sell[f] = 0.0
            if need > 0 and f == DB:
                firm_pay += need                   # firms make up what the fund cannot pay this year
            elif need > 0:
                paid_out[f] -= need                # the other funds pay out less this year, and sell shares to the
                sell[f] = min(need, shares[f])     # direct owners for money they will have next year
            # What came in beyond what went out buys shares: this year's payments in, less what the fund pays out, and
            # what came in last year beyond the fund's own plan (what firms paid, and its part of firms that were sold).
            extra = max(cash[f] - self.expected[f], 0.0) if self.expected else 0.0
            spare[f] = max(min(-need, certain[f] - paid_out[f] + extra), 0.0)
        # the direct owners buy what the funds sell, in proportion to what the funds hold of each firm
        sold = sum(sell.values())
        d1 = d.copy()
        if sold > 0 and held > 0:
            d1 = d1 + through * (sold / held)

        # part 8: insiders' trades with the owners' funds (hype module). The owners' funds pay insiders out of what they
        # have to spare this year, before they buy shares on offer, and what insiders pay them adds to it.
        trade = np.zeros(count)
        net = 0.0                            # what insiders pay the owners' funds, net
        if BOOK in L.extra and INSIDERS in L.holds:
            position = L.extra[BOOK] - 1.0
            current = L.extra[INSIDER]
            low = np.minimum(d1, self.control_block)
            trade = np.where(d1 > 0, np.clip(position - current, low - d1, 1.0 - d1), 0.0)
            buy = float((np.maximum(trade, 0.0) * K).sum())
            sell_i = float((np.maximum(-trade, 0.0) * K).sum())
            money = max(float(L.holds[INSIDERS]), 0.0)
            of_shares = shares[OF] - sell[OF]
            if buy - sell_i > min(money, of_shares):          # insiders pay out of their money, for shares the funds hold
                limit = sell_i + min(money, of_shares)
                trade = np.where(trade > 0, trade * (limit / buy if buy > 0 else 0.0), trade)
                buy = limit
            elif sell_i - buy > spare[OF]:                    # the funds pay out of what they have to spare
                limit = buy + spare[OF]
                trade = np.where(trade < 0, trade * (limit / sell_i if sell_i > 0 else 0.0), trade)
                sell_i = limit
            net = buy - sell_i
            if net > 0:
                pays.append(Transfer("shares bought by insiders", payer=INSIDERS, receiver=OF, source=self.name,
                                     amount=float(net), sale=True))
            elif net < 0:
                pays.append(Transfer("shares sold by insiders", payer=OF, receiver=INSIDERS, source=self.name,
                                     amount=float(-net), sale=True))
            self.shift += float((trade * K).sum() / K.sum())
            shares[OF] -= net
            spare[OF] = max(spare[OF] + net, 0.0) if net > 0 else spare[OF] + net
        d1 = d1 + trade

        # buying: shares on offer, with what each fund has to spare
        listed = self.listed(L, K)
        offer = np.zeros(count)
        offer[listed] = self.sell_rate * np.maximum(d1[listed] - self.control_block, 0.0) * K[listed]
        offered, wanted = float(offer.sum()), sum(max(v, 0.0) for v in spare.values())
        took = min(1.0, wanted / offered) if offered > 0 else 0.0
        bought_firm = offer * took
        bought = {f: (float(bought_firm.sum()) * max(spare[f], 0.0) / wanted if wanted > 0 else 0.0) for f in FUNDS}
        out["owners_placed"] = float(bought_firm.sum() / wanted) if wanted > 0 else 0.0
        trade = d1 + 0.0 - d - (through * (sold / held) if sold > 0 and held > 0 else 0.0)   # insiders' part alone, for the record
        d1 = d1 - np.where(K > 0, bought_firm / np.where(K > 0, K, 1.0), 0.0)
        d_new = d1

        # the payments
        if in_wages > 0:
            pays.append(Transfer("paid into defined benefit funds by wage earners", payer=WAGE_EARNERS, receiver=DB,
                                 source=self.name, amount=float(in_wages)))
        firms = in_firms + funding + firm_pay
        if firms > 0 and (sponsors.sum() > 0 or by_firm.sum() > 0):
            weight = sponsors if sponsors.sum() > 0 else by_firm
            pays.append(Transfer("paid into defined benefit funds by firms", payer=firms * weight / weight.sum(),
                                 receiver=DB, source=self.name))
        if dc_in > 0:
            pays.append(Transfer("paid into defined contribution accounts", payer=WAGE_EARNERS, receiver=DC,
                                 source=self.name, amount=float(dc_in)))
        if of_net > 0:
            pays.append(Transfer("paid into owners' funds", payer=OWNERS, receiver=OF, source=self.name,
                                 amount=float(of_net), sale=True, if_short="less"))     # owners who lack the money put in less
        retired_part = retired_pool / value[DC] if value[DC] > 0 else 0.0
        for f, label, who, part in ((DB, "pensions paid", RETIRED, 1.0),
                                    (DC, "drawn from defined contribution accounts by retired people", RETIRED, retired_part),
                                    (DC, "drawn from defined contribution accounts at working age", WAGE_EARNERS, 1.0 - retired_part)):
            if paid_out[f] * part > 0:
                pays.append(Transfer(label, payer=f, receiver=who, source=self.name, amount=float(paid_out[f] * part)))
        if paid_out[OF] > 0:
            pays.append(Transfer("taken out of owners' funds", payer=OF, receiver=OWNERS, source=self.name,
                                 amount=float(paid_out[OF]), sale=True))
        for f in FUNDS:
            if bought[f] > 0:
                pays.append(Transfer("shares bought by funds", payer=f, receiver=OWNERS, source=self.name,
                                     amount=float(bought[f]), sale=True))
            if sell[f] > 0:
                pays.append(Transfer("shares sold by funds", payer=OWNERS, receiver=f, source=self.name,
                                     amount=float(sell[f]), sale=True))

        # the money each fund will hold from this year's own plan, to find next year what came in beyond it
        self.expected = {f: cash[f] + certain[f] - paid_out[f] - bought[f] for f in FUNDS}
        self.expected[DB] += in_firms + funding + firm_pay
        self.expected[OF] += net
        # the funds' holdings after the year's moves: the mix, and the retired part of the accounts
        for f in FUNDS:
            shares[f] += bought[f] - sell[f]
        total = sum(max(v, 0.0) for v in shares.values())
        if total > 0:
            self.mix = {f: max(shares[f], 0.0) / total for f in FUNDS}
        dc_after = value[DC] + dc_in - paid_out[DC]
        self.dc_retired = float(np.clip((retired_pool - paid_out[DC] * retired_part) / dc_after, 0.0, 1.0)) if dc_after > 0 else 0.0

        pension_in = in_wages + in_firms + funding + firm_pay + dc_in
        pension_out = paid_out[DB] + paid_out[DC]
        out.update(owners_fund_money=float(sum(cash.values()) / K.sum()),
                   owners_pension_in=pension_in / income, owners_pension_out=pension_out / income,
                   owners_pension_net=(pension_in - pension_out) / income,
                   owners_funds_net=(max(of_net, 0.0) - paid_out[OF]) / income,
                   owners_insider_shift=self.shift, owners_db_funded=value[DB] / owed if owed > 0 else 1.0,
                   owners_given_back=float(given))
        changes = [Publish(key, value_, self.name) for key, value_ in out.items()] + pays
        changes.append(SetAttribute(INSIDER, L.extra[INSIDER] + trade, self.name))
        d0 = L.extra[ATTRIBUTE]
        if (d_new != d0).any():
            changes.append(Scale(ATTRIBUTE, np.where(d0 > 0, d_new / np.where(d0 > 0, d0, 1.0), 1.0), self.name))
        return changes
