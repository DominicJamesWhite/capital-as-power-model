"""Module 15: three rules for when the largest firms turn from buying firms to raising prices.

The third rule runs by default. The other two, and module 7 (regime.py), can run in its place.

WHY

Module 7 chooses when dominant capital, the firms that act together, turns from mergers to raising
prices. Its rule compares the volume of mergers over the last 5 years with the volume over the
last 20. A rule with a 20-year memory can produce a cycle of about 20 years by itself, whatever
else happens in the model. The 3 rules below use no window of years. Each remembers only the
present intensity of stagflation and, for 2 of them, last year's total employment. Stagflation is
the book's name for inflation that comes with slow growth and high unemployment.

All 3 use the cohesion of module 7 without change, so a comparison between rules shows the
effect of the trigger alone. Cohesion is how far firms can act together, from the bodies they join and
pay for (the sabotage module's in_concert). All 3 limit the
intensity by cohesion.

THE THREE RULES IN PLAIN WORDS

1. TargetsRegime (regime_targets in registry.py). The turn depends on how things stand now,
   not on what happened in past years. The merger module reports the part of the firms within
   reach that dominant capital does not yet hold. While dominant capital holds more than `reach_held_to_turn`
   of its reach, the gains from breadth have dried up and the intensity of stagflation rises
   each year. Breadth is growth by buying firms or hiring. While it holds less, because a
   boundary has opened or new firms have appeared, the intensity falls each year.

2. AheadRegime (regime_ahead in registry.py). The turn depends on this year's figures only.
   The rule compares 2 rates over the same year:
     - how fast firms grew by buying: employees acquired, as a part of all employees
     - the customary merger-to-expansion ratio (`buy_to_build_turn`, 0.11 from the 1887-2017 US
       buy-to-build median in `data/mergers.csv`) times gross employment expansion (employment
       growth floored at working-population growth so contractions do not count as merger booms)
   While buying runs ahead of that pace, the intensity falls. Otherwise it rises.

3. ConsensusRegime (regime_consensus in registry.py, which runs by default). The motive is the
   one in rule 1: dominant capital holds more than `reach_held_to_turn` of its reach. A motive alone makes the
   intensity creep up slowly, because the large owners are hesitant. It rises fast only when
   people cannot resist: when unemployment is above its usual level and popular resistance is
   low. The slow creep itself cuts hiring (through the stagflation module), so dominant capital
   makes the slack that lets its own consensus form. The consensus ends in 3 ways:
     - Employment that grows faster than the working population breaks coordination into a
       price war.
     - Popular resistance sets the rulers arguing over whether to stop.
     - The motive goes when there are again firms within reach to buy.

WHAT IT IS BASED ON (Capital as Power, 2009, unless another source is named)

  - Chapter 16, "Stop-gap": inflation "is not the weapon of first choice. It is only when the
    gains from breadth dry up that dominant capital, seeing its differential accumulation
    undermined, moves reluctantly toward relying on inflationary redistribution". The benefits
    "come with mounting 'risks' which the large owners and leading government officials are
    often hesitant to take". (Rules 1 and 3: the motive. Rule 3: the slow creep.)
  - Chapter 15, "Three transformations": dominant capital "is bound to reach its 'envelope',
    namely the boundaries of its own corporate universe with few or no takeover targets to
    speak of". The book's envelope is a boundary around an industry, a sector or a country.
    (Rule 1 reads drying up from how many firms are left to buy.)
  - Chapter 17, "Amalgamation versus stagflation": "when amalgamation resumed, with dominant
    capital breaking through its existing envelope and into a broader universe, stagflation
    promptly abated". (Rules 1 and 3: the intensity falls when there are firms to buy again.)
  - Chapter 14, Proposition 5: "For amalgamation to run ahead of overall growth, dominant
    capital must successively break its 'envelopes'". Proposition 7: inflation is "a much more
    potent response to declining mergers and acquisitions", and it is "often facilitated by
    previous corporate centralization". Proposition 8: "Occasional discontinuities in the
    process ... push dominant capital toward an alternative regime of stagflationary
    redistribution." (Rule 2 tests whether amalgamation, growth by buying firms, runs ahead of
    overall growth.)
  - Chapter 16, "The stagflation norm": buyers "are forced. And the way to force them is by
    creating, imposing and maintaining various forms of social crisis, apparent or real".
    "The effect of these crises on inflation is twofold. On the one hand, they undermine the
    ability of most people to resist price increases. On the other hand, they enable a
    consensus to emerge within dominant capital that inflation can be used with relative
    impunity." (Rule 3: the fast rise needs slack and low resistance.)
  - Chapter 16, "The imperative of crisis": bottlenecks "have to be actively created and
    instituted by the key players", and "unless it manages to cap overall growth, coordination
    is bound to disintegrate into a price war, leading to disinflation or even outright
    deflation". Growth "works to cool it off by undermining the ability to coordinate".
    (Rule 3: the creep makes the slack, and growth ends the consensus.)
  - Chapter 16, "The politics of inflation": "The ruling class itself starts to bicker over the
    spoils of the process, over how to manage it and over whether or not to terminate it."
    (Rule 3: resistance ends the consensus.)
  - Chapter 17, "A new type of cycle": "there is nothing automatic or equilibrating about
    them", and "there is no inherent reason why amalgamation and stagflation should be cyclical
    in the first place". (No rule here has a fixed period.)
  - Nitzan, "Regimes of differential accumulation" (2001): "Previous crises were defused when
    dominant capital broke its 'envelope' ... And if, after this merger wave ends, there is
    indeed no new universe to conquer, what will bring stagflation to an end?" (Rule 1 can
    produce a period of stagflation that it never ends.)

RULES MADE FOR THIS MODEL

The literature describes conduct and gives no rule, no threshold and no rate. Every number
below is this model's own choice. The book also gives no rule for these choices:

  - Rules 1 and 3 read "the gains from breadth dry up" from the part of its reach that dominant
    capital holds.
  - Rule 2 reads it from one year's buying against one year's growth of employment.
  - Rule 3 measures how far people cannot resist as unemployment above its usual level, times 1
    minus popular resistance.
  - Rule 3 takes off the 3 ways a consensus ends as separate yearly amounts.
  - Cohesion and the limit it places on the intensity come from regime.py, where they are also
    this model's own choice.

WHAT IS MISSING

The book's crises include war, reparations, default and oil embargoes. The only crisis these
rules can see is slack in employment. In the book, particular coalitions of firms form the
consensus. Here dominant capital is one group with one intensity.
"""
import numpy as np
from core import Publish
from modules.regime import Regime


