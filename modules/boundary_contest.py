"""Module 14: the contest over a boundary. Module 9 (envelope.py) can run in its place.

THE RULE IN PLAIN WORDS

Dominant capital, the firms that act together, tries to open the boundaries that limit which
firms it can buy. Other forces try to keep them shut. The module moves 2 boundaries: first the one around
each sector, then the one around the country.

The push to open a boundary is the product of 3 numbers, each between 0 and 1. Dominant capital
pushes together with the government agencies it is tied to.

  1. The need: the part of the firms within its reach that dominant capital already holds. Module 9
     calls the same number pressure. The merger module supplies it.
  2. The sway: how far firms acting in concert and the government act as one. The module measures
     it by the part of the government's debt that firms hold, each by its concert (core.concert_of),
     from the debt module. No firm sways the government because of its rank. The sway is
     complete when that part reaches `full_sway`.
  3. The commitment: 1 minus the intensity of stagflation. Stagflation is the book's name for
     inflation that comes with slow growth and high unemployment. While dominant capital gains
     through prices, it does not press for openings that would let rivals take its margins.

The hold against opening is the roadblocks: a number that the resistance module raises as mergers
grow. Popular resistance takes no part, because the population is "impartial to breadth".

The outcome:

  - When the push is larger than the hold, the nearest closed boundary opens, at a speed in
    proportion to the difference.
  - When the hold is larger than the push by more than `close_margin`, the widest open boundary
    closes again.
  - In a year when a boundary opens, every firm of dominant capital loses a little of its markup,
    in proportion to the opening, because the wider field brings new rivals.

WHAT IT IS BASED ON (Capital as Power, 2009, unless another source is named)

  - Chapter 14, Proposition 5: "For amalgamation to run ahead of overall growth, dominant
    capital must successively break its 'envelopes', spreading from the industry, to the
    sector, to the national economy, and ultimately to the world as a whole." The book's
    envelope is a boundary around an industry, a sector or a country. Amalgamation is growth by
    buying other firms.
  - Chapter 15, "Three transformations": dominant capital "is bound to reach its 'envelope',
    namely the boundaries of its own corporate universe with few or no takeover targets to
    speak of". Amalgamation "is restricted by the ability of broader state institutions to
    quickly accommodate the new corporate formations", and "as amalgamation builds up momentum,
    it also generates higher and higher roadblocks, contradictions and counter-forces".
  - The footnote to that sentence: "The 1933 Glass-Steagall Act, for instance, barred US banks
    from making industrial investments", and "similar transformational effects were brought on
    by the post-war dismantling of the Japanese Zaibatsu". The 2001 regimes paper says the Act
    "reversed an earlier diversification trend". This is the reason a boundary can close.
  - Chapter 15, "Breaking the envelope": "amalgamation is simply too important to give up",
    and "to take advantage of this broader pool, dominant capital has to break through its
    original 'envelope'". Mergers "create a strong drive toward 'jurisdictional integration',
    to use Olson's terminology (1982). Yet this very integration pits dominant capital against
    new rivals under new circumstances".
  - The footnote on South Africa: "With capital trapped at home, they gobbled up all available
    companies in their industries before acquiring companies in other sectors and becoming
    conglomerates." This is the reason the inner boundary gives way before the outer one.
  - Chapter 15, "Differential advantage": mergers make the fused entities "increasingly
    intertwined with other larger firms and government bodies, and more involved in setting
    polices and regulations". Chapter 14 defines dominant capital as "the leading
    corporate-government coalitions". Chapter 17 names an alliance of merger firms "backed by
    Third-Way governments", under which "capital controls gave way to deregulation".
  - Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013), reporting Henry Carter
    Adams: "Through concentrated ownership of government bonds, the bondholding class exerts
    control over the government apparatus". This is the reason the module measures the sway by
    dominant capital's part of the government's debt.
  - Chapter 15, "Globalization": "dominant capital is often half-hearted about indiscriminate
    deregulation, particularly when such deregulation allows competitors to undermine its
    differential margins". Chapter 17: "the power processes that support one type of
    differential accumulation tend to undermine the other". These are the reasons for the
    commitment and for the loss of markup when a boundary opens.
  - The footnote that criticises studies which treat deregulation "as external societal
    'shocks' to which business 'responds' with amalgamation". Nothing in this module comes from
    outside the model.

RULES MADE FOR THIS MODEL

The literature says who opens a boundary, why, and what holds it. It gives no rule for the
contest and no rates. The product of 3 numbers, the comparison with roadblocks and every setting
below are this model's own choice. The module does not use Olson's own argument, that a wider
jurisdiction breaks up the coalitions formed inside the narrower ones. The book borrows only his
term. The loss of markup follows the book's sentences.

WHAT IS MISSING

The dismantling of the Zaibatsu and the breaking up of the South African groups were forced
sales. The list of firms does not record which of a firm's employees it bought across which
boundary. So this module cannot make dominant capital sell what a closed boundary forbids. A
closing only stops further buying across the boundary.
"""
import numpy as np
from core import ScaleComponent, Set, Publish, concert_of

