"""The core of the model: the part of the code that keeps the list of firms and does the bookkeeping.

The core holds the firms, applies the changes that modules propose, and reports differential
capitalization, breadth and depth. It has no behaviour of its own. With no modules, nothing changes.

Capitalization of a firm (Capital as Power, chapter 11, equation 8):

    K = employees * earnings_per_employee * hype / (risk * normal_rate_of_return)

Capitalization is what owners think a firm is worth. Hype is how far their hopes for its earnings
run ahead of the earnings. Risk is how unsure they are. The normal rate of return is the return
they expect on any holding.

No module changes earnings per employee directly. The core works them out from named
components, and each component belongs to one module:

    earnings_per_employee = wage * markup + other income per employee
    markup                = the markup components combined (see below)
    other income          = the sum of the income components

No module changes a firm's price directly either. The core works out the price of what one
employee makes in a year from the wage and the components (Capital as Power, chapter 16,
equation 1: earnings are unit price less unit cost; chapter 12, "The markup and the target
rate of return": a price is a cost with a markup "tacked onto" it):

    cost per employee     = wage * (1 + the sum of the cost components)
    price                 = cost per employee + wage * markup

For example, with a wage of 1, costs of 0.2 and a markup of 0.1, the price is 1.2 + 0.1 = 1.3.

A cost component is a named cost other than the wage, counted in wages for each employee. It
belongs to one module. Other income, such as interest, is not a receipt from sales and is not
part of the price.

The wage is the same for every firm. A module can give a firm its own pay with a cost component
marked as pay. Its value is what the firm pays each employee above the wage, or below it if the
value is negative. Like any cost, it is in the price, and the markup is added to it. Unlike other
costs, wage earners receive it. The wage bill is the wage times each firm's employees and its own
pay (Ledger.wage_bill). Without such a component, the wage bill is the wage times all employees.

How markup components combine. A module says how when it registers a component:

  - Most components multiply together. A markup of 1.1 from one module and 1.2 from another
    give 1.1 * 1.2 = 1.32.
  - Some components hold the same buyers, so they cannot all count in full. They are put in a
    named group (in the model, the size, protection and wants of a firm's buyers). Inside a
    group, only the largest premium counts in full. Each other premium counts for a set part of
    its excess over 1. The part is a setting and is 0 unless changed.
  - A value below 1 is a discount, and a discount always counts in full.
  - A group member marked `zero_sum` moves earnings between the open firms of an industry and
    adds nothing to the industry's total markup. After the year's changes, the core trims the
    `zero_sum` discounts (or, if gains exceed losses, the `zero_sum` premiums) in each industry
    so that the open firms of the industry earn the same total from their priced markups as they
    would from the group's non-`zero_sum` members alone (a rule made for this model; the book
    gives no rule for combining holds on buyers; see Model._balance_overlap_groups).

How moves of a markup in one year combine. A module moves its component either by a ratio
(ScaleComponent) or by an amount added to the markup (MoveMarkup):

  - The core adds the amounts of every module for each firm and moves the firm's priced markup
    once by the sum. A fall is taken out of the margin by squeeze. With a markup of 0.10, a rise
    of 0.06 and a fall of 0.05 give 0.11.
  - Ratios then multiply the result.

Each component that moved by an amount takes a part of the move. The rises share a rise by all of
them, and the falls share the rest of the move, each in proportion to its amount.

What a multiplying component holds. The base markup is a level: the markup the firm would have
with no gains or losses from other modules. Every other multiplying component holds the part of
its owner's moves of the markup that still stands. At the end of each year the core cancels,
inside each firm, moves in opposite directions against each other (see Model._net). No firm's
markup changes when this is done, and no source is credited with a gain for it.

Transfers. A transfer is money that passes in a year from a payer to a receiver without being
the price of anything, such as a tax or interest. A module proposes a transfer with both sides
named, and the core settles it (see Model._settle). The payer and the receiver are each either
firms on the list or a named party: wage earners, the government, or a party that a module
registers. No payer pays more than it has in that year:

  - A firm has its earnings of the year before any transfer.
  - Wage earners have the wage bill.
  - The government has what it received earlier and has not paid out, and what it receives in
    the same year.

What a payer cannot pay, the receiver does not get. The core enters the net amount that each firm
receives or pays under a module's transfers in an income component of that module.

A transfer can be marked as a loan. Owners lend to the government out of their earnings of the
year, or the government repays them. The core pays a loan as it pays any transfer. A loan is not
income to anybody, so the core does not enter it in the component. The year's results show what
was lent.

A transfer can also be marked as a price: money that firms pay for something they get from the
receiver, such as public services that the government sells. Like a loan, a price is not income to
anybody and is not entered in the component. Unlike a loan, it gives nobody a holding of a debt.
The core records what each firm paid as a price in the year, less what it received as one, in the
added attribute PAID_AS_PRICE. In a merger the buyer takes the sum. The sales module takes each
firm's amount out of that firm's own money.

A price can also be marked as a sale: the price of a firm, of a part of a firm, or of shares in one,
paid in the year of the sale. Every sale has a payer and a receiver, and the payer pays it in full:

  - A firm that pays a sale pays it whatever its earnings of the year. It pays from what it has, and
    what it lacks, lenders lend it out of what they have. The module that keeps the account of
    sales books that loan the next year (PRICE_LENT in the sales module), and the failure module adds
    it to the firm's debt. So a sale is left out of what the core lets a firm pay of its earnings.
  - The owners of firms, as a class, are a party (OWNERS). They receive the price of a firm that is
    sold, or of shares that they sell, and they can pay a price. They pay last in the year, out of the
    money they received in it as prices; what they lack, they pay in shares (an exchange of ownership)
    or they buy less (Transfer.if_short). The core does not hold their money: the account of sales
    books what they received and paid. A price is no income to them: they do not spend it on goods.
  - A party that holds money pays its sales first, in full, and its other transfers out of the rest.
  - A party that holds money pays a sale out of what it holds. If it cannot pay a sale in full, the
    core stops the run.
  - A party that holds money can buy with what it has left at the end of the year (a sale marked
    `out_of_surplus`). It pays after the owners of firms have paid, out of what it still holds, and no
    more than it asked. If it has less left than it asked, it pays what it has and buys less. The funds
    of the owners module use this to put into shares all the money they would otherwise keep. When the
    sales module keeps stocks of money (`Ledger.add_money`), firms, wage earners and non-bank owners
    carry money from year to year and bank loans create deposits; without `money_stocks`, money that a
    party keeps is money that owners spent and did not have (the sales module, `owners_saved`).

A price can also be paid in the buyer's own shares: an exchange of ownership (Exchange). No money moves, so it is no
transfer and changes nobody's money. The core records each exchange with its payer and receiver and the worth of the
shares, and what each firm gave in its own shares in the added attribute PAID_IN_SHARES. A buyer pays in cash only what
it can pay without borrowing (Ledger.set_cash_rule), and the part STOCK_PART of a price in shares, as US buyers do.

The core books a merger as a sale. The buyer pays the target's owners its capitalization at the start of
the year times one plus a premium (Merge.premium, ACQUISITION_PREMIUM unless the module gives another).
A party that holds part of a firm that is sold, such as a fund, is given shares in the buyer for its part: a module that keeps
such holdings declares them with Ledger.add_stakes, and the core pays the rest to the owners of firms.
A module that sells a firm in another way books it with sale_of_firms, which pays the owners of each firm
in the same way.

A transfer from firms can be marked as paid to an owner (to_owner): the part of a firm's payout that
belongs to a party because the party owns that part of the firm, such as a sovereign wealth fund. A
firm's earnings are already the income of its owners, so the firm's earnings do not fall and the core
does not enter the money in the component. The money leaves the other owners: the account of sales
takes it out of what they lay out on goods. The receiver must be a party.

A party that holds money can be registered as an agency: a government agency with money of its own,
such as a sovereign wealth fund. An agency pays only out of what it held at the start of the year, so
it can pay the government and be paid by it in the same year. A party can also name the added
attribute that holds the part of each firm it owns (Ledger.add_party, `owns`). The sales module pays
it that part of each firm's payout.

An agency can hold a claim on the government's surplus (Ledger.claim_surplus). When the government
has money to spare in a year, after its spending and before it repays any debt, it pays the agency
the claimed part of it, no more than the limit the agency's module gives for the year (SurplusLimit),
such as what a fund can still invest. The rest repays debt as any surplus does. The money to spare is
what the government holds from earlier years, plus the year's taxes and other receipts less its
spending. Taxes collected to repay the holders of the debt are left out. The government pays the
claim only out of what it has left after all its other transfers of the year (Transfer,
`out_of_surplus`), so it never pays more than it holds. The core adds the claim to the government's
account as spending under its label.

The government has one account. A module that makes the government pay more than its tax
collects, or less, reports the gap, and the core adds up the gaps of all modules. The government
uses the money it holds before it borrows. It repays its debt, no more than it owes, with what is
left over. For example, if one module is short by 100, another has 30 to spare and the government
holds 20, owners lend it 50.

When the debt module keeps a record of the public debt that each firm holds (the attribute HELD),
the core keeps the government's debt holder by holder. Firms hold it in HELD. Parties other than
firms, such as households, hold it in Ledger.public_debt_of_parties: a module gives them their part
of the first year's debt before the first year (Ledger.hand_public_debt). Each year the core adds
to each holder's record what it lent and takes off what it was repaid. The government repays every
holder in proportion to what it holds, and no more than all of them hold. Nothing else may change
a holder's holdings: no module may scale or set them. A firm that closes takes its holdings with it,
and the government owes them no more.

A module that keeps a debt that firms hold, such as the debt of households, declares it to the
core with Ledger.add_debt. It names the added attribute that holds what each firm is owed, and
the numbers it publishes each year for the debt owed and for what was lent, repaid and written
off in the year.

A firm that closes takes with it the debts it is owed, as it takes the debt it owes. Its owners
lose its capitalization, which priced the interest it received. The core lists what ended in
the year's results under "books". A firm that is bought passes what it is owed to its buyer.

The check of the books. At the end of each year the core checks the stocks it keeps against the
flows of the year:

  - no firm paid more than it had, and wage earners paid no more than the wage bill;
  - each party that holds money: what it holds changed by what it received less what it paid,
    and it holds no less than nothing;
  - the public debt that each firm and each other holder holds changed only by what it lent and
    was repaid, and no holder was repaid more than it held;
  - the government's debt that the debt module reports is what all holders held at the start of
    the year;
  - each declared debt changed by what its module publishes as lent, less what it publishes as
    repaid and written off, and comes to the debt owed that the module publishes;
  - each book of loans that firms owe (Ledger.add_loans), such as firms' own debt, after the year's
    transfers and before the year's mergers: every loan has a borrower and a holder, a firm in the
    list or a registered party; no firm holds its own debt; no loan is owed by or to a firm that
    closes in the year; what each firm owes is what its loans come to; and the whole book changed
    from last year's by what the module publishes as lent, less what it publishes as repaid,
    written off and cancelled;
  - a write-off whose module names each holder's loss (HOLDERS): the losses charged come to the
    debt written off;
  - a merger passes every holding to the buyer, and a new firm holds nothing;
  - every sale was paid in full, except a sale paid out of what is left at the end of the year, and what
    the payer paid is what the receivers received.

Two more checks guard the core's own arithmetic in Model._settle, and cannot catch a module's
fault: in each transfer the receivers got what the payer paid, no more than was asked, and each
component that records transfers adds up to what firms received less what they paid under its
module's transfers. Both sides of a transfer come from one amount, so they match by construction.

A module that keeps records by firm follows the firms through the year's mergers, closures and new
firms with L.accounts["moved_to"] (where each firm of the start of the year now stands: its own place,
its buyer's, or -1 if it closed), L.accounts["moved_bought"] (the firms that were bought) and
L.accounts["split_from"] (new firms made of parts of other firms, with the part).

A declared debt is checked only against the numbers its module publishes, and no transfer backs
them. Household debt is one such debt. Lenders pay nothing when they lend, and nobody receives what
households repay, yet the sales module adds what was lent less what was repaid to what wage earners
spend. The household debt module scales the holdings to its own principal, so this check cannot fail
for it. It catches only a change to the holdings by another module, or holdings that do not come to
what the module publishes as owed.

When a check fails, the core stops the run with a message that names the module and the gap. It
allows a gap only as large as rounding by the computer: one part in a thousand million of the
amounts compared (BOOKS_ROUNDING). For a sum over firms the amounts are never taken as less than
all income in the year, because a sum keeps the rounding of its largest parts. For example, in a
year with an income of 100,000, a debt repaid in full may leave 0.0001 owed, and no more.

Write-offs. When lenders write off a debt, no money moves and nobody receives anything. A module
that writes off firms' debt proposes a write-off with the amount for each firm and names who held
the debt: the owners of firms, a party, or HOLDERS with the loss charged to each firm and party that
held it. The failure module names each holder: the lender firms and the holders outside the list of
firms. The core lists each write-off in the year's results: the holder, the amount, the part owed
by firms that close in the year, what those firms were worth at the start of the year, and with
HOLDERS what was charged to firms and to each party.

Transfers in pairs. Interest on a loan goes to the holder of that loan. A transfer from firms to firms
can name, for each payment, the firm that pays and the firm that receives (Transfer, `pairs`). A firm
that pays a part of what it is asked pays that part of each of its pairs, and each receiver gets what
its own payers paid. Interest can be marked to be paid first (Transfer, `first`): firms and wage
earners pay it before any other transfer of the year, and what a firm receives under it adds to what
it has for its other transfers, as a lender pays its taxes and the interest on its funding out of the
interest it receives. Interest is paid before profit, and profit is what is taxed. A module can ask to be told what each firm
paid of a transfer once it is settled (Transfer, `on_paid`), so that it can lend a payer what it could
not pay in the same year. A book of loans names the labels of the transfers that pay its interest, and
the core checks that the interest paid, the interest lent and the interest written off come to the
interest owed.

Two kinds of money are spent on goods, so they are not transfers between the parties above:

  - A module can name a party that spends all it receives, in the same year, on what firms sell.
    An example is a government agency that buys arms with a tax. Such a party holds nothing.
  - A module can mark a cost component as spent on what other firms sell. The buyers pay it in
    the price, and the sellers receive it as part of their sales.

The core only records both facts. A module that keeps an account of sales reads them.

Rules made for this model. Nitzan and Bichler give no rule for how several sources of power
over the same buyers combine. These are this model's own choices:

  - splitting the markup into named components;
  - which components multiply together and which share buyers in a group;
  - adding the year's moves by an amount before the ratios multiply;
  - the rule for a group, and how a gain is divided among the members of a group;
  - cancelling opposite moves among the multiplying components;
  - a payer who cannot pay in full pays every one of its transfers in the same proportion.

The list of transfers is bookkeeping.

Run the scripts from the folder that holds this file, for example:
    python checks.py
"""
import zlib
from dataclasses import dataclass
from itertools import combinations
from math import factorial
import numpy as np

# The terms of the formula that a module may scale directly, and whether each raises (+1) or
# lowers (-1) capitalization. Modules change earnings per employee through components only.
TERMS = {"employees": 1, "hype": 1, "risk": -1}
ATTR = {"employees": "n", "hype": "h", "risk": "d"}

WAGE_EARNERS = "wage earners"      # a party to transfers: it has the wage bill of the year
RETIRED = "retired people"         # a party that a module registers: it receives pensions and spends all it receives on goods
GOVERNMENT = "government"          # a party to transfers: it has what it holds and what it receives in the year
LENT = "lent to the government"    # the loan that covers what the government is short of in a year (Model._government_loans)
REPAID = "repaid by the government"
OWNERS = "owners"                  # the owners of firms, as a class: a party, and a holder of debt in a write-off
HOLDERS = "the holders of the debt"   # in a write-off: the module names the firms and parties that held the debt and their losses
                                   # that receives the price of a firm or shares it sells and pays prices out of its money
PUBLIC_DEBT = "public debt"        # the name under which the core checks and lists the public debt that firms hold
HELD = "public debt held"        # an added attribute: the government's debt that each firm holds, in money.
                                   # The debt module adds it; the core changes it by each year's loans (Model._settle).
PAID_AS_PRICE = "paid as a price"  # an added attribute: what each firm paid as a price in the last year, less what it
                                   # received as one, in money. The core adds it with the first price that firms pay or
                                   # receive and sets it every year (Model._settle). No module may set it.
PAID_IN_SHARES = "paid in shares"  # an added attribute: the worth of the shares in itself that each firm gave in the year as the
                                   # price of firms or parts of firms, less the worth of shares it received (Exchange). Kept as
                                   # PAID_AS_PRICE is.
PAID_FOR_FIRMS = "paid in sales"   # an added attribute: the part of PAID_AS_PRICE that the firm paid in sales, less what it
                                   # received in them: the price of firms, parts of firms and shares. Kept as PAID_AS_PRICE is.
FIRM_NET_CASH = "net cash from transfers"   # an added attribute: all money each firm received in transfers, loans and sales in the
                                            # last year, less all money it paid in them. Kept as PAID_AS_PRICE is.
PAID_TO_OWNERS = "paid to owning parties"   # an added attribute: what each firm paid in the last year to parties that own parts of
                                            # firms (`to_owner`, such as the sovereign fund). Kept as PAID_AS_PRICE is.

# The premium paid in an acquisition, as a part of the target's worth. The offer premium averages 45 per cent of the
# target's share price 42 trading days before the offer, in 6,150 control bids for US public targets, 1980 to 2008
# (Betton, Eckbo, Thompson and Thorburn 2014, as reported by Eckbo, Malenko and Thorburn, "Corporate Takeovers: Theory
# and Evidence", ECGI working paper 1030/2025, section 7.2). It measures what bidders offer above the market price of
# listed firms. Most firms bought in the model would not be listed. For such firms Officer (Journal of Financial
# Economics, 2007) finds prices 15 to 30 per cent below those of comparable listed targets, and later work finds no
# such discount, so the evidence supports about 0.0 to 0.45 for them. The book gives no figure: it says only that the
# accountants book a price above book value as intangible assets (chapter 10, "Tobin's Q: adding intangibles"). The
# model takes 0.45, the one figure measured directly. A premium passes worth from the buyer's owners to the target's.
ACQUISITION_PREMIUM = 0.45

# The part of the price of a firm that a buyer pays in its own shares. In 15,368 US acquisitions by public bidders from
# 1981 to 2017 (Dessaint, Eckbo and Golubov 2024, as reported by Eckbo, Malenko and Thorburn 2025, Table 2), the 6,755
# purchases of private firms were paid all in cash in 2,713, all in the bidder's shares in 2,616, and with both in the
# other 1,426; the 3,814 purchases of subsidiaries were paid all in cash in 2,916, all in shares in 435, and with both
# in 463. The counts are of deals, not of their worth, and the source does not say how a mixed payment divides; this
# model counts half of it as shares. So a buyer pays 0.39 + 0.21 / 2 = 0.49 of the price of a firm in shares, and
# 0.11 + 0.12 / 2 = 0.17 of the price of a part of a firm, a subsidiary.
STOCK_PART = 0.49
SUBSIDIARY_STOCK_PART = 0.17

# A firm that pays out all it has keeps this part of its earnings. It allows for rounding and is not
# a rule of the model. Without it, a rounding error could leave earnings just below zero. Earnings of
# exactly zero have no logarithm, and the core needs one to divide the year's gain among its sources.
ROUNDING = 1e-12

# The gap that the check of the books at the end of each year allows, as a part of the amounts compared:
# one part in a thousand million. Rounding by the computer leaves gaps of about one part in ten million million
# in sums over a million firms, so this is far above rounding and far below any fault of the books.
BOOKS_ROUNDING = 1e-9

BASE = "base"                      # the markup of the industry; always present; multiplies with the others
HOLD_ON_BUYERS = "hold on buyers"  # the group of premiums that come from a hold on the same buyers (a rule made for this model)
GROUP = "in the group given privileges"   # an added attribute, kept only for a test of whether a group marked at the start
                                   # comes to lead (Model, `privileges`): 1 for a firm of the group, 0 otherwise. No rule reads it
GROUP_SIZE = "size of the group given privileges"   # a shared number kept with GROUP: the count the group stands for
MEMBER = "member of its industry's body"   # an added attribute, kept by the sabotage module: 1 for a firm that belongs to the body
                                   # through which the firms of its industry act together, and pays for it; 0 otherwise
CONCERT = "concert"                # an added attribute, kept by the sabotage module: the part of its industry's employees with
                                   # which a firm sets its price. For a member of its industry's body, the part the members hold;
                                   # for any other firm, its own share (see concert_of)


class LedgerError(RuntimeError):
    """The list of firms holds an impossible value, a module broke a rule of the core, or the books do not balance."""


# ---------------------------------------------------------------- changes a module may propose

@dataclass
class Scale:
    """Multiply one term of some or all firms by a factor. Not for earnings per employee and not
    for the price: the core works both out from the wage and the components."""
    term: str            # "employees", "hype" or "risk", or the name of an added attribute
    factor: object       # one number for all firms, or an array with one number per firm
    source: str


@dataclass
class SetAttribute:
    """Replace the values of an added per-firm attribute. Only the module that added it with an
    owner may do this. The values are for the firms as they stand at the start of the year, before
    the year's mergers, dissolutions and foundings."""
    name: str
    values: object       # one number for all firms, or an array with one number per firm
    source: str


@dataclass
class SetComponent:
    """Replace the values of a component. Only the module that owns the component may do this."""
    name: str
    values: object       # one number for all firms, or an array with one number per firm
    source: str


@dataclass
class ScaleComponent:
    """Multiply a component by a factor. Only the module that owns the component may do this."""
    name: str
    factor: object       # one number for all firms, or an array with one number per firm
    source: str


@dataclass
class MoveMarkup:
    """Move each firm's markup by an amount, kept in a component that the module owns and that
    multiplies with the others (a component in no group). The amount is a number added to the
    markup that the firm's price asks (Ledger.priced_markup), as it stands at the start of the year.

    A rule that works out a change of the markup as an amount proposes it this way, and not as a
    ratio with ScaleComponent. The core adds the amounts of every module for each firm and moves
    the markup once by the sum, by the rule for a fall (squeeze). It then gives each component
    its part of the move: the rises share a rise by all of them, and the falls share the rest,
    each in proportion to its amount. Ratios from ScaleComponent multiply the
    result. So two rules that each add 0.05 to a markup of 0.001 add 0.10 together, where their
    ratios multiplied would add 2.6."""
    name: str
    amount: object       # one number for all firms, or an array with one number per firm
    source: str


@dataclass
class Merge:
    """Buyers absorb targets. Employees and earnings add. Capitalization is preserved,
    then the buyer's risk is multiplied by risk_factor. Each buyer pays the owners of each of
    its targets the target's capitalization at the start of the year times 1 + premium, as a
    sale (see the top of this file)."""
    buyers: np.ndarray   # positions in the list of firms
    targets: np.ndarray  # positions in the list of firms, each target at most once
    source: str
    risk_factor: float = 1.0
    premium: float = ACQUISITION_PREMIUM
    stock: float = STOCK_PART


@dataclass
class Exchange:
    """An exchange of ownership: the payer gives shares worth `value` to the receiver as the price of a firm or a part
    of one. No money moves, so it is no transfer and nobody's money changes; the core records it with both sides.

    payer     the name of a party, or an array with the worth of the shares that each firm gives in itself.
    receiver  the name of a party, or an array with each firm's part of what is received (divided by their sum).
    value     the worth given, when the payer is a party."""
    label: str
    payer: object
    receiver: object
    source: str
    value: float = None
    of_firms: object = None    # optional per-firm worth of the firms or parts being sold, so closing targets are left out


@dataclass
class Found:
    """Add new firms.

    With `epe` left out, a new firm takes the average base markup of its industry and the
    default of every other component. A new firm made of part of another firm (`parent`, `part`)
    takes that part of each attribute named in `split`, and the other firm keeps the rest; if the
    other firm closes in the year, the core leaves that new firm out (`Model._drop_closing_purchases`),
    so a closing firm is not both closed and sold off in parts. With `epe` given, the base markup is set so that the new
    firm has exactly those earnings per employee. `components` may give values for named
    components; the others take their default. The price of a new firm is not given: the core
    works it out from the wage and the new firm's components, as for every firm."""
    employees: np.ndarray
    epe: np.ndarray      # earnings per employee at founding, or None
    hype: np.ndarray
    risk: np.ndarray
    industry: np.ndarray
    source: str
    extra: dict = None        # optional values for added per-firm attributes; others take their default
    components: dict = None   # optional values for named components; others take their default
    parent: np.ndarray = None  # for a new firm made of part of a firm that is sold: that firm's position at the start of the year
    part: np.ndarray = None    # and the part of it that the new firm takes
    split: tuple = ()          # added attributes, such as a debt, of which the new firm takes that part of the parent's value
                               # as it stands after the year's other changes, and the parent keeps the rest


@dataclass
class Dissolve:
    """Remove firms."""
    positions: np.ndarray
    source: str


@dataclass
class Set:
    """Change a number shared by all firms, such as the wage or the working population."""
    key: str
    value: float
    source: str


@dataclass
class Publish:
    """Make a number available for other modules to read in the next step."""
    key: str
    value: float
    source: str


@dataclass
class Transfer:
    """Move money, in this year, from a payer to a receiver. Both sides are always named.

    payer     the name of a party (WAGE_EARNERS, GOVERNMENT, or a party registered with
              Ledger.add_party), or an array with the money that each firm is asked to pay.
    receiver  the name of a party, or an array with each firm's part of what is received
              (the parts are divided by their sum).
    amount    the money asked from a payer that is a party. Left out when firms pay: the amount
              asked is then the sum of the array.
    loan      True when the money is lent or repaid and is no income to anybody: owners who lend to
              the government pay it out of their earnings of the year, and their earnings do not
              fall; a repayment adds nothing to the earnings of the firms that receive it.
    price     True when the money is the price of something that the payer gets from the receiver,
              such as public services that the government sells to firms. Like a loan, it is no
              income to anybody and the payer's earnings do not fall. Unlike a loan, it gives nobody
              a holding of a debt.
    sale      True when the price is that of a firm, a part of one, or shares in one. A sale is a
              price, and the payer pays it in full (see the top of this file).
    to_owner  True when firms pay a party the part of their payout that belongs to the party as the
              owner of that part of each firm. A firm's earnings are already its owners' income, so
              they do not fall. The receiver must be a party.
    out_of_surplus  True when a party pays this only out of what it has left after all its other
              transfers of the year, such as the government's payment of its surplus to a fund. A sale
              marked so is paid after the owners of firms have paid, out of what the party still holds.
    pairs     for a transfer that firms pay to firms, when each payment goes to a named receiver, such as
              interest on a loan to the firm that holds it: three arrays of the same length, the paying
              firm, the receiving firm and the amount asked, one entry for each pair. Make it with
              paired_transfer. Each receiver gets what its own payers paid on its pairs: a payer that pays
              a part of what it is asked pays that part of each of its pairs. Every receiver must take part
              in the year's transfers, and no firm may pay itself.
    on_paid   for a transfer that firms pay: a function that the core calls with what each firm paid, once the
              transfer is settled, so that the module can lend a payer what it could not pay.
    first     for interest that firms or wage earners pay: it is paid before any other transfer of the year,
              and what a firm receives under it, it can pay its other transfers with, as a lender pays its
              taxes out of the interest it receives. Interest is paid before profit, and profit is taxed.
    The core pays out no more than the payer has (see Model._settle). The proposing module must
    have registered an income component with transfers=True if firms pay or receive: the core
    enters there, for each firm, what it received less what it paid, for each employee."""
    label: str           # what the transfer is, in words; the year's results list it under this label
    payer: object
    receiver: object
    source: str
    amount: float = None
    loan: bool = False
    price: bool = False
    sale: bool = False
    if_short: str = "shares"   # when the owners of firms (OWNERS) pay and lack the money: "shares", they pay the rest in
                               # shares (an exchange of ownership); "less", they buy less and pay only what they have
    to_owner: bool = False
    out_of_surplus: bool = False
    pairs: tuple = None
    on_paid: object = None
    first: bool = False
    of_firms: object = None    # optional per-firm price of the firms or parts being sold, so closing targets are left out
    tax_rate: object = None    # optional rate on post-change pre-tax corporate earnings, sized in Model.step
    press_total: float = None  # optional target repayment split at one rate across post-change wages and earnings (debt module)
    match_tax: str = None      # optional label of a firm tax transfer of the same module whose post-change total sets this amount
    from_wealth: bool = False  # True when OWNERS pay in equity cash out of their money stock / wealth and receive new shares

    def __post_init__(self):
        if self.sale:
            self.price = True


