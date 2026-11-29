"""Module 18: who owns the firms.

THE RULE IN PLAIN WORDS

The model keeps a list of firms. Without this module the list says nothing about who owns
them. This module gives every firm one more number: the part of the firm that its own large
owners hold directly. Institutional investors hold the rest. These are funds that hold many
firms at once. The module changes no price, earnings, employment or capitalization. It
moves money: into the funds, and from the funds to the owners who sell them shares.

  1. At the start, each firm's own owners hold all of it directly. A new firm starts the
     same way.
  2. The listed firms are the largest by capitalization: 1 firm in every 500, and never
     fewer than the top 100. Institutional investors can buy only listed firms.
  3. Each year the direct owners of a listed firm offer for sale a fixed part of what they
     hold above a controlling block. They never sell the controlling block.
  4. Two kinds of institutional investor are paid money each year:
       - wage earners pay a fixed part of the wage bill out of their wages into funds fed
         from wages, which represent pension funds
       - owners pay a fixed part of all earnings into funds fed from capitalist earnings,
         which represent mutual funds, hedge funds and similar funds. They pay it out of
         what firms pay out to them, so they lay out that much less on goods (sales module).
     Each kind is a party that holds money. The two kinds buy the shares on offer in
     proportion to the money each was paid in the year, and pay the direct owners the worth
     of the shares they buy. These are sales in the core's record. If the money is less than
     the value of the shares on offer, only that much is sold. Money that finds no shares
     stays with the fund. A fund keeps it and does not spend it on goods. The hype module
     pays for the shares that insiders trade with the funds out of this money.
  5. In a merger, the buyer's pattern of ownership covers the whole merged firm. The buyer
     pays for the bought firm (core.py, the part of the code that keeps the list of firms and
     does the bookkeeping). The funds are paid for their part of it, split between the two
     kinds by their parts of all fund holdings, and its direct owners for the rest.
  6. The module traces each firm's capitalization and earnings from the firm to its direct
     owners or to one of the two kinds of fund, and from there to two groups of households:
     the richest 1 per cent, which represents the small minority that holds assets for
     accumulation, and everyone else. Three settings from Sandy Brian Hager's tables give
     the part of each kind of holding that the richest 1 per cent own: directly held
     shares, pension funds and mutual funds.
  7. The module publishes these readouts every year, measured at the start of the year:
       owners_indirect            part of all capitalization held through institutional investors
       owners_indirect_top        the same part for the top 100 firms
       owners_wide                part of the institutional holdings that is in funds fed from wages
       owners_income_direct       part of all capitalist earnings that goes to direct owners
       owners_income_wage_funds   part that goes to funds fed from wages
       owners_income_profit_funds part that goes to funds fed from capitalist earnings
       owners_top_percent_cap     part of all capitalization that the richest 1 per cent own in the end
       owners_top_percent_income  part of all income (wages and earnings) that reaches the richest 1 per cent as owners
       owners_reach               part of all employees who work in firms where the institutional
                                  investors together hold at least a controlling block
       owners_placed              part of the funds' new money that found shares to buy
       owners_fund_money          the money the two kinds of fund hold, as a part of all capitalization

No other module reads these numbers. Ownership is reported and does not change what firms do.
This follows the literature (see chapter 13 below). The money paid into funds does change what
is bought, because wage earners and owners do not spend it on goods.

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
    and merger". Parts 1 to 4 are based on this passage. Its "roughly half" is the figure to
    compare with the readout owners_indirect.
  - Chapter 14, "The universe of owners". There are "two types of assets: those that are held
    for use and those that are held for accumulation. The vast majority of owners hold the
    first type", which includes "primarily savings and pensions". "The aggregate magnitude of
    these assets could be substantial, but their individual size tends to be small. Most
    importantly, these assets give their owners little or no control over other people."
    "A small minority of owners holds the second type of assets", which "give their owners
    direct and indirect control over other people". The same section says: "we focus not on
    individual owners, but on groups of owners". The two kinds of fund in part 4 and the two
    groups of households in part 6 are based on this.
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
    rules are based on this paper: the controlling block of 10 per cent in parts 3 and 7,
    and buying in proportion to what is on offer among the largest firms.

RULES MADE FOR THIS MODEL

The literature says who the owners are and how much they hold at certain dates. It gives no
rule for how ownership passes from direct owners to institutional investors, so parts 2, 3
and 4 are rules made for this model. Four numbers come from the literature: the controlling
block of 10 per cent, and the three parts held by the richest 1 per cent (51.3, 15.3 and 47
per cent in 2010). Hager shows that those three parts moved, so holding them fixed for the
whole run is this model's own choice. These numbers have no source:
  - 1 firm in 500 is listed
  - direct owners offer 5 per cent a year
  - wage earners pay 3 per cent of the wage bill into funds
  - owners pay 20 per cent of earnings into funds
That funds pay the worth of the shares, with no premium, is this model's own choice. In part 5
the core books every merger as a purchase for money and none as an exchange of shares.

WHAT IS MISSING

  - The institutional investors are two running totals, not separate funds, so the module
    cannot show 3 managers holding a fifth of every large firm.
  - Funds never sell, and pension funds pay nothing out to pensioners. They receive no
    part of what firms pay out on the shares they hold.
  - Money that finds no shares stays with the fund and is never spent. In the literature,
    money that chases shares raises their prices, which is hype. This module does not
    move hype.
  - Banks, insurance companies and corporations that hold other corporations are treated
    like other funds.
  - The module does not trace who owns the corporate debt or the government's debt of
    module 2.
  - The richest 1 per cent also receive salaries, and the module counts those as wages.
  - Jongchul Kim's paper on money market funds ("Propertization", 2018) gives nothing the
    list of firms could hold.
"""
import numpy as np
from core import Scale, Publish, Transfer, top_positions, WAGE_EARNERS, OWNERS