class _Replacement:
    """What the three rules share: the cohesion of regime.py and the limit it sets on the intensity."""

    def __init__(self, rise_per_year=0.15, fall_per_year=0.10, limit_per_cohesion=4.0, cohesion_from_unemployment=20.0,
                 usual_unemployment=0.05):
        self.rise_per_year = rise_per_year    # how much the intensity of stagflation rises in a year when the rule says turn (module 7 uses the same)
        self.fall_per_year = fall_per_year    # how much the intensity of stagflation falls in a year when the rule says do not turn (module 7 uses the same)
        self.limit_per_cohesion = limit_per_cohesion   # the intensity cannot be more than this many times cohesion (module 7 uses the same)
        self.usual_unemployment = usual_unemployment   # unemployment above this level raises cohesion and leaves people less able to resist
        self.cohesion_from_unemployment = cohesion_from_unemployment   # the rise in cohesion for each unit of unemployment above usual, as in module 7
        self._cohesion = Regime(cohesion_from_unemployment=cohesion_from_unemployment, usual_unemployment=usual_unemployment).cohesion
        self.intensity = 0.0
        self.employment = None    # total employment at the start of last year
        self._seed_intensity = None   # set by a historical start: the opening intensity, from inflation in the year before the first


    def opening_intensity(self, c):
        """A historical start (starts.py) begins with the intensity that the last year's consumer price inflation
        gives, as a part of the stagflation module's `max_rise`, within the limit that cohesion sets. Inflation stands
        in for the concerted price rise. The stated start begins at 0."""
        if self._seed_intensity is None:
            return 0.0
        self.intensity = float(np.clip(float(self._seed_intensity), 0.0, min(1.0, self.limit_per_cohesion * c)))
        return self.intensity

    def start(self, L):
        c = self._cohesion(L)
        out = {"cohesion": c, "stagflation_intensity": self.opening_intensity(c)}
        out.update({k: 0.0 for k in self.supplies[2:]})
        return out

    def growth(self, L):
        """Growth of total employment over the last year (zero in the first year)."""
        now = float(L.n.sum())
        g = 0.0 if self.employment is None else now / self.employment - 1.0
        self.employment = now
        return g

    def finish(self, L, extra):
        c = self._cohesion(L)
        self.intensity = float(np.clip(self.intensity, 0.0, min(1.0, self.limit_per_cohesion * c)))   # no cohesion, no inflation
        return [Publish("cohesion", c, self.name),
                Publish("stagflation_intensity", self.intensity, self.name)] \
            + [Publish(k, float(v), self.name) for k, v in extra.items()]


class TargetsRegime(_Replacement):
    """Rule 1: the turn comes when dominant capital already holds most of the firms within its reach."""
    name = "regime by targets"
    replaces = ("regime", "regime by lead", "regime by consensus")
    reads = ("in_concert", "unemployment", "pool_open")
    supplies = ("cohesion", "stagflation_intensity", "breadth_dried")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "cohesion": ("Cohesion", "index", "How far the firms that act together can act in concert, from 0 to 1."),
        "stagflation_intensity": ("Intensity of stagflation", "index", "How hard the firms that act together push prices up, from 0 to 1."),
        "breadth_dried": ("Reach already held", "share", "Part of its reach that the top 100 already hold."),
    }

    def __init__(self, reach_held_to_turn=0.5, **common):
        super().__init__(**common)
        self.reach_held_to_turn = reach_held_to_turn   # the part of the firms within reach that the top 100 must hold before they turn to price rises (module 9 uses the same)

    def propose(self, L, rng):
        held = 1.0 - L.accounts["pool_open"]          # the part of its reach that dominant capital already holds
        dried = held > self.reach_held_to_turn
        self.intensity += self.rise_per_year if dried else -self.fall_per_year
        return self.finish(L, {"breadth_dried": held})