COST = "rival cost"    # this module's part of the markup: the markup lost to new rivals when a boundary opens. It multiplies the other parts


class BoundaryContest:
    name = "boundary contest"
    replaces = ("envelope",)      # both move the boundaries around sectors and the country, so only one of them runs
    reads = ("pool_open", "in_concert")
    supplies = ("pressure", "boundary_push", "boundary_hold")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "pressure": ("Pressure on boundaries", "share", "Part of the reach of firms acting in concert that they already hold."),
        "boundary_push": ("Push on boundaries", "index", ""),
        "boundary_hold": ("Hold on boundaries", "index", ""),
    }

    def __init__(self, full_sway=0.25, hold=1.0, speed=0.3, close_margin=0.3, rival_cost=0.10, top=100):
        self.full_sway = full_sway        # the part of the government's debt dominant capital must hold for its sway to be complete
        self.hold = hold                  # how much push one unit of roadblocks holds back
        self.speed = speed                # yearly movement of a boundary per unit by which the push exceeds the hold
        self.close_margin = close_margin  # how far the hold must exceed the push before a boundary closes again
        self.rival_cost = rival_cost      # part of dominant capital's markup lost to new rivals when a boundary opens fully
        self.top = top

    def start(self, L):
        L.add_component(COST, self.name)
        return {"pressure": 0.0, "boundary_push": 0.0, "boundary_hold": 0.0}

    def sway(self, L):
        """How far dominant capital and government agencies act as one, from 0 to 1."""
        A = L.accounts
        debt = A.get("government_debt", 0.0)
        if debt > 0:                                       # dominant capital's part of the government's debt (debt module)
            tie = A.get("government_debt_dominant", 0.0) / debt
        else:                                              # without the debt module: the employees' average concert
            tie = A["in_concert"]
        return float(min(1.0, tie / self.full_sway))

    def propose(self, L, rng):
        A = L.accounts
        need = 1.0 - A["pool_open"]                        # the part of its reach that dominant capital already holds
        commitment = 1.0 - min(1.0, A.get("stagflation_intensity", 0.0))
        push = need * self.sway(L) * commitment
        hold = self.hold * A.get("roadblocks", 0.0)
        hold = hold * (1.0 - A.get("barrier_bargain", 0.0))   # forced sales at home traded for an opening (another module). 0 without it
        net = push - hold
        sector, nation = L.shared.get("perm_sector", 0.0), L.shared.get("perm_nation", 0.0)
        changes = [Publish("pressure", need, self.name),
                   Publish("boundary_push", push, self.name),
                   Publish("boundary_hold", hold, self.name)]
        opened = 0.0
        if net > 0:                                        # the nearest closed boundary gives way first
            if sector < 1.0:
                new = min(1.0, sector + self.speed * net)
                opened = new - sector
                changes.append(Set("perm_sector", new, self.name))
            elif nation < 1.0:
                new = min(1.0, nation + self.speed * net)
                opened = new - nation
                changes.append(Set("perm_nation", new, self.name))
        elif -net > self.close_margin:                     # the hold is larger: the widest open boundary closes first
            back = self.speed * (-net - self.close_margin)
            if nation > 0.0:
                changes.append(Set("perm_nation", max(0.0, nation - back), self.name))
            elif sector > 0.0:
                changes.append(Set("perm_sector", max(0.0, sector - back), self.name))
        if opened > 0 and self.rival_cost > 0:             # the wider field brings new rivals to dominant capital's margins
            # each firm loses markup to new rivals as far as it held its price with others (its concert)
            f = 1.0 - self.rival_cost * opened * concert_of(L)
            changes.append(ScaleComponent(COST, f, self.name))   # the price falls with the markup. The core (core.py, which keeps the list of firms) works it out
        return changes
