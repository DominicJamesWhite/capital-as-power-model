"""Module 38: governments as owners.

THE RULE IN PLAIN WORDS

Without this module no government agency owns any part of a firm. This module adds one sovereign
wealth fund: a government agency that holds its own money and a part of firms. Every payment to
and from the fund has a payer and a receiver in the core's record of transfers. Each year the fund
is judged against the average, and the verdict changes how the agency behaves toward the mergers of
dominant capital. The module changes no price and no employment directly.

  1. Where the money comes from (`funded_by`).
       - "surplus", the default. When the government has money to spare in a year, it pays the fund
         the part `surplus_part` of it before it repays any debt. The money to spare is what the
         government holds from earlier years, plus the year's taxes and other receipts less its
         spending. Taxes collected to repay the holders of the public debt are left out. The core
         pays the fund only out of what the government has left after all its other payments, so
         the fund never receives more than the government holds. It pays the fund no more than the
         fund can still invest: the room left under each firm's limit after the year's buying,
         valued at the firm's capitalization. The rest of the surplus repays debt as any surplus
         does. In a year with no surplus the fund gets nothing new.
       - "none". No new money comes in. The fund lives on what its shares pay.
     A third source, an oil take on the earnings of oil firms (`industries.oil_firms`), is not yet
     built.
     With either source, the fund starts with the part `start_stake` of every firm, 0 by
     default. It pays nothing for that opening stake.
  2. What the shares pay. The fund owns part of each firm. It receives that part of each firm's
     payout to its owners, as the sales module works the payout out firm by firm. The money comes
     out of the payout, so the firm's earnings do not fall, and the other owners lay out that much
     less on goods, as for what they pay into funds.
  3. Paying the government. Each year the fund pays the government the part `pays_government`
     of its value, out of the money it holds at the start of the year. The value is the fund's
     part of each firm's capitalization, added up. If the fund holds less, it pays what it holds
     and the module reports the shortfall. It never borrows and never sells to pay. The
     government counts the payment as money received.
  4. What the fund buys (`mandate`). Each year the fund spends all the money it held at the start
     of the year, after its payment to the government. It pays the owners of firms the
     capitalization of the parts it buys, as the funds of the owners module do, in full.
       - "index", the default. The fund buys the same additional part of every firm, new firms
         included, so it spends on each in proportion to its capitalization. No stake may pass
         `stake_cap`. Money that finds no room is spent on the firms that still have room.
       - "strategic". The fund buys towards the stake `strategic_stake` in every firm of the
         industries `strategic_industries`, the same additional part of each, and buys nothing
         else.
     Money that finds no room because every firm the fund may buy is at its limit, the fund pays
     to the government in the same year. The government spends it or repays its debt, as it does
     with any money it receives. The fund keeps nothing idle: what it holds at a year end is what
     it received in that year.
  5. What the fund sells. Nothing. A stake in a firm that closes is lost with the firm. When a firm
     that the fund holds part of is bought, the core gives the fund shares in the buyer for its part
     (Ledger.add_stakes). The fund's stake in the merged firm is its stakes in both firms, at their
     capitalization when it last valued them, over the worth of both.
  6. The money held over the year end. The fund holds what it receives in a year until it spends it
     the next year. Owners do not spend that money: its part of the payout comes out of what they
     lay out on goods, and the price of shares is no income to them. In the sales account
     (`owners_saved`) the rise over the year in the money the fund holds counts as saved: the fund
     pays all of it out the next year, to owners for shares or to the government.
  7. The verdict. Each year the module compares two rates of growth over the year just ended.
     The first is the growth in the value of the shares that the fund held, with no new money
     counted. The second is the growth of the average capitalization of all firms. The verdict is
     the first less the second. A fund that grew by 5 per cent while the average grew by 8 per
     cent has failed. A fund that shrank by 2 per cent while the average shrank by 6 per cent has
     succeeded.
  8. Wearing down roadblocks. The module averages the verdict over the last five years. When that
     average is below zero the agency is trailing the average. It then wears down the roadblocks
     that stand in the way of mergers, because mergers are what lift the firms it holds above the
     average. The yearly wearing down is `relief`, times the part of the fund's assets held as
     shares at the start of the year, times how far the fund trails. A fund that trails by 5 per
     cent a year counts as trailing completely. A fund that beats the average does nothing. The
     resistance module subtracts this number, times the level of roadblocks, from the level of
     roadblocks. The number is 0 when this module is off.
  9. Readouts: see `figures` below.

WHAT IT IS BASED ON

  - Capital as Power, chapter 13, "Sovereign owners?". Governments used to park their foreign
    reserves "in liquid foreign government bonds". Then "massive shifts in the global
    distribution of income gave rise to a significant concentration of foreign currency assets -
    first in the hands of oil-producing countries, and more recently also in the coffers of Asian
    governments", and "many governments started to invest their holdings through a new
    institution: the 'sovereign wealth fund'". The government's surplus as a source of money
    is based on this. An oil take, also based on it, waits on issue #117.
  - The same section. The book quotes an official of Abu Dhabi: "maximizing risk-adjusted
    returns, relative to well-established market indices; taking a long-term view; avoiding
    leverage; and investing in a well-diversified portfolio", with "minority stakes in companies
    that have included no control rights". The index mandate, the limit on each stake and the
    verdict against the average are based on this. The five years of part 8 represent "a
    long-term view". The fund never borrows.
  - The same section. "By setting up and managing sovereign wealth funds, governments are further
    integrating, if not locking themselves, into the larger architecture of capitalist power."
    And "it is not clear how their investment and divestment decisions would differ from the
    business-as-usual policies of ExxonMobil, Bechtel or Samsung." Part 8 is based on this.
  - Chapter 14, "Differential accumulation": "The goal is not to maximize but to exceed, not to
    meet but to beat." Part 7 is this test applied to the fund.
  - Chapter 12, a note on the price of oil: the value of the funds of oil-producing governments
    "swells and contracts with the ups and downs of petroleum prices".
  - The Santiago Principles define a sovereign wealth fund as "owned by the general government"
    (International Forum of Sovereign Wealth Funds, "What is a SWF?"). Here the fund is an agency
    of the government that keeps its own money.
  - Norway's Government Pension Fund Global. "The government's net cash flow from petroleum
    activities has been transferred to the fund each year", and the government spends "only its
    expected real return - currently estimated to 3 %" (Norwegian Petroleum, "Management of
    revenues"). The Ministry of Finance lowered the estimate from 4 to 3 per cent in 2017. The
    fund owns "almost 1.5 percent of all shares in the world's listed companies" (Norges Bank
    Investment Management, "About the fund"). Its benchmark has held 70 per cent equities since
    2017 (Ministry of Finance, strategic benchmark index). `pays_government` is the 3 per cent.
    The 1.5 per cent can be set beside the readout `sovereign_part`.
  - `stake_cap`, 0.10: "The equity portfolio may not be invested in more than 10 per cent of the
    voting shares in an individual company" (Norges Bank, Investment Mandate Government Pension
    Fund Global, last amended 6 February 2019, section 3.2, paragraph 10, quoting the Ministry of
    Finance's management mandate). It measures a limit set in law for one fund, not what funds
    hold.
  - Funds that take large or controlling stakes at home. Temasek says its Singapore companies are
    ones "in which we typically hold a shareholding interest of at least 20%" (Temasek Review,
    "Strategy"). The Public Investment Fund of Saudi Arabia holds 62 per cent of Saudi Telecom
    (stc annual report 2025). Mubadala of Abu Dhabi held 77.05 per cent of GlobalFoundries
    (Schedule 13G, filed for 31 March 2026). The strategic mandate is based on these.

RULES MADE FOR THIS MODEL

  - The two sources of money, the two mandates and the choice among them. The literature
    describes funds of each kind. It gives no rule for one fund.
  - `surplus_part`, 0 by default, as in the United States, which has no national fund and repays
    debt with a surplus: the surpluses of 1998 to 2001 cut the debt held by the public by $452.8
    billion (Congressional Research Service, "Recent Changes in Federal Debt and Its Major
    Components", RS20645). With 0 the fund receives nothing and holds nothing. At 1 the fund
    receives the whole surplus, as in Chile and Singapore. Chile's
    Fiscal Responsibility Law of 2006 sends the effective fiscal surplus into two funds: the
    Pension Reserve Fund receives up to 0.5 per cent of last year's GDP, and the Economic and
    Social Stabilization Fund receives the rest (Ministry of Finance of Chile, sovereign wealth
    funds). In Singapore, budget surpluses add to the past reserves, which GIC, the Monetary
    Authority of Singapore and Temasek invest (Ministry of Finance of Singapore, reserves). A
    government that pays its surplus into a fund repays no debt with it.
  - The surplus is paid to the fund in the year it arises, before the government repays any debt.
    Without that, the debt module would repay debt with every surplus, and the government would
    never hold money to pay.
  - Limiting the surplus to what the fund can invest, and paying the government what finds no
    room.
  - `strategic_stake`, 0.5, and `strategic_industries`, the resource industries of the nature
    module (`211`, `212`, `213` and `324`: mining, oil and gas, and petroleum refining; any BEA
    codes, names or indices may be given). Both are this model's own choice. The stakes reported
    above run from 20 to 77 per cent.
  - Paying owners the capitalization of the part bought. The fund's buying does not raise the
    price of shares.
  - Every number of parts 7 and 8: five years, a shortfall of 5 per cent a year as complete, and
    `relief` 0.3.
  - Judging the fund against the average of all firms. The index fund is nearly the same thing
    as the list of firms, so it could not be judged against that list.

WHAT IS MISSING

There is one government agency and one fund, so funds of different governments cannot be judged
against each other. The fund does not cross a border even when the second country is switched on.
When the module that traces owners is also on, the two modules do not know of each other, and the
fund's stake should be read as a part of what that module calls institutional holdings. In a
merger the core gives the fund shares worth its part of the price, premium included, and the
fund's stake counts the two firms at their capitalization. Without the sales module the fund receives nothing from its shares, because no module works out a
payout.
"""
import numpy as np
from core import Publish, SetAttribute, Transfer, GovernmentGap, SurplusLimit, GOVERNMENT, OWNERS, top_positions
import industries as ind_table
from industries import RESOURCE_CODES
from modules.debt import REPAID, PROCEEDS