class AheadRegime(_Replacement):
    """Rule 2: the turn comes in any year in which buying does not run ahead of overall growth."""
    name = "regime by lead"
    replaces = ("regime", "regime by targets", "regime by consensus")
    reads = ("in_concert", "unemployment", "merger_volume")
    supplies = ("cohesion", "stagflation_intensity", "breadth_lead")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "cohesion": ("Cohesion", "index", "How far the firms that act together can act in concert, from 0 to 1."),
        "stagflation_intensity": ("Intensity of stagflation", "index", "How hard the firms that act together push prices up, from 0 to 1."),
        "breadth_lead": ("Lead of buying over growth", "rate", ""),
    }

    def __init__(self, buy_to_build_turn=0.11, normal_growth_floor=True, **common):
        super().__init__(**common)
        self.buy_to_build_turn = buy_to_build_turn         # 1887-2017 US buy-to-build median (11.1%, Francis 2018 in data/mergers.csv)
        self.normal_growth_floor = normal_growth_floor     # True: floor expansion at workforce_growth so slumps do not mimic merger booms

    def propose(self, L, rng):
        A = L.accounts
        first_year = self.employment is None          # nothing has been bought or hired yet, so there is nothing to compare
        growth = self.growth(L)
        # employees acquired last year, as a part of all employees, set against customary buy-to-build times expansion
        bought = A["merger_volume"]
        expansion = max(growth, L.shared["workforce_growth"]) if self.normal_growth_floor else growth
        lead = bought - self.buy_to_build_turn * expansion
        if not first_year:
            self.intensity += -self.fall_per_year if lead > 0 else self.rise_per_year
        return self.finish(L, {"breadth_lead": lead})


class ConsensusRegime(_Replacement):
    """Rule 3: a motive, and a consensus that crisis lets form and that growth and resistance dissolve."""
    name = "regime by consensus"
    replaces = ("regime", "regime by targets", "regime by lead")
    reads = ("in_concert", "unemployment", "pool_open")
    supplies = ("cohesion", "stagflation_intensity", "impunity")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "cohesion": ("Cohesion", "index", "How far the firms that act together can act in concert, from 0 to 1."),
        "stagflation_intensity": ("Intensity of stagflation", "index", "How hard the firms that act together push prices up, from 0 to 1."),
        "impunity": ("Unable to resist", "index", "How far people cannot resist price rises, from 0 to 1. Unemployment above usual, times one minus popular resistance."),
    }

    def __init__(self, reach_held_to_turn=0.5, rise_if_resisted=0.02, cannot_resist_gap=0.05, price_war_fall=5.0,
                 resistance_fall=0.2, scale_resistance_fall=True, **common):
        super().__init__(**common)
        self.reach_held_to_turn = reach_held_to_turn   # the part of the firms within reach that the top 100 must hold before they want to turn to price rises
        self.rise_if_resisted = rise_if_resisted       # how much the intensity rises in a year when the top 100 want to turn but people can still resist
        self.cannot_resist_gap = cannot_resist_gap     # how far unemployment must be above usual for people to be wholly unable to resist price rises
        self.price_war_fall = price_war_fall           # the fall in intensity for each unit by which employment grows faster than the working population
        self.resistance_fall = resistance_fall         # the proportional yearly fall in intensity at full popular resistance
        self.scale_resistance_fall = scale_resistance_fall   # True: ruling-class bickering erodes active stagflation intensity in proportion to intensity

    def propose(self, L, rng):
        A = L.accounts
        growth = self.growth(L)
        resistance = min(1.0, A.get("resistance", 0.0))
        slack = float(np.clip((A["unemployment"] - self.usual_unemployment) / self.cannot_resist_gap, 0.0, 1.0))
        impunity = slack * (1.0 - resistance)
        motive = (1.0 - A["pool_open"]) > self.reach_held_to_turn
        if motive:
            self.intensity += self.rise_if_resisted + (self.rise_per_year - self.rise_if_resisted) * impunity
        else:
            self.intensity -= self.fall_per_year
        self.intensity -= self.price_war_fall * max(0.0, growth - L.shared["workforce_growth"])
        active = max(0.0, self.intensity) if self.scale_resistance_fall else 1.0
        self.intensity -= self.resistance_fall * resistance * active
        return self.finish(L, {"impunity": impunity})