def paired_transfer(label, payers, receivers, amounts, count, source):
    """A transfer from firms to firms in which each payment goes to its own receiver (Transfer, `pairs`). `payers`
    and `receivers` are positions in the list of firms, `amounts` what each payer is asked to pay each receiver, and
    `count` the number of firms. Returns the Transfer."""
    payers, receivers = np.asarray(payers, dtype=int), np.asarray(receivers, dtype=int)
    amounts = np.asarray(amounts, dtype=float)
    return Transfer(label, payer=np.bincount(payers, amounts, count), receiver=np.bincount(receivers, amounts, count),
                    source=source, pairs=(payers, receivers, amounts))


def stakes(L):
    """The parts of each firm that parties hold, from every module that declared holdings with
    Ledger.add_stakes, as a list of (party, parts), for the firms as they stand now."""
    out = []
    for owner in sorted(L.stakes):
        for party, parts in sorted(L.stakes[owner](L).items()):
            out.append((party, np.clip(np.broadcast_to(np.asarray(parts, dtype=float), len(L)), 0.0, 1.0)))
    return out


def sale_of_firms(L, label, source, prices, payer):
    """The sale of whole firms, as transfers. `prices` holds the price of each firm sold, for every firm in the list
    (0 for a firm not sold). Each party that holds part of a firm (stakes) receives that part of its price, and the
    owners of firms receive the rest. `payer` is the name of a party, or a function that takes what one receiver
    gets for each firm sold and returns the money that each firm is asked to pay for it. Returns a list."""
    prices = np.broadcast_to(np.asarray(prices, dtype=float), len(L))
    held = stakes(L)
    total = sum((parts for _, parts in held), np.zeros(len(L)))
    scale = np.where(total > 1.0, 1.0 / np.where(total > 1.0, total, 1.0), 1.0)    # parts that add up to more than the firm
    shares = [(party, prices * parts * scale) for party, parts in held]
    shares.append((OWNERS, prices * np.maximum(1.0 - total * scale, 0.0)))
    out = []
    for party, amounts in shares:
        total = float(amounts.sum())
        if total <= 0:
            continue
        if isinstance(payer, str):
            out.append(Transfer(label, payer=payer, receiver=party, source=source, amount=total, sale=True,
                                of_firms=amounts))
        else:
            out.append(Transfer(label, payer=payer(amounts), receiver=party, source=source, sale=True,
                                of_firms=amounts))
    return out


@dataclass
class WriteOff:
    """Debt of firms or of a party that their lenders write off in this year. It is no payment: no money moves and
    nobody receives anything. The core lists it (see the top of this file).

    firms     an array with the debt written off for each firm, in money, for the firms as they stand at
              the start of the year; or, when `debtor` names a party, the total amount written off in money.
    holder    who held the debt: OWNERS, the name of a party, or HOLDERS when the module names each holder.
    charged   with HOLDERS: an array with the loss charged to each firm that held the debt, in money.
    charged_parties  with HOLDERS: the loss charged to each party that held the debt, by name.
    debtor    optional party that owed the debt (such as WAGE_EARNERS for household debt); None when firms owe it.
    With HOLDERS the core checks that the losses charged come to the debt written off."""
    label: str
    firms: object
    source: str
    holder: str = OWNERS
    charged: object = None
    charged_parties: dict = None
    debtor: str = None


@dataclass
class SurplusLimit:
    """The most of the government's surplus that an agency with a claim on it can take in this year, in money,
    such as what a fund can still invest. The core pays the claim up to this amount, and the government uses
    the rest of its surplus as it uses any (see Model._government_loans)."""
    party: str
    amount: float
    source: str


@dataclass
class GovernmentGap:
    """What a module makes the government pay in the year, less the tax it collects for it. Above 0
    the government is short; below 0 it has collected more than it pays. The core adds up the gaps
    of every module and keeps one account for the government (see Model._government_loans).
    `taxed_earnings` and `taxed_wages` are what the module's tax at a rate set in law asks of firms'
    earnings and of wages in the year, and `base_earnings` and `base_wages` the earnings and the wage
    bill that the tax is charged on; the core only records them, and adds up the rates."""
    label: str
    gap: float
    source: str
    taxed_earnings: float = 0.0
    taxed_wages: float = 0.0
    base_earnings: float = 0.0
    base_wages: float = 0.0


def lend_to_government(label, gap, L, receiver, source, taxed=(0.0, 0.0), bases=(0.0, 0.0)):
    """The gap between what a module makes the government pay and the tax it collects for it, as a
    change for the core. `L` and `receiver` are kept so that every module calls it in the same way.
    `taxed` is what a tax at a rate set in law asks of firms' earnings and of wages, and `bases` the
    earnings and the wage bill it is charged on, for the year's results. Returns a list."""
    e, w = float(taxed[0]), float(taxed[1])
    if not (gap != 0.0 and np.isfinite(gap)) and not (e > 0 or w > 0):
        return []
    return [GovernmentGap(label, float(gap) if np.isfinite(gap) else 0.0, source, e, w,
                          float(bases[0]), float(bases[1]))]


# ---------------------------------------------------------------- components

@dataclass
class Component:
    kind: str                       # "markup", "income" or "cost"
    owner: str                      # the name of the one module that may change it (None: nobody yet)
    neutral: float                  # 1 for a markup component, 0 for an income or a cost component
    default: float                  # the value a newly founded firm takes
    group: str = None               # None: the component multiplies with the others. Otherwise the name of its group.
    paid_from_wages: bool = False   # income component only: the income is taken out of the wage bill,
                                    # so it is already counted in total income (used by the capitalist share)
    settled: bool = False           # income component only: the core sets it each year from the owner's transfers.
                                    # Every such income has a payer inside the model, so it adds nothing to total income.
    bought_from_firms: bool = False # cost component only: firms spend this cost on what other firms in the model sell
    unpriced: bool = False          # markup component only: a part of the markup that firms did not receive,
                                    # while their price stays as it was (see Ledger.priced_markup)
    wages: bool = False             # cost component only: what the firm pays its own employees above the wage
                                    # (below it if negative); it is part of the wage bill (see Ledger.wage_bill)
    zero_sum: bool = False          # markup component in an overlap group only: moves earnings between the firms of an
                                    # industry and leaves each industry's total priced markup unchanged (see Model._balance_overlap_groups)
    market_wide: bool = True        # markup component only: True for an industry-wide price condition that newcomers inherit in full,
                                    # False for an advantage built up by specific firms
    industry_default: bool = False  # True when a newly founded firm takes the employee-weighted average of its industry
                                    # (or of all firms if its industry is empty) instead of `default`


def group_value(values, part):
    """The combined premium of one group of markup components that hold the same buyers
    (a rule made for this model; the book gives no rule for this).

    The largest premium counts in full. Each other premium counts for `part` of its excess
    over 1. A value below 1 is a discount, and discounts multiply in full. With part = 1 the
    result is the plain product of all values; with one member it is that member's value."""
    if len(values) == 1:
        return values[0]
    P = np.stack(values)
    up, down = np.maximum(P, 1.0), np.minimum(P, 1.0)
    largest = up.max(axis=0)
    counted = 1.0 + part * (up - 1.0)
    return down.prod(axis=0) * largest * counted.prod(axis=0) / (1.0 + part * (largest - 1.0))


# ---------------------------------------------------------------- the list of firms

class Ledger:
    def __init__(self, employees, epe, industry, sector_of_industry=None,
                 hype=1.0, risk=1.0, shared=None, industries=None, arms=None):
        self.n = np.array(employees, dtype=float)
        size = self.n.size
        self.h = np.broadcast_to(np.asarray(hype, dtype=float), size).copy()
        self.d = np.broadcast_to(np.asarray(risk, dtype=float), size).copy()
        self.ind = np.array(industry, dtype=int)
        self.industries = industries
        if sector_of_industry is None:
            if industries is None:
                raise ValueError("Ledger requires sector_of_industry or an industries table.")
            sector_of_industry = industries.sector_of
        self.sector_of = np.array(sector_of_industry, dtype=int)
        self.shared = {"nrr": 0.05, "wage": 1.0, "workforce": float(self.n.sum()),
                       "workforce_growth": 0.0, "hiring_growth": 0.0}
        if shared:
            self.shared.update(shared)
            if "hiring_growth" not in shared and "workforce_growth" in shared:
                self.shared["hiring_growth"] = self.shared["workforce_growth"]
        self.accounts = {}
        self.extra = {}          # added per-firm attributes, by name
        self.extra_default = {}
        self.extra_adds = set()  # the added attributes that add up in a merger
        self.extra_max = set()   # the added attributes where the buyer keeps the larger value in a merger
        self.extra_by_n = set()  # the added attributes weighted by employees in a merger
        self.extra_owner = {}    # the module that may set each owned attribute
        self.debts = {}          # the debts that firms hold and modules keep, by name (see add_debt)
        self.loans = {}          # the debts that firms owe, kept as books of loans, by name (see add_loans)
        self.money = None        # the stocks of money that firms and parties hold in the sales account (see add_money)
        self.same_year_receipts = True   # firms may pay taxes and lend the government out of income received in the same year
        self.post_change_taxes = True    # statutory rates on firms' earnings apply to earnings after the year's changes
        self.balance_zero_sum = True     # zero_sum members of an overlap group leave each industry's total priced markup unchanged
        self.linear_squeeze = True       # True: a fall of the markup subtracts in full down to ROUNDING; False: earlier sqrt(m^2 + F^2) - F curve
        self.allow_losses = True         # True: firms book negative earnings when costs or unsold goods exceed sales; False: clamp above zero
        self.national_income_share = True  # True: capital_share is primary operating surplus over National Income (BEA NIPA Table 1.12); False: legacy after-transfer E / total_income
        self.merge_by_base = True        # True: mergers weight multiplying markup gains by employees times base so the buyer's base stays between the merged firms' bases; False: legacy markup-earnings weight
        self.separate_firm_netting = True  # True: Model._net cancels industry-wide (`market_wide`) and single-firm multiplying markup moves within their own groups before cancelling any leftover cross-group opposite sign; False: pooled netting
        # Components of earnings per employee. At the start the whole markup is the base markup.
        base = np.broadcast_to(np.asarray(epe, dtype=float), size) / self.shared["wage"]
        self.components = {BASE: base.copy()}
        self.info = {BASE: Component("markup", None, 1.0, 1.0)}
        # Parties to transfers other than firms. `holds` lists the parties that keep what they receive
        # until they pay it out, with the money each holds. A party in `parties` and not in `holds`
        # only receives: the model does not follow what it does with the money.
        self.parties = {WAGE_EARNERS, GOVERNMENT, OWNERS}
        self.stakes = {}         # for each module that keeps parties' holdings of firms: a function that gives them (add_stakes)
        self.cash_rule = None    # the module that keeps the account of sales: what each firm can pay in cash in the year (set_cash_rule)
        self.holds = {GOVERNMENT: 0.0}
        self.public_debt_of_parties = {}   # the public debt that each party other than firms holds, in money (see hand_public_debt)
        self.opened = False      # True once the first year has begun: the opening holdings of the public debt are then fixed
        self.buyers = set()      # the parties that spend all they receive, in the same year, on what firms sell
        self.agencies = set()    # government agencies that hold their own money and pay out of what they held at the start of the year
        self.owned_parts = {}    # for a party that owns part of firms and is paid that part of their payout: the added attribute with its parts
        self.surplus_claims = {} # for an agency with a claim on the government's surplus: (the part, the label, the labels of the
                                 # government's account that are left out of the surplus)
        self.orders = {}         # for a party that buys from firms it names: the added attribute that names them
        self.overlap = {}        # for each group, the part of a smaller premium's excess that counts
        self.e = None            # earnings per employee: stored, and always equal to wage * markup + other income
        self.p = None            # price of one employee's output: stored, and always equal to wage * (1 + markup + costs)
        if arms is not None:
            from industries import ARMS
            self.add_attribute(ARMS, np.asarray(arms, dtype=float), -1.0, owner="core")
        self.refresh()

    # ---- added attributes

    def add_attribute(self, name, values, default, adds=False, keeps_max=False, by_employees=False, owner=None):
        """Give every firm an extra attribute, such as a label for a group of firms. A module calls this
        in its start(). In a merger the buyer keeps its own value, with `adds` takes the sum of its own
        and its targets' values (as for a debt), with `keeps_max` keeps whichever value is largest
        (as for the remaining years of a patent), or with `by_employees` takes the employee-weighted
        average (as for the share of employees covered by a patent). A new firm takes `default` unless
        the Found change supplies a value. With an `owner`, that module alone may set the values
        (SetAttribute)."""
        self.extra[name] = np.broadcast_to(np.asarray(values), self.n.size).copy()
        self.extra_default[name] = default
        if adds:
            self.extra_adds.add(name)
        if keeps_max:
            self.extra_max.add(name)
        if by_employees:
            self.extra_by_n.add(name)
        if owner is not None:
            self.extra_owner[name] = owner

    def add_debt(self, name, attribute, owner, owed, lent, repaid, written_off):
        """Declare a debt that firms hold and a module keeps, such as the debt of households, so that the
        core can check its books (see the top of this file). `attribute` is an added attribute, owned by
        `owner` and adding up in a merger, that holds what each firm is owed, in money. `owed`, `lent`,
        `repaid` and `written_off` are the keys of numbers that the module publishes every year, in money:
        the debt owed after the year's loans, and what was lent, repaid and written off in the year. A
        module calls this in its start()."""
        if self.extra_owner.get(attribute) != owner or attribute not in self.extra_adds:
            raise LedgerError(f"module '{owner}' declared the debt '{name}' on the attribute '{attribute}'. The "
                              f"attribute must be one it added with itself as owner and with adds=True.")
        self.debts[name] = {"attribute": attribute, "owner": owner, "owed": owed, "lent": lent,
                            "repaid": repaid, "written_off": written_off}

    def add_loans(self, name, attribute, owner, book, flows, interest_labels=()):
        """Declare a debt that firms owe, kept as a book of loans, so that the core can check its books (see the top of
        this file). `attribute` is an added attribute, owned by `owner` and adding up in a merger, that holds what each
        firm owes, in money. `book` is a function of no arguments that returns the loans as the module holds them at the
        time of the check: four arrays, the borrower, the holder (a position in the list of firms, or -1 - k for the
        party at place k of the list that comes fifth), the principal and the interest a year, and the list of the
        parties that hold loans. `flows` is a function of no arguments that returns the year's flows, in money: what was
        "lent", "repaid", "written_off" and "cancelled" (what ended because a firm came to hold its own debt), and the
        interest of the year: what was "interest_owed", what the borrowers could not pay and were lent
        ("interest_lent"), and what was written off with the loans ("interest_written_off"). `interest_labels` are the
        labels of the transfers that pay that interest. A module calls this in its start()."""
        if self.extra_owner.get(attribute) != owner or attribute not in self.extra_adds:
            raise LedgerError(f"module '{owner}' declared the loans '{name}' on the attribute '{attribute}'. The "
                              f"attribute must be one it added with itself as owner and with adds=True.")
        self.loans[name] = {"attribute": attribute, "owner": owner, "book": book, "flows": flows,
                            "interest_labels": tuple(interest_labels), "total": None}

    def add_money(self, attribute, owner, state):
        """Declare the stocks of money that firms and parties hold, so that the core checks them each year.
        `attribute` is an added attribute, owned by `owner` and adding up in a merger, that holds each firm's money.
        `state` is a function of no arguments that returns a dictionary for the last settled year: `ready` (True once a
        year has been settled), `parties` (money held by each party outside `holds`), `holds_snapshot` (sum of `holds`
        at the end of that year), `opening_total` (opening money before the first settled year, or None after),
        `deposits_created` (bank deposits created by new loans in that year) and `deposits_repaid` (bank deposits
        extinguished by loan repayments in that year)."""
        if self.extra_owner.get(attribute) != owner or attribute not in self.extra_adds:
            raise LedgerError(f"module '{owner}' declared money stocks on the attribute '{attribute}'. The attribute "
                              f"must be one it added with itself as owner and with adds=True.")
        self.money = {"attribute": attribute, "owner": owner, "state": state, "total": None}

    def hand_public_debt(self, parts):
        """Before the first year only: give parties other than firms their part of the opening public debt.
        `parts` maps each party, registered with add_party, to its part of the debt that firms hold. The core takes
        that part of every firm's holdings (the attribute HELD) and records it as the party's holdings, so the debt keeps its
        size. From then on the core changes a party's holdings only by what it lends and is repaid, as it does a
        firm's. A module calls this in its start(), after the debt module has added HELD."""
        if self.opened:
            raise LedgerError("the opening holdings of the public debt can be given out only before the first year")
        if HELD not in self.extra:
            raise LedgerError("no module keeps a record of the public debt that firms hold, so there is none to give out")
        total = sum(float(v) for v in parts.values())
        for party, part in sorted(parts.items()):
            if party not in self.parties or party == GOVERNMENT:
                raise LedgerError(f"'{party}' cannot hold the public debt: it is the government or no module registered it")
            if not 0.0 <= float(part) <= 1.0:
                raise LedgerError(f"the part of the public debt given to '{party}' must be from 0 to 1")
        if total > 1.0 + BOOKS_ROUNDING:
            raise LedgerError(f"the parts of the public debt given to parties come to {total:.6g}, more than the whole")
        whole = float(self.extra[HELD].sum())
        for party, part in sorted(parts.items()):
            self.public_debt_of_parties[party] = self.public_debt_of_parties.get(party, 0.0) + float(part) * whole
        self.extra[HELD] = self.extra[HELD] * max(1.0 - total, 0.0)

    def add_party(self, name, holds=False, buys=False, orders=None, agency=False, owns=None):
        """Name a party to transfers that is not a firm, such as a group of households. A module
        calls this in its start(). With holds=False the party only receives. With holds=True it
        keeps what it receives and can pay it out later, as the government does. With buys=True
        the party spends all it receives, in the same year, on what firms sell, and holds nothing.
        `orders` names an added attribute that says which firms such a party buys from: each firm's
        value, against the sum over all firms, is its part of what the party buys. With agency=True
        the party is a government agency that holds its own money, such as a sovereign wealth fund.
        It must hold money, and it pays only out of what it held at the start of the year. `owns`
        names an added attribute with the part of each firm, from 0 to 1, that the party owns and
        whose payout it is paid."""
        if holds and buys:
            raise LedgerError(f"party '{name}': a party that spends all it receives cannot hold money")
        if orders is not None and not buys:
            raise LedgerError(f"party '{name}': only a party that buys can name the firms it buys from")
        if agency and not holds:
            raise LedgerError(f"party '{name}': a government agency with its own money must hold it")
        if owns is not None and owns not in self.extra:
            raise LedgerError(f"party '{name}': the part of each firm it owns must be an added attribute")
        if agency:
            self.agencies.add(name)
        if owns is not None:
            self.owned_parts[name] = owns
        self.parties.add(name)
        if holds:
            self.holds.setdefault(name, 0.0)
        if buys:
            self.buyers.add(name)
        if orders is not None:
            self.orders[name] = orders

    def claim_surplus(self, name, part, label, left_out=()):
        """Give an agency a claim on `part` of the government's money to spare in each year, paid before the
        government repays any debt and no more than the agency's module allows for the year (SurplusLimit; see
        Model._government_loans). `label` names the payment in the year's results and in the government's account.
        `left_out` names labels of the government's account whose taxes are not part of the surplus, such as a tax
        collected to repay the holders of the debt. A module calls this in its start()."""
        if name not in self.agencies:
            raise LedgerError(f"'{name}' cannot claim the government's surplus: it is no agency registered with add_party")
        if not 0.0 <= float(part) <= 1.0:
            raise LedgerError(f"the part of the government's surplus claimed by '{name}' must be from 0 to 1")
        if sum(p for p, _, _ in self.surplus_claims.values()) + float(part) > 1.0 + BOOKS_ROUNDING:
            raise LedgerError("the claims on the government's surplus come to more than the whole")
        self.surplus_claims[name] = (float(part), label, tuple(left_out))

    def set_cash_rule(self, rule):
        """Name a function that gives, for the list of firms at the start of the year, the money each firm can pay this
        year for firms it buys without borrowing. A buyer pays in cash up to that, and the rest in its own shares. The
        module that keeps the account of sales calls this in its start(). Without it, a buyer pays the cash part in full."""
        self.cash_rule = rule

    def add_stakes(self, owner, parts):
        """Declare that parties hold parts of firms, so that a party is paid for its part when a firm is sold.
        `parts` is a function that takes the list of firms and returns, for each such party, the part of each firm
        it holds. A module calls this in its start()."""
        self.stakes[owner] = parts

    # ---- components

    def add_component(self, name, owner, kind="markup", group=None, default=None, values=None,
                      paid_from_wages=False, transfers=False, bought_from_firms=False, unpriced=False, wages=False,
                      zero_sum=False, market_wide=None, industry_default=False):
        """Register a component of earnings per employee. A module calls this in its start().

        kind    "markup" (neutral value 1), "income" (neutral value 0, in money per employee) or
                "cost" (neutral value 0; a cost other than the wage, counted in wages per employee:
                0.03 is a cost of three per cent of the wage for each employee). A cost component
                enters the price and never the earnings. A module that moves a markup without
                moving the price says so by moving a cost component by the opposite amount.
        group   None if the component multiplies with the others; otherwise the name of the group
                of components that hold the same buyers.
        default the value a newly founded firm takes (the neutral value unless given).
        transfers  income component only, and at most one for each module: the core sets it each
                year to what each firm received less what it paid under the owner's Transfer
                changes, for each employee. The owner cannot set it directly.
        bought_from_firms  cost component only: firms spend this cost on what other firms in the
                model sell, so the money is part of other firms' sales.
        unpriced  either a markup component in a group of its own (the part of the markup that
                firms did not receive while their price stayed as it was; `priced_markup` leaves it
                out) or a cost component that offsets that unpriced shortfall (`priced_costs` leaves
                it out).
        wages   cost component only: what the firm pays its own employees above the wage, counted in
                wages (below it if negative). It is in the price like any cost, and it is part of the
                wage bill, so wage earners receive it (wage_bill, own_pay).
        zero_sum  priced markup component in an overlap group only: moves earnings between the open
                firms of an industry and leaves each industry's total priced markup unchanged.
        market_wide  markup component only: True for an industry-wide condition (defaults to True when
                `group is None`, False in a group), False for a firm-specific advantage.
        industry_default  True when a newly founded firm takes its industry's employee-weighted
                average of this component (or the economy-wide average if its industry has no open
                firms) instead of `default`.
        The base markup exists from the start; registering it gives it its owner."""
        if kind not in ("markup", "income", "cost"):
            raise LedgerError(f"component '{name}': kind must be 'markup', 'income' or 'cost'")
        if name in self.info:
            if name == BASE and self.info[BASE].owner in (None, owner):
                self.info[BASE].owner = owner
                return
            raise LedgerError(f"module '{owner}' cannot register component '{name}': "
                              f"it already belongs to '{self.info[name].owner}'")
        neutral = 1.0 if kind == "markup" else 0.0
        if transfers and kind != "income":
            raise LedgerError(f"component '{name}': only an income component can record transfers")
        if transfers and self.transfer_component(owner) is not None:
            raise LedgerError(f"module '{owner}' already has a component that records its transfers")
        if kind != "markup" and group is not None:
            raise LedgerError(f"component '{name}': only a markup component can be in an overlap group")
        if bought_from_firms and kind != "cost":
            raise LedgerError(f"component '{name}': only a cost component can be laid out on what firms sell")
        if unpriced and not ((kind == "markup" and group == name) or kind == "cost"):
            raise LedgerError(f"component '{name}': only a cost component or a markup component in an overlap group of its own can be unpriced")
        if wages and (kind != "cost" or bought_from_firms):
            raise LedgerError(f"component '{name}': only a cost component that is not laid out on what firms sell can be pay")
        if zero_sum and (kind != "markup" or group is None or unpriced):
            raise LedgerError(f"component '{name}': only a priced markup component in an overlap group can be zero_sum")
        if industry_default and transfers:
            raise LedgerError(f"component '{name}': a component that records transfers cannot take an industry default")
        is_market_wide = (kind == "markup" and group is None) if market_wide is None else bool(market_wide)
        self.info[name] = Component(kind, owner, neutral, neutral if default is None else float(default),
                                    group, bool(paid_from_wages), bool(transfers), bool(bought_from_firms),
                                    bool(unpriced), bool(wages), bool(zero_sum), is_market_wide,
                                    bool(industry_default))
        start = neutral if values is None else values
        self.components[name] = np.broadcast_to(np.asarray(start, dtype=float), self.n.size).copy()
        if group is not None:
            self.overlap.setdefault(group, 0.0)     # only the largest premium counts, unless set otherwise
        self.refresh()

    def transfer_component(self, owner):
        """The name of the income component that records a module's transfers, or None."""
        for name, c in self.info.items():
            if c.settled and c.owner == owner:
                return name
        return None

    def markup_from(self, components):
        """The markup that a set of component arrays gives. Names are taken in alphabetical order,
        so the result does not depend on the order in which modules registered them."""
        out, groups = 1.0, {}
        for name in sorted(components):
            c = self.info[name]
            if c.kind != "markup":
                continue
            if c.group is None:
                out = out * components[name]
            else:
                groups.setdefault(c.group, []).append(components[name])
        for g in sorted(groups):
            out = out * group_value(groups[g], self.overlap[g])
        return np.broadcast_to(np.asarray(out, dtype=float), self.n.size)

    def markup(self):
        """Each firm's markup: the combination of its markup components."""
        return self.markup_from(self.components)

    def priced_markup(self):
        """Each firm's markup as its price asks it: the markup without any part that firms did not receive."""
        comps = {name: v for name, v in self.components.items() if not self.info[name].unpriced}
        return self.markup_from(comps)

    def markup_with(self, name, values):
        """Each firm's markup if one component had the given values and nothing else changed."""
        comps = dict(self.components)
        comps[name] = np.broadcast_to(np.asarray(values, dtype=float), self.n.size)
        return self.markup_from(comps)

    def markup_without(self, name):
        """Each firm's markup with one component at its neutral value."""
        return self.markup_with(name, self.info[name].neutral)

    def stacking_markup(self):
        """The product of the markup components that multiply together (every component outside a group)."""
        out = 1.0
        for name in sorted(self.components):
            c = self.info[name]
            if c.kind == "markup" and c.group is None:
                out = out * self.components[name]
        return np.broadcast_to(np.asarray(out, dtype=float), self.n.size)

    def market_markup(self):
        """Each firm's multiplying markup stripped of firm-specific multiplying advantages (`cost-cutting edge`,
        `stagflation lead` and `war premium`). Worked out from `stacking_markup()` and un-netted standing attributes so
        that `Model._net` never alters it."""
        sm = self.stacking_markup()
        s_rel = np.ones(self.n.size)
        if "standing cost edge" in self.extra:
            s = self.extra["standing cost edge"]
            k = self.sector_of.size
            lvl = np.bincount(self.ind, self.n * s, k) / np.maximum(np.bincount(self.ind, self.n, k), 1e-12)
            lvl_i = lvl[self.ind]
            s_rel = np.where(lvl_i > 0, s / np.where(lvl_i > 0, lvl_i, 1.0), 1.0)
        lead = np.zeros(self.n.size)
        cap = np.log1p(np.maximum(sm, 0.0))
        for attr in ("ahead of wages", "war gain"):
            if attr in self.extra:
                lead = lead + np.clip(self.extra[attr], 0.0, cap)
        lead = np.minimum(lead, cap)
        floor_mm = ROUNDING if self.allow_losses else 1e-300
        base_sm = np.where(lead > 0.0, np.maximum((sm - np.expm1(lead)) * np.exp(-lead), floor_mm), sm)
        return np.maximum(base_sm / np.maximum(s_rel, 1e-300), floor_mm)

    def other_income(self, only_outside_wages=False):
        """Other income per employee: the sum of the income components. With only_outside_wages,
        leave out the components that are paid out of the wage bill and the components that record
        transfers, because every transfer is paid by somebody whose income is already counted."""
        out = np.zeros(self.n.size)
        for name in sorted(self.components):
            c = self.info[name]
            if c.kind == "income" and not (only_outside_wages and (c.paid_from_wages or c.settled)):
                out = out + self.components[name]
        return out

    def has_income(self):
        return any(c.kind == "income" for c in self.info.values())

    def costs(self):
        """Costs other than the wage, for each employee, counted in wages: the sum of the cost components."""
        out = np.zeros(self.n.size)
        for name in sorted(self.components):
            if self.info[name].kind == "cost":
                out = out + self.components[name]
        return out

    def priced_costs(self):
        """Costs other than the wage that belong to the price asked, for each employee, counted in wages:
        the sum of the cost components without any entry (`unpriced=True`) that only offsets an unpriced
        sales shortfall."""
        out = np.zeros(self.n.size)
        for name in sorted(self.components):
            c = self.info[name]
            if c.kind == "cost" and not c.unpriced:
                out = out + self.components[name]
        return out

    def outlays_on_firms(self):
        """The costs that firms spend on what other firms in the model sell, for each employee, counted in wages."""
        out = np.zeros(self.n.size)
        for name in sorted(self.components):
            if self.info[name].bought_from_firms:
                out = out + self.components[name]
        return out

    def has_costs(self):
        return any(c.kind == "cost" for c in self.info.values())

    def pays_own(self):
        """Whether any firm pays its employees other than the wage: a cost component marked as pay exists."""
        return any(c.wages for c in self.info.values())

    def own_pay(self):
        """Each firm's average pay, as a multiple of the wage: 1 plus its cost components marked as pay."""
        out = np.ones(self.n.size)
        for name in sorted(self.components):
            if self.info[name].wages:
                out = out + self.components[name]
        return out

    def wage_bill(self, which=None):
        """What firms pay their employees in a year, in money: the wage times employees, plus each firm's
        pay above or below the wage (cost components marked as pay). `which` picks firms (a mask or positions)."""
        n = self.n if which is None else self.n[which]
        if not self.pays_own():
            return self.shared["wage"] * n.sum()
        pay = self.own_pay() if which is None else self.own_pay()[which]
        return self.shared["wage"] * (n * pay).sum()

    def wages_taxed(self, which=None):
        """The pay that a tax on wages is charged on, in money: the wage bill of firms and the pay of public
        employees. Public employees pay the same taxes on their pay as other employees. The privatisation module
        publishes their pay as a part of the wage bill (`public_pay_part`), and a tax reads last year's part."""
        return self.wage_bill(which) * (1.0 + max(float(self.accounts.get("public_pay_part", 0.0)), 0.0))

    def kept_wage_share(self):
        """The part of employed wages that working households kept last year after taxes, transfers and
        household debt interest (`wage_earners_net`). Intra-household retirement flows (`RETIRED`) stay inside
        working households, and `public_pay_part` divides by all private and public employees together."""
        A = self.accounts
        pf = A.get("party_flows") or {}
        w = pf.get(WAGE_EARNERS)
        if not w:
            return max(1.0 + float(A.get("wage_earners_net", 0.0)), 0.0)
        wb = float(w["wage_bill"])
        ret = (float(pf[RETIRED]["received"]) - float(pf[RETIRED]["paid"])) / wb if (RETIRED in pf and wb > 0.0) else 0.0
        pub = max(float(A.get("public_pay_part", 0.0)), 0.0)
        return max((1.0 + float(A.get("wage_earners_net", 0.0)) + ret) / (1.0 + pub), 0.0)

    def unit_cost(self):
        """The cost of one employee's output: the wage and the named costs."""
        return self.shared["wage"] * (1.0 + self.costs()) if self.has_costs() else np.full(self.n.size, self.shared["wage"])

    def components_of(self, positions):
        """A copy of every component's values for the given firms, to hand to a Found change."""
        return {name: values[positions].copy() for name, values in self.components.items()}

    def refresh(self):
        """Work out earnings per employee and the price from the wage and the components."""
        e = self.shared["wage"] * self.markup()
        self.p = self.unit_cost() + e   # price = cost + earnings from the markup (chapter 16, equation 1)
        self.e = e + self.other_income() if self.has_income() else e.copy()

    def __len__(self):
        return self.n.size

    @property
    def sector(self):
        return self.sector_of[self.ind]

    def earnings(self):
        return self.n * self.e

    def markup_earnings(self):
        """The part of each firm's earnings that comes from its markup."""
        return self.n * (self.shared["wage"] * self.markup()) if self.has_income() else self.n * self.e

    def expected_epe(self):
        """Each firm's capitalized expected earnings per employee: `L.e` when at least `0.002 * wage` (or whenever
        `allow_losses` is off), and a smooth positive turnaround valuation below that so loss-making firms have positive
        equity worth (Banerjee and Hofmann 2020, Table 1 and Table A1)."""
        if not self.allow_losses or not self.has_income():
            return self.e
        return _expected_epe(self.e, self.shared["wage"])

    def cap(self):
        return self.n * self.expected_epe() * self.h / (self.d * self.shared["nrr"])


