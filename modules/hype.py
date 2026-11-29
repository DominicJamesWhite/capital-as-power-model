"""Module 19: hype as a lever.

WHAT HYPE IS HERE

The book defines hype as "the ratio of expected future earnings to actual future earnings"
(chapter 11, "Decomposition"). It is "the ex post collective error of capitalists when pricing
the asset", and it "is revealed only once the earnings are reported". Hype is never a
departure from a "true value". This module keeps to that definition.

The earnings in the list of firms at the start of a year are the earnings that have already
arrived. A firm's hype term at that moment is the earnings that owners expect for the coming
year, divided by the earnings that have arrived. The module calls this number the multiple.
A year later the list shows what did arrive. The module then divides what was expected by
what arrived. That ratio is the book's hype for the year just ended, and the module calls it
the revealed hype. Every correction in the rule acts on the revealed hype. No part of the
rule pulls a price toward a value or names a level at which hype turns.

THE TWO GROUPS OF OWNERS

Insiders are the owners who know what is about to happen to the multiple of a firm of
dominant capital (the 100 largest firms), and who can shape it. Outsiders are all other
owners. The module does not count how much of each firm the insiders usually hold. It counts
only how far they move from that: the part of a firm they have bought from outsiders beyond
their usual part, or have sold to outsiders. A sale can go beyond what they hold, which is a
short sale.

THE RULE IN PLAIN WORDS

  1. Revealed error. For each firm the module remembers the earnings per employee of a year
     ago. A firm's revealed hype is last year's multiple, times the earnings per employee of
     a year ago, divided by the earnings per employee now. The revealed hype of the whole
     economy is the same ratio for all firms taken together.
  2. Forecasters follow each other. Each year all forecasters revise all multiples by one
     common amount. That amount removes a fixed part of the error that the arrived earnings
     revealed for all firms together. The forecasters correct only part of the error, and a
     year late.
  3. Each firm. The module also corrects a single firm's multiple, more slowly, for the
     amount by which its own revealed error differs from the common one.
  4. Mergers. The firms of dominant capital receive an upward push in proportion to the
     employees that dominant capital bought in the year before, measured against its own
     employees. The push ends when the buying ends.
  5. Insiders trade. Insiders know the reported earnings, the habits of the forecasters and
     the mergers under way. So they know the change that parts 2, 3 and 4 are about to bring
     to the multiple of each firm of dominant capital. They buy a firm in proportion to the
     rise that is coming and sell it in proportion to the fall that is coming. Their
     position in a firm cannot exceed a fixed part of the firm in either direction. They
     close their position in a firm that has dropped out of dominant capital.
     Every trade is paid for in the year, at the firm's worth at the start of the year.
     Insiders are a party that holds money. They pay outsiders for the shares they buy, and
     outsiders pay them for the shares they sell. The core books one payment a year, the
     difference, as a sale. Insiders pay out of the money they hold: when they hold too
     little, their purchases are cut in the same proportion, and the rest waits. Outsiders
     are the owners of firms as a class, who pay out of the money they have.
  6. Insiders push. Insiders talk up the firms in which they hold more than their usual
     part, and talk down the firms that they have sold short. The yearly push on a firm's
     multiple is in proportion to their position in it and to the cohesion of dominant
     capital, which measures how far its members can act together.
  7. Hype feeds mergers. The module publishes the hype of dominant capital divided by the
     hype of all firms. The merger module multiplies the amount each buyer seeks by this
     number. This is the only change to another module, and the number is 1 when this module
     is off.
  8. What insiders gain. The year's change in a firm's multiple changes its capitalization.
     The module splits that change in two.
       - The change that parts 2, 3 and 4 bring is the one insiders knew of when they
         traded. Their position times this change passes from outsiders to insiders.
         Outsiders hold the other side of every position, so it is what they lose against
         a year in which nobody traded and nobody talked. It is negative when insiders hold
         a position against the change, as they do while they close a position slowly.
       - The change that the insiders' talk in part 6 brings is paid by nobody. It raises or
         lowers the capitalization of the firm for every holder, in proportion to what each
         holds. A short position counts as a negative holding. The insiders' part of it is
         their position times this change.
     The module divides each year's sums by the capitalization of all firms. It publishes
     the part that passed, its running sum, the change that the talk brought to all firms,
     and the running sum of the insiders' part of that change. What insiders have gained by
     selling dearer than they bought is the money they hold, which the module also publishes.
  9. With the owners module on. The owners module keeps, for every firm, the part that the
     firm's own large owners hold directly. Funds hold the rest. This module treats the
     direct owners of dominant capital as the insiders and the funds as the outsiders.
     Each purchase or sale in part 5 moves the same part of the firm between direct owners
     and the funds. The money follows the shares that move: insiders pay the funds for what
     direct holdings gain, and the funds pay insiders for what they lose. The funds pay out of
     the money they hold that found no shares (owners module); when they hold too little, the
     sales are cut in the same proportion and the rest waits, as insiders' purchases do. The
     gains of part 8 move no shares: a gain on shares that direct owners
     hold shows already in the worth of those shares. Direct holdings cannot go above the
     whole firm or below the controlling block of the owners module. A purchase or sale that
     these limits hold back waits, and shows in a later year when there is room for it. The
     module keeps, on each firm, the part of the insiders' position that it has moved into
     direct holdings. This record is nearly exact. In a year when the owners module also
     changes a firm's direct holdings, the core multiplies the two modules' factors. So the
     shares that this module moves are its own change times the owners module's factor,
     which with the default settings is never below 0.95. The record counts its own change
     alone. The difference builds up from year to year.

HOW A SWING REVERSES

No part of the rule tells hype when to turn. When the multiples of dominant capital rise,
the reported earnings a year later fall short of what was expected. Parts 2 and 3 then pull
the multiples down. The pull grows with the error, so at some point the fall that is coming
outweighs the rise that is coming. From that year the insiders in part 5 sell. Their push in
part 6 weakens as they sell and turns downward when they are short. When the multiples have
fallen below what the arriving earnings support, parts 2 to 6 work in the other direction
and insiders buy again.

WHAT THE MODULE PUBLISHES

  hype_average           the multiple of all firms taken together
  hype_dominant          the multiple of dominant capital
  hype_revealed          the book's hype for the year just ended, all firms together
  hype_insiders          the insiders' position in dominant capital as a part of the largest
                         position they may hold (+1 fully bought, -1 fully sold short)
  merger_hype            the number that the merger module reads (part 7)
  hype_passed_year       the part of all capitalization that passed from outsiders to
                         insiders in the year, through trades on the known change
                         (negative when insiders lost)
  hype_passed            the running sum of hype_passed_year
  hype_passed_dominant   the same running sum, with each year's gain divided by the
                         capitalization of dominant capital alone
  hype_talk_year         the change in all capitalization that the insiders' talk brought in
                         the year, as a part of all capitalization; nobody paid it
  hype_talk_insiders     the running sum of the insiders' part of that change, as a part of
                         all capitalization
  hype_insiders_money    the money insiders hold, as a part of all capitalization
  hype_shift             with the owners module on, the running sum of the yearly parts of
                         all capitalization that the trades of part 9 moved from the funds
                         to direct owners, at each year's prices (below 0 when direct owners
                         sold the funds more than they bought); 0 otherwise

The module changes the hype term of firms through Scale. It keeps three numbers of its own on
each firm: last year's earnings per employee, the insiders' position, and the part of that
position that shows in direct holdings. With the owners module on, it also scales that
module's number "held_directly".

THE LINKS TO SYSTEMIC FEAR

The module reads L.accounts.get("systemic_fear", 0.0). The eruptions module supplies that
number. It is 0, and has no effect, when that module is off. When it is above 0, every
upward push in parts 4 and 6 is multiplied by 1 minus the number. This is based on Bichler
and Nitzan, "A CasP Model of the Stock Market" (2016): when "the level of hype" is "already
high", "increasing it further ... becomes harder and harder". The form of the link is a rule
made for this model.

The module also reads L.accounts.get("power_fear", 0.0), which the module on the power index
and systemic fear supplies. Every change that this module makes to hype in a year is
multiplied by 1 minus that number. It is 0, and has no effect, when that module is off.

WHAT IT IS BASED ON

  - Chapter 11, "Decomposition": the definition quoted above, and "When they are excessively
    optimistic, the hype factor is greater than 1. When they are exceedingly pessimistic,
    hype is less than 1."
  - Chapter 11, "Movers and shakers of hype". Expectations "eventually converge to actual
    earnings", so the hype coefficient "tends to revert to a long-term mean value of 1".
    Parts 2 and 3 are that convergence. If the movements of hype are large and patterned,
    "this situation would open the door for 'insiders' to practically print their own money
    and therefore to try to manipulate hype to that end". The insider "knows something about
    future earnings that other capitalists do not"; examples are "a KKR partner who is
    secretly orchestrating a big leveraged buyout" and a financier "discretely informed of an
    imminent Fed-financed bailout". This knowledge "allows them to buy assets for which
    earning expectations fall short of 'true' earnings - and wait". Part 5 is based on this.
    The active insider "knows not only how to identify hype, but also how to shape its
    trajectory", and "tends to operate not individually, but in loosely organized pacts of
    capitalists, public officials, pundits and assorted 'opinion makers'". "The active
    insiders in the scheme leveraged their positions - and then stirred the capitalist
    imagination and frothed the hype to amplify their gains many times over." Part 6 is
    based on this: the position comes first and the push follows it. On gains and on the
    reversal: "By definition, a rise in hype inflates the fortunes of outsiders who
    unknowingly happened to ride the bandwagon." So the part of a rise that insiders' talk
    brings goes to every holder, and part 8 does not count it as taken from outsiders. The
    passive insider knows "something about future earnings that other capitalists do not",
    and this "gives insiders a better sense of whether the asset in question is under- or
    over-hyped". The histories of such episodes "will tell you how huge fortunes have been
    made and many more lost". "Since hype is a cyclical process, its
    reversion works both ways. And so, as the upswing builds momentum and hype becomes
    excessive, those 'in the know' start selling the market short to those who are not in
    the know. Eventually - and if need be with a little inside push - the market tips. And
    as prices reverse direction, the short-positioned insiders see their fortunes swell as
    fast as the market sinks. Finally, when the market bottoms, the insider starts
    accumulating under-hyped assets so that the process can start anew." Parts 5, 6 and 8
    follow this passage.
  - Chapter 11, "Flocks of experts and the inefficiency of markets": forecast errors "tend to
    be large, persistent and very similar to those of their peers. They do not seem to learn
    from their own mistakes, they act as a herd, and when they do respond to circumstances,
    their adjustment is painfully lethargic." Analysts "pay far more attention to the
    changing sentiment of other analysts than to the changing facts". This is why part 2
    moves all multiples together and only part of the way, and why part 3 is slower than
    part 2.
  - Chapter 11, "Let there be hype": "there is no built-in 'mechanism' to stop the
    insiders". "Since the experts tend to move in a flock, it is enough to influence or
    co-opt those who lead (the mean estimate) in order to shift the entire pack". "A dollar
    invested in changing earning expectations could yield a return far greater than a dollar
    spent on increasing the earnings themselves."
  - Appendix to chapter 11, Figure 11.2. The estimates of strategists "are usually set at the
    beginning of the year as some positive multiple of current earnings". The strategists
    "underestimate earning when they are rising" and "overestimate them when they are stable
    or falling". The module takes from the appendix only the idea of a multiple of current
    earnings. The direction of the errors is not a setting. It follows from parts 1 and 2,
    because a multiple set before earnings rise turns out too low. The appendix also reports
    readings from 1.43 to 0.74, a mean of 1.02, an average multiple of 1.08 and a cycle of
    "four to five years". These describe one index of 500 firms between 1988 and 2006. The
    module uses none of them as a setting.
  - Chapter 12, on goodwill: what makes the capitalization of a merged firm "greater than
    the sum of its parts is the additional social power generated by the merger: the power
    to increase differential earnings, raise differential hype and reduce differential
    uncertainty". Chapter 15, "Differential advantage": "mergers often generate differential
    hype that owners can leverage to their own advantage". Part 4 is based on these.
  - Chapter 17: "'high-technology' was firing up both investor's hype and the stock market,
    giving mergers and acquisition repeated shots of adrenalin". Nitzan and Bichler,
    "Dominant Capital and the New Wars" (2004): "Corporate takeover thrives on investors'
    hype and an open takeover pool". Part 7 is based on these.
  - Chapter 12, "The absentee ownership of power": owners through funds "merely buy and sell
    shares of these assets and collect the flow of dividends. Often, their diversification is
    so extensive that they don't know exactly what they own." This is why part 9 treats the
    funds as the outsiders.

RULES MADE FOR THIS MODEL

The literature gives the definition of hype, the direction of every effect and the order of
the insiders' moves. It gives no rule and no rate. So every number in the rule is this
model's own choice, and none comes from a figure in the literature:
  - forecasters remove 50 per cent of the common revealed error each year
  - the module removes 20 per cent of a firm's own further error each year
  - the push from mergers is half of the employees bought, as a part of dominant capital's
    own employees
  - insiders buy 1 per cent of a firm for each per cent of rise that is coming
  - their position is at most 10 per cent of a firm in either direction
  - their yearly push at the largest position equals the cohesion of dominant capital
  - buyers seek 1 per cent more for each per cent of differential hype
  - with the owners module on, direct holdings cannot fall below 10 per cent, which is the
    controlling block of that module
The forms are this model's own choices as well:
  - Insiders know the coming change exactly. The book says only that they know more than
    others.
  - Their push is tied to cohesion.
  - Insiders trade only the firms of dominant capital.
  - Part 7 uses differential hype. A buyer pays with firms that are dear against what it
    buys, and the passages speak of hype in general.
  - Forecasters forecast earnings per employee, so they foresee the employees a firm gains
    by merger.
  - Part 8 counts only the gains that come from changes in hype.
  - Part 8 measures what passes against a year in which insiders neither traded nor talked.
  - In part 9, as in the owners module, a buyer's pattern of ownership covers the whole
    merged firm, and so does the insiders' position.
  - Trades are paid at the worth of the shares at the start of the year, with no premium.
  - In part 9 the module's record of what it has moved into direct holdings counts its own
    change, not that change times the owners module's factor of the same year.

WHAT IS MISSING

  - The insiders are one group, and the module does not say which owners belong to it.
  - Outsiders are one group, so the module cannot say which of them lose.
  - The owners module does not learn of the trades in part 9 when it works out the mix of
    the funds. The funds pay and receive for them in proportion to the money each holds and
    to its part of fund holdings.
  - Insiders hold the money they gain and never spend it.
  - The correction in part 2 comes one year after the error, because a module sees only the
    list of firms at the start of a year.
  - The level of the average multiple has no effect on any other module. Only the
    differential part of hype and the insiders' gains have effects.

WHAT THE RULE LEAVES OUT ON PURPOSE

  - A level of hype at which the insiders' push turns round. The hype of dominant capital at
    1.43 times the average is only the largest reading of one index in one sample, so the
    module does not use it as a turning level.
  - A swing of fixed length in the forecasters' revisions. The appendix reports "four to
    five years" as the cycle it saw in the errors of strategists for one index. That is an
    outcome, so it cannot be a setting.
  - A measure of systemic fear of its own. The 2 standard deviations in the 2016 paper
    belong to the share price index divided by the wage rate. The module on the power index
    and systemic fear measures that.
"""
import numpy as np
from core import Scale, SetAttribute, Publish, Transfer, dominant_positions, OWNERS