ATTRIBUTE = "held_directly"     # the part of a firm that its own large owners hold directly
PENSION = "funds fed from wages"         # a party that holds money: pension funds
PROFIT_FUNDS = "funds fed from earnings"  # a party that holds money: mutual funds, hedge funds and similar funds
FUNDS = (PENSION, PROFIT_FUNDS)


class Owners:
    name = "owners"
    reads = ()
    supplies = ("owners_indirect", "owners_indirect_top", "owners_wide", "owners_income_direct",
                "owners_income_wage_funds", "owners_income_profit_funds", "owners_top_percent_cap",
                "owners_top_percent_income", "owners_reach", "owners_placed", "owners_fund_money")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "owners_indirect": ("Held through funds", "share", "Part of all capitalization held through institutional investors."),
        'owners_indirect_top': ('Top 100 held through funds', 'share', "Part of the top 100's capitalization held through institutional investors."),
        "owners_wide": ("Fund holdings fed from wages", "share", "Part of institutional holdings in funds fed from wages."),
        "owners_income_direct": ("Earnings to direct owners", "share", "Part of all capitalist earnings that goes to direct owners."),
        "owners_income_wage_funds": ("Earnings to funds fed from wages", "share", "Part of all capitalist earnings that goes to funds fed from wages."),
        "owners_income_profit_funds": ("Earnings to funds fed from profits", "share", "Part of all capitalist earnings that goes to funds fed from capitalist earnings."),
        "owners_top_percent_cap": ("Capitalization owned by the richest 1%", "share", "Part of all capitalization that the richest 1% own in the end."),
        "owners_top_percent_income": ("Income to the richest 1% as owners", "share", "Part of all income that reaches the richest 1% as owners."),
        "owners_reach": ("Employees in fund-controlled firms", "share", "Part of all employees in firms where funds together hold a controlling block."),
        'owners_placed': ('Fund money placed', 'share', "Part of the funds' new money that found shares to buy."),
        'owners_fund_money': ('Money held by funds', 'share', "Money that the two kinds of fund hold, as a part of all capitalization."),
    }

    def __init__(self, listed_one_in=500, sell_rate=0.05, control_block=0.10, save_wages=0.03,
                 save_earnings=0.20, rich_direct=0.513, rich_wage_funds=0.153, rich_profit_funds=0.47,
                 top=100):
        self.listed_one_in = listed_one_in   # 1 firm in this many is listed and can be bought by funds (never fewer than the top 100)
        self.sell_rate = sell_rate           # part of their holding above the controlling block that direct owners of a listed firm offer each year
        self.control_block = control_block   # the block that direct owners never sell; 10 per cent is the upper figure Baines and Hager report from Zeitlin
        self.save_wages = save_wages         # part of the wage bill that wage earners pay into funds fed from wages (pension funds) each year
        self.save_earnings = save_earnings   # part of all earnings that owners pay into funds fed from capitalist earnings (mutual funds and similar funds) each year
        self.rich_direct = rich_direct              # part of directly held shares that the richest 1 per cent own (Hager 2013, Table 2, corporate stocks, 2010); holding one year's figure fixed for the whole run is this model's own choice, and the same table gives 76 per cent for 1953
        self.rich_wage_funds = rich_wage_funds      # part of pension assets that the richest 1 per cent own (Hager 2013, Table 2, 2010); holding one year's figure fixed for the whole run is this model's own choice, and the same table gives 5.5 per cent for 1953
        self.rich_profit_funds = rich_profit_funds  # part of mutual fund assets that the richest 1 per cent own (Hager 2015, for 2010); holding one year's figure fixed for the whole run is this model's own choice, and Hager gives 40 per cent for 1983
        self.top = top
        self.wide = 0.0                      # part of all institutional holdings that is in funds fed from wages

    def measure(self, L):
        """The readouts, from the list of firms as it stands."""
        K, E, n, d = L.cap(), L.earnings(), L.n, L.extra[ATTRIBUTE]
        top = top_positions(K, np.arange(len(L)), self.top)
        through = 1.0 - d                                    # part of each firm held through funds
        # part of each firm that the richest 1 per cent of households own in the end
        rich = d * self.rich_direct + through * (self.wide * self.rich_wage_funds
                                                 + (1.0 - self.wide) * self.rich_profit_funds)
        income = E.sum() + L.wage_bill()
        e_through = float((through * E).sum() / E.sum())
        return {"owners_indirect": float((through * K).sum() / K.sum()),
                "owners_indirect_top": float((through[top] * K[top]).sum() / K[top].sum()),
                "owners_wide": float(self.wide),
                "owners_income_direct": 1.0 - e_through,
                "owners_income_wage_funds": e_through * self.wide,
                "owners_income_profit_funds": e_through * (1.0 - self.wide),
                "owners_top_percent_cap": float((rich * K).sum() / K.sum()),
                "owners_top_percent_income": float((rich * E).sum() / income),
                "owners_reach": float(n[through >= self.control_block - 1e-12].sum() / n.sum())}

    def start(self, L):
        L.add_attribute(ATTRIBUTE, 1.0, 1.0)     # every firm, old or new, starts wholly held by its own owners
        for party in FUNDS:
            L.add_party(party, holds=True)
        L.add_stakes(self.name, self.stakes)
        out = self.measure(L)
        out["owners_placed"] = out["owners_fund_money"] = 0.0
        return out

    def stakes(self, L):
        """The part of each firm that each kind of fund holds, for the core to pay them when a firm is sold."""
        through = np.clip(1.0 - L.extra[ATTRIBUTE], 0.0, 1.0)
        return {PENSION: through * self.wide, PROFIT_FUNDS: through * (1.0 - self.wide)}

    def propose(self, L, rng):
        K, E, d = L.cap(), L.earnings(), L.extra[ATTRIBUTE]
        count = len(L)
        out = self.measure(L)

        # part 2: the listed firms
        listed = top_positions(K, np.arange(count), max(self.top, count // self.listed_one_in))
        # part 3: what direct owners offer this year, in money
        offer = np.zeros(count)
        offer[listed] = self.sell_rate * np.maximum(d[listed] - self.control_block, 0.0) * K[listed]
        # part 4: the money the two kinds of fund bring
        from_wages = (self.save_wages * L.shared["wage"] * L.n.sum() if not L.pays_own()
                      else self.save_wages * L.wage_bill())
        from_earnings = self.save_earnings * E.sum()
        money = from_wages + from_earnings
        offered = offer.sum()
        sold = offer * min(1.0, money / offered) if offered > 0 else offer
        spent = sold.sum()
        out["owners_placed"] = float(spent / money) if money > 0 else 0.0
        out["owners_fund_money"] = float(sum(L.holds.get(p, 0.0) for p in FUNDS) / K.sum())
        # wage earners and owners pay into the funds; each fund pays the direct owners for its part of the shares bought
        pays = [Transfer("paid into funds from wages", payer=WAGE_EARNERS, receiver=PENSION, source=self.name,
                         amount=float(from_wages), price=True),
                Transfer("paid into funds from earnings", payer=OWNERS, receiver=PROFIT_FUNDS, source=self.name,
                         amount=float(from_earnings), price=True)]
        if spent > 0:
            for party, part in (PENSION, from_wages / money), (PROFIT_FUNDS, from_earnings / money):
                if part > 0:
                    pays.append(Transfer("shares bought by funds", payer=party, receiver=OWNERS, source=self.name,
                                         amount=float(spent * part), sale=True))

        # the mix of the institutional holdings after this year's purchases
        held = ((1.0 - d) * K).sum()
        if held + spent > 0 and money > 0:
            self.wide = float((self.wide * held + spent * from_wages / money) / (held + spent))

        changes = [Publish(key, value, self.name) for key, value in out.items()] + pays
        if spent > 0:
            changes.append(Scale(ATTRIBUTE, (d - sold / K) / d, self.name))
        return changes