def _expected_epe(e, wage):
    """Smooth positive capitalized expected earnings per employee from realized `e` and `wage`."""
    e = np.asarray(e, dtype=float)
    tau = 0.002 * float(wage)
    return np.where(e >= tau, e, (tau * tau) / np.maximum(2.0 * tau - e, 1e-300))


def top_positions(K, members, top):
    """Positions of the `top` largest firms by capitalization among `members`."""
    k = min(top, members.size)
    part = np.argpartition(K[members], -k)[-k:]
    return members[part]


def concert_of(L):
    """Each firm's concert: the part of its industry's employees with which it sets its price, from 0 to 1.

    The sabotage module keeps it (CONCERT) from the bodies firms join and pay for: a member of its industry's body
    acts with the part of the industry that the members hold, and any other firm with its own share. A rule that
    gives a firm power from acting with others reads this, and never the firm's rank. Without the sabotage module,
    or for a firm founded this year, it is the firm's own share of its industry's employees."""
    k = L.sector_of.size
    own = L.n / np.maximum(np.bincount(L.ind, L.n, k), 1e-300)[L.ind]
    if CONCERT not in L.extra:
        return own
    return np.maximum(L.extra[CONCERT], own)


def acts_in_concert(L, member=None):
    """True for each firm that sets its price together with others: a member of its industry's body (MEMBER), a firm
    that dominant capital across a border owns (the cross_border module) and a firm of a second country's own group
    of firms that act together (the second_country module). All False without those modules. `member` gives the
    members in place of the record MEMBER."""
    if member is None:
        member = (L.extra[MEMBER] > 0.5) if MEMBER in L.extra else np.zeros(len(L), dtype=bool)
    group = np.asarray(member, dtype=bool)
    if "owned_abroad" in L.extra:
        group = group | (L.extra["owned_abroad"] > 1.5)
    if "second_country_group" in L.extra:
        group = group | (L.extra["second_country_group"] > 0.5)
    return group


def squeeze(markup, change, linear=True):
    """A markup after a rule has moved it by an amount.

    With `linear` on (the default), a rise is added and a fall is subtracted in full down to `ROUNDING`
    (or the starting markup if already smaller), so ordinary falls are never slowed and a markup
    component stays positive for the bookkeeping. Firms whose markups fall below the normal return cut
    back production first (sabotage `own_hiring`) and are shut down by their owners if their return
    stays below normal (`failure.owners_give_up`): "produce only if you expect to earn at least the
    normal rate of return. Otherwise, shut down" (Capital as Power, chapter 12, "Is free competition
    free of power?").

    With `linear` off, a fall F is taken out of the margin m along the curve sqrt(m^2 + F^2) - F, an
    earlier rule chosen by comparing runs (a fall of 0.01 from 0.10 leaves 0.0905; a fall as large as
    the markup leaves 41 per cent of it)."""
    markup = np.asarray(markup, dtype=float)
    change = np.broadcast_to(np.asarray(change, dtype=float), markup.shape)
    if linear:
        fall = np.where(markup > 0.0, np.maximum(markup + change, np.minimum(markup, ROUNDING)), markup)
        return np.where(change >= 0.0, markup + change, fall)
    with np.errstate(divide="ignore", over="ignore", invalid="ignore"):
        f = np.minimum(change, 0.0)
        fall = markup * markup / (np.sqrt(markup * markup + f * f) - f)     # the same as sqrt(m^2 + F^2) - F, without cancelling
        fall = np.where(markup > 0.0, np.maximum(fall, np.minimum(markup, 1e-300)), fall)
    return np.where(change >= 0, markup + change, fall)


# What the workbench calls each number the core reports every year: label, unit, note. The units
# are the same as in a module's `figures`: "share" (a part of a whole, from 0 to 1), "rate" (a
# change in a year), "times" (a multiple), "index" (a scale from 0 to 1) and "number".
# Most keys are readouts (below). The rest are numbers the core keeps in L.shared or L.accounts,
# or that the workbench works out from the readouts (inflation, mergers against hiring).
CORE_FIGURES = {
    "firms": ("Number of firms", "number", ""),
    "dk": ("Differential capitalization", "times", "Average capitalization of a top 100 firm divided by that of the average firm (equals the top 100's share of all capitalization times the number of firms divided by 100)."),
    "dk_fixed": ("Differential capitalization (10-year fixed group)", "times", "Average capitalization of the 100 largest firms of 10 years earlier (or of the start in the first 10 years, counting closed or bought-out members at zero) divided by that of the average firm."),
    "breadth": ("Breadth", "times", "Employees of the average top 100 firm divided by those of the average firm (equals the top 100's share of all employees times the number of firms divided by 100)."),
    "depth": ("Depth", "times", "Earnings per employee of the top 100 divided by those of the average firm."),
    "d_earnings": ("Differential earnings", "times", "Average earnings of a top 100 firm divided by those of the average firm."),
    "d_multiple": ("Differential expected-earnings multiple", "times", "Expected-to-current earnings multiple of the top 100 divided by that of all firms (includes accurately expected growth as well as hype)."),
    "d_risk": ("Differential risk", "times", "Risk of the top 100 divided by the risk of all firms."),
    "top_share_employees": ("Top 100 share of employees", "share", ""),
    "top_share_cap": ("Top 100 share of capitalization", "share", ""),
    "employees_top_percent": ("Largest 1 per cent of firms: share of employees", "share",
                              "Employees of the 1 per cent of firms with the most employees, as a part of all employees."),
    "cap_top_percent": ("Largest 1 per cent of firms: share of capitalization", "share",
                        "Capitalization of the 1 per cent of firms worth the most, as a part of all capitalization."),
    "earnings_top_percent": ("Largest 1 per cent of firms: share of earnings", "share",
                             "Earnings of the 1 per cent of firms that earn the most, as a part of all earnings."),
    "cap_top_tenth_percent": ("Largest 0.1 per cent of firms: share of capitalization", "share",
                              "Capitalization of the 0.1 per cent of firms worth the most, as a part of all capitalization."),
    "earnings_top_tenth_percent": ("Largest 0.1 per cent of firms: share of earnings", "share",
                                   "Earnings of the 0.1 per cent of firms that earn the most, as a part of all earnings."),
    "employees_top_tenth_percent": ("Largest 0.1 per cent of firms: share of employees", "share",
                                    "Employees of the 0.1 per cent of firms with the most employees, as a part of all employees."),
    "gini_cap": ("Gini index of capitalization", "index",
                 "How unevenly capitalization is spread over all firms: 0 if every firm is worth the same, close to 1 if one firm is worth everything."),
    "gini_earnings": ("Gini index of earnings", "index", "The same, for earnings."),
    "gini_employees": ("Gini index of employees", "index", "The same, for employees."),
    "hh_cap": ("Herfindahl-Hirschman index of capitalization", "index",
               "The sum over all firms of the square of each firm's part of all capitalization."),
    "hh_earnings": ("Herfindahl-Hirschman index of earnings", "index", "The same, for earnings."),
    "hh_employees": ("Herfindahl-Hirschman index of employees", "index", "The same, for employees."),
    "capital_share": ("Capitalist share of income", "share", "Part of all income that goes to owners, each income counted once."),
    "unemployment": ("Unemployment", "share", "Part of the working population without paid work."),
    "price_level": ("Price level", "number", "Average price, weighted by employees. The wage at the start is 1."),
    "other_costs": ("Costs other than the wage", "number", "Average, counted in wages."),
    "power_index": ("Power index", "times", "Average capitalization of a top 100 firm, divided by the wage."),
    "employment": ("Employment", "number", "Number of people employed."),
    "markup": ("Average markup", "share", "Weighted by employees."),
    "markup_top": ("Average markup of the top 100", "share", "Weighted by employees."),
    "price_over_cost_p50": ("Price over unit cost: median", "times",
                            "50th percentile of price divided by unit cost, weighted by sales."),
    "price_over_cost_p75": ("Price over unit cost: 75th percentile", "times",
                            "75th percentile of price divided by unit cost, weighted by sales."),
    "price_over_cost_p90": ("Price over unit cost: 90th percentile", "times",
                            "90th percentile of price divided by unit cost, weighted by sales."),
    "other_income_part": ("Other income", "share", "Other income as a part of capitalist income."),
    "other_income_part_top": ("Other income of the top 100", "share", "Other income as a part of the top 100's capitalist income."),
    "inflation": ("Inflation", "rate", "Change in the price level from the year before."),
    "mergers_against_hiring": ("Mergers against new hiring", "times", "Employees bought by the top 100 for each new hire."),
    "da": ("Differential accumulation", "rate", "Change in differential capitalization in the year, on a log scale."),
    "concentration": ("Top 100 share of employees, as modules read it", "share", ""),
    "wage_earners_net": ("Net transfers to wage earners", "number", "What wage earners received less what they paid, as a part of the wage bill."),
    "wage": ("Wage", "number", "The wage at the start is 1."),
    "workforce": ("Working population", "number", ""),
    "workforce_growth": ("Growth of the working population", "rate", ""),
    "hiring_growth": ("Pace of hiring", "rate", "Natural increase of the working population plus people drawn into wage work."),
    "nrr": ("Normal rate of return", "rate", ""),
    "perm_sector": ("Opening of the sector boundary", "index", "How freely the top 100 can buy outside their industry but inside their sector."),
    "perm_nation": ("Opening of the national boundary", "index", "How freely the top 100 can buy anywhere in the country."),
}
# Numbers in CORE_FIGURES that are not readouts: where each comes from.
CORE_FIGURES_ELSEWHERE = {"inflation": "workbench", "mergers_against_hiring": "workbench", "da": "accounts",
                          "concentration": "accounts", "wage_earners_net": "accounts", "wage": "shared",
                          "workforce": "shared", "workforce_growth": "shared", "hiring_growth": "shared",
                          "nrr": "shared", "perm_sector": "shared", "perm_nation": "shared"}
FIGURE_UNITS = ("share", "rate", "times", "index", "number")


def spread(x):
    """How unevenly an amount is spread over firms, measured over every firm: the Gini index, the
    Herfindahl-Hirschman index, and the parts held by the largest 1 per cent and 0.1 per cent of firms.
    These measures do not pick out a fixed number of firms. Chapter 14, "Dominant capital":
    "The most elegant solution is to not delineate it all, and instead use an integral index such as Gini or
    Herfindahl-Hirschman (HH)". The Herfindahl-Hirschman index of firms that are all
    the same size is 1 divided by their number, so it falls as the number of firms grows. The Gini index and
    the parts of the largest 1 and 0.1 per cent do not depend on the number of firms in that way."""
    x = np.sort(np.asarray(x, dtype=float))
    count, total = x.size, float(x.sum())
    if count == 0 or total <= 0:
        return {"gini": 0.0, "hh": 0.0, "percent": 0.0, "tenth_percent": 0.0}
    rank = np.arange(1, count + 1)
    largest = lambda part: float(x[count - max(1, round(part * count)):].sum() / total)
    return {"gini": float(2.0 * (rank * x).sum() / (count * total) - (count + 1.0) / count),
            "hh": float(((x / total) ** 2).sum()),
            "percent": largest(0.01), "tenth_percent": largest(0.001)}


def weighted_quantiles(values, weights, quantiles):
    """Quantiles of `values`, weighted by `weights`, over entries where `weights` is above zero."""
    values = np.asarray(values, dtype=float)
    weights = np.asarray(weights, dtype=float)
    ok = np.isfinite(values) & np.isfinite(weights) & (weights > 0)
    if not ok.any():
        return tuple(1.0 for _ in quantiles)
    v, w = values[ok], weights[ok]
    order = np.argsort(v)
    v, w = v[order], w[order]
    cum = np.cumsum(w) / w.sum()
    return tuple(float(np.interp(q, cum, v)) for q in quantiles)


def readouts(L, top=100, mask=None, group=None):
    """Differential capitalization, breadth, depth and other readouts for a set of firms, such as
    one industry, one sector or the whole country.

    mask selects the firms (default: all firms).
    group fixes the top group by position (default: the `top` largest of the firms selected).
    """
    K = L.cap()
    members = np.arange(len(L)) if mask is None else np.flatnonzero(mask)
    g = top_positions(K, members, top) if group is None else np.asarray(group)
    E, n, h, d = L.earnings(), L.n, L.h, L.d

    def _ratio(num, den, default=0.0):
        return float(num / den) if den != 0.0 else default

    def parts(idx):
        if idx.size == 0:
            return {"count": 0, "employees": 0.0, "epe": 0.0, "earnings": 0.0,
                    "hype": 1.0, "risk": 1.0, "cap": 0.0}
        e_sum, n_sum = E[idx].sum(), n[idx].sum()
        expected = (E[idx] * h[idx]).sum()
        eh_over_d = (E[idx] * h[idx] / d[idx]).sum()
        return {"count": idx.size,
                "employees": n_sum / idx.size,
                "epe": e_sum / n_sum if n_sum != 0.0 else 0.0,
                "earnings": e_sum / idx.size,
                "hype": expected / e_sum if e_sum != 0.0 else 1.0,
                "risk": expected / eh_over_d if eh_over_d != 0.0 else 1.0,
                "cap": K[idx].mean()}

    D, A = parts(g), parts(members)
    emp = n[members].sum()
    top_count = max(1, round(0.01 * members.size))                   # the largest 1 per cent of the firms selected
    wage = L.shared["wage"]
    markup = L.markup()
    if L.has_income():
        other = n * L.other_income()                              # other income, in money
        from_markup = E[members].sum() - other[members].sum()
        primary_cap = from_markup + (n * L.other_income(only_outside_wages=True))[members].sum()
        # Total income counts each primary income once (BEA NIPA Table 1.12 National Income); secondary fiscal
        # and consumer-interest transfers (`settled` and `paid_from_wages`) are excluded from primary National Income.
        w_mem = wage * emp if not L.pays_own() else L.wage_bill(members)
        if L.national_income_share:
            cap_num = max(primary_cap, 0.0)
            total_income = cap_num + w_mem
        else:
            cap_num = E[members].sum()
            total_income = primary_cap + w_mem
        e_mem, e_top = E[members].sum(), E[g].sum()
        other_part = other[members].sum() / e_mem if e_mem != 0.0 else 0.0
        other_part_top = other[g].sum() / e_top if e_top != 0.0 else 0.0
    else:
        total_income = E[members].sum() + (wage * emp if not L.pays_own() else L.wage_bill(members))
        cap_num = E[members].sum()
        other_part = other_part_top = 0.0
    S = {"cap": spread(K[members]), "earnings": spread(E[members]), "employees": spread(n[members])}
    uc = L.unit_cost()[members]
    pc = np.where(uc > 0, L.p[members] / np.where(uc > 0, uc, 1.0), np.nan)
    pc_p50, pc_p75, pc_p90 = weighted_quantiles(pc, np.where(uc > 0, n[members] * L.p[members], 0.0), (0.50, 0.75, 0.90))
    k_mem = K[members].sum()
    n_top = n[g].sum()
    emp_top_pct = (np.partition(n[members], members.size - top_count)[-top_count:].sum() / emp
                   if members.size > 0 and emp > 0 else 0.0)
    cap_top_pct = (np.partition(K[members], members.size - top_count)[-top_count:].sum() / k_mem
                   if members.size > 0 and k_mem > 0 else 0.0)
    wf = L.shared["workforce"]
    return {
        "firms": members.size,
        "dk": _ratio(D["cap"], A["cap"]),                # differential capitalization
        "dk_fixed": _ratio(D["cap"], A["cap"]),          # 10-year fixed-group differential capitalization (overridden in Model.step)
        "breadth": _ratio(D["employees"], A["employees"]),   # differential employees
        "depth": _ratio(D["epe"], A["epe"]),             # differential earnings per employee
        "d_earnings": _ratio(D["earnings"], A["earnings"]),
        "d_multiple": _ratio(D["hype"], A["hype"], 1.0),
        "d_risk": _ratio(D["risk"], A["risk"], 1.0),
        "top_share_employees": n_top / emp if emp > 0 else 0.0,
        "top_share_cap": K[g].sum() / k_mem if k_mem > 0 else 0.0,
        "employees_top_percent": emp_top_pct,
        "cap_top_percent": cap_top_pct,
        # The spread over all firms (see spread). Differential capitalization above is the top 100's part of all
        # capitalization times the number of firms divided by 100, so it grows with the number of firms.
        "earnings_top_percent": S["earnings"]["percent"],
        "cap_top_tenth_percent": S["cap"]["tenth_percent"],
        "earnings_top_tenth_percent": S["earnings"]["tenth_percent"],
        "employees_top_tenth_percent": S["employees"]["tenth_percent"],
        "gini_cap": S["cap"]["gini"], "gini_earnings": S["earnings"]["gini"], "gini_employees": S["employees"]["gini"],
        "hh_cap": S["cap"]["hh"], "hh_earnings": S["earnings"]["hh"], "hh_employees": S["employees"]["hh"],
        "capital_share": cap_num / total_income if total_income != 0.0 else 0.0,   # primary capitalist income as a part of National Income (NIPA Table 1.12)
        "unemployment": 1.0 - emp / wf if wf > 0 else 0.0,
        "price_level": (L.p[members] * n[members]).sum() / emp if emp > 0 else 0.0,   # average price, weighted by employees
        "other_costs": (L.costs()[members] * n[members]).sum() / emp if emp > 0 else 0.0,   # average cost other than the wage, counted in wages
        "power_index": D["cap"] / wage if wage != 0.0 else 0.0,
        "employment": emp,
        "markup": (n[members] * markup[members]).sum() / emp if emp > 0 else 0.0,        # average markup, weighted by employees
        "markup_top": (n[g] * markup[g]).sum() / n_top if n_top > 0 else 0.0,            # the same for the top group
        "price_over_cost_p50": pc_p50,                               # price divided by unit cost, percentiles weighted by sales
        "price_over_cost_p75": pc_p75,
        "price_over_cost_p90": pc_p90,
        "other_income_part": other_part,                 # other income as a part of capitalist income
        "other_income_part_top": other_part_top,         # the same for the top group
    }


def _logmean(a, b):
    # Close is judged by the ratio alone: earnings per employee near 0 (a firm that paid out all it had)
    # can be far apart in ratio although both are tiny, and then only the true log mean divides exactly.
    diff_ln = np.log(a) - np.log(b)
    same = np.isclose(a, b, atol=0.0) | (diff_ln == 0.0)
    return np.where(same, a, (a - b) / np.where(same, 1.0, diff_ln))


# ---------------------------------------------------------------- the model