SEEN = "hype_epe_seen"        # earnings per employee of each firm a year ago; negative means "none yet"
BOOK = "hype_insider_book"    # one plus the part of a firm that insiders hold beyond their usual part (below one: sold, or sold short)
OWNED = "held_directly"       # the number the owners module keeps on each firm, used only when that module is on
SHOWN = "hype_shown"          # with the owners module on: the part of the insiders' position that shows in direct holdings
INSIDERS = "insiders"         # a party that holds money: the insiders of part 5
FUNDS = ("funds fed from wages", "funds fed from earnings")   # the owners module's two kinds of fund, the outsiders of part 9


class Hype:
    name = "hype"
    reads = ("merger_volume", "cohesion")
    supplies = ("hype_average", "hype_dominant", "hype_revealed", "hype_insiders", "merger_hype",
                "hype_passed_year", "hype_passed", "hype_passed_dominant", "hype_talk_year", "hype_talk_insiders",
                "hype_shift", "hype_insiders_money")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "hype_average": ("Average hype", "times", "Expected earnings divided by earnings, for all firms."),
        "hype_dominant": ("Hype of the top 100", "times", "Expected earnings divided by earnings, for the top 100."),
        "hype_revealed": ("Hype revealed", "times", ""),
        "hype_insiders": ("Position of insiders", "number", ""),
        "merger_hype": ("Buying push from hype", "times", "Multiplies what the top 100 seek to buy when their firms are hyped above the rest."),
        "hype_passed_year": ("Capitalization passed to insiders", "rate", "Part of all capitalization that passed from outsiders to insiders in the year, through trades on the change insiders knew of."),
        "hype_passed": ("Capitalization passed to insiders, total", "share", "Running sum of the yearly parts."),
        'hype_passed_dominant': ('Capitalization passed to insiders, against the top 100', 'share', "Running sum, with each year measured against the top 100's capitalization."),
        "hype_talk_year": ("Capitalization added by insiders' talk", "rate", "Change in all capitalization that insiders' talk brought in the year. Every holder shares it and nobody pays it."),
        "hype_talk_insiders": ("Insiders' part of what their talk added, total", "share", "Running sum of the insiders' part of the change their talk brought, against all capitalization."),
        "hype_shift": ("Moved into direct holdings", "share", "With the owners module on, running sum of the yearly parts of capitalization moved into direct holdings by the insiders' trades."),
        "hype_insiders_money": ("Money held by insiders", "share", "Money that insiders hold from their trades, as a part of all capitalization."),
    }

    def __init__(self, herd=0.5, own=0.2, trade=1.0, bound=0.10, lever=1.0, goodwill=0.5,
                 takeover=1.0, block=0.10, top=100):
        self.herd = herd           # part of the common revealed error that all forecasters remove from every multiple each year (this model's own choice; "painfully lethargic")
        self.own = own             # part of a firm's own revealed error, beyond the common one, that the module removes each year (this model's own choice; forecasters attend to each other more than to the facts)
        self.trade = trade         # part of a firm that insiders buy in a year for each unit by which the logarithm of its revealed hype is below zero, and sell for each unit above (this model's own choice)
        self.bound = bound         # the largest part of a firm that insiders can hold beyond their usual part, or sell short (this model's own choice; it limits positions and leaves hype free)
        self.lever = lever         # yearly push on a firm's multiple when insiders hold their largest position in it and dominant capital acts fully together (this model's own choice)
        self.goodwill = goodwill   # push on the multiples of dominant capital per unit of employees it bought last year, as a part of its own (this model's own choice)
        self.takeover = takeover   # per cent change in what buyers seek for each per cent by which the hype of dominant capital exceeds the hype of all firms (this model's own choice)
        self.block = block         # with the owners module on: the part of a firm that direct owners never sell; the same 10 per cent as in that module
        self.top = top
        self.passed = 0.0          # running sum of the yearly parts of all capitalization that passed from outsiders to insiders
        self.passed_dominant = 0.0  # the same, with each year measured against the capitalization of dominant capital
        self.talk_insiders = 0.0   # running sum of the insiders' part of the change in capitalization that their talk brought
        self.shift = 0.0           # with the owners module on: running sum of the yearly parts of all capitalization moved into direct holdings

    def start(self, L):
        L.add_attribute(SEEN, -1.0, -1.0)
        L.add_attribute(BOOK, 1.0, 1.0)
        L.add_attribute(SHOWN, 0.0, 0.0, owner=self.name)
        L.add_party(INSIDERS, holds=True)
        return {"hype_insiders_money": 0.0, "hype_average": 1.0, "hype_dominant": 1.0, "hype_revealed": 1.0, "hype_insiders": 0.0,
                "merger_hype": 1.0, "hype_passed_year": 0.0, "hype_passed": 0.0,
                "hype_passed_dominant": 0.0, "hype_talk_year": 0.0, "hype_talk_insiders": 0.0, "hype_shift": 0.0}

    def pay(self, net, outsiders, weights):
        """The year's one payment for the insiders' trades: insiders pay the outsiders `net` when it is above 0, and
        the outsiders pay insiders when it is below. Several outsiders share it by `weights`."""
        if abs(net) <= 0 or weights.sum() <= 0:
            return []
        weights = weights / weights.sum()
        out = []
        for party, w in zip(outsiders, weights):
            if w <= 0:
                continue
            if net > 0:
                out.append(Transfer("shares bought by insiders", payer=INSIDERS, receiver=party, source=self.name,
                                    amount=float(net * w), sale=True))
            else:
                out.append(Transfer("shares sold by insiders", payer=party, receiver=INSIDERS, source=self.name,
                                    amount=float(-net * w), sale=True))
        return out

    def propose(self, L, rng):
        A = L.accounts
        E, h, e, n, seen = L.earnings(), L.h, L.e, L.n, L.extra[SEEN]
        held = L.extra[BOOK] - 1.0
        K = L.cap()
        top = dominant_positions(L, self.top)
        dominant = np.zeros(len(L), dtype=bool)
        dominant[top] = True

        # part 1: what was expected a year ago over what arrived
        known = seen > 0
        revealed = np.where(known, h * np.where(known, seen, 1.0) / e, 1.0)
        herd_revealed = float((E * revealed).sum() / E.sum())
        err, herd_err = np.log(revealed), np.log(herd_revealed)

        # part 2: forecasters remove part of the common error; part 3: and, more slowly, part of each firm's own
        change = -self.herd * herd_err - self.own * (err - herd_err)

        # part 4: mergers of the year before raise the multiples of dominant capital
        # (systemic fear from the eruptions module weakens upward pushes; 0, no effect, when that module is off)
        fear = float(np.clip(A.get("systemic_fear", 0.0), 0.0, 1.0))
        merged = self.goodwill * A["merger_volume"] * n.sum() / n[top].sum() * (1 - fear)
        change = change + np.where(dominant, merged, 0.0)
        # (the link to the module on the power index and systemic fear: near the ceiling of the power index, owners hold the
        # multiple of current earnings still, so every change of the year is multiplied by 1 minus "power_fear"; 0, no effect, without that module)
        hold = 1.0 - float(np.clip(A.get("power_fear", 0.0), 0.0, 1.0))
        change = change * hold

        # part 5: insiders know the change that is coming; they buy before a rise and sell before a fall
        position = np.where(dominant, np.clip(held + self.trade * change, -self.bound, self.bound), 0.0)
        bought = position - held
        money = float(L.holds.get(INSIDERS, 0.0))
        with_funds = OWNED in L.extra and all(p in L.holds for p in FUNDS)
        pays = []
        if not with_funds:
            # insiders trade with the owners of firms; they buy no more than their money and what they sell pay for
            buy, sell = float((np.maximum(bought, 0.0) * K).sum()), float((np.maximum(-bought, 0.0) * K).sum())
            if buy - sell > money:
                bought = np.where(bought > 0, bought * (sell + money) / buy, bought)
                position = held + bought
                buy = sell + money
            pays = self.pay(buy - sell, (OWNERS,), np.ones(1))

        # part 6: insiders talk up what they hold and talk down what they have sold short
        push = self.lever * A["cohesion"] * position / self.bound
        push = np.where(push > 0, push * (1 - fear), push) * hold
        foreseen = np.exp(change)           # the change insiders knew of when they traded
        factor = np.exp(change + push)

        # part 8: the trade on the known change passes from outsiders to insiders; the talk adds to (or takes from)
        # every holder's shares, and nobody pays it
        gain = position * K * (foreseen - 1.0)
        talk = K * (factor - foreseen)
        passed_year = float(gain.sum() / K.sum())
        self.passed += passed_year
        self.passed_dominant += float(gain.sum() / K[top].sum())
        talk_year = float(talk.sum() / K.sum())
        self.talk_insiders += float((position * talk).sum() / K.sum())

        hype_dominant = float((E[top] * h[top]).sum() / E[top].sum())
        hype_average = float((E * h).sum() / E.sum())
        changes = [Scale("hype", factor, self.name),
                   Scale(SEEN, e / seen, self.name),                 # remember this year's earnings per employee
                   Scale(BOOK, (1.0 + position) / (1.0 + held), self.name)]

        # part 9: with the owners module on, the trades show in who holds the firms
        if OWNED in L.extra:
            # (a gain on shares held shows in their worth and moves no shares; a purchase that the whole firm, or a sale
            # that the controlling block, holds back shows in a later year, when there is room for it)
            d, shown = L.extra[OWNED], L.extra[SHOWN]
            wanted = d + position - shown
            new = np.where(d > 0, np.minimum(1.0, np.maximum(wanted, np.minimum(d, self.block))), d)
            if with_funds:
                # the money follows the shares that move; each side pays no more than it holds
                moved = (new - d) * K
                buy, sell = float(np.maximum(moved, 0.0).sum()), float(np.maximum(-moved, 0.0).sum())
                held_by_funds = np.array([max(L.holds[p], 0.0) for p in FUNDS])
                if buy - sell > money:
                    new = np.where(moved > 0, d + (new - d) * (sell + money) / buy, new)
                    buy = sell + money
                elif sell - buy > held_by_funds.sum():
                    new = np.where(moved < 0, d + (new - d) * (buy + held_by_funds.sum()) / sell, new)
                    sell = buy + float(held_by_funds.sum())
                wide = float(L.accounts.get("owners_wide", 0.5))
                pays = self.pay(buy - sell, FUNDS, held_by_funds if buy < sell else np.array([wide, 1.0 - wide]))
            self.shift += float(((new - d) * K).sum() / K.sum())
            changes.append(Scale(OWNED, np.where(d > 0, new / np.where(d > 0, d, 1.0), 1.0), self.name))
            changes.append(SetAttribute(SHOWN, shown + new - d, self.name))

        return changes + pays + [
            Publish("hype_insiders_money", money / float(K.sum()), self.name),
            Publish("hype_average", hype_average, self.name),
            Publish("hype_dominant", hype_dominant, self.name),
            Publish("hype_revealed", herd_revealed, self.name),
            Publish("hype_insiders", float((position[top] * K[top]).sum() / (self.bound * K[top].sum())), self.name),
            # part 7: buyers whose firms are hyped above the rest seek more
            Publish("merger_hype", (hype_dominant / hype_average) ** self.takeover, self.name),
            Publish("hype_passed_year", passed_year, self.name),
            Publish("hype_passed", self.passed, self.name),
            Publish("hype_passed_dominant", self.passed_dominant, self.name),
            Publish("hype_talk_year", talk_year, self.name),
            Publish("hype_talk_insiders", self.talk_insiders, self.name),
            Publish("hype_shift", self.shift, self.name)]