FUND = "sovereign wealth fund"            # the party: a government agency that holds its own money
ATTRIBUTE = "held by the sovereign fund"  # the part of each firm that the fund holds, from 0 to 1
VALUED = "worth of the sovereign fund's stake"   # the fund's stake times the firm's capitalization, when the fund last valued it.
                                          # It adds up in a merger, so a buyer's stake becomes the fund's holdings in both firms.
WORTH = "worth when the sovereign fund valued it"   # the firm's capitalization at that time; it adds up in a merger
SURPLUS_LABEL = "surplus paid into the sovereign fund"
TO_GOVERNMENT = "paid by the sovereign fund to the government"
BOUGHT = "shares bought by the sovereign fund"
NO_ROOM = "money the sovereign fund could not invest, paid to the government"


class SovereignFunds:
    name = "sovereign_funds"
    reads = ("party_flows", "transfers")
    supplies = ("sovereign_relief", "sovereign_verdict", "sovereign_part", "sovereign_stake_top",
                "sovereign_dk", "sovereign_rank", "sovereign_money", "sovereign_dependence",
                "sovereign_income_from_shares", "sovereign_received", "sovereign_paid_government",
                "sovereign_shortfall", "sovereign_unspent")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "sovereign_relief": ("Wearing down of roadblocks", "index", ""),
        'sovereign_verdict': ('Fund verdict', 'rate', "Growth of the fund's holdings less growth of the average, over the year."),
        'sovereign_part': ("Fund's share of capitalization", 'share', 'The fund as a part of all capitalization.'),
        'sovereign_stake_top': ("Fund's stake in the top 100", 'share', "The fund's part of the top 100. A readout only."),
        'sovereign_dk': ("Fund's differential capitalization", 'times', "The fund's value divided by the average capitalization of a firm."),
        'sovereign_rank': ("Fund's rank", 'number', 'The rank the fund would have if it were a firm.'),
        'sovereign_money': ("Fund's money", 'share', 'The money the fund held at the start of the year, as a part of all capitalization.'),
        'sovereign_dependence': ('Dependence on shares', 'share', "Part of the fund's assets held as shares at the start of the year."),
        'sovereign_income_from_shares': ('Income from shares', 'share', "Part of what the fund received last year that its shares paid."),
        'sovereign_received': ('Money received by the fund', 'share', 'What the fund received last year, as a part of all income.'),
        'sovereign_paid_government': ('Paid to the government', 'share', 'What the fund pays the government this year, as a part of all income.'),
        'sovereign_shortfall': ('Shortfall of the payment to the government', 'share', 'What the fund could not pay the government, as a part of all income.'),
        'sovereign_unspent': ('Money that found no shares', 'share', 'Money the fund paid the government because every firm it may buy is at its limit, as a part of all income.'),
    }

    def __init__(self, funded_by="surplus", surplus_part=0.0, start_stake=0.0, mandate="index",
                 stake_cap=0.10, strategic_stake=0.5, strategic_industries=RESOURCE_CODES, pays_government=0.03,
                 judged_over=5, full_shortfall=0.05, relief=0.3):
        self.funded_by = funded_by            # where the money comes from: "surplus" or "none"
        self.surplus_part = surplus_part      # part of the government's surplus paid into the fund, up to what it can invest: 0 as in the United States, which has no national fund; 1 as in Chile and Singapore
        self.start_stake = start_stake        # part of every firm the fund holds at the start, paid for by nobody
        self.mandate = mandate                # what the fund buys: "index" or "strategic"
        self.stake_cap = stake_cap            # the largest part of any one firm the index fund holds: Norway's limit of 10 per cent of the voting shares (Norges Bank, Investment Mandate, section 3.2)
        self.strategic_stake = strategic_stake          # the stake the strategic fund buys towards; this model's own choice
        self.strategic_industries = tuple(strategic_industries)   # BEA codes, names or indices of the industries the strategic fund buys; this model's own choice
        self.pays_government = pays_government          # part of its value the fund pays the government each year: Norway's 3 per cent (fiscal rule since 2017)
        self.judged_over = judged_over        # years over which the verdict is averaged ("a long-term view")
        self.full_shortfall = full_shortfall  # a fund that trails the average by this much a year counts as trailing completely
        self.relief = relief                  # part of the roadblocks that a fund all in shares and trailing completely wears down in a year; 0 makes the module a readout only
        self.fund_after = 0.0                 # value of the fund after last year's buying
        self.mean_after = 1.0                 # average capitalization of a firm at that time
        self.verdicts = []                    # the yearly verdicts so far

    def strategic_mask(self, L):
        """Boolean mask of industries targeted under the strategic mandate."""
        if not self.strategic_industries:
            return np.zeros(L.sector_of.size, dtype=bool)
        return ind_table.of(L).matching(*self.strategic_industries)

    def limit(self, L):
        """The largest stake the fund may hold in each firm under its mandate."""
        if self.mandate == "index":
            return np.full(len(L), float(self.stake_cap))
        if self.mandate == "strategic":
            return np.where(self.strategic_mask(L)[L.ind], float(self.strategic_stake), 0.0)
        raise ValueError(f"the sovereign fund's mandate must be 'index' or 'strategic', not '{self.mandate}'")

    def start(self, L):
        if self.funded_by not in ("surplus", "none"):
            raise ValueError(f"the sovereign fund's money must come from 'surplus' or 'none', not '{self.funded_by}'.")
        self.limit(L)                              # stops the run at once if the mandate is not known
        if self.mandate == "index" and self.start_stake > self.stake_cap:
            raise ValueError("the sovereign fund's opening stake is above its limit")
        L.add_attribute(ATTRIBUTE, float(self.start_stake), 0.0, owner=self.name)   # a new firm starts with no stake
        K = np.maximum(L.cap(), 0.0)
        L.add_attribute(VALUED, float(self.start_stake) * K, 0.0, adds=True, owner=self.name)
        L.add_attribute(WORTH, K, 0.0, adds=True, owner=self.name)
        L.add_party(FUND, holds=True, agency=True, owns=ATTRIBUTE)
        # The core pays the fund for its part of a firm that is sold: in a merger, in shares of the buyer.
        L.add_stakes(self.name, lambda L: {FUND: np.clip(L.extra[ATTRIBUTE], 0.0, 1.0)})
        if self.funded_by == "surplus":
            L.claim_surplus(FUND, self.surplus_part, SURPLUS_LABEL, left_out=(REPAID, PROCEEDS))
        out = {key: 0.0 for key in self.supplies}
        out["sovereign_rank"] = float(len(L) + 1)
        return out

    def propose(self, L, rng):
        A = L.accounts
        K = L.cap()
        # The fund's stake in each firm. A firm that bought another in a merger holds the fund's stakes in both: the
        # core gave the fund shares in the buyer for its part of the target. So the stake is the worth of the two stakes
        # over the worth of the two firms, as last valued.
        valued, worth0 = L.extra[VALUED], L.extra[WORTH]
        held = np.clip(np.where(worth0 > 0, valued / np.where(worth0 > 0, worth0, 1.0), L.extra[ATTRIBUTE]), 0.0, 1.0)
        money = max(float(L.holds[FUND]), 0.0)                   # what the fund holds at the start of the year
        fund_now, mean_now = float((held * K).sum()), float(K.mean())
        income = float(np.maximum(L.earnings(), 0.0).sum()) + L.wage_bill()

        # part 7: the verdict on the year just ended
        verdict = 0.0
        if self.fund_after > 0 and fund_now > 0:
            verdict = float(np.log(fund_now / self.fund_after) - np.log(mean_now / self.mean_after))
            self.verdicts.append(verdict)
        recent = self.verdicts[-self.judged_over:]
        shortfall = max(0.0, -float(np.mean(recent))) if recent else 0.0

        # part 3: the payment to the government, out of the money the fund holds
        due = self.pays_government * fund_now
        to_government = min(due, money)
        spend = money - to_government

        # part 4: the same additional part of every firm it may buy, up to its limit
        room = np.where(L.n > 0, np.maximum(self.limit(L) - held, 0.0), 0.0)
        worth = np.maximum(K, 0.0)
        if spend >= float((room * worth).sum()):
            added = room
        else:
            low, high = 0.0, float(room.max()) if room.size else 0.0
            for _ in range(100):                   # find the additional part that uses up the money
                mid = 0.5 * (low + high)
                if float((np.minimum(mid, room) * worth).sum()) > spend:
                    high = mid
                else:
                    low = mid
            added = np.minimum(low, room)
        cost = added * worth
        bought = float(cost.sum())
        unspent = max(spend - bought, 0.0)         # finds no room: paid to the government this year
        new = held + added
        still = float((np.maximum(room - added, 0.0) * worth).sum())   # what the fund can still invest
        self.fund_after, self.mean_after = float((new * K).sum()), mean_now

        # part 8: wearing down roadblocks
        assets = fund_now + money
        dependence = fund_now / assets if assets > 0 else 0.0
        pressure = min(1.0, shortfall / self.full_shortfall)
        relief = self.relief * dependence * pressure

        flows = A.get("party_flows", {}).get(FUND, {})
        received = float(flows.get("received", 0.0))
        from_shares = float(A.get("transfers", {}).get(f"payout to {FUND}", {}).get("paid", 0.0))
        out = {"sovereign_relief": relief,                                       # read by the resistance module
               "sovereign_verdict": verdict,
               "sovereign_part": self.fund_after / float(K.sum()),
               "sovereign_stake_top": 0.0,
               "sovereign_dk": self.fund_after / mean_now,
               "sovereign_rank": float(1 + (K > self.fund_after).sum()),
               "sovereign_money": money / float(K.sum()),
               "sovereign_dependence": dependence,
               "sovereign_income_from_shares": from_shares / received if received > 0 else 0.0,
               "sovereign_received": received / income if income > 0 else 0.0,
               "sovereign_paid_government": to_government / income if income > 0 else 0.0,
               "sovereign_shortfall": (due - to_government) / income if income > 0 else 0.0,
               "sovereign_unspent": unspent / income if income > 0 else 0.0}
        top = top_positions(K, np.arange(len(L)), 100)                          # a readout only: no rule uses it
        if top.size and K[top].sum() > 0:
            out["sovereign_stake_top"] = float((new[top] * K[top]).sum() / K[top].sum())
        changes = [Publish(key, float(value), self.name) for key, value in out.items()]
        if to_government > 0:
            changes += [Transfer(TO_GOVERNMENT, payer=FUND, receiver=GOVERNMENT, source=self.name, amount=to_government),
                        GovernmentGap(TO_GOVERNMENT, -to_government, self.name)]
        if unspent > 0:
            changes += [Transfer(NO_ROOM, payer=FUND, receiver=GOVERNMENT, source=self.name, amount=unspent),
                        GovernmentGap(NO_ROOM, -unspent, self.name)]
        if self.funded_by == "surplus":
            changes.append(SurplusLimit(FUND, still, self.name))
        if bought > 0:
            # The fund buys shares from the owners of firms, as funds do (owners module), and pays them in full.
            changes.append(Transfer(BOUGHT, payer=FUND, receiver=OWNERS, source=self.name, amount=bought, sale=True))
        if (new != L.extra[ATTRIBUTE]).any():
            changes.append(SetAttribute(ATTRIBUTE, new, self.name))
        changes += [SetAttribute(VALUED, new * worth, self.name), SetAttribute(WORTH, worth, self.name)]
        return changes