class Model:
    """A list of firms and a list of modules. In each step (one year):

    1. every module reads the same list of firms, as it stands at the start of the step, and proposes changes;
    2. all scalings and all changes to components are applied together, the wage is updated,
       and earnings per employee and the price are worked out again from the components;
    3. mergers, foundings and dissolutions are applied in a fixed order. A firm that closes in the year neither
       buys nor is bought in it (see _drop_closing_purchases);
    4. shared numbers and published accounts are updated;
    5. the change in differential capitalization is divided among its sources.

    After step 2, and again after step 3, the core cancels opposite moves in the markup
    components that multiply together (see _net). This changes no firm's markup, and no source
    is credited for it.

    The order in which modules are listed makes no difference to the result. The core applies
    changes in the alphabetical order of their sources, and combines components in the
    alphabetical order of their names.
    """
    CORE_SUPPLIES = ("unemployment", "capital_share", "concentration", "transfers", "wage_earners_net", "party_flows", "government",
                     "exchanges", "moved_to", "moved_bought", "split_from")

    def __init__(self, ledger, modules=(), top=100, seed=0, overlap=None, netting=True,
                 privileges="worth"):
        self.L = ledger
        # privileges: a test of whether a group of firms marked at the start comes to lead. No rule gives a group, a
        # rank or a count of firms anything: firms gain power from the bodies they join and pay for and from what
        # they hold (concert_of, acts_in_concert). "worth", the default, marks no group. "first_year" marks the
        # `top` largest firms at the start, and "random" `top` firms picked at random. A firm keeps its place in
        # such a group for as long as it exists, a firm it buys does not bring one, and a new firm has none. The
        # marks change nothing in a run; readouts compare the group with the `top` largest firms of each year.
        if privileges not in ("worth", "first_year", "random"):
            raise ValueError(f"privileges is 'worth', 'first_year' or 'random', not '{privileges}'")
        self.privileges = privileges
        self.modules = list(modules)
        self.top = top
        self.seed = seed
        self.netting = netting      # False keeps every module's moves without cancelling them; for comparisons only
        self.streams = {m.name: np.random.default_rng([seed, zlib.crc32(m.name.encode())])
                        for m in self.modules}
        self._arms_streams = {}
        self.history = []
        self.settlement = {"transfers": [], "parties": {}}     # the list of last year's transfers
        self.exchanges = []                                     # last year's exchanges of ownership
        self.books = None               # the core's record of the stocks it checks: set when the first year begins
        self.government = {"gaps": {}, "held": 0.0, "lent": 0.0, "taxed_earnings": 0.0, "taxed_wages": 0.0,
                           "rate_earnings": 0.0, "rate_wages": 0.0}
        supplied = set(self.CORE_SUPPLIES)
        for m in self.modules:
            supplied.update(getattr(m, "supplies", ()))
        for m in self.modules:
            optional = set(getattr(m, "optional_reads", ()))
            missing = [r for r in getattr(m, "reads", ()) if r not in supplied and r not in optional]
            if missing:
                raise ValueError(f"module '{m.name}' reads {missing}, which no active module supplies")
        self._core_accounts()
        # A component that starts at a value other than its neutral one changes the opening list of
        # firms (an opening cost is in the opening price). A module registers such a component in
        # register(). The core calls register() for every module, in the alphabetical order of their
        # names, before any start(). So every start() reads the same opening list of firms, and the
        # order of the modules cannot matter.
        for m in sorted(self.modules, key=lambda m: m.name):
            if hasattr(m, "register"):
                m.register(self.L)
        for m in self.modules:
            self.L.accounts.update(m.start(self.L) if hasattr(m, "start") else {})
        # overlap: for a named group, the part of each smaller premium's excess over 1 that counts
        # (0: only the largest counts; 1: all multiply in full). A setting, and a rule made for this model.
        for g, part in (overlap or {}).items():
            self.L.overlap[g] = float(part)
        self.L.opened = True
        self.L.refresh()
        c0 = top_positions(self.L.cap(), np.arange(len(self.L)), top)
        self._cohorts = [(c0, c0.size)]
        if privileges != "worth":
            count = len(self.L)
            group = np.zeros(count)
            if privileges == "first_year":
                group[top_positions(self.L.cap(), np.arange(count), top)] = 1.0
            else:
                pick = np.random.default_rng([seed, zlib.crc32(b"privileges")]).choice(count, min(top, count), replace=False)
                group[pick] = 1.0
            self.L.add_attribute(GROUP, group, 0.0, owner="core")
            self.L.shared[GROUP_SIZE] = top

    def _core_accounts(self):
        r = readouts(self.L, self.top)
        # "transfers": for each label, the money asked and the money paid in the last year, what firms lent the
        # government under it, what firms received under it less what they paid, and what they paid as a price. A module reads it the next
        # year, like every account, to learn whether its transfers were paid in full.
        paid = {}
        for t in self.settlement["transfers"]:
            row = paid.setdefault(t["label"], {"asked": 0.0, "paid": 0.0, "lent_to_government": 0.0, "to_firms": 0.0,
                                               "paid_as_price": 0.0, "received_as_price": 0.0, "sales_to_firms": 0.0,
                                               "paid_to_owners": 0.0})
            row["asked"] += t["asked"]
            row["paid"] += t["paid"]
            if t.get("price") and t["payer"] == "firms":   # what firms paid as the price of something they got
                row["paid_as_price"] += t["paid"]
            if t.get("price") and t["receiver"] == "firms":    # what firms received as the price of something they gave
                row["received_as_price"] += t["paid"]
                if t.get("sale"):                           # of that, the price of firms, parts of firms or shares
                    row["sales_to_firms"] += t["paid"]
            if t.get("to_owner"):           # what firms paid a party as its part of their payout as an owner
                row["paid_to_owners"] += t["paid"]
            if t["loan"]:                   # money firms lent to the government (above 0) or it repaid them (below 0)
                row["lent_to_government"] += t["paid"] * ((t["payer"] == "firms") - (t["receiver"] == "firms"))
            elif not (t.get("price") or t.get("to_owner")):   # what firms received less what they paid: income to them
                row["to_firms"] += t["paid"] * ((t["receiver"] == "firms") - (t["payer"] == "firms"))
        # "wage_earners_net": what wage earners received in transfers less what they paid, as a part of the wage bill.
        w = self.settlement["parties"].get(WAGE_EARNERS)
        net = (w["received"] - w["paid"]) / w["wage_bill"] if w and w["wage_bill"] > 0 else 0.0
        # "party_flows": for each party that is not a firm, what it received and paid in transfers in the last
        # year and what it holds. It is empty in a year with no transfers.
        flows = {p: dict(row) for p, row in self.settlement["parties"].items()}
        # "government": the government's one account in the last year: each label's gap, what it held at the
        # start, what it borrowed (below 0: repaid), and what the taxes at rates in law asked of firms' earnings
        # and of wages (see Model._government_loans).
        gov = {k: (dict(v) if isinstance(v, dict) else v) for k, v in self.government.items()}
        self.L.accounts["exchanges"] = [dict(e) for e in getattr(self, "exchanges", [])]     # last year's exchanges of ownership
        self.L.accounts.update(unemployment=r["unemployment"], capital_share=r["capital_share"],
                               concentration=r["top_share_employees"], transfers=paid, wage_earners_net=net,
                               party_flows=flows, government=gov)

    def _lndk(self, group=None):
        K = self.L.cap()
        g = top_positions(K, np.arange(len(K)), self.top) if group is None else group
        return float(np.log(K[g].mean() / K.mean()))

    # ---- the guard

    def _guard(self, touched, stage):
        """Stop the run if the list of firms holds an impossible value, and name the sources that
        changed the offending firms in this step."""
        L = self.L
        tests = [("employees that are negative or not finite", ~np.isfinite(L.n) | (L.n < 0)),
                 ("earnings per employee that are not finite" if L.allow_losses
                  else "earnings per employee that are negative or not finite",
                  ~np.isfinite(L.e) if L.allow_losses else (~np.isfinite(L.e) | (L.e < 0))),
                 ("a price that is not finite or not positive", ~np.isfinite(L.p) | (L.p <= 0)),
                 ("hype that is not finite or not positive", ~np.isfinite(L.h) | (L.h <= 0)),
                 ("risk that is not finite or not positive", ~np.isfinite(L.d) | (L.d <= 0))]
        if L.has_costs():
            unit = L.unit_cost()
            tests.append(("a cost for each employee that is not finite or not above zero", ~np.isfinite(unit) | (unit <= 0)))
        for name, values in L.components.items():
            c = L.info[name]
            bad = ~np.isfinite(values) | ((values <= 0) if c.kind == "markup" else False)
            tests.append((f"a value of the component '{name}' (owned by '{c.owner}') that is not finite"
                          + (" or not positive" if c.kind == "markup" else ""), bad))
        for what, bad in tests:
            if np.any(bad):
                sources = sorted(s for s, mask in touched.items() if mask[bad].any())
                named = ", ".join(sources) if sources else "none (no change of this step touched them)"
                raise LedgerError(
                    f"The run was stopped in step {len(self.history) + 1}, {stage}. "
                    f"{int(np.sum(bad))} of {len(L)} firms have {what}. "
                    f"Sources that changed these firms in this step: {named}.")

    # ---- the check of the books at the end of each year (see the top of this file)

    def _tracked(self):
        """The debts that firms hold and the core checks, each with the added attribute that holds them."""
        L = self.L
        out = {PUBLIC_DEBT: HELD} if HELD in L.extra else {}
        for name in sorted(L.debts):
            out[name] = L.debts[name]["attribute"]
        return out

    def _unbalanced(self, gap, scale, what, modules=(), one_firm=False):
        """Stop the run if `gap` is larger than rounding by the computer allows for amounts of `scale`. A sum over
        firms keeps the rounding of its largest parts, so for a sum the scale is never less than all income in the
        year. For one firm's figure (`one_firm`) it is the firm's own amounts."""
        scale = float(scale) if one_firm else max(float(scale), self._income)
        allowed = BOOKS_ROUNDING * scale
        if np.isfinite(gap) and abs(gap) <= allowed:
            return
        named = ", ".join(sorted(set(modules))) if modules else "no module's change explains it"
        raise LedgerError(f"The books do not balance at the end of year {len(self.history) + 1}. {what} "
                          f"Module: {named}. Gap: {gap:,.6g}. Rounding by the computer allows {allowed:,.3g}, "
                          f"one part in a thousand million of {scale:,.6g}.")

    def _open_books(self):
        """What the core checks the year against: each firm's holdings of each debt at the start of the year. When
        the first year begins, the core also takes the money each party holds as the opening stock."""
        L = self.L
        tracked = self._tracked()
        if self.books is None:
            self.books = {"holds": dict(L.holds)}
        self._flows, self._before_structure, self._ended = {}, {}, {}
        self._income = float(np.maximum(L.earnings(), 0.0).sum()) + L.wage_bill()     # all income at the start of the year
        self._parties_open = dict(L.public_debt_of_parties)       # the public debt that parties other than firms hold
        return {name: L.extra[a].copy() for name, a in tracked.items()}

    def _check_holdings(self, opening, changes):
        """After the year's transfers and before the year's mergers: each component that records transfers holds what
        firms received less what they paid under its module's transfers. Each firm's holdings of the public debt changed
        by what it lent less what it was repaid, and each declared debt by what its module says was lent, repaid
        and written off, and it comes to the debt owed that the module publishes."""
        L = self.L
        st = self.settlement.get("check")
        if st:              # a guard on the core's arithmetic: each component that records transfers holds what firms received less what they paid
            for source, total in sorted(st["to_firms"].items()):
                name = L.transfer_component(source)
                recorded = float((L.n * L.components[name]).sum())
                gross = sum(abs(paid) for t, _, paid, _ in st["rows"] if t.source == source)
                self._unbalanced(recorded - total, gross + abs(total),
                                 f"The income '{name}', added up over firms, is not what firms received less what "
                                 f"they paid under the module's transfers.", [source])
        published = {c.key: c.value for c in changes if isinstance(c, Publish)}
        for name, a in self._tracked().items():
            before, now = opening[name], L.extra[a]
            touching = [c.source for c in changes if (isinstance(c, Scale) and c.term == a)
                        or (isinstance(c, SetAttribute) and c.name == a)]
            if name == PUBLIC_DEBT:
                change = self.settlement.get("lent_by_firm", np.zeros(len(L)))
                loans = self.settlement.get("loans", {"lent": 0.0, "repaid": 0.0})
                # The holdings must have changed by the year's loans and repayments, with no floor at 0. The update
                # in step() clears only rounding below 0, so a repayment above what a firm holds shows here as a gap.
                expected = before + change
                size = np.abs(before) + np.abs(change)
                allowed = BOOKS_ROUNDING * (size + size.sum() / max(len(L), 1))
                short = expected < -allowed
                if short.any():
                    worst = int(np.argmin(np.where(short, expected, 0.0)))
                    repayers = [t.source for t, _, p, _ in (st or {}).get("rows", [])
                                if t.loan and isinstance(t.payer, str) and t.payer == GOVERNMENT and p > 0]
                    self._unbalanced(float(expected[worst]), float(allowed[worst] / BOOKS_ROUNDING),
                                     f"The government repaid more of its debt than the firm held, for "
                                     f"{int(short.sum())} of the firms. The gap is what the firm with the largest "
                                     f"one was repaid beyond its holdings.", repayers or [GOVERNMENT], one_firm=True)
                gap = now - expected
                bad = ~(np.abs(gap) <= allowed)
                if bad.any():
                    worst = int(np.argmax(np.where(bad, np.abs(gap), -1.0)))
                    self._unbalanced(float(gap[worst]), float(allowed[worst] / BOOKS_ROUNDING),
                                     f"The public debt that {int(bad.sum())} firms hold changed by more or less than "
                                     f"they lent the government less what it repaid them. The gap is for the firm "
                                     f"with the largest one.", touching, one_firm=True)
                self._check_parties(touching)
                # The debt the debt module reports is what its holders hold: firms and parties, at the start of the year.
                reporters = [c.source for c in changes if isinstance(c, Publish) and c.key == "government_debt"]
                if reporters:
                    held = float(before.sum()) + sum(self._parties_open.values())
                    reported = float(published["government_debt"])
                    self._unbalanced(reported - held, abs(reported) + abs(held),
                                     f"The government's debt that the module reports is not the public debt that "
                                     f"firms and other holders hold at the start of the year, {held:,.6g}.", reporters)
                lent_parties = self.settlement.get("lent_by_party", {})
                self._flows[name] = {"lent": loans["lent"] + sum(max(v, 0.0) for v in lent_parties.values()),
                                     "repaid": loans["repaid"] - sum(min(v, 0.0) for v in lent_parties.values()),
                                     "written_off": 0.0}
            else:
                d = L.debts[name]
                keys = ("lent", "repaid", "written_off", "owed")
                missing = [d[k] for k in keys if d[k] not in published]
                if missing:
                    raise LedgerError(f"module '{d['owner']}' declared the debt '{name}' and did not publish "
                                      f"{', '.join(missing)} in year {len(self.history) + 1}")
                lent, repaid, written_off, owed = (float(published[d[k]]) for k in keys)
                s0, s1 = float(before.sum()), float(now.sum())
                scale = abs(s0) + abs(lent) + abs(repaid) + abs(written_off)
                self._unbalanced(s1 - (s0 + lent - repaid - written_off), scale,
                                 f"What firms hold of '{name}' changed by more or less than was lent, less what was "
                                 f"repaid and written off.", touching or [d["owner"]])
                self._unbalanced(s1 - owed, scale, f"What firms hold of '{name}' is not the debt owed that its "
                                 f"module publishes.", [d["owner"]])
                self._flows[name] = {"lent": lent, "repaid": repaid, "written_off": written_off, "owed": owed}
            self._before_structure[name] = float(now.sum())
        if L.money is not None:
            m = L.money
            a, owner = m["attribute"], m["owner"]
            now = L.extra[a]
            others = [c.source for c in changes if ((isinstance(c, Scale) and c.term == a)
                      or (isinstance(c, SetAttribute) and c.name == a)) and c.source != owner]
            ms = m["state"]()
            firm_expected = float(ms["firm_total"])
            self._unbalanced(float(now.sum()) - firm_expected, abs(firm_expected) + float(np.abs(now).sum()),
                             f"What firms hold of '{a}' is not the money that '{owner}' accounted for.",
                             others or [owner])
            allowed_f = BOOKS_ROUNDING * (np.abs(now) + max(float(np.abs(now).sum()), self._income) / max(len(L), 1))
            neg = now < -allowed_f
            if neg.any():
                worst = int(np.argmin(np.where(neg, now, 0.0)))
                self._unbalanced(float(now[worst]), float(allowed_f[worst] / BOOKS_ROUNDING),
                                 f"{int(neg.sum())} firms hold less than nothing in '{a}'. The gap is for the firm "
                                 f"with the largest shortfall.", others or [owner], one_firm=True)
            parties_m = dict(ms["parties"])
            for p, val in sorted(parties_m.items()):
                val = float(val)
                if val < -BOOKS_ROUNDING * max(abs(val), self._income):
                    self._unbalanced(val, abs(val), f"'{p}' holds less than nothing in money.", [owner])
            if ms["ready"]:
                prev = float(ms["opening_total"]) if m["total"] is None else m["total"]
                created, repaid_m = float(ms["deposits_created"]), float(ms["deposits_repaid"])
                total_now = float(now.sum()) + sum(float(v) for v in parties_m.values()) + float(ms["holds_snapshot"])
                scale_m = abs(prev) + abs(total_now) + abs(created) + abs(repaid_m)
                self._unbalanced(total_now - (prev + created - repaid_m), scale_m,
                                 "All money held by firms and parties changed by more or less than the deposits "
                                 "created by bank loans less the deposits extinguished by loan repayments.",
                                 others or [owner])
                m["total"] = total_now
            self._money_before = float(now.sum())
            self._money_ended = 0.0
            self._money_state = ms

    def _check_loans(self, changes, closing):
        """After the year's transfers and before the year's mergers: each book of loans that firms owe (Ledger.add_loans).
        Every loan has a borrower and a holder in the list or a registered party, no firm holds its own debt, and no
        loan names a firm that closes this year. What each firm owes is what its loans come to. The whole book changed
        from last year's by what the module publishes as lent, less what it publishes as repaid, written off and
        cancelled. Returns, for each book, the year's flows and what is held, for the year's results."""
        L = self.L
        published = {c.key: c.value for c in changes if isinstance(c, Publish)}
        out = {}
        count = len(L)
        for name in sorted(L.loans):
            d = L.loans[name]
            owner = [d["owner"]]
            borrower, holder, principal, interest, parties = d["book"]()
            parties = list(parties)
            borrower, holder = np.asarray(borrower, dtype=int), np.asarray(holder, dtype=int)
            principal, interest = np.asarray(principal, dtype=float), np.asarray(interest, dtype=float)
            if not (len(borrower) == len(holder) == len(principal) == len(interest)):
                raise LedgerError(f"The books do not balance in year {len(self.history) + 1}. The book of '{name}' "
                                  f"does not give a borrower, a holder, a principal and an interest for every loan.")
            bad = ((borrower < 0) | (borrower >= count) | (holder < -len(parties)) | (holder >= count) | (borrower == holder)
                   | ~np.isfinite(principal) | ~np.isfinite(interest) | (principal < 0) | (interest < 0))
            if bad.any():
                raise LedgerError(f"The books do not balance in year {len(self.history) + 1}. {int(bad.sum())} loans of "
                                  f"'{name}' have no borrower or holder in the list, are owed by a firm to itself, or "
                                  f"are below nothing. Module: {d['owner']}.")
            for party in parties:
                if party not in L.parties:
                    raise LedgerError(f"The loans of '{name}' held outside the list of firms name '{party}', which no "
                                      f"module registered.")
            live = principal > 0
            ends = closing[borrower[live]].any() or closing[holder[live & (holder >= 0)]].any()
            if ends:
                raise LedgerError(f"The books do not balance in year {len(self.history) + 1}. A loan of '{name}' is "
                                  f"still owed by or to a firm that closes this year. Module: {d['owner']}.")
            owed = np.bincount(borrower, principal, count)
            debt = L.extra[d["attribute"]]
            allowed = BOOKS_ROUNDING * (np.abs(debt) + np.abs(owed) + float(np.abs(debt).sum()) / max(count, 1))
            gap = owed - debt
            if (np.abs(gap) > allowed).any():
                worst = int(np.argmax(np.abs(gap) - allowed))
                self._unbalanced(float(gap[worst]), float(allowed[worst] / BOOKS_ROUNDING),
                                 f"What {int((np.abs(gap) > allowed).sum())} firms owe of '{name}' is not what their "
                                 f"loans come to. The gap is for the firm with the largest one.", owner, one_firm=True)
            flows = d["flows"]()
            keys = ("lent", "repaid", "written_off", "cancelled")
            lent, repaid, written_off, cancelled = (float(flows[k]) for k in keys)
            # The interest of the year: what the holders received in money, what the borrowers were lent because they
            # could not pay it, and what was written off with the loans, come to the interest owed.
            paid = sum(row["paid"] for row in self.settlement["transfers"] if row["label"] in d["interest_labels"])
            owed_i = float(flows.get("interest_owed", 0.0))
            got_i = paid + float(flows.get("interest_lent", 0.0)) + float(flows.get("interest_written_off", 0.0))
            self._unbalanced(got_i - owed_i, abs(owed_i) + abs(got_i),
                             f"The interest on '{name}' that its holders received, that borrowers were lent and that was "
                             f"written off does not come to the interest owed, {owed_i:,.6g}.", owner)
            total = float(principal.sum())
            if d["total"] is not None:
                scale = abs(d["total"]) + abs(lent) + abs(repaid) + abs(written_off) + abs(cancelled)
                self._unbalanced(total - (d["total"] + lent - repaid - written_off - cancelled), scale,
                                 f"The loans of '{name}' changed by more or less than was lent, less what was repaid, "
                                 f"written off and cancelled.", owner)
            d["total"] = total
            out[name] = {"lent": lent, "repaid": repaid, "written_off": written_off, "cancelled": cancelled,
                         "owed": total, "held_by_firms": float(principal[holder >= 0].sum()),
                         "held_by_parties": {p: float(principal[holder == -1 - k].sum()) for k, p in enumerate(parties)},
                         "interest_owed": owed_i, "interest_paid": paid,
                         "interest_lent": float(flows.get("interest_lent", 0.0)),
                         "interest_written_off": float(flows.get("interest_written_off", 0.0))}
        return out

    def _check_parties(self, touching):
        """The public debt that each party other than firms holds changed only by what it lent the government less what
        the government repaid it, and no party was repaid more than it held."""
        L = self.L
        change = self.settlement.get("lent_by_party", {})
        for p in sorted(set(self._parties_open) | set(L.public_debt_of_parties) | set(change)):
            before, moved = self._parties_open.get(p, 0.0), change.get(p, 0.0)
            now, size = L.public_debt_of_parties.get(p, 0.0), abs(before) + abs(moved)
            if before + moved < -BOOKS_ROUNDING * max(size, self._income):
                self._unbalanced(before + moved, size, f"The government repaid '{p}' more of its debt than it held.",
                                 [GOVERNMENT])
            self._unbalanced(now - max(before + moved, 0.0), size, f"The public debt that '{p}' holds changed by more or "
                             f"less than it lent the government less what it repaid it.", touching or [GOVERNMENT])

    def _pass_holdings(self, opening, bought, remove, merging, dissolving):
        """After the year's mergers and before firms leave the list: every bought firm's holdings passed to its
        buyer. The holdings of firms that close end with them."""
        L = self.L
        for name, a in self._tracked().items():
            values = L.extra[a]
            before = self._before_structure[name]
            self._unbalanced(float(values[~bought].sum()) - before, abs(before) + float(np.abs(values).sum()),
                             f"In the year's mergers the holdings of '{name}' did not pass to the buyers in full.",
                             merging)
            self._ended[name] = float(values[remove & ~bought].sum())
        if L.money is not None:
            values = L.extra[L.money["attribute"]]
            before = self._money_before
            self._unbalanced(float(values[~bought].sum()) - before, abs(before) + float(np.abs(values).sum()),
                             f"In the year's mergers the holdings of '{L.money['attribute']}' did not pass to the "
                             f"buyers in full.", merging)
            self._money_ended = float(values[remove & ~bought].sum())

    def _check_books(self, opening, structural, closing=None, bought=None, split_from=None, published=None):
        """At the end of the year: what each firm and wage earners paid, every party's money and every debt that firms
        hold match the flows of the year. A declared debt is checked against the numbers its module publishes. Returns the record of the debts: for each, what was lent, repaid and
        written off in the year, what firms hold at the end, and what ended with firms that closed; for a declared
        debt also the debt owed that its module publishes."""
        L = self.L
        if closing is not None and bought is not None and (bought & closing).any():
            raise LedgerError(f"The books do not balance at the end of year {len(self.history) + 1}. "
                              f"{int((bought & closing).sum())} firms were both bought in a merger and closed.")
        if closing is not None and published is not None and "firms_bought" in published:
            rec = np.asarray(published["firms_bought"], dtype=np.int64).reshape(2, -1)
            if rec.size and (closing[rec[0]].any() or closing[rec[1]].any()):
                raise LedgerError(f"The books do not balance at the end of year {len(self.history) + 1}. "
                                  f"`firms_bought` names a firm that closed in the same year.")
        if closing is not None:
            for c in structural:
                if isinstance(c, Found) and c.parent is not None and len(c.employees):
                    if closing[np.asarray(c.parent, dtype=int)].any():
                        raise LedgerError(f"The books do not balance at the end of year {len(self.history) + 1}. "
                                          f"Part of a firm that closed in the year was also sold off as a new firm.")
        st = self.settlement.get("check")
        received, paid_out = (st["received"], st["paid_out"]) if st else ({}, {})
        if st:
            for t, asked, paid, got in st["rows"]:      # a guard on the core's arithmetic in Model._settle
                size = max(abs(asked), abs(paid), abs(got))
                self._unbalanced(paid - got, size, f"In the transfer '{t.label}' the payer paid {paid:,.6g} and the "
                                 f"receiver received {got:,.6g}.", [t.source])
                if t.sale and abs(paid - asked) > BOOKS_ROUNDING * size:
                    self._unbalanced(paid - asked, size, f"The sale '{t.label}' was not paid in full: the payer paid "
                                     f"{paid:,.6g} of {asked:,.6g}.", [t.source])
                if paid < -BOOKS_ROUNDING * size or paid > asked + BOOKS_ROUNDING * size:
                    self._unbalanced(paid - asked, size, f"In the transfer '{t.label}' the payer paid {paid:,.6g}, "
                                     f"which is below nothing or more than the {asked:,.6g} asked.", [t.source])
            means, paid = st["means"], st["paid_by_firm"]
            over = paid - means
            allowed = BOOKS_ROUNDING * (means + means.sum() / max(means.size, 1))
            if (over > allowed).any():
                worst = int(np.argmax(over - allowed))
                payers = [t.source for t, _, p, _ in st["rows"] if not isinstance(t.payer, str) and p > 0]
                self._unbalanced(float(over[worst]), float(allowed[worst] / BOOKS_ROUNDING),
                                 f"{int((over > allowed).sum())} firms paid more than they had in the year. The gap is "
                                 f"for the firm with the largest one.", payers, one_firm=True)
            payers = [t.source for t, _, p, _ in st["rows"] if isinstance(t.payer, str) and t.payer == WAGE_EARNERS]
            if st["wages_paid"] > st["wage_bill"] * (1.0 + BOOKS_ROUNDING):
                self._unbalanced(st["wages_paid"] - st["wage_bill"], st["wage_bill"],
                                 "Wage earners paid more than the wage bill.", payers)
        for p in sorted(L.holds):
            start = self.books["holds"].get(p, 0.0)
            expected = start + received.get(p, 0.0) - paid_out.get(p, 0.0)
            size = abs(start) + received.get(p, 0.0) + paid_out.get(p, 0.0)
            self._unbalanced(L.holds[p] - expected, size, f"The money that '{p}' holds changed by more or less than "
                             f"it received less what it paid in transfers.")
            if L.holds[p] < -BOOKS_ROUNDING * size:
                self._unbalanced(L.holds[p], size, f"'{p}' holds less than nothing.")
        self.books["holds"] = dict(L.holds)
        record = {}
        founders = sorted({c.source for c in structural if isinstance(c, Found)})
        for name, a in self._tracked().items():
            before = self._before_structure.get(name, float(opening[name].sum()))
            ended = self._ended.get(name, 0.0)
            end = float(L.extra[a].sum())
            flows = self._flows.get(name, {"lent": 0.0, "repaid": 0.0, "written_off": 0.0})
            self._unbalanced(end - (before - ended), abs(before) + abs(ended),
                             f"New firms brought holdings of '{name}' that nobody lent.", founders)
            record[name] = dict(flows, held_by_firms=end, ended_with_closing_firms=ended)
            if name == PUBLIC_DEBT:         # the holders that are not firms, and the whole debt
                record[name]["held_by_parties"] = dict(sorted(L.public_debt_of_parties.items()))
                record[name]["owed"] = end + sum(L.public_debt_of_parties.values())
        if L.money is not None:
            a = L.money["attribute"]
            before, ended_m = self._money_before, self._money_ended
            end_m = float(L.extra[a].sum())
            self._unbalanced(end_m - (before - ended_m), abs(before) + abs(ended_m),
                             f"New firms brought holdings of '{a}' that nobody lent or paid in.", founders)
            ms = self._money_state
            parties_m = {k: float(v) for k, v in sorted(ms["parties"].items())}
            record["money"] = {"held_by_firms": end_m, "held_by_parties": parties_m,
                               "holds_snapshot": float(ms["holds_snapshot"]),
                               "deposits_created": float(ms["deposits_created"]),
                               "deposits_repaid": float(ms["deposits_repaid"]),
                               "ended_with_closing_firms": ended_m,
                               "total": float(L.money["total"] or 0.0)}
        return record

    # ---- cancelling opposite moves in the markup components that multiply together

    def _net(self, base_move=None):
        """Cancel opposite moves among each firm's markup components that multiply together.

        A rule made for this model. Several rules move a firm's markup, and each keeps its moves
        in its own component. Say one rule pushes up every year and another pushes down every year.
        Each component would then grow or shrink without limit, while the markup itself stays
        ordinary. So in every multiplying component other than the base, the core keeps only the
        part of its owner's moves that still stands:

          - a gain stands until a later fall of the markup takes it away;
          - a loss stands until a later rise of the markup restores it;
          - the base holds the rest: the markup the firm would have with no gains or losses.

        Each year, in each firm, the core sets what pushes up against what pushes down. These are
        the standing gains (components above 1), the standing losses (components below 1), and
        this year's move of the base by its owner (`base_move`, the change in its logarithm). The
        smaller side is cancelled in full. The larger side keeps the difference, and each of its
        members keeps the same proportion of what it had. The sums are in logarithms, so the
        product of the components, and so the firm's markup, is the same before and after. No
        source is credited for it.

        Components in a group are levels that their owners set. Income components are amounts
        of money. Neither takes part."""
        L = self.L
        names = sorted(n for n, c in L.info.items() if c.kind == "markup" and c.group is None and n != BASE)
        if not self.netting or not names:
            return

        def _net_subset(sub_names, y_in):
            y_cur = np.zeros(len(L)) if y_in is None else y_in.copy()
            if not sub_names:
                return y_cur, False
            X = np.log(np.stack([L.components[n] for n in sub_names]))
            up = np.maximum(X, 0.0).sum(axis=0) + np.maximum(y_cur, 0.0)
            down = -(np.minimum(X, 0.0).sum(axis=0) + np.minimum(y_cur, 0.0))
            cancelled = np.minimum(up, down)
            act = np.flatnonzero(cancelled > 0)
            if act.size == 0:
                return y_cur, False
            keep_up = 1.0 - cancelled[act] / up[act]
            keep_down = 1.0 - cancelled[act] / down[act]
            for name, x in zip(sub_names, X):
                xa = x[act]
                L.components[name][act] = np.exp(xa * np.where(xa > 0, keep_up, keep_down))
            if y_in is not None:
                ya = y_cur[act]
                y_after = ya * np.where(ya > 0, keep_up, keep_down)
                L.components[BASE][act] *= np.exp(y_after - ya)
                y_cur[act] = y_after
            return y_cur, True

        if L.separate_firm_netting:
            mw_names = [n for n in names if L.info[n].market_wide]
            fs_names = [n for n in names if not L.info[n].market_wide]
            y_rem, did_mw = _net_subset(mw_names, base_move)
            _, did_fs = _net_subset(fs_names, None)
            _, did_all = _net_subset(names, y_rem if base_move is not None else None)
            if did_mw or did_fs or did_all:
                L.refresh()
            return

        _, did = _net_subset(names, base_move)
        if did:
            L.refresh()

    # ---- moves of the markup by an amount

    def _amounts_to_ratios(self, changes):
        """Add up the year's moves of the markup by an amount (MoveMarkup) and turn them into ratios.

        For each firm the core adds the amounts of every module and moves the markup that its price
        asks once by the sum, with squeeze. A fall is so never taken twice from what is left. The
        move is then a ratio of the new markup to the old one. The rises share the move from the old
        markup to the old markup plus every rise, and the falls share the move from there to the new
        markup, each in proportion to its amount and counted in logarithms. The parts multiply back
        to the whole ratio, and the year's gain is credited to each module by its part. Where one
        module alone moved a firm's markup, its component takes the whole ratio. Ratios proposed with ScaleComponent multiply with these, so they act on the
        markup after the amounts have been added. Adding the amounts is a rule made for this model."""
        moves = [c for c in changes if isinstance(c, MoveMarkup)]
        if not moves:
            return changes
        L, count = self.L, len(self.L)
        amounts = [np.broadcast_to(np.asarray(c.amount, dtype=float), count) for c in moves]
        for c, a in zip(moves, amounts):
            if not np.all(np.isfinite(a)):
                raise LedgerError(f"module '{c.source}' moved the markup of '{c.name}' by an amount that is not finite")
        total = sum(amounts, np.zeros(count))
        rises = sum((np.maximum(a, 0.0) for a in amounts), np.zeros(count))
        falls = sum((np.maximum(-a, 0.0) for a in amounts), np.zeros(count))
        before = L.priced_markup()
        after = squeeze(before, total, linear=L.linear_squeeze)
        ratio = after / before
        # The rises take the move from the old markup to the old markup plus all the rises; the falls take the move
        # from there to the new markup. Each side is shared in proportion to the amounts on it. Both moves are
        # finite, however near to each other the rises and the falls come.
        up = np.log((before + rises) / before)
        down = np.log(after / (before + rises))
        safe = lambda x: np.where(x > 0.0, x, 1.0)
        out = [c for c in changes if not isinstance(c, MoveMarkup)]
        for c, a in zip(moves, amounts):
            alone = (a == total) & (a != 0.0)
            part = np.where(a > 0.0, up * a / safe(rises), np.where(a < 0.0, down * -a / safe(falls), 0.0))
            out.append(ScaleComponent(c.name, np.where(alone, ratio, np.exp(part)), c.source))
        out.sort(key=lambda c: c.source)
        return out

    # ---- one step

    def step(self):
        L = self.L
        opening = self._open_books()
        changes = []
        if hasattr(L, "_raw_zero_sum"):
            L._raw_zero_sum.clear()
        for m in self.modules:          # each module has its own random stream, so listing order cannot matter
            for c in m.propose(L, self.streams[m.name]):
                if isinstance(c, (SetComponent, ScaleComponent, MoveMarkup)):
                    if c.name not in L.info:
                        raise LedgerError(f"module '{m.name}' tried to change the component '{c.name}', "
                                          f"which no module has registered")
                    if L.info[c.name].owner != m.name:
                        raise LedgerError(f"module '{m.name}' tried to change the component '{c.name}', "
                                          f"which belongs to '{L.info[c.name].owner}'. A module may change "
                                          f"only the components it owns.")
                    if L.info[c.name].settled:
                        raise LedgerError(f"module '{m.name}' tried to set the component '{c.name}' directly. It "
                                          f"records transfers, and the core sets it from the module's Transfer changes.")
                    if isinstance(c, MoveMarkup) and (L.info[c.name].kind != "markup" or L.info[c.name].group is not None):
                        raise LedgerError(f"module '{m.name}' tried to move the markup by an amount through the component "
                                          f"'{c.name}'. Only a markup component in no group can hold such a move.")
                elif isinstance(c, SetAttribute):
                    if L.extra_owner.get(c.name) != m.name:
                        raise LedgerError(f"module '{m.name}' tried to set the attribute '{c.name}', which it does "
                                          f"not own. A module may set only the attributes it added with an owner.")
                elif isinstance(c, SurplusLimit):
                    if c.party not in L.surplus_claims or not (np.isfinite(c.amount) and c.amount >= 0):
                        raise LedgerError(f"module '{m.name}' limited the surplus claim of '{c.party}', which has no "
                                          f"claim, or gave a limit below nothing or not a number")
                elif isinstance(c, (Transfer, GovernmentGap, WriteOff, Exchange)):
                    if c.source != m.name:
                        raise LedgerError(f"module '{m.name}' proposed a transfer under the name '{c.source}'")
                    if isinstance(c, Transfer) and c.from_wealth and (c.payer != OWNERS or not c.sale):
                        raise LedgerError(f"module '{m.name}' set from_wealth on '{c.label}', which is allowed only "
                                          f"for a sale paid by OWNERS")
                    if isinstance(c, WriteOff):
                        if c.holder not in (OWNERS, HOLDERS) and c.holder not in L.parties:
                            raise LedgerError(f"module '{m.name}' wrote off debt held by '{c.holder}', which is neither "
                                              f"the owners of firms nor a party that a module has registered")
                        if c.debtor is not None and c.debtor not in (WAGE_EARNERS, OWNERS, GOVERNMENT) and c.debtor not in L.parties:
                            raise LedgerError(f"module '{m.name}' wrote off debt owed by '{c.debtor}', which is not a party")
                elif isinstance(c, Scale) and c.term == "price":
                    raise LedgerError(f"module '{m.name}' proposed Scale('price', ...). The price is worked out from "
                                      f"the wage, the markup and the cost components and cannot be scaled directly. "
                                      f"A change of the markup moves the price by itself. To move a markup without "
                                      f"moving the price, register a cost component in start() with "
                                      f"L.add_component(name, owner, kind='cost') and move it by the opposite amount.")
                elif isinstance(c, Scale) and (c.term == "epe" or c.term in L.info):
                    raise LedgerError(f"module '{m.name}' proposed Scale('{c.term}', ...). Earnings per employee "
                                      f"are worked out from components and cannot be scaled directly. Register a "
                                      f"component in start() with L.add_component and change it with "
                                      f"SetComponent or ScaleComponent.")
                changes.append(c)
        changes.sort(key=lambda c: c.source)     # a stable sort: listing order cannot matter, a module's own order is kept
        changes = self._amounts_to_ratios(changes)
        self._check_mergers([c for c in changes if isinstance(c, Merge)])
        # A firm that closes this year employs nobody in the year and sells nothing, so it takes no part in the
        # year's transfers: it pays nothing, receives nothing and lends nothing.
        closing = np.zeros(len(L), dtype=bool)
        for c in changes:
            if isinstance(c, Dissolve):
                closing[np.asarray(c.positions, dtype=int)] = True
        ln0 = self._lndk()
        K0 = L.cap()
        changes = self._drop_closing_purchases(changes, closing, L.n, K0)
        if closing.any():
            for m in sorted(self.modules, key=lambda x: x.name):
                if hasattr(m, "drop_closing"):
                    changes = m.drop_closing(L, changes, closing)
            changes.sort(key=lambda c: c.source)
        attribution = {}

        def credit(source, amount):
            attribution[source] = attribution.get(source, 0.0) + float(amount)

        count = len(L)
        group = top_positions(K0, np.arange(count), self.top)
        touched = {}                    # for the guard: which firms each source changed in this step

        def touch(source, mask):
            touched[source] = touched.get(source, np.zeros(len(L), dtype=bool)) | mask

        # --- all scalings together
        logf = {}

        def add_log(source, values):
            logf[source] = logf.get(source, 0.0) + values

        for c in changes:
            if isinstance(c, SetAttribute):     # touches no term of capitalization
                L.extra[c.name] = np.broadcast_to(np.asarray(c.values, dtype=float), count).copy()
        for c in changes:
            if isinstance(c, Scale):
                f = np.broadcast_to(np.asarray(c.factor, dtype=float), count)
                arr = getattr(L, ATTR[c.term]) if c.term in ATTR else L.extra[c.term]   # an added attribute holding numbers
                arr *= f
                if c.term in ATTR:
                    touch(c.source, f != 1.0)
                if c.term in TERMS:
                    with np.errstate(divide="ignore", invalid="ignore"):
                        add_log(c.source, TERMS[c.term] * np.log(f))

        # --- components and the wage, then earnings per employee
        comp_changes = [c for c in changes if isinstance(c, (SetComponent, ScaleComponent))]
        wage_sets = [c for c in changes if isinstance(c, Set) and c.key == "wage"]
        merger_cash, merger_shares = self._merger_sales(changes, K0)
        transfers = [c for c in changes if isinstance(c, Transfer)] + merger_cash
        exchanges = [c for c in changes if isinstance(c, Exchange)] + merger_shares
        # Write-offs: no money moves. The record names who held the debt, and what the firms that close were worth.
        written_off = []
        for c in changes:
            if isinstance(c, WriteOff):
                if c.debtor is None:
                    amount = np.broadcast_to(np.asarray(c.firms, dtype=float), count)
                    if not np.all(np.isfinite(amount) & (amount >= 0)):
                        raise LedgerError(f"module '{c.source}' wrote off debt that is below zero or not finite")
                    gone = closing & (amount > 0)
                    row = {"label": c.label, "source": c.source, "holder": c.holder,
                           "amount": float(amount.sum()), "of_closing": float(amount[gone].sum()),
                           "worth_of_closing": float(K0[gone].sum())}
                else:
                    total_amt = float(c.firms)
                    if not (np.isfinite(total_amt) and total_amt >= 0):
                        raise LedgerError(f"module '{c.source}' wrote off debt that is below zero or not finite")
                    row = {"label": c.label, "source": c.source, "debtor": c.debtor, "holder": c.holder,
                           "amount": total_amt, "of_closing": 0.0, "worth_of_closing": 0.0}
                if c.holder == HOLDERS:
                    # The module names each holder's loss. The losses charged must come to the debt written off.
                    charged = np.broadcast_to(np.asarray(0.0 if c.charged is None else c.charged, dtype=float), count)
                    parties = dict(c.charged_parties or {})
                    if not np.all(np.isfinite(charged) & (charged >= 0)) or any(not (np.isfinite(v) and v >= 0)
                                                                                 for v in parties.values()):
                        raise LedgerError(f"module '{c.source}' charged the holders of a debt losses that are below "
                                          f"zero or not finite")
                    for p in parties:
                        if p not in L.parties:
                            raise LedgerError(f"module '{c.source}' charged a loss to '{p}', which no module registered")
                    total = float(charged.sum()) + sum(parties.values())
                    if abs(total - row["amount"]) > BOOKS_ROUNDING * max(row["amount"], total, 1e-300):
                        raise LedgerError(f"The books do not balance in year {len(self.history) + 1}. Module "
                                          f"'{c.source}' wrote off {row['amount']:,.6g} of debt and charged its holders "
                                          f"{total:,.6g}.")
                    row["charged_to_firms"] = float(charged.sum())
                    row["charged_to_parties"] = {p: float(v) for p, v in sorted(parties.items())}
                written_off.append(row)
        gaps = [c for c in changes if isinstance(c, GovernmentGap)]
        limits = {}
        for c in changes:
            if isinstance(c, SurplusLimit):
                limits[c.party] = min(limits.get(c.party, np.inf), float(c.amount))
        government = None
        recording = sorted(name for name, c in L.info.items() if c.settled)    # the components that record transfers
        self.settlement = {"transfers": [], "parties": {}}
        for name in PAID_AS_PRICE, PAID_FOR_FIRMS, PAID_IN_SHARES, FIRM_NET_CASH, PAID_TO_OWNERS:   # nothing was paid this year, unless the settlement says so
            if name in L.extra:
                L.extra[name] = np.zeros(count)
        self.exchanges = self._settle_exchanges(exchanges, closing)
        active_zero_sum = L.balance_zero_sum and any(
            c.zero_sum and not np.all(L.components[name] == 1.0) for name, c in L.info.items()
        )
        if comp_changes or wage_sets or recording or transfers or gaps or active_zero_sum:
            w0, e0, m0 = L.shared["wage"], L.e.copy(), L.markup().copy()
            old = {name: L.components[name].copy() for name in {c.name for c in comp_changes} | set(recording)}
            for c in comp_changes:
                v = np.broadcast_to(np.asarray(c.values if isinstance(c, SetComponent) else c.factor,
                                               dtype=float), count)
                if isinstance(c, SetComponent):
                    L.components[c.name] = v.copy()
                else:
                    L.components[c.name] = L.components[c.name] * v
            if L.balance_zero_sum:
                self._balance_overlap_groups(closing, old)
            for c in wage_sets:
                L.shared["wage"] = c.value
            w1 = L.shared["wage"]
            L.refresh()
            # After the year's scalings, markups and wage, the core knows what each payer has. Owners lend the
            # government out of what their firm has in the year, less what the year's other transfers ask of it.
            # This is the money the settlement lets the firm pay with.
            # The government also borrows the tax that does not reach it:
            #   - what firms that close in the year were asked;
            #   - what firms whose earnings fell below what they were asked cannot pay;
            #   - what wage earners cannot pay when asked for more than the wage bill.
            # The settlement works these out by the same rule.
            # What a firm has is its earnings without last year's transfers, which the settlement replaces.
            settled = sum((L.components[name] for name in recording), np.zeros(count))
            raw_e0 = np.where(closing, 0.0, np.maximum(L.n * (L.e - settled), 0.0))
            means = raw_e0 * (1.0 - ROUNDING)
            takes_part = ~closing & (L.n > 0)
            wage_bill = L.wage_bill(~closing)
            # Interest paid first comes out of what firms have, and what they receive under it adds to it, as in
            # Model._settle (step 0).
            means, paid0, got0, wage_bill_left = self._after_first(transfers, means, closing, settled, details=True)
            e_base1 = np.maximum(raw_e0 + got0 - paid0, 0.0)
            # Wage earners pay their non-first transfers before corporate taxes and government loans settle, so firms
            # hold what wage earners paid them (`same_year_receipts`), and statutory rates on corporate earnings are
            # evaluated on the post-change pre-tax base (`post_change_taxes`).
            w_firms_raw = np.zeros(count)
            for t in transfers:
                if (isinstance(t.payer, str) and t.payer == WAGE_EARNERS and not t.first
                        and not isinstance(t.receiver, str) and not (t.loan or t.price)):
                    parts = np.where(takes_part, np.broadcast_to(np.asarray(t.receiver, dtype=float), count), 0.0)
                    amt = float(t.amount)
                    if parts.sum() > 0 and amt > 0:
                        w_firms_raw = w_firms_raw + parts * (amt / parts.sum())
            def _is_pretax_charge(t):
                return (not isinstance(t.payer, str) and not t.first and not t.sale and not t.loan
                        and not t.price and not t.to_owner and t.tax_rate is None and t.press_total is None
                        and not (isinstance(t.receiver, str) and t.receiver == GOVERNMENT))

            def _is_corp_tax(t):
                return (not isinstance(t.payer, str) and not t.first and not t.sale and not t.loan
                        and not t.price and not t.to_owner
                        and ((isinstance(t.receiver, str) and t.receiver == GOVERNMENT)
                             or t.tax_rate is not None or t.press_total is not None))

            def _is_aftertax_outlay(t):
                return (not isinstance(t.payer, str) and not t.first and not t.sale and not t.loan
                        and (t.to_owner or t.price))

            def _pretax_deductions(cur_means):
                if not L.post_change_taxes:
                    return np.zeros(count), np.zeros(count)
                asks1 = [(t, np.where(closing, 0.0, np.broadcast_to(np.asarray(t.payer, dtype=float), count)))
                         for t in transfers if _is_pretax_charge(t)]
                if not asks1:
                    return np.zeros(count), np.zeros(count)
                ask1 = sum((a for _, a in asks1), np.zeros(count))
                over1 = (ask1 > cur_means) & (ask1 > 0)
                able1 = np.where(over1, cur_means / np.where(over1, ask1, 1.0), 1.0)
                paid1 = ask1 * able1
                got1 = np.zeros(count)
                for t, a in asks1:
                    if not isinstance(t.receiver, str) and not (t.loan or t.price):
                        p_tot = float((a * able1).sum())
                        if t.pairs is not None:
                            py, rc, am = t.pairs
                            with np.errstate(divide="ignore", invalid="ignore"):
                                pt = np.where(a > 0, (a * able1) / a, 0.0)
                            got1 = got1 + np.bincount(rc, am * pt[py], count)
                        else:
                            parts = np.where(takes_part, np.broadcast_to(np.asarray(t.receiver, dtype=float), count), 0.0)
                            if parts.sum() > 0 and p_tot > 0:
                                got1 = got1 + parts * (p_tot / parts.sum())
                return paid1, got1

            got_w_try = w_firms_raw if L.same_year_receipts else np.zeros(count)
            paid1, got1 = _pretax_deductions(np.maximum(means + got_w_try * (1.0 - ROUNDING), 0.0))
            if L.post_change_taxes:
                e_try = np.where(takes_part, np.maximum(e_base1 + got_w_try + got1 - paid1, 0.0), 0.0)
                transfers = self._size_press_taxes(transfers, e_try, closing)
            of_wages_nf = [t for t in transfers if isinstance(t.payer, str) and t.payer == WAGE_EARNERS and not t.first]
            asked_wages_nf = sum(float(t.amount) for t in of_wages_nf)
            able_wages_nf = min(1.0, wage_bill_left / asked_wages_nf) if asked_wages_nf > 0 else 1.0
            if able_wages_nf < 1.0 and L.same_year_receipts and w_firms_raw.sum() > 0:
                for _ in range(2):
                    got_w_try = w_firms_raw * able_wages_nf
                    paid1, got1 = _pretax_deductions(np.maximum(means + got_w_try * (1.0 - ROUNDING), 0.0))
                    if L.post_change_taxes and any(t.press_total is not None for t in transfers):
                        e_try = np.where(takes_part, np.maximum(e_base1 + got_w_try + got1 - paid1, 0.0), 0.0)
                        transfers = self._size_press_taxes(transfers, e_try, closing)
                        of_wages_nf = [t for t in transfers if isinstance(t.payer, str) and t.payer == WAGE_EARNERS and not t.first]
                        asked_wages_nf = sum(float(t.amount) for t in of_wages_nf)
                        able_wages_nf = min(1.0, wage_bill_left / asked_wages_nf) if asked_wages_nf > 0 else 1.0
            got_w = w_firms_raw * able_wages_nf if L.same_year_receipts else np.zeros(count)
            means_w = np.maximum(means + got_w * (1.0 - ROUNDING), 0.0)
            if L.post_change_taxes:
                paid1, got1 = _pretax_deductions(means_w)
                means_after1 = np.maximum(means_w + got1 * (1.0 - ROUNDING) - paid1, 0.0)
                e_pre = np.where(takes_part, np.maximum(e_base1 + got_w + got1 - paid1, 0.0), 0.0)
                transfers, gaps = self._size_earnings_taxes(transfers, gaps, e_pre, closing)
                taxes_f = [(t, np.broadcast_to(np.asarray(t.payer, dtype=float), count))
                           for t in transfers if _is_corp_tax(t)]
                ask_tax = sum((np.where(closing, 0.0, a) for _, a in taxes_f), np.zeros(count))
                over_tax = (ask_tax > means_after1) & (ask_tax > 0)
                able_tax = np.where(over_tax, means_after1 / np.where(over_tax, ask_tax, 1.0), 1.0)
                paid_tax = ask_tax * able_tax
                means_after_tax = np.maximum(means_after1 - paid_tax, 0.0)
                after_f = [(t, np.broadcast_to(np.asarray(t.payer, dtype=float), count))
                           for t in transfers if _is_aftertax_outlay(t)]
                ask_after = sum((np.where(closing, 0.0, a) for _, a in after_f), np.zeros(count))
                over_after = (ask_after > means_after_tax) & (ask_after > 0)
                able_after = np.where(over_after, means_after_tax / np.where(over_after, ask_after, 1.0), 1.0)
                paid_after = ask_after * able_after
                base_left = np.maximum(means_after_tax - paid_after, 0.0)
                uncollected = (sum(float(a.sum() - (np.where(closing, 0.0, a) * able_tax).sum())
                                   for t, a in taxes_f if isinstance(t.receiver, str) and t.receiver == GOVERNMENT)
                               + sum(float(a.sum() - (np.where(closing, 0.0, a) * able_after).sum())
                                     for t, a in after_f if isinstance(t.receiver, str) and t.receiver == GOVERNMENT))
                gov_from_firms = (sum(float((np.where(closing, 0.0, a) * able_tax).sum())
                                      for t, a in taxes_f if isinstance(t.receiver, str) and t.receiver == GOVERNMENT)
                                  + sum(float((np.where(closing, 0.0, a) * able_after).sum())
                                        for t, a in after_f if isinstance(t.receiver, str) and t.receiver == GOVERNMENT)
                                  + sum(float(np.where(closing, 0.0, np.broadcast_to(np.asarray(t.payer, dtype=float), count)).sum())
                                        for t in transfers if not isinstance(t.payer, str) and not t.first and t.sale
                                        and isinstance(t.receiver, str) and t.receiver == GOVERNMENT))
                means_had_base = means_w + got1 * (1.0 - ROUNDING)
            else:
                # A sale is paid in full whatever the firm earns, so it is left out of what the firm has to pay with.
                by_firms = [(t, np.broadcast_to(np.asarray(t.payer, dtype=float), count))
                            for t in transfers if not isinstance(t.payer, str) and not t.sale
                            and not t.first]
                asked_all = sum((np.where(closing, 0.0, ask) for _, ask in by_firms), np.zeros(count))
                over_all = (asked_all > means_w) & (asked_all > 0)
                able = np.where(over_all, means_w / np.where(over_all, asked_all, 1.0), 1.0)
                uncollected = sum(float(ask.sum() - (np.where(closing, 0.0, ask) * able).sum())
                                  for t, ask in by_firms if isinstance(t.receiver, str) and t.receiver == GOVERNMENT
                                  and not t.loan)
                gov_from_firms = (sum(float((np.where(closing, 0.0, ask) * able).sum())
                                      for t, ask in by_firms if isinstance(t.receiver, str) and t.receiver == GOVERNMENT
                                      and not t.loan)
                                  + sum(float(np.where(closing, 0.0, np.broadcast_to(np.asarray(t.payer, dtype=float), count)).sum())
                                        for t in transfers if not isinstance(t.payer, str) and not t.first and t.sale
                                        and isinstance(t.receiver, str) and t.receiver == GOVERNMENT))
                base_left = np.maximum(means_w - asked_all, 0.0)
                means_had_base = means_w
            of_wages0 = [t for t in transfers if isinstance(t.payer, str) and t.payer == WAGE_EARNERS and t.first]
            asked_w0 = sum(float(t.amount) for t in of_wages0)
            if asked_w0 > wage_bill and asked_w0 > 0:
                uncollected += sum(float(t.amount) for t in of_wages0
                                   if isinstance(t.receiver, str) and t.receiver == GOVERNMENT) * (1.0 - wage_bill / asked_w0)
            if asked_wages_nf > wage_bill_left and asked_wages_nf > 0:
                uncollected += sum(float(t.amount) for t in of_wages_nf
                                   if isinstance(t.receiver, str) and t.receiver == GOVERNMENT) * (1.0 - able_wages_nf)
            g_vec = np.zeros(count)
            if L.same_year_receipts:
                for t in transfers:
                    if (isinstance(t.payer, str) and t.payer == GOVERNMENT and not isinstance(t.receiver, str)
                            and not (t.loan or t.price or t.out_of_surplus)):
                        parts = np.where(takes_part, np.broadcast_to(np.asarray(t.receiver, dtype=float), count), 0.0)
                        amt = float(t.amount)
                        if parts.sum() > 0 and amt > 0:
                            g_vec = g_vec + parts * (amt / parts.sum())
            holders = np.where(closing, 0.0, np.maximum(L.extra[HELD], 0.0)) if HELD in L.extra else None
            k_open = np.where(closing, 0.0, K0)
            if L.same_year_receipts and g_vec.sum() > 0:
                left1 = base_left + g_vec * (1.0 - ROUNDING)
                government = self._government_loans(gaps, left1, k_open, uncollected, holders, limits)
                if government["lent"] <= 0:
                    left, firms_had_sum = base_left, float(means_had_base.sum())
                elif float(left1.sum()) >= government["lent"]:
                    left = left1
                    firms_had_sum = float((means_had_base + g_vec * (1.0 - ROUNDING)).sum())
                else:
                    asked_gov_sales = sum(float(t.amount) for t in transfers if isinstance(t.payer, str)
                                          and t.payer == GOVERNMENT and t.sale and not t.out_of_surplus)
                    asked_gov_others = sum(float(t.amount) for t in transfers if isinstance(t.payer, str)
                                           and t.payer == GOVERNMENT and not t.sale and not t.out_of_surplus)
                    gov_in = float(L.holds[GOVERNMENT]) + gov_from_firms
                    for t in transfers:
                        if isinstance(t.receiver, str) and t.receiver == GOVERNMENT:
                            if isinstance(t.payer, str) and t.payer == WAGE_EARNERS and not t.first:
                                gov_in += float(t.amount) * able_wages_nf
                            elif isinstance(t.payer, str) and t.payer == WAGE_EARNERS and t.first:
                                able_w0_g = min(1.0, wage_bill / asked_w0) if asked_w0 > 0 else 1.0
                                gov_in += float(t.amount) * able_w0_g
                            elif isinstance(t.payer, str) and t.payer not in (WAGE_EARNERS, GOVERNMENT, OWNERS) and not t.out_of_surplus:
                                gov_in += float(t.amount)
                    c_pre = max(gov_in - asked_gov_sales, 0.0)
                    g_lend = float((g_vec * (1.0 - ROUNDING)).sum())
                    alpha_gov = max(0.0, min(1.0, (c_pre + float(base_left.sum())) / max(asked_gov_others - g_lend, 1e-300)))
                    left = base_left + alpha_gov * g_vec * (1.0 - ROUNDING)
                    firms_had_sum = float((means_had_base + alpha_gov * g_vec * (1.0 - ROUNDING)).sum())
                    government = self._government_loans(gaps, left, k_open, uncollected, holders, limits)
            else:
                left = base_left
                firms_had_sum = float(means_had_base.sum())
                government = self._government_loans(gaps, left, k_open, uncollected, holders, limits)
            # for the year's results: what all firms had before any transfer, and what owners had left to lend after taxes
            government["firms_had"], government["could_lend"] = firms_had_sum, float(left.sum())
            transfers += government.pop("loans")
            if recording or transfers:
                self.owner_swaps = []
                self.settlement = self._settle(transfers, group, closing)
                if self.owner_swaps:      # what the owners of firms paid in shares for lack of money
                    self.exchanges = self.exchanges + self._settle_exchanges(self.owner_swaps, closing, add=True)
                # Each firm's holdings of the government's debt grow by what it lent and fall by what it was repaid.
                # The floor at 0 only clears rounding: the check of the books stops the run when a firm is repaid
                # more than it holds (Model._check_holdings).
                if HELD in L.extra:
                    L.extra[HELD] = np.maximum(L.extra[HELD] + self.settlement["lent_by_firm"], 0.0)
                for p, change in sorted(self.settlement["lent_by_party"].items()):    # the same for parties other than firms
                    L.public_debt_of_parties[p] = max(L.public_debt_of_parties.get(p, 0.0) + change, 0.0)
                for m in self.modules:
                    if hasattr(m, "after_settle"):
                        extra_pub = m.after_settle(L, self.settlement, closing)
                        if extra_pub:
                            changes.extend(extra_pub)
            for name in old:
                touch(L.info[name].owner, L.components[name] != old[name])
            # Divide the change in the logarithm of earnings per employee among the sources, exactly.
            # e = M + O, with M = wage * markup and O = other income. The change in ln e is the change
            # in M plus the change in O, each divided by the logarithmic mean of e before and after.
            # The change in ln M is the change in ln wage, plus that of each multiplying component, plus
            # that of each group.
            with np.errstate(divide="ignore", invalid="ignore"):
                dw_tau = None
                if L.has_income():
                    M0_v, M1_v = w0 * m0, w1 * L.markup()
                    tau0, tau1 = 0.002 * w0, 0.002 * w1
                    if L.allow_losses and ((e0 < tau0) | (e0 < tau1) | (L.e < tau1)).any():
                        ec0 = _expected_epe(e0, w0)
                        ec_mid = _expected_epe(e0, w1) if w1 != w0 else ec0
                        ec1 = _expected_epe(L.e, w1)
                        if w1 != w0:
                            dw_tau = np.log(ec_mid / ec0)
                        both_hi = (L.e >= tau1) & (e0 >= tau1)
                        both_lo = (L.e <= tau1) & (e0 <= tau1)
                        de = L.e - e0
                        far = np.abs(de) > 1e-12 * tau1
                        sec = np.where(both_hi, 1.0,
                              np.where(both_lo, (tau1 * tau1) / ((2.0 * tau1 - L.e) * (2.0 * tau1 - e0)),
                              np.where(far, (ec1 - ec_mid) / np.where(far, de, 1.0), 1.0)))
                        inv_lm_e = sec / _logmean(ec1, ec_mid)
                        weight = _logmean(M1_v, M0_v) * inv_lm_e
                    else:
                        lm_e = _logmean(L.e, e0)
                        weight = _logmean(M1_v, M0_v) / lm_e
                        inv_lm_e = 1.0 / lm_e
                else:
                    inv_lm_e, weight = None, 1.0
                if w1 != w0:
                    sources = sorted({c.source for c in wage_sets})
                    w_term = weight * np.full(count, np.log(w1 / w0)) + (0.0 if dw_tau is None else dw_tau)
                    for s in sources:
                        touch(s, np.ones(count, dtype=bool))
                        add_log(s, w_term / len(sources))
                groups = {}
                for name in sorted(old):
                    c = L.info[name]
                    if c.kind == "cost":          # a cost enters the price and not the earnings: nothing to divide
                        continue
                    if c.kind == "income":
                        add_log(c.owner, (L.components[name] - old[name]) * inv_lm_e)
                    elif c.group is None:
                        add_log(c.owner, weight * np.log(L.components[name] / old[name]))
                    else:
                        groups.setdefault(c.group, []).append(name)
                for g in sorted(groups):
                    for owner, share in self._group_shares(g, groups[g], old).items():
                        add_log(owner, weight * share)

        self._check_holdings(opening, changes)
        loan_books = self._check_loans(changes, closing)
        if (L.d < 1.0).any():          # risk is 1 when owners are fully confident; it cannot go lower
            floor = np.maximum(L.d, 1.0)
            logf["risk floor"] = -np.log(floor / L.d)
            L.d[:] = floor
        self._guard(touched, "after the year's scalings")
        if logf:
            K1 = L.cap()
            lm = _logmean(K1, K0)
            w_top = np.zeros(len(L))
            w_top[group] = lm[group] / _logmean(K1[group].sum(), K0[group].sum())
            w_all = lm / _logmean(K1.sum(), K0.sum())
            for source in sorted(logf):
                credit(source, ((w_top - w_all) * logf[source]).sum())
        # The year's gain has been divided among its sources. Now cancel opposite moves in the multiplying components.
        base_move = None
        if comp_changes and BASE in old:
            base_move = np.log(L.components[BASE] / old[BASE])
        self._net(base_move)
        ln_fixed = self._lndk(group=group)
        ln_now = self._lndk()
        # Never negative up to rounding: re-picking the `top` largest firms cannot lower their mean.
        if abs(ln_now - ln_fixed) > 0:
            credit("turnover", ln_now - ln_fixed)

        # --- structural changes, in a fixed order that does not depend on module order
        structural = [c for c in changes if isinstance(c, (Merge, Found, Dissolve))]
        rank = {Merge: 0, Dissolve: 1, Found: 2}
        structural.sort(key=lambda c: (rank[type(c)], c.source))
        ind_defaults = None
        if any(isinstance(c, Found) and len(c.employees) for c in structural):
            ind_names = [nm for nm, info in L.info.items() if info.industry_default]
            if ind_names:
                ind_defaults = {}
                open_n = np.where(closing, 0.0, L.n)
                n_j_def = np.bincount(L.ind, open_n, L.sector_of.size)
                tot_open_n = float(open_n.sum())
                for nm in ind_names:
                    vals = L.components[nm]
                    c_j = np.bincount(L.ind, open_n * vals, L.sector_of.size)
                    overall = float((open_n * vals).sum() / tot_open_n) if tot_open_n > 0 else L.info[nm].default
                    ind_defaults[nm] = np.where(n_j_def > 0, c_j / np.where(n_j_def > 0, n_j_def, 1.0), overall)
        remove = np.zeros(len(L), dtype=bool)
        for c in structural:
            if isinstance(c, Merge):
                self._merge(c, remove)
                touch(c.source, np.isin(np.arange(len(L)), c.buyers))
        bought = remove.copy()          # the firms that were bought; the firms dissolved are marked next
        for c in structural:
            if isinstance(c, Dissolve):
                remove[c.positions] = True
        if remove.any():
            merging = sorted({c.source for c in structural if isinstance(c, Merge)})
            dissolving = sorted({c.source for c in structural if isinstance(c, Dissolve)})
            sources = merging if bought.any() else dissolving
            if bought.any() and (remove & ~bought).any():
                # Firms were bought and other firms were dissolved in the same year. The core works out the gain
                # in two steps, so that each kind of change is credited with its own part: first the list without
                # the firms that were bought, then the list without the dissolved firms as well.
                K = L.cap()[~bought]
                ln_bought = float(np.log(K[top_positions(K, np.arange(K.size), self.top)].mean() / K.mean()))
                for s in merging:
                    credit(s, (ln_bought - ln_now) / len(merging))
                ln_now = ln_bought
                sources = dissolving
            self._pass_holdings(opening, bought, remove, merging, dissolving)
            keep = ~remove
            for name in "n", "e", "h", "d", "p", "ind":
                setattr(L, name, getattr(L, name)[keep])
            for name in L.extra:
                L.extra[name] = L.extra[name][keep]
            for name in L.components:
                L.components[name] = L.components[name][keep]
            touched = {s: mask[keep] for s, mask in touched.items()}
            ln_after = self._lndk()
            for s in sources:          # one source in practice; shared equally if several
                credit(s, (ln_after - ln_now) / len(sources))
            ln_now = ln_after
        where = np.cumsum(~remove) - 1 if remove.any() else np.arange(count)   # each firm's position after removals
        if remove.any():
            self._cohorts = [(where[pos[~remove[pos]]], sz) for pos, sz in self._cohorts]
        # Where each firm of the start of the year is now, for a module that keeps records by firm (L.accounts["moved_to"]):
        # its own position, its buyer's if it was bought, and -1 if it closed. New firms made of parts of firms
        # (Found, `parent`) are listed in L.accounts["split_from"] as (new firm, the firm it was part of, the part).
        moved_to = np.where(remove, -1, where)
        for c in structural:
            if isinstance(c, Merge) and np.asarray(c.targets).size:
                moved_to[np.asarray(c.targets, dtype=int)] = where[np.asarray(c.buyers, dtype=int)]
        split_from = []
        for c in structural:
            if isinstance(c, Found) and len(c.employees):
                k = len(c.employees)
                if c.parent is not None and c.split:
                    parent_now = np.where(remove[c.parent], -1, where[c.parent])
                    split_from.append((np.arange(len(L), len(L) + k), parent_now, np.asarray(c.part, dtype=float),
                                       tuple(c.split)))
                self._found(c, None if c.parent is None else np.where(remove[c.parent], -1, where[c.parent]),
                            ind_defaults=ind_defaults)
                touched = {s: np.concatenate([mask, np.zeros(k, dtype=bool)]) for s, mask in touched.items()}
                touch(c.source, np.arange(len(L)) >= len(L) - k)
                ln_after = self._lndk()
                credit(c.source, ln_after - ln_now)
                ln_now = ln_after
        if structural:                  # a merger averages components, which can leave a gain beside a loss
            self._net()

        # --- shared numbers and published accounts
        for c in changes:
            if isinstance(c, Set) and c.key != "wage":      # the wage was updated with the scalings
                L.shared[c.key] = c.value
        published = {c.key: c.value for c in changes if isinstance(c, Publish)}
        L.accounts.update(published)
        L.accounts["moved_to"], L.accounts["split_from"] = moved_to, split_from
        L.accounts["moved_bought"] = bought if structural else np.zeros(count, dtype=bool)   # the firms that were bought
        self._guard(touched, "after the year's mergers, dissolutions and foundings")
        if government is None:          # no module reported a gap, so nothing was lent or repaid
            government = self._government_loans([], np.zeros(count), K0)
            government.pop("loans")
            government["firms_had"] = government["could_lend"] = 0.0
        self.government = {k: government[k] for k in ("gaps", "held", "lent", "taxed_earnings", "taxed_wages",
                                                      "rate_earnings", "rate_wages")}
        books = self._check_books(opening, structural, closing, bought if structural else np.zeros(count, dtype=bool),
                                  split_from, published)
        books.update(loan_books)
        self._core_accounts()

        r = readouts(L, self.top)
        c_pos, c_sz = self._cohorts[0]
        K_end = L.cap()
        a_cap = float(K_end.mean()) if len(L) else 0.0
        c_denom = min(c_sz, len(L))
        r["dk_fixed"] = float(K_end[c_pos].sum() / c_denom / a_cap) if c_denom > 0 and a_cap > 0 else 0.0
        cur_top = top_positions(K_end, np.arange(len(L)), self.top)
        self._cohorts.append((cur_top, cur_top.size))
        if len(self._cohorts) > 10:
            self._cohorts.pop(0)
        r["da"] = ln_now - ln0                      # differential accumulation in this step (log change)
        r["attribution"] = attribution
        r["published"] = published
        r["transfers"] = self.settlement["transfers"]      # every transfer of the year: label, payer, receiver, asked, paid
        r["parties"] = self.settlement["parties"]          # for each party that is not a firm: received, paid, and what it holds
        r["government"] = government                       # the government's one account: each module's gap, what it held, what it borrowed
        r["exchanges"] = self.exchanges                    # every exchange of ownership of the year: label, payer, receiver, worth
        r["written_off"] = written_off                     # every write-off of the year: label, source, holder, amount, and the firms that closed
        r["books"] = books                                 # the stocks the core checked: each debt that firms hold, with the year's flows
        self.history.append(r)
        return r

    # ---- transfers

    def _government_loans(self, gaps, have, K, uncollected=0.0, holders=None, limits=None):
        """The government's one account. Each module that taxes at a rate set in law reports its gap:
        what it makes the government pay less the tax it collects for it. The core:

          1. adds up the gaps;
          2. adds the tax that firms closing in the year were asked and do not pay (`uncollected`);
          3. sets against them the money the government holds from earlier years.

        Then:

          - If the sum is more than the government holds, owners lend it the rest, each firm in
            proportion to `have`: its earnings in the year, after the year's changes to markups and
            the wage and before any transfer, less what the year's other transfers ask of it. This is
            what its owners have to lend, and the money the settlement lets the firm pay with. So no
            firm is asked to lend more than it has, unless all firms together have less than the
            government needs.
          - If it is less, the government repays its debt with what is left over. What is left
            after that it holds. When the debt module keeps the record of holdings (the attribute
            HELD, given here as `holders`, and the holdings of parties other than firms), every
            holder is repaid in proportion to what it holds, and the government repays no more
            than all of them hold. So no holder is repaid money it never lent. Without that record,
            the government repays no more than the debt last published by the debt module, and each
            firm is repaid in proportion to its capitalization `K`, as holdings of the debt are in
            Hager (2015).

        The loans are transfers marked as loans: they are not income to anybody. Returns the year's
        account: each
        module's gap, the tax not collected from closing firms, what the government held, and the
        amount lent (below 0: repaid), with the transfers under "loans"."""
        L = self.L
        by_label = {}
        gaps = sorted(gaps, key=lambda g: (g.source, g.label))
        for g in gaps:
            by_label[g.label] = by_label.get(g.label, 0.0) + g.gap
        held = float(L.holds[GOVERNMENT])
        record = {"gaps": by_label, "held": held, "lent": 0.0, "loans": [], "uncollected": float(uncollected),
                  "taxed_earnings": sum(g.taxed_earnings for g in gaps),   # asked by the taxes at rates in law
                  "taxed_wages": sum(g.taxed_wages for g in gaps),
                  # the rates in law added up, each as a part of the income it is charged on
                  "rate_earnings": sum(g.taxed_earnings / g.base_earnings for g in gaps if g.base_earnings > 0),
                  "rate_wages": sum(g.taxed_wages / g.base_wages for g in gaps if g.base_wages > 0)}
        claims = {p: c for p, c in sorted(L.surplus_claims.items()) if c[0] > 0}
        if (not gaps or (not any(g.gap != 0.0 for g in gaps) and uncollected <= 0.0)) and not (claims and held > 0):
            return record
        others = {p: v for p, v in sorted(L.public_debt_of_parties.items()) if v > 0} if holders is not None else {}
        need = sum(by_label[k] for k in sorted(by_label)) + uncollected - held
        # Agencies that claim part of the surplus are paid before the government repays any debt, up to the limit their
        # module gives. The surplus is the money to spare, without the taxes collected to repay the holders of the debt.
        record["to_agencies"] = {}
        for p, (part, label, left_out) in claims.items():
            surplus = held - uncollected - sum(by_label[k] for k in sorted(by_label) if k not in left_out)
            claim = min(part * max(min(surplus, -need), 0.0), (limits or {}).get(p, np.inf))
            if claim > 0:
                need += claim
                by_label[label] = by_label.get(label, 0.0) + claim
                record["to_agencies"][p] = claim
                record["loans"].append(Transfer(label, payer=GOVERNMENT, receiver=p, source=GOVERNMENT, amount=claim,
                                                out_of_surplus=True))
        if need > 0 and have.sum() > 0:
            record["lent"] = need
            record["loans"].append(Transfer(LENT, payer=need * have / have.sum(), receiver=GOVERNMENT,
                                            source=GOVERNMENT, loan=True))
        elif need < 0 and holders is not None:
            # Every holder, firm or party, by what it holds. The government repays no more than they hold.
            firms = float(holders.sum())
            owed = firms + sum(others.values())
            pay = min(-need, owed)
            if pay > 0:
                record["lent"] = -pay
                if firms > 0:
                    record["loans"].append(Transfer(REPAID, payer=GOVERNMENT, receiver=holders, source=GOVERNMENT,
                                                    amount=pay * firms / owed, loan=True))
                for p, v in others.items():
                    record["loans"].append(Transfer(REPAID, payer=GOVERNMENT, receiver=p, source=GOVERNMENT,
                                                    amount=pay * v / owed, loan=True))
        elif need < 0:
            owed = max(float(L.accounts.get("government_debt", 0.0)), 0.0)    # the debt last published by the debt module
            K = np.maximum(K, 0.0)
            if K.sum() > 0 and owed > 0:
                record["lent"] = -min(-need, owed)
                record["loans"].append(Transfer(REPAID, payer=GOVERNMENT, receiver=K, source=GOVERNMENT,
                                                amount=min(-need, owed), loan=True))
        return record

    def _size_press_taxes(self, transfers, e_pre, closing):
        """Re-size any repayment tax (`press_total`, debt module) at one uniform rate across post-change wages and earnings."""
        if not any(t.press_total is not None for t in transfers):
            return transfers
        L = self.L
        wages_post = L.wages_taxed(~closing)
        e_sum = float(e_pre.sum())
        rates = {}
        out = []
        for t in transfers:
            if t.press_total is not None:
                press = float(t.press_total)
                denom = wages_post + e_sum
                r_p = press / denom if denom > 0 else 0.0
                rates[t.source] = r_p
                t = Transfer(t.label, payer=np.where(closing, 0.0, r_p * e_pre), receiver=t.receiver, source=t.source,
                             amount=t.amount, loan=t.loan, price=t.price, sale=t.sale, if_short=t.if_short,
                             to_owner=t.to_owner, out_of_surplus=t.out_of_surplus, pairs=t.pairs, on_paid=t.on_paid,
                             first=t.first, of_firms=t.of_firms, press_total=t.press_total)
            out.append(t)
        if not rates:
            return out
        return [Transfer(t.label, payer=t.payer, receiver=t.receiver, source=t.source,
                         amount=rates[t.source] * wages_post, loan=t.loan, price=t.price, sale=t.sale,
                         if_short=t.if_short, to_owner=t.to_owner, out_of_surplus=t.out_of_surplus, pairs=t.pairs,
                         on_paid=t.on_paid, first=t.first, of_firms=t.of_firms)
                if (isinstance(t.payer, str) and t.payer == WAGE_EARNERS and not t.first
                    and isinstance(t.receiver, str) and t.receiver == GOVERNMENT and t.source in rates) else t
                for t in out]

    def _size_earnings_taxes(self, transfers, gaps, e_pre, closing):
        """Evaluate statutory corporate tax rates (`tax_rate`) on post-change pre-tax earnings `e_pre`, and update
        matching government gaps and redistribution transfers."""
        if not any(t.tax_rate is not None for t in transfers):
            return transfers, gaps
        count = e_pre.size
        e_sum = float(e_pre.sum())
        by_src = {}
        by_match = {}
        out_t = []
        for t in transfers:
            if t.tax_rate is not None:
                r_vec = np.broadcast_to(np.asarray(t.tax_rate, dtype=float), count)
                old_sum = float(np.broadcast_to(np.asarray(t.payer, dtype=float), count).sum())
                new_payer = np.where(closing, 0.0, r_vec * e_pre)
                new_sum = float(new_payer.sum())
                by_src[t.source] = (old_sum, new_sum)
                by_match[(t.source, t.label)] = new_sum
                t = Transfer(t.label, payer=new_payer, receiver=t.receiver, source=t.source, amount=t.amount,
                             loan=t.loan, price=t.price, sale=t.sale, if_short=t.if_short, to_owner=t.to_owner,
                             out_of_surplus=t.out_of_surplus, pairs=t.pairs, on_paid=t.on_paid, first=t.first,
                             of_firms=t.of_firms, tax_rate=t.tax_rate)
            out_t.append(t)
        if by_match:
            out_t = [Transfer(t.label, payer=t.payer, receiver=t.receiver, source=t.source,
                              amount=by_match[(t.source, t.match_tax)], loan=t.loan, price=t.price, sale=t.sale,
                              if_short=t.if_short, to_owner=t.to_owner, out_of_surplus=t.out_of_surplus, pairs=t.pairs,
                              on_paid=t.on_paid, first=t.first, of_firms=t.of_firms, match_tax=t.match_tax)
                     if t.match_tax is not None and (t.source, t.match_tax) in by_match else t
                     for t in out_t]
        out_g = []
        for g in gaps:
            if g.source in by_src and (g.taxed_earnings > 0 or g.base_earnings > 0):
                old_sum, new_sum = by_src[g.source]
                g = GovernmentGap(g.label, float(g.gap + old_sum - new_sum), g.source,
                                  new_sum, g.taxed_wages, e_sum, g.base_wages)
            out_g.append(g)
        return out_t, out_g

    def _after_first(self, transfers, means, closing, settled, details=False):
        """What each firm has for the year's other transfers once the interest paid first is settled (step 0 of
        Model._settle): its earnings less what it paid first, plus what it received first. The same arithmetic as the
        settlement, worked out before it, so that the government borrows only the tax that will go uncollected."""
        L = self.L
        count = len(L)
        wage_bill = L.wage_bill(~closing)
        firsts = [t for t in transfers if t.first]
        if not firsts:
            return (means, np.zeros(count), np.zeros(count), wage_bill) if details else means
        takes_part = ~closing & (L.n > 0)
        asked_w0 = sum(float(t.amount) for t in firsts if isinstance(t.payer, str) and t.payer == WAGE_EARNERS)
        able_w0 = min(1.0, wage_bill / asked_w0) if asked_w0 > 0 else 1.0
        wage_bill_left = max(wage_bill - asked_w0 * able_w0, 0.0)
        asks = [(t, np.where(closing, 0.0, np.broadcast_to(np.asarray(t.payer, dtype=float), count)))
                for t in firsts if not isinstance(t.payer, str)]
        asked0 = sum((ask for _, ask in asks), np.zeros(count))
        over0 = (asked0 > means) & (asked0 > 0)
        able0 = np.where(over0, means / np.where(over0, asked0, 1.0), 1.0)
        paid0, got0 = np.zeros(count), np.zeros(count)

        def receive(t, paid_by_firms, total):
            if isinstance(t.receiver, str):
                return np.zeros(count)
            if t.pairs is not None and paid_by_firms is not None:
                payers, receivers, amounts = t.pairs
                ask = np.where(closing, 0.0, np.broadcast_to(np.asarray(t.payer, dtype=float), count))
                with np.errstate(divide="ignore", invalid="ignore"):
                    part = np.where(ask > 0, paid_by_firms / ask, 0.0)
                return np.bincount(receivers, amounts * part[payers], count)
            parts = np.where(takes_part, np.broadcast_to(np.asarray(t.receiver, dtype=float), count), 0.0)
            return parts * (total / parts.sum()) if parts.sum() > 0 and total > 0 else np.zeros(count)

        for t, ask in asks:
            paid = ask * able0
            paid0 += paid
            got0 += receive(t, paid, float(paid.sum()))
        for t in firsts:
            if isinstance(t.payer, str) and t.payer == WAGE_EARNERS:
                got0 += receive(t, None, float(t.amount) * able_w0)
        after = np.maximum(means + got0 * (1.0 - ROUNDING) - paid0, 0.0)
        return (after, paid0, got0, wage_bill_left) if details else after

    def _settle(self, transfers, group, closing=None):
        """Settle the year's transfers, and enter the firms' side in the components that record them.

        Every transfer has a payer and a receiver, and no payer pays more than it has.

          - A firm has its earnings of the year before any transfer: its employees times the wage
            times its markup, plus its other income that is not a transfer. These are the figures
            after the year's scalings, markups and wage, and before the year's mergers. (A firm
            that pays all it has keeps one part in a million million, as an allowance for rounding.)
          - Wage earners have the wage bill of the year.
          - The government, and any other party registered as holding money, has what it held at the
            start of the year and what it receives in transfers during the year.
          - A party registered as receiving only cannot pay. The owners of firms (OWNERS) are the one
            exception: they pay prices in full, out of the money that the account of sales gives them.
          - A sale is paid in full. A firm pays it whatever it earns; a party that holds money must hold
            enough for it, or the core stops the run.

        A payer that is asked for more than it has pays every one of its transfers in that stage in
        the same proportion (a rule made for this model). What a payer does not pay, the receiver
        does not get. Interest marked `first` settles first, then wage earners and pre-tax business
        charges, then corporate taxes on pre-tax profit, then after-tax payouts and prices, and then
        parties that hold money, with the government's deficit loan settled alongside its outlays so
        firms can lend public-debt interest received the same year. So the result does not depend on
        the order of the modules.

        The core enters the firms' side as money for each employee, using the employees each firm
        has after the year's scalings. So the whole amount settled is the amount that changes the
        firms' earnings, to the last unit.

        A firm that closes in the year (`closing`) employs nobody in the year and sells nothing.
        It pays nothing and receives nothing, and its employees are not in the wage bill. A firm
        with no employees receives nothing. What a transfer gives to firms goes to the others in
        the same proportions. So the list of transfers and the firms' components always give
        the same total.

        Returns the year's results: one row for each transfer, and one for each party."""
        L = self.L
        count = len(L)
        recording = [name for name, c in L.info.items() if c.settled]
        for name in recording:                     # last year's amounts are replaced and never added to
            L.components[name] = np.zeros(count)
        L.refresh()
        out = np.zeros(count, dtype=bool) if closing is None else closing     # firms that close this year take no part
        takes_part = ~out & (L.n > 0)              # a firm with no employees records nothing, so it receives nothing
        wage_bill = L.wage_bill(~out)
        means = np.where(out, 0.0, np.maximum(L.n * L.e, 0.0) * (1.0 - ROUNDING))    # what each firm has: its earnings before any transfer

        rows = []
        for t in transfers:
            by_firms = not isinstance(t.payer, str)
            to_firms = not isinstance(t.receiver, str)
            for side in ([] if by_firms else [t.payer]) + ([] if to_firms else [t.receiver]):
                if side not in L.parties:
                    raise LedgerError(f"module '{t.source}' named '{side}' in the transfer '{t.label}', and no "
                                      f"such party exists. Register it in start() with L.add_party.")
            if t.to_owner and (not by_firms or to_firms or t.loan or t.price):
                raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' is marked as paid to an owner. "
                                  f"Such a transfer is paid by firms to a party, and is neither a loan nor a price.")
            if t.out_of_surplus and by_firms:
                raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' is paid out of a surplus, and "
                                  f"only a party has one")
            if (by_firms or to_firms) and not (t.loan or t.price or t.to_owner) and L.transfer_component(t.source) is None:
                raise LedgerError(f"module '{t.source}' proposed the transfer '{t.label}', which firms pay or "
                                  f"receive, and has no component to record it. Register one in start() with "
                                  f"L.add_component(name, owner, kind='income', transfers=True).")
            if by_firms:
                ask = np.broadcast_to(np.asarray(t.payer, dtype=float), count)
                if out.any():
                    ask = np.where(out, 0.0, ask)
                asked = float(ask.sum())
            else:
                if t.amount is None:
                    raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' has a party as payer and no amount")
                if not to_firms and t.payer == t.receiver:
                    raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' has '{t.payer}' on both sides")
                if t.payer == OWNERS and not t.price:
                    raise LedgerError(f"module '{t.source}' asked the owners of firms to pay the transfer '{t.label}'. "
                                      f"They pay only prices, out of the money they have.")
                if t.payer not in (WAGE_EARNERS, OWNERS) and t.payer not in L.holds:
                    raise LedgerError(f"module '{t.source}' asked '{t.payer}' to pay the transfer '{t.label}'. That "
                                      f"party only receives: the model keeps no money for it.")
                ask, asked = None, float(t.amount)
            parts = None
            if to_firms:
                parts = np.broadcast_to(np.asarray(t.receiver, dtype=float), count)
                if not np.all(np.isfinite(parts)) or (parts < 0).any() or (asked > 0 and parts.sum() <= 0):
                    raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' divides what is received "
                                      f"among firms in parts that are negative, missing or all zero")
            if t.first and (t.sale or t.price or t.loan or t.to_owner
                            or (not by_firms and t.payer != WAGE_EARNERS)):
                raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' is marked to be paid first, and only "
                                  f"interest that firms or wage earners pay can be")
            if t.pairs is not None:
                payers, receivers, amounts = t.pairs
                if not (by_firms and to_firms) or t.loan or t.price or t.to_owner:
                    raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' names its pairs, and only income "
                                      f"that firms pay to firms can be paid in pairs")
                if (len(payers) != len(receivers) or len(payers) != len(amounts) or (np.asarray(amounts) < 0).any()
                        or not np.all(np.isfinite(amounts)) or (len(payers) and (min(payers.min(), receivers.min()) < 0
                                                                                or max(payers.max(), receivers.max()) >= count))):
                    raise LedgerError(f"the pairs of the transfer '{t.label}' of module '{t.source}' are not firms in the "
                                      f"list, or ask for amounts below nothing")
                if (payers == receivers).any():
                    raise LedgerError(f"in the transfer '{t.label}' of module '{t.source}' a firm pays itself")
                if (amounts > 0).any() and not takes_part[receivers[amounts > 0]].all():
                    raise LedgerError(f"in the transfer '{t.label}' of module '{t.source}' a firm that closes this year "
                                      f"or has no employees is named to receive a payment")
                expected = np.bincount(payers, amounts, count)
                if not np.allclose(np.broadcast_to(np.asarray(t.payer, dtype=float), count), expected, rtol=1e-12, atol=0.0):
                    raise LedgerError(f"in the transfer '{t.label}' of module '{t.source}' what each firm is asked is not "
                                      f"the sum of its pairs")
            if not np.isfinite(asked) or asked < 0 or (ask is not None and (ask < 0).any()):
                raise LedgerError(f"the transfer '{t.label}' of module '{t.source}' asks for an amount that is "
                                  f"negative or not a number. A transfer in the other direction names the other payer.")
            if parts is not None and not takes_part.all():
                parts = np.where(takes_part, parts, 0.0)
                if parts.sum() <= 0:                # no firm is left to receive it, so nobody pays it
                    asked = 0.0
                    ask = None if ask is None else np.zeros(count)
            rows.append({"t": t, "ask": ask, "asked": asked, "parts": parts, "paid": None})

        holds_start = dict(L.holds)
        received = {p: 0.0 for p in L.parties}
        paid_out = {p: 0.0 for p in L.parties}
        net = {}                                    # for each module, what each firm received less what it paid
        lent_by_firm = np.zeros(count)              # what each firm lent the government, less what it repaid the firm
        paid_by_firm = np.zeros(count)              # for the check of the books: all that each firm paid, loans too
        price_by_firm = np.zeros(count)             # what each firm paid as a price, less what it received as one
        sale_by_firm = np.zeros(count)              # the part of it paid and received in sales
        cash_by_firm = np.zeros(count)              # all money each firm received in this settlement less all money it paid
        to_owner_by_firm = np.zeros(count)          # what each firm paid to parties that own part of it (`to_owner`)
        prices = {p: {"price_received": 0.0, "price_paid": 0.0, "sale_received": 0.0, "sale_paid": 0.0}
                  for p in L.parties}                  # what each party received and paid as prices, and of that as sales
        loans = {"lent": 0.0, "repaid": 0.0}        # what firms lent the government in the year, and what it repaid them
        lent_by_party = {}                          # what each party other than firms lent the government, less what it repaid the party
        loans_received = {p: 0.0 for p in L.parties}   # loans and repayments that each party received, and paid
        loans_paid = {p: 0.0 for p in L.parties}

        def give(row, total, paid_by_firms=None):
            t = row["t"]
            row["paid"] = float(total)
            if paid_by_firms is not None:
                cash_by_firm[:] -= paid_by_firms
                if not (t.loan or t.price or t.to_owner):   # money lent, paid as a price or paid to an owner does not lower earnings
                    net[t.source] = net.get(t.source, 0.0) - paid_by_firms
                elif t.loan and isinstance(t.receiver, str) and t.receiver == GOVERNMENT:
                    lent_by_firm[:] += paid_by_firms
                    loans["lent"] += float(paid_by_firms.sum())
                if t.price:
                    price_by_firm[:] += paid_by_firms
                if t.sale:
                    sale_by_firm[:] += paid_by_firms
                if t.to_owner:
                    to_owner_by_firm[:] += paid_by_firms
                # a sale is paid in full, beyond what the firm has (see the top of this file), and a payment out of
                # what a firm received in the year is not paid out of its earnings before transfers
                if not t.sale:
                    paid_by_firm[:] += paid_by_firms
                row["paid_top"] = float(paid_by_firms[group].sum())
                row["paid_side"] = float(paid_by_firms.sum())
            else:
                paid_out[t.payer] += float(total)
                row["paid_side"] = float(total)
                if t.price:
                    prices[t.payer]["price_paid"] += float(total)
                if t.sale:
                    prices[t.payer]["sale_paid"] += float(total)
                if t.loan:
                    loans_paid[t.payer] += float(total)
                    if isinstance(t.receiver, str) and t.receiver == GOVERNMENT:
                        lent_by_party[t.payer] = lent_by_party.get(t.payer, 0.0) + float(total)
            if row["parts"] is not None:
                if t.pairs is not None and paid_by_firms is not None:
                    # each receiver gets what its own payers paid on its pairs
                    payers, receivers, amounts = t.pairs
                    with np.errstate(divide="ignore", invalid="ignore"):
                        part_paid = np.where(row["ask"] > 0, paid_by_firms / row["ask"], 0.0)
                    share = np.bincount(receivers, amounts * part_paid[payers], count)
                else:
                    share = row["parts"] * (total / row["parts"].sum()) if total > 0 else np.zeros(count)
                if not (t.loan or t.price):   # a repayment, or a price, is no income
                    net[t.source] = net.get(t.source, 0.0) + share
                elif t.loan and isinstance(t.payer, str) and t.payer == GOVERNMENT:
                    lent_by_firm[:] -= share
                    loans["repaid"] += float(share.sum())
                cash_by_firm[:] += share
                if t.price:
                    price_by_firm[:] -= share
                if t.sale:
                    sale_by_firm[:] -= share
                row["received_top"] = float(share[group].sum())
                row["received_side"] = float(share.sum())
                row["share"] = share
            else:
                received[t.receiver] += float(total)
                row["received_side"] = float(total)
                if t.price:
                    prices[t.receiver]["price_received"] += float(total)
                if t.sale:
                    prices[t.receiver]["sale_received"] += float(total)
                if t.loan:
                    loans_received[t.receiver] += float(total)
                    if isinstance(t.payer, str) and t.payer == GOVERNMENT:
                        lent_by_party[t.receiver] = lent_by_party.get(t.receiver, 0.0) - float(total)

        # 0. interest that comes first (Transfer, `first`): wage earners pay it out of the wage bill, and firms out of
        # their earnings, before any other transfer. What a firm receives under it, it can pay its other transfers with.
        firsts = [row for row in rows if row["t"].first]
        asked_w0 = sum(row["asked"] for row in firsts if row["ask"] is None and row["t"].payer == WAGE_EARNERS)
        able_w0 = min(1.0, wage_bill / asked_w0) if asked_w0 > 0 else 1.0
        for row in firsts:
            if row["ask"] is None and row["t"].payer == WAGE_EARNERS:
                give(row, row["asked"] * able_w0)
        wage_bill_left = max(wage_bill - asked_w0 * able_w0, 0.0)
        asked0 = sum((row["ask"] for row in firsts if row["ask"] is not None), np.zeros(count))
        over0 = (asked0 > means) & (asked0 > 0)
        able0 = np.where(over0, means / np.where(over0, asked0, 1.0), 1.0)
        paid0 = np.zeros(count)
        for row in firsts:
            if row["ask"] is not None:
                paid = row["ask"] * able0
                paid0 = paid0 + paid
                give(row, paid.sum(), paid)
                if row["t"].on_paid is not None:
                    row["t"].on_paid(paid)
        received0 = sum((row["share"] for row in firsts if "share" in row), np.zeros(count))
        had = means + received0 * (1.0 - ROUNDING)       # what each firm had: its earnings and what it received first
        means = np.maximum(had - paid0, 0.0)
        # 1. wage earners pay out of the wage bill (when `same_year_receipts` is on, before firms pay taxes and lend,
        # so firms hold what wage earners paid them in the year).
        def settle_wages():
            asked_of_wages = sum(row["asked"] for row in rows if row["ask"] is None and row["t"].payer == WAGE_EARNERS
                                 and not row["t"].first)
            able_wages = min(1.0, wage_bill_left / asked_of_wages) if asked_of_wages > 0 else 1.0
            for row in rows:
                if row["ask"] is None and row["t"].payer == WAGE_EARNERS and not row["t"].first:
                    give(row, row["asked"] * able_wages)

        if L.same_year_receipts:
            settle_wages()
            received_w = sum((row["share"] for row in rows
                              if row["ask"] is None and row["t"].payer == WAGE_EARNERS and not row["t"].first
                              and "share" in row and not (row["t"].loan or row["t"].price)), np.zeros(count))
            had = had + received_w * (1.0 - ROUNDING)
            means = np.maximum(had - paid0, 0.0)

        # 2. firms pay taxes and non-loan transfers out of their earnings. A firm pays a sale in full: what it lacks,
        # lenders lend it. With `post_change_taxes`, deductible pre-tax charges (funding interest, dues, restructuring
        # fees, pension contributions) settle before corporate taxes, and after-tax payouts and takeover prices settle
        # after corporate taxes. With `same_year_receipts`, the government's deficit loan (`LENT`) settles with the
        # government's own outlays below so that firms can lend out of the public-debt interest they receive in the year.
        def is_gov_loan(row):
            return (L.same_year_receipts and row["ask"] is not None and not row["t"].first and not row["t"].sale
                    and row["t"].loan and row["t"].source == GOVERNMENT
                    and isinstance(row["t"].receiver, str) and row["t"].receiver == GOVERNMENT)

        if L.post_change_taxes:
            def is_pretax_row(row):
                t = row["t"]
                return (row["ask"] is not None and not t.first and not t.sale and not t.loan
                        and not t.price and not t.to_owner and t.tax_rate is None and t.press_total is None
                        and not (isinstance(t.receiver, str) and t.receiver == GOVERNMENT))

            def is_tax_row(row):
                t = row["t"]
                return (row["ask"] is not None and not t.first and not t.sale and not t.loan
                        and not t.price and not t.to_owner
                        and ((isinstance(t.receiver, str) and t.receiver == GOVERNMENT)
                             or t.tax_rate is not None or t.press_total is not None))

            def is_aftertax_row(row):
                t = row["t"]
                return (row["ask"] is not None and not t.first and not t.sale and not is_gov_loan(row)
                        and (t.to_owner or t.price or t.loan))

            ask1 = sum((row["ask"] for row in rows if is_pretax_row(row)), np.zeros(count))
            over1 = (ask1 > means) & (ask1 > 0)
            able1 = np.where(over1, means / np.where(over1, ask1, 1.0), 1.0)
            paid1 = np.zeros(count)
            for row in rows:
                if is_pretax_row(row):
                    paid = row["ask"] * able1
                    paid1 = paid1 + paid
                    give(row, paid.sum(), paid)
                    if row["t"].on_paid is not None:
                        row["t"].on_paid(paid)
            received1 = sum((row["share"] for row in rows if is_pretax_row(row) and "share" in row
                             and not (row["t"].loan or row["t"].price)), np.zeros(count))
            had = had + received1 * (1.0 - ROUNDING)
            means = np.maximum(means + received1 * (1.0 - ROUNDING) - paid1, 0.0)

            ask_tax = sum((row["ask"] for row in rows if is_tax_row(row)), np.zeros(count))
            over_tax = (ask_tax > means) & (ask_tax > 0)
            able_tax = np.where(over_tax, means / np.where(over_tax, ask_tax, 1.0), 1.0)
            paid_tax = np.zeros(count)
            for row in rows:
                if is_tax_row(row):
                    paid = row["ask"] * able_tax
                    paid_tax = paid_tax + paid
                    give(row, paid.sum(), paid)
                    if row["t"].on_paid is not None:
                        row["t"].on_paid(paid)
            means = np.maximum(means - paid_tax, 0.0)

            ask_after = sum((row["ask"] for row in rows if is_aftertax_row(row)), np.zeros(count))
            over_after = (ask_after > means) & (ask_after > 0)
            able_after = np.where(over_after, means / np.where(over_after, ask_after, 1.0), 1.0)
            paid_after = np.zeros(count)
            for row in rows:
                if row["ask"] is not None and not row["t"].first and not is_gov_loan(row):
                    if row["t"].sale:
                        paid = row["ask"]
                        give(row, paid.sum(), paid)
                        if row["t"].on_paid is not None:
                            row["t"].on_paid(paid)
                    elif is_aftertax_row(row):
                        paid = row["ask"] * able_after
                        paid_after = paid_after + paid
                        give(row, paid.sum(), paid)
                        if row["t"].on_paid is not None:
                            row["t"].on_paid(paid)
            base_left = np.maximum(means - paid_after, 0.0)
        else:
            asked_of_firms = np.zeros(count)
            for row in rows:
                if row["ask"] is not None and not row["t"].sale and not row["t"].first and not is_gov_loan(row):
                    asked_of_firms = asked_of_firms + row["ask"]
            over_firms = (asked_of_firms > means) & (asked_of_firms > 0)
            able = np.where(over_firms, means / np.where(over_firms, asked_of_firms, 1.0), 1.0)
            paid_firms_pre = np.zeros(count)
            for row in rows:
                if row["ask"] is not None and not row["t"].first and not is_gov_loan(row):
                    paid = row["ask"] if row["t"].sale else row["ask"] * able
                    if not row["t"].sale:
                        paid_firms_pre = paid_firms_pre + paid
                    give(row, paid.sum(), paid)
                    if row["t"].on_paid is not None:
                        row["t"].on_paid(paid)
            base_left = np.maximum(means - paid_firms_pre, 0.0)

        if not L.same_year_receipts:
            settle_wages()

        # 3. parties that hold money pay out of what they hold and what they have received this year
        def at_end(row):          # a sale paid out of what is left at the end of the year, after the owners of firms (5.)
            return row["ask"] is None and row["t"].sale and row["t"].out_of_surplus
        gov_loans = [row for row in rows if is_gov_loan(row)]
        waiting = [row for row in rows if row["paid"] is None and not is_gov_loan(row)
                   and not (isinstance(row["t"].payer, str) and row["t"].payer == OWNERS)
                   and not at_end(row)]
        gov_loans_done = not gov_loans
        while waiting or not gov_loans_done:
            payers = sorted({row["t"].payer for row in waiting})
            # the owners of firms pay last, so nobody waits for what they pay
            still_to_receive = {row["t"].receiver for row in waiting if row["parts"] is None}
            ready = [p for p in payers if p not in still_to_receive or p in L.agencies]   # an agency spends nothing it receives in the year
            if not gov_loans_done and (GOVERNMENT in ready or GOVERNMENT not in payers) and GOVERNMENT not in still_to_receive:
                gov_mine = [row for row in waiting if row["t"].payer == GOVERNMENT]
                gov_sales_ask = sum(row["asked"] for row in gov_mine if row["t"].sale)
                gov_others = [row for row in gov_mine if not row["t"].sale and not row["t"].out_of_surplus]
                gov_others_ask = sum(row["asked"] for row in gov_others)
                g_vec = np.zeros(count)
                for row in gov_others:
                    if row["parts"] is not None and not (row["t"].loan or row["t"].price) and row["asked"] > 0:
                        g_vec = g_vec + row["parts"] * (row["asked"] / row["parts"].sum())
                c_pre = max(L.holds[GOVERNMENT] + received[GOVERNMENT] - gov_sales_ask, 0.0)
                g_lend = float((g_vec * (1.0 - ROUNDING)).sum())
                if c_pre + float(base_left.sum()) + g_lend >= gov_others_ask:
                    alpha_gov = 1.0
                else:
                    alpha_gov = max(0.0, min(1.0, (c_pre + float(base_left.sum())) / max(gov_others_ask - g_lend, 1e-300)))
                left_firm = base_left + alpha_gov * g_vec * (1.0 - ROUNDING)
                asked_gl = sum((row["ask"] for row in gov_loans), np.zeros(count))
                over_gl = (asked_gl > left_firm) & (asked_gl > 0)
                able_gl = np.where(over_gl, left_firm / np.where(over_gl, asked_gl, 1.0), 1.0)
                for row in gov_loans:
                    paid_gl = row["ask"] * able_gl
                    give(row, paid_gl.sum(), paid_gl)
                    if row["t"].on_paid is not None:
                        row["t"].on_paid(paid_gl)
                gov_loans_done = True
                if not waiting:
                    break
            if not ready:
                raise LedgerError(f"the transfers among {', '.join(payers)} go round in a circle, so none of "
                                  f"them can be settled first")
            for p in ready:
                mine = [row for row in waiting if row["t"].payer == p]
                has = L.holds[p] + (0.0 if p in L.agencies else received[p])
                # A party pays its sales first, in full, and its other transfers in the same proportion out of the rest.
                # A transfer paid out of a surplus comes last, out of what is left after all the others.
                sales = [row for row in mine if row["t"].sale]
                others = [row for row in mine if not row["t"].sale and not row["t"].out_of_surplus]
                last = [row for row in mine if not row["t"].sale and row["t"].out_of_surplus]
                asked_sales = sum(row["asked"] for row in sales)
                # rounding by the computer is allowed, as in the check of the books: against all firms' earnings of the year
                if sales and asked_sales - has > BOOKS_ROUNDING * max(asked_sales, float(means.sum())):
                    raise LedgerError(f"'{p}' holds {has:,.6g} and was asked for {asked_sales:,.6g} in sales, so it cannot "
                                      f"pay in full the sale '{sales[0]['t'].label}' of module '{sales[0]['t'].source}'. "
                                      f"A party pays a sale out of what it holds.")
                able_s = min(1.0, has / asked_sales) if asked_sales > 0 else 1.0
                for row in sales:
                    give(row, row["asked"] * able_s)
                left = max(has - asked_sales * able_s, 0.0)
                asked = sum(row["asked"] for row in others)
                able_p = min(1.0, left / asked) if asked > 0 else 1.0
                for row in others:
                    give(row, row["asked"] * able_p)
                left = max(left - sum(row["paid"] for row in others), 0.0)
                asked = sum(row["asked"] for row in last)
                able_l = min(1.0, left / asked) if asked > 0 else 1.0
                for row in last:
                    give(row, row["asked"] * able_l)
                if p == GOVERNMENT and gov_loans:
                    got_gov = sum((row["share"] for row in others
                                   if "share" in row and not (row["t"].loan or row["t"].price)), np.zeros(count))
                    had = had + got_gov * (1.0 - ROUNDING)
            waiting = [row for row in waiting if row["paid"] is None]
        # 4. the owners of firms pay prices last, out of the money they received in the year for firms and shares they
        # sold, as the account of sales counts it, less what firms paid them in cash for firms. What they lack, they pay in shares or they buy less (Transfer.if_short).
        owed = [row for row in rows if row["paid"] is None and isinstance(row["t"].payer, str) and row["t"].payer == OWNERS]
        swaps = []
        if owed:
            # What firms paid them in cash for firms they bought, lenders may have to lend back to those firms (the account
            # of sales), so owners do not pay with it.
            lendable = sum(row["paid"] for row in rows if row["t"].sale and row["ask"] is not None and row["parts"] is None
                           and row["t"].receiver == OWNERS and row["paid"] is not None)
            ord_owed = [row for row in owed if not row["t"].from_wealth]
            wealth_owed = [row for row in owed if row["t"].from_wealth]
            has = max(received[OWNERS] - lendable, 0.0)
            asked = sum(row["asked"] for row in ord_owed)
            able_o = min(1.0, has / asked) if asked > 0 else 1.0
            for row in ord_owed:
                give(row, row["asked"] * able_o)
                rest = row["asked"] - row["paid"]
                row["in_shares"] = rest if row["t"].if_short == "shares" else 0.0
                if row["in_shares"] > 0:
                    t = row["t"]
                    swaps.append(Exchange(t.label, payer=OWNERS, receiver=t.receiver if row["parts"] is None else row["parts"],
                                          source=t.source, value=float(rest)))
            if wealth_owed:
                # Equity paid in by owners to cover firm losses draws on `owners_money` when money stocks are tracked
                # (leaving half free for non-bank debt rollovers), or on owners' accumulated wealth when not tracked.
                asked_w = sum(row["asked"] for row in wealth_owed)
                if L.accounts.get("money_stocks_on", 0.0) > 0:
                    rem_ord = max(has - sum(row["paid"] for row in ord_owed), 0.0)
                    has_w = 0.5 * max(float(L.accounts.get("owners_money", 0.0)), 0.0) + rem_ord
                    able_w = min(1.0, has_w / asked_w) if asked_w > 0 else 1.0
                else:
                    able_w = 1.0
                for row in wealth_owed:
                    give(row, row["asked"] * able_w)
                    row["in_shares"] = 0.0
                    if row["paid"] > 0 and row["parts"] is not None:
                        t = row["t"]
                        swaps.append(Exchange(t.label, payer=row["share"], receiver=OWNERS, source=t.source))
        self.owner_swaps = swaps
        # 5. parties that hold money buy out of what they still hold, after the owners of firms have paid. An agency
        # still pays only out of what it held at the start of the year.
        for p in sorted({row["t"].payer for row in rows if at_end(row)}):
            mine = [row for row in rows if at_end(row) and row["t"].payer == p]
            if p not in L.holds:
                raise LedgerError(f"module '{mine[0]['t'].source}' asked '{p}' to pay the sale '{mine[0]['t'].label}' out "
                                  f"of what it has left. Only a party that holds money has anything left.")
            left = max(L.holds[p] + (0.0 if p in L.agencies else received[p]) - paid_out[p], 0.0)
            asked = sum(row["asked"] for row in mine)
            able_e = min(1.0, left / asked) if asked > 0 else 1.0
            for row in mine:
                give(row, row["asked"] * able_e)

        for p in L.holds:
            L.holds[p] = L.holds[p] + received[p] - paid_out[p]
        for source, amounts in net.items():
            name = L.transfer_component(source)
            L.components[name] = np.where(L.n > 0, amounts / np.where(L.n > 0, L.n, 1.0), 0.0)
        L.refresh()
        # What each firm paid as a price, less what it received as one. In a merger the buyer takes the sum.
        if PAID_AS_PRICE not in L.extra and any(row["t"].price and (row["ask"] is not None or row["parts"] is not None)
                                                for row in rows):
            L.add_attribute(PAID_AS_PRICE, 0.0, 0.0, adds=True, owner="core")
        if PAID_AS_PRICE in L.extra:
            L.extra[PAID_AS_PRICE] = price_by_firm
        if PAID_FOR_FIRMS not in L.extra and any(row["t"].sale and (row["ask"] is not None or row["parts"] is not None)
                                                 for row in rows):
            L.add_attribute(PAID_FOR_FIRMS, 0.0, 0.0, adds=True, owner="core")
        if PAID_FOR_FIRMS in L.extra:
            L.extra[PAID_FOR_FIRMS] = sale_by_firm
        if FIRM_NET_CASH not in L.extra and rows:
            L.add_attribute(FIRM_NET_CASH, 0.0, 0.0, adds=True, owner="core")
        if FIRM_NET_CASH in L.extra:
            L.extra[FIRM_NET_CASH] = cash_by_firm
        if PAID_TO_OWNERS not in L.extra and any(row["t"].to_owner and row["ask"] is not None for row in rows):
            L.add_attribute(PAID_TO_OWNERS, 0.0, 0.0, adds=True, owner="core")
        if PAID_TO_OWNERS in L.extra:
            L.extra[PAID_TO_OWNERS] = to_owner_by_firm
        parties = {p: {"received": received[p], "paid": paid_out[p], "holds": L.holds.get(p),
                       "loans_received": loans_received[p], "loans_paid": loans_paid[p], **prices[p]}
                   for p in sorted(L.parties)}
        parties[WAGE_EARNERS]["wage_bill"] = wage_bill
        record = []
        for row in rows:
            t = row["t"]
            record.append({"label": t.label, "source": t.source,
                           "payer": t.payer if row["ask"] is None else "firms",
                           "receiver": t.receiver if row["parts"] is None else "firms",
                           "asked": row["asked"], "paid": row["paid"], "loan": bool(t.loan), "price": bool(t.price),
                           "sale": bool(t.sale), "to_owner": bool(t.to_owner), "first": bool(t.first),
                           "paid_by_top": row.get("paid_top", 0.0),            # the part the hundred largest firms paid
                           "received_by_top": row.get("received_top", 0.0)})   # the part they received
        # For the check of the books at the end of the year (Model._check_books).
        def asked_of(row):
            # what the owners of firms paid in shares counts as paid; what they did not buy was not asked. So does
            # what a party did not buy out of what it had left at the end of the year.
            if not (isinstance(row["t"].payer, str) and row["t"].payer == OWNERS) and not at_end(row):
                return row["asked"]
            return row["paid_side"]      # the rest was paid in shares (an exchange) or not bought
        check = {"rows": [(row["t"], asked_of(row), row["paid_side"], row["received_side"]) for row in rows],
                 "owners_paid": paid_out[OWNERS], "owners_received": received[OWNERS],
                 "means": had, "paid_by_firm": paid_by_firm, "wage_bill": wage_bill,
                 "wages_paid": paid_out[WAGE_EARNERS], "holds_start": holds_start, "received": dict(received),
                 "paid_out": dict(paid_out), "to_firms": {s: float(np.sum(a)) for s, a in net.items()},
                 }
        return {"transfers": record, "parties": parties, "lent_by_firm": lent_by_firm, "lent_by_party": lent_by_party,
                "loans": loans, "check": check}

    def _balance_overlap_groups(self, closing, old):
        """Keep each industry's total priced markup unchanged across the `zero_sum` members of an overlap group.

        A rule made for this model; the book gives no rule for combining holds on buyers. Non-`zero_sum`
        members of the group (such as legal protections) set each firm's institutional baseline P_i.
        When `zero_sum` members (such as price leadership and persuasion) overlap with P_i or with each
        other, a winner's smaller premium is clipped while every rival's discount counts in full, or under
        higher overlap settings premiums reinforce more than discounts. In each industry, whichever side
        of (raw_i - P_i) exceeds the other across open firms is trimmed back so that open firms earn the
        same total from their priced markups as they would from P_i alone."""
        L = self.L
        count, k, ind = len(L), L.sector_of.size, L.ind
        zs_groups = sorted({c.group for c in L.info.values() if c.zero_sum and c.group is not None})
        if not zs_groups:
            return
        for g in zs_groups:
            members = sorted(name for name, c in L.info.items() if c.group == g)
            if any(not np.all(np.isfinite(L.components[m]) & (L.components[m] > 0)) for m in members):
                continue
            zs_names = [m for m in members if L.info[m].zero_sum]
            fixed_names = [m for m in members if not L.info[m].zero_sum]
            part = L.overlap[g]
            other_comps = {name: v for name, v in L.components.items()
                           if not L.info[name].unpriced and L.info[name].group != g}
            r = L.markup_from(other_comps)
            w = np.where(closing, 0.0, np.maximum(L.n * r, 0.0))
            pos = w > 0.0
            raw_zs = getattr(L, "_raw_zero_sum", None) if L.allow_losses else None
            if raw_zs:
                for m in zs_names:
                    if m in raw_zs and raw_zs[m].shape == L.components[m].shape:
                        if m not in old:
                            old[m] = L.components[m].copy()
                        L.components[m] = raw_zs[m].copy()
            fixed_vals = [L.components[m] for m in fixed_names]
            zs_vals = [L.components[m] for m in zs_names]
            P = group_value(fixed_vals, part) if fixed_vals else np.ones(count)
            raw = group_value(fixed_vals + zs_vals, part)
            G = np.bincount(ind, np.where(pos, w * np.maximum(raw - P, 0.0), 0.0), k)
            D = np.bincount(ind, np.where(pos, w * np.maximum(P - raw, 0.0), 0.0), k)
            Gi, Di = G[ind], D[ind]

            trim_loss = pos & (Di > Gi * (1.0 + 1e-15)) & (raw < P)
            if trim_loss.any():
                idx = np.flatnonzero(trim_loss)
                target = P[idx] - (Gi[idx] / Di[idx]) * (P[idx] - raw[idx])
                f_sub = [v[idx] for v in fixed_vals]
                z_sub = [v[idx].copy() for v in zs_vals]
                ceil_g = group_value(f_sub + [np.maximum(zv, 1.0) for zv in z_sub], part)
                with np.errstate(divide="ignore", invalid="ignore"):
                    num = np.log(target / ceil_g)
                    den = np.log(raw[idx] / ceil_g)
                    alpha = np.where(den < 0.0, np.clip(num / den, 0.0, 1.0), 1.0)
                for m, zv in zip(zs_names, z_sub):
                    upd = np.where(zv < 1.0, zv ** alpha, zv)
                    if not np.array_equal(upd, zv):
                        if m not in old:
                            old[m] = L.components[m].copy()
                        L.components[m][idx] = upd

            trim_gain = pos & (Gi > Di * (1.0 + 1e-15)) & (raw > P)
            if trim_gain.any():
                idx = np.flatnonzero(trim_gain)
                target = P[idx] + (Di[idx] / Gi[idx]) * (raw[idx] - P[idx])
                f_sub = [v[idx] for v in fixed_vals]
                z_sub = [L.components[m][idx].copy() for m in zs_names]
                if part == 1.0:
                    floor_g = group_value(f_sub + [np.minimum(zv, 1.0) for zv in z_sub], part)
                    with np.errstate(divide="ignore", invalid="ignore"):
                        num = np.log(target / floor_g)
                        den = np.log(raw[idx] / floor_g)
                        beta = np.where(den > 0.0, np.clip(num / den, 0.0, 1.0), 1.0)
                    for m, zv in zip(zs_names, z_sub):
                        upd = np.where(zv > 1.0, zv ** beta, zv)
                        if not np.array_equal(upd, zv):
                            if m not in old:
                                old[m] = L.components[m].copy()
                            L.components[m][idx] = upd
                elif part == 0.0:
                    floor_g = group_value(f_sub + [np.minimum(zv, 1.0) for zv in z_sub], 0.0)
                    f_up = np.maximum(np.stack(f_sub), 1.0).max(axis=0) if f_sub else np.ones(idx.size)
                    d_part = floor_g / f_up
                    z_max = np.maximum(np.stack(z_sub), 1.0).max(axis=0)
                    with np.errstate(divide="ignore", invalid="ignore"):
                        beta = np.where(z_max > 1.0, np.clip((target / d_part - 1.0) / (z_max - 1.0), 0.0, 1.0), 1.0)
                    for m, zv in zip(zs_names, z_sub):
                        upd = np.where(zv > 1.0, 1.0 + beta * (zv - 1.0), zv)
                        if not np.array_equal(upd, zv):
                            if m not in old:
                                old[m] = L.components[m].copy()
                            L.components[m][idx] = upd
                else:
                    lo, hi = np.zeros(idx.size), np.ones(idx.size)
                    for _ in range(56):
                        mid = 0.5 * (lo + hi)
                        cur = group_value(f_sub + [np.where(zv > 1.0, 1.0 + mid * (zv - 1.0), zv) for zv in z_sub], part)
                        lo = np.where(cur < target, mid, lo)
                        hi = np.where(cur < target, hi, mid)
                    beta = 0.5 * (lo + hi)
                    for m, zv in zip(zs_names, z_sub):
                        upd = np.where(zv > 1.0, 1.0 + beta * (zv - 1.0), zv)
                        if not np.array_equal(upd, zv):
                            if m not in old:
                                old[m] = L.components[m].copy()
                            L.components[m][idx] = upd

    def _group_shares(self, g, changed, old):
        """Divide the change in the logarithm of a group's combined premium among the owners of
        the members that changed.

        A rule made for this model. Each owner is credited with the average of what its own
        change adds, taken over every order in which the year's changes to the group could be
        applied (the Shapley value). The shares add up to the whole change exactly. They do not
        depend on the order in which modules are listed."""
        L = self.L
        members = sorted(name for name in L.components if L.info[name].group == g)
        part = L.overlap[g]

        def value(new_names):
            return np.log(group_value([L.components[m] if (m in new_names or m not in old) else old[m]
                                       for m in members], part))

        changed = sorted(changed)
        k = len(changed)
        cache = {}

        def v(subset):
            key = frozenset(subset)
            if key not in cache:
                cache[key] = value(key)
            return cache[key]

        shares = {}
        for name in changed:
            rest = [m for m in changed if m != name]
            total = 0.0
            for size in range(k):
                w = factorial(size) * factorial(k - size - 1) / factorial(k)
                for subset in combinations(rest, size):
                    total = total + w * (v(subset + (name,)) - v(subset))
            owner = L.info[name].owner
            shares[owner] = shares.get(owner, 0.0) + total
        return shares

    def _check_mergers(self, mergers):
        """Refuse a year's mergers, before any change is made, if one of them names a firm that cannot
        take part: a target named twice, a firm named as both buyer and target, or a firm that a
        merger earlier in the year's order has already bought. The message names the module."""
        bought = np.zeros(len(self.L), dtype=bool)
        for c in sorted(mergers, key=lambda c: c.source):      # the order in which the core applies them
            b, t = np.asarray(c.buyers, dtype=int), np.asarray(c.targets, dtype=int)
            fault = ("the same firm as the target of two mergers" if np.unique(t).size < t.size else
                     "a firm as both buyer and target" if np.isin(t, b).any() else
                     "a firm that another merger of this step has already bought" if bought[t].any() or bought[b].any()
                     else None)
            if fault:
                raise LedgerError(f"The run was stopped in step {len(self.history) + 1}, before the year's changes. "
                                  f"Module '{c.source}' named {fault}.")
            bought[t] = True

    def _drop_closing_purchases(self, changes, closing, n, K=None):
        """A firm that closes in the year neither buys, is bought, nor sells off a division in it.
        - Leaves out of each Merge every purchase whose buyer or target closes, and updates `firms_bought`,
          `merger_volume`, `second_money_inward` and `second_money_outward`.
        - Leaves out of each Found with `parent` every spin-off whose parent closes, restores the closing parent's
          employees and equipment scalings to 1, and takes the dropped employees off `barrier_sales`.
        - Scales down or drops any sale Transfer or Exchange carrying `of_firms` when any sold firm closes.

        A target whose buyer closes stays in the list with its own debt and its own employees. A firm that closes
        ends whole with its own debt, which the module that closes it writes off, and its employees count once
        among those of the firms that closed."""
        if not closing.any():
            return changes
        L = self.L
        count = len(n)
        country = L.extra.get("country")
        out, left_out, in_lost, out_lost = [], 0.0, 0.0, 0.0
        barrier_lost, antitrust_lost, spinoff_sources = 0.0, 0.0, set()
        for c in changes:
            if isinstance(c, Merge):
                b, t = np.asarray(c.buyers, dtype=int), np.asarray(c.targets, dtype=int)
                keep = ~(closing[b] | closing[t])
                if not keep.all():
                    bd, td = b[~keep], t[~keep]
                    left_out += float(n[td].sum())
                    if K is not None and country is not None:
                        price_d = K[td] * (1.0 + c.premium)
                        in_lost += float(price_d[(country[bd] < 1.5) & (country[td] > 1.5)].sum())
                        out_lost += float(price_d[(country[bd] > 1.5) & (country[td] < 1.5)].sum())
                    c = Merge(b[keep], t[keep], c.source, c.risk_factor, c.premium, c.stock)
            elif isinstance(c, Found) and c.parent is not None:
                src = np.asarray(c.parent, dtype=int)
                keep = ~closing[src]
                if not keep.all():
                    emp = np.asarray(c.employees, dtype=float)
                    lost_emp = float(emp[~keep].sum())
                    if c.source == "antitrust":
                        antitrust_lost += lost_emp
                    else:
                        barrier_lost += lost_emp
                    spinoff_sources.add(c.source)
                    if not keep.any():
                        continue
                    k_tot = emp.size
                    s_epe = None if c.epe is None else (np.asarray(c.epe)[keep] if np.ndim(c.epe) else c.epe)
                    s_h = np.broadcast_to(np.asarray(c.hype, dtype=float), k_tot)[keep]
                    s_d = np.broadcast_to(np.asarray(c.risk, dtype=float), k_tot)[keep]
                    s_ind = np.asarray(c.industry, dtype=int)[keep]
                    s_extra = ({k: (np.asarray(v)[keep] if np.ndim(v) and np.asarray(v).shape[0] == k_tot else v)
                                for k, v in c.extra.items()} if c.extra is not None else None)
                    s_comp = ({k: (np.asarray(v)[keep] if np.ndim(v) and np.asarray(v).shape[0] == k_tot else v)
                               for k, v in c.components.items()} if c.components is not None else None)
                    s_part = np.asarray(c.part, dtype=float)[keep] if c.part is not None else None
                    c = Found(emp[keep], s_epe, s_h, s_d, s_ind, c.source, extra=s_extra, components=s_comp,
                              parent=src[keep], part=s_part, split=c.split)
            elif isinstance(c, Transfer) and c.of_firms is not None:
                of_arr = np.broadcast_to(np.asarray(c.of_firms, dtype=float), count)
                if (of_arr[closing] > 0).any():
                    kept_arr = np.where(closing, 0.0, of_arr)
                    raw_sum, kept_sum = float(of_arr.sum()), float(kept_arr.sum())
                    if kept_sum <= 0 or raw_sum <= 0:
                        continue
                    ratio = kept_sum / raw_sum
                    payer = c.payer if isinstance(c.payer, str) else np.broadcast_to(np.asarray(c.payer, dtype=float), count) * ratio
                    receiver = c.receiver if isinstance(c.receiver, str) else np.where(closing, 0.0, np.broadcast_to(np.asarray(c.receiver, dtype=float), count))
                    amt = None if c.amount is None else float(c.amount) * ratio
                    c = Transfer(c.label, payer=payer, receiver=receiver, source=c.source, amount=amt,
                                 loan=c.loan, price=c.price, sale=c.sale, if_short=c.if_short,
                                 to_owner=c.to_owner, out_of_surplus=c.out_of_surplus, pairs=c.pairs,
                                 on_paid=c.on_paid, first=c.first, of_firms=kept_arr)
            elif isinstance(c, Exchange) and c.of_firms is not None:
                of_arr = np.broadcast_to(np.asarray(c.of_firms, dtype=float), count)
                if (of_arr[closing] > 0).any():
                    kept_arr = np.where(closing, 0.0, of_arr)
                    raw_sum, kept_sum = float(of_arr.sum()), float(kept_arr.sum())
                    if kept_sum <= 0 or raw_sum <= 0:
                        continue
                    ratio = kept_sum / raw_sum
                    payer = c.payer if isinstance(c.payer, str) else np.broadcast_to(np.asarray(c.payer, dtype=float), count) * ratio
                    receiver = c.receiver if isinstance(c.receiver, str) else np.where(closing, 0.0, np.broadcast_to(np.asarray(c.receiver, dtype=float), count))
                    val = None if c.value is None else float(c.value) * ratio
                    c = Exchange(c.label, payer=payer, receiver=receiver, source=c.source, value=val, of_firms=kept_arr)
            elif isinstance(c, Publish) and c.key == "firms_bought":
                record = np.asarray(c.value, dtype=np.int64)
                if record.size:
                    keep = ~(closing[record[0]] | closing[record[1]])
                    c = Publish(c.key, record[:, keep], c.source)
            out.append(c)
        if spinoff_sources:
            fixed = []
            for c in out:
                if isinstance(c, Scale) and c.source in spinoff_sources and np.ndim(c.factor):
                    f = np.broadcast_to(np.asarray(c.factor, dtype=float), count)
                    if ((f[closing] > 0.0) & (f[closing] < 1.0)).any():
                        c = Scale(c.term, np.where(closing, 1.0, f), c.source)
                fixed.append(c)
            out = fixed
        total_n = float(n.sum())
        for key, delta in (("merger_volume", left_out / total_n if left_out > 0 and total_n > 0 else 0.0),
                           ("second_money_inward", in_lost),
                           ("second_money_outward", out_lost),
                           ("barrier_sales", barrier_lost / total_n if barrier_lost > 0 and total_n > 0 else 0.0),
                           ("antitrust_breakup_employees", antitrust_lost / total_n if antitrust_lost > 0 and total_n > 0 else 0.0)):
            if delta > 0:
                pubs = [c for c in out if isinstance(c, Publish) and c.key == key]
                if pubs:
                    after = max(0.0, float(pubs[-1].value) - delta)
                    out = [Publish(c.key, after, c.source) if c is pubs[-1] else c for c in out]
        return out

    def _merger_sales(self, changes, K):
        """The year's mergers as sales. Each buyer pays the owners of each of its targets the target's capitalization at
        the start of the year, `K`, times 1 + the merger's premium. A party that holds part of a target, such as a fund,
        is given shares in the buyer for its part: its holding passes into the merged firm. The target's own owners are
        paid the merger's cash part in money, as far as the buyer can pay it without borrowing (Ledger.set_cash_rule),
        and the rest in the buyer's shares. Returns the transfers and the exchanges."""
        L = self.L
        count = len(L)
        transfers, exchanges = [], []
        merges = [c for c in changes if isinstance(c, Merge) and np.asarray(c.targets).size]
        if not merges:
            return transfers, exchanges
        avail = np.full(count, np.inf) if L.cash_rule is None else np.maximum(np.asarray(L.cash_rule(L), dtype=float), 0.0)
        held = stakes(L)
        total = sum((parts for _, parts in held), np.zeros(count))
        scale = np.where(total > 1.0, 1.0 / np.where(total > 1.0, total, 1.0), 1.0)
        direct = np.maximum(1.0 - total * scale, 0.0)
        label = "firms bought in mergers"
        for c in sorted(merges, key=lambda c: c.source):
            b, t = np.asarray(c.buyers, dtype=int), np.asarray(c.targets, dtype=int)
            price = K[t] * (1.0 + c.premium)
            wanted = np.zeros(count)
            np.add.at(wanted, b, price * direct[t] * (1.0 - c.stock))
            cash = np.minimum(wanted, avail)
            avail = avail - cash
            part = np.where(wanted > 0, cash / np.where(wanted > 0, wanted, 1.0), 0.0)   # each buyer's part paid in cash
            cash_t = price * direct[t] * (1.0 - c.stock) * part[b]
            shares_t = price * direct[t] - cash_t
            if cash_t.sum() > 0:
                asked = np.zeros(count)
                np.add.at(asked, b, cash_t)
                transfers.append(Transfer(label, payer=asked, receiver=OWNERS, source=c.source, amount=None, sale=True))
            if shares_t.sum() > 0:
                given = np.zeros(count)
                np.add.at(given, b, shares_t)
                exchanges.append(Exchange(label, payer=given, receiver=OWNERS, source=c.source))
            for party, parts in held:
                stake_t = price * parts[t] * scale[t]
                if stake_t.sum() > 0:
                    given = np.zeros(count)
                    np.add.at(given, b, stake_t)
                    exchanges.append(Exchange(label, payer=given, receiver=party, source=c.source))
        return transfers, exchanges

    def _settle_exchanges(self, exchanges, closing, add=False):
        """Record the year's exchanges of ownership, with both sides, and what each firm gave in its own shares less what it
        received (PAID_IN_SHARES). No money moves. A firm that closes in the year gives and receives nothing."""
        L = self.L
        count = len(L)
        given_by_firm = np.zeros(count)
        rows = []
        for e in exchanges:
            for side in ([] if not isinstance(e.payer, str) else [e.payer]) + ([] if not isinstance(e.receiver, str) else [e.receiver]):
                if side not in L.parties:
                    raise LedgerError(f"module '{e.source}' named '{side}' in the exchange '{e.label}', and no such party exists")
            if isinstance(e.payer, str):
                if e.value is None or not np.isfinite(e.value) or e.value < 0:
                    raise LedgerError(f"the exchange '{e.label}' of module '{e.source}' has a party as payer and no worth")
                value = float(e.value)
            else:
                give = np.where(closing, 0.0, np.broadcast_to(np.asarray(e.payer, dtype=float), count))
                if not np.all(np.isfinite(give)) or (give < 0).any():
                    raise LedgerError(f"the exchange '{e.label}' of module '{e.source}' gives shares worth below nothing")
                given_by_firm += give
                value = float(give.sum())
            if not isinstance(e.receiver, str):
                raw_parts = np.broadcast_to(np.asarray(e.receiver, dtype=float), count)
                if not np.all(np.isfinite(raw_parts)) or (raw_parts < 0).any() or (value > 0 and raw_parts.sum() <= 0):
                    raise LedgerError(f"the exchange '{e.label}' of module '{e.source}' names no firm to receive it")
                parts = np.where(closing, 0.0, raw_parts)
                if parts.sum() <= 0:                # no firm is left to receive it, so nobody gives or receives it
                    if not isinstance(e.payer, str):
                        given_by_firm -= give
                    value = 0.0
                elif isinstance(e.payer, str) and raw_parts.sum() > 0 and not np.array_equal(parts, raw_parts):
                    value = value * (float(parts.sum()) / float(raw_parts.sum()))
                if value > 0:
                    given_by_firm -= parts * (value / parts.sum())
            rows.append({"label": e.label, "source": e.source,
                         "payer": e.payer if isinstance(e.payer, str) else "firms",
                         "receiver": e.receiver if isinstance(e.receiver, str) else "firms", "value": value})
        if PAID_IN_SHARES not in L.extra and rows:
            L.add_attribute(PAID_IN_SHARES, 0.0, 0.0, adds=True, owner="core")
        if PAID_IN_SHARES in L.extra:
            L.extra[PAID_IN_SHARES] = L.extra[PAID_IN_SHARES] + given_by_firm if add else given_by_firm
        return rows

    def _merge(self, c, remove):
        """Buyers absorb targets. Employees, earnings and expected earnings add, so totals are kept.
        Each income component adds, and so does each cost component, so the value of what the two
        firms sell is kept as well. With `merge_by_base` on, each multiplying markup component other
        than the base is weighted by employees times base, each overlap-group component is weighted by
        earnings from the markup, and the buyer's base markup stays between the merged firms' bases
        while keeping total markup earnings unchanged."""
        L = self.L
        b, t = np.asarray(c.buyers), np.asarray(c.targets)
        if t.size == 0:
            return
        nrr, wage = L.shared["nrr"], L.shared["wage"]
        K = L.cap()
        EC = L.n * L.expected_epe() if L.allow_losses else L.earnings()
        EH = EC * L.h
        ME = L.markup_earnings()
        ub = np.unique(b)

        def summed(part):
            total = part.copy()
            np.add.at(total, b, part[t])
            return total

        K_sum, EC_sum, EH_sum, n_sum, ME_sum = (summed(x) for x in (K, EC, EH, L.n, ME))
        if L.merge_by_base:
            b_pre = L.components[BASE]
            b_low, b_high = b_pre.copy(), b_pre.copy()
            np.minimum.at(b_low, b, b_pre[t])
            np.maximum.at(b_high, b, b_pre[t])
            NB = np.maximum(L.n * b_pre, 1e-300)
            NB_sum = summed(NB)
            for name in sorted(L.components):
                info = L.info[name]
                if name == BASE:
                    continue
                if info.kind == "markup":
                    weight, total = (NB, NB_sum) if info.group is None else (ME, ME_sum)
                else:
                    weight, total = (L.n, n_sum)
                L.components[name][ub] = summed(weight * L.components[name])[ub] / total[ub]
        else:
            for name in sorted(L.components):
                info = L.info[name]
                if name == BASE:
                    continue
                weight, total = (ME, ME_sum) if info.kind == "markup" else (L.n, n_sum)
                L.components[name][ub] = summed(weight * L.components[name])[ub] / total[ub]
        for name in sorted(L.extra_adds):                   # a debt, for example: the buyer takes on its targets'
            L.extra[name][ub] = summed(L.extra[name])[ub]
        for name in sorted(L.extra_max):                    # a patent's remaining term: the buyer keeps the longer one
            np.maximum.at(L.extra[name], b, L.extra[name][t])
        for name in sorted(L.extra_by_n):                   # share of employees under a patent: weighted by employees
            L.extra[name][ub] = summed(L.n * L.extra[name])[ub] / np.maximum(n_sum[ub], 1e-300)
        L.n[ub] = n_sum[ub]
        L.components[BASE][ub] = 1.0
        rest = L.markup()[ub]                               # the buyer's markup apart from its base
        b_raw = ME_sum[ub] / (wage * n_sum[ub]) / rest
        if L.merge_by_base:
            b_new = np.clip(b_raw, b_low[ub], b_high[ub])
            L.components[BASE][ub] = b_new
            need = b_new != b_raw
            if need.any():
                ub_n = ub[need]
                q = b_raw[need] / b_new[need]
                stack_others = sorted(nm for nm, info in L.info.items()
                                      if info.kind == "markup" and info.group is None and nm != BASE)
                if stack_others:
                    # Target product of BASE and stack_others is target_m / group_mult, avoiding subnormal products.
                    saved_stack = {nm: L.components[nm][ub_n].copy() for nm in stack_others}
                    L.components[BASE][ub_n] = 1.0
                    for nm in stack_others:
                        L.components[nm][ub_n] = 1.0
                    group_mult = L.markup()[ub_n]
                    L.components[BASE][ub_n] = b_new[need]
                    for nm in stack_others:
                        L.components[nm][ub_n] = saved_stack[nm]
                    stack_target = ME_sum[ub_n] / (wage * n_sum[ub_n]) / group_mult
                    if len(stack_others) > 1:
                        log_q = np.log(q)
                        X = np.abs(np.log(np.stack([L.components[nm][ub_n] for nm in stack_others])))
                        x_sum = X.sum(axis=0)
                        has_x = x_sum > 1e-12
                        shares = np.where(has_x, X / np.where(has_x, x_sum, 1.0), 1.0 / len(stack_others))
                        for idx, nm in enumerate(stack_others[:-1]):
                            L.components[nm][ub_n] *= np.exp(shares[idx] * log_q)
                    last_nm = stack_others[-1]
                    prod_ex = b_new[need].copy()
                    for nm in stack_others[:-1]:
                        prod_ex = prod_ex * L.components[nm][ub_n]
                    normal_range = np.isfinite(prod_ex) & (prod_ex > 1e-290) & (prod_ex < 1e290)
                    if normal_range.all():
                        L.components[last_nm][ub_n] = stack_target / prod_ex
                    else:
                        log_others = np.log(b_new[need])
                        for nm in stack_others[:-1]:
                            log_others = log_others + np.log(L.components[nm][ub_n])
                        log_fb = np.exp(np.log(stack_target) - log_others)
                        L.components[last_nm][ub_n] = np.where(normal_range, stack_target / np.where(normal_range, prod_ex, 1.0), log_fb)
                else:
                    # Only overlap-group components exist alongside BASE: scale premiums/discounts from 1 where possible.
                    grp_names = [nm for nm, info in L.info.items() if info.kind == "markup" and info.group is not None]
                    if grp_names and all(L.overlap.get(L.info[nm].group, 0.0) == 0.0 for nm in grp_names):
                        for pos, qi in zip(ub_n, q):
                            if qi > 1.0:
                                ups = [nm for nm in grp_names if L.components[nm][pos] > 1.0]
                                if ups:
                                    top_u = max(L.components[nm][pos] for nm in ups)
                                    scale_u = (top_u * qi - 1.0) / (top_u - 1.0)
                                    for nm in ups:
                                        L.components[nm][pos] = 1.0 + (L.components[nm][pos] - 1.0) * scale_u
                                else:
                                    L.components[grp_names[0]][pos] *= qi
                            else:
                                L.components[grp_names[0]][pos] *= qi
                    L.components[BASE][ub_n] = 1.0
                    rest_adj = L.markup()[ub_n]
                    L.components[BASE][ub_n] = ME_sum[ub_n] / (wage * n_sum[ub_n]) / rest_adj
        else:
            L.components[BASE][ub] = b_raw
        if L.has_income():
            L.e[ub] = (wage * L.markup() + L.other_income())[ub]
        else:
            L.e[ub] = wage * L.markup()[ub]
        L.p[ub] = (L.unit_cost() + wage * L.markup())[ub]
        ec_after = L.n[ub] * L.expected_epe()[ub] if L.allow_losses else EC_sum[ub]
        L.h[ub] = EH_sum[ub] / ec_after
        L.d[ub] = np.maximum(EH_sum[ub] / (nrr * K_sum[ub]) * c.risk_factor, 1.0)
        remove[t] = True

    def _found(self, c, parent=None, ind_defaults=None):
        """Add new firms. Each component takes the value the Found change gives, its industry average
        when marked `industry_default`, or its default. A component that records transfers starts at 0:
        the core sets it from the next year's transfers. The base markup takes the average of the
        industry entered, weighted by employees, unless the change gives earnings per employee; it is
        then set to produce exactly those earnings."""
        L = self.L
        k = len(c.employees)
        given = c.components or {}
        ind = np.asarray(c.industry, dtype=int)
        new = {}
        for name, info in L.info.items():
            if info.settled:            # a new firm took no part in the year's transfers, whatever the change gives
                new[name] = np.zeros(k)
            elif name in given:
                new[name] = np.broadcast_to(np.asarray(given[name], dtype=float), k).copy()
            elif info.industry_default:
                if ind_defaults is not None and name in ind_defaults:
                    new[name] = ind_defaults[name][ind].copy()
                else:
                    n_j = np.bincount(L.ind, L.n, L.sector_of.size)
                    c_j = np.bincount(L.ind, L.n * L.components[name], L.sector_of.size)
                    overall = float((L.n * L.components[name]).sum() / L.n.sum()) if L.n.sum() > 0 else info.default
                    n_ind = n_j[ind]
                    new[name] = np.where(n_ind > 0, c_j[ind] / np.where(n_ind > 0, n_ind, 1.0), overall)
            elif name != BASE:
                new[name] = np.full(k, info.default)
        if BASE not in new:
            if c.epe is None:
                n_j = np.bincount(L.ind, L.n, L.sector_of.size)
                b_j = np.bincount(L.ind, L.n * L.components[BASE], L.sector_of.size)
                overall = (L.n * L.components[BASE]).sum() / L.n.sum() if L.n.sum() > 0 else 1.0
                n_ind = n_j[ind]
                new[BASE] = np.where(n_ind > 0, b_j[ind] / np.where(n_ind > 0, n_ind, 1.0), overall)
            else:
                new[BASE] = np.ones(k)
        old_size = len(L)
        L.n = np.concatenate([L.n, c.employees])
        L.h = np.concatenate([L.h, c.hype]); L.d = np.concatenate([L.d, c.risk])
        L.ind = np.concatenate([L.ind, ind])
        for name in L.components:
            L.components[name] = np.concatenate([L.components[name], new[name]])
        for name in L.extra:
            g = (c.extra or {}).get(name)
            add = np.full(k, L.extra_default[name]) if g is None else np.asarray(g)
            L.extra[name] = np.concatenate([L.extra[name], add])
        fresh = np.arange(old_size, old_size + k)
        from industries import ARMS
        if ARMS in L.extra:
            unset = fresh[L.extra[ARMS][fresh] < 0]
            if unset.size:
                if L.industries is not None:
                    rng_a = self._arms_streams.get(c.source)
                    if rng_a is None:
                        rng_a = np.random.default_rng([self.seed, zlib.crc32((c.source + ":arms").encode())])
                        self._arms_streams[c.source] = rng_a
                    L.extra[ARMS][unset] = (rng_a.random(unset.size) < L.industries.arms_share[L.ind[unset]]).astype(float)
                else:
                    L.extra[ARMS][unset] = 0.0
        if parent is not None and c.split:
            # the new firm takes its part of each named attribute of the firm it was part of
            alive = parent >= 0
            part = np.where(alive, np.asarray(c.part, dtype=float), 0.0)
            whole = np.zeros(old_size)
            np.add.at(whole, parent[alive], part[alive])
            for name in c.split:
                values = L.extra[name]
                values[fresh] = np.where(alive, values[np.maximum(parent, 0)] * part, 0.0)
                values[:old_size] = values[:old_size] * (1.0 - whole)
        if c.epe is not None and BASE not in given:
            other = L.other_income()[fresh] if L.has_income() else 0.0
            rest = L.markup()[fresh]                        # with the base at 1
            L.components[BASE][fresh] = (np.asarray(c.epe, dtype=float) - other) / (L.shared["wage"] * rest)
        L.refresh()

    def run(self, steps):
        for _ in range(steps):
            self.step()
        return self.history
