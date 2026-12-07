"""Module 31: eruptions that change the rules.

THE RULE IN PLAIN WORDS

The resistance module holds a level of popular resistance that contests power inside the rules:
it wins wages, weakens how the firms of dominant capital act together and raises their risk. This module adds
the other kind of resistance, the kind that for a short time puts the rules themselves out of
force. It holds one number, the level of the eruption, between 0 and 1. The number is 0 in
ordinary years.

  1. The strain. Each year in which popular resistance is at or above a threshold adds one
     to a count of years. A year below the threshold puts the count back to zero.
  2. The eruption. In each year without an eruption, the chance that one begins is a fixed
     rate times the count of years, and never more than 1. The module draws a random number
     from its own stream to decide. Sustained opposition therefore makes an eruption likely,
     and the year in which it comes is still not fixed in advance.
  3. Its course. An eruption stays at full strength for a few years. After that the level
     falls by a fixed part of itself each year, and it is put to zero when it is small. No
     new eruption can begin while one lasts, and the count of years starts again from zero.
  4. What it suspends. While the level is above zero the module publishes four numbers, each
     equal to the level times a setting. Four existing modules read them.
       - The sabotage module multiplies the grip of dominant capital on its target markup by
         one minus the first number. At a full eruption the industries that dominant capital
         holds drift toward the normal markup like any other industry.
       - The stagflation module multiplies the intensity of stagflation by one minus the
         second number. At a full eruption there are no concerted price rises and no cut in
         hiring.
       - The merger module multiplies the employees that each buyer seeks by one minus the
         third number. At a full eruption nobody buys a firm.
       - The resistance module multiplies the repression that module 17 (war and the armed
         forces) publishes by one minus the fourth number. At a full eruption the armed forces
         wear down no resistance. This number matters only when module 17 is on.
  5. Fear. The risk of every firm is multiplied by 1 plus a setting times the level. The
     module removes last year's rise before it applies this year's, so the rise lasts only as
     long as the eruption. Every firm is treated alike, so the rise lowers all capitalization
     and leaves differential capitalization nearly unchanged. The module also publishes the
     level under the name "systemic_fear", which the hype and risk shaping modules
     already read.
  6. Readouts. The module publishes the level, the count of years of strain, and the number
     of eruptions so far.

The module invents no new rule. It cannot. An eruption in the literature is the appearance of
something new: "autonomy and cooperation", "direct self-rule". The module can only switch off,
for a time, rules that the model already has. What people build while the rules are off is
outside the model, and when the eruption fades the old rules come back exactly as they were.

Nothing comes from outside. Popular resistance is produced by the inflation, the unemployment
and the concentration that dominant capital itself produces. The random draw represents the
book's statement that the moment of an eruption cannot be anticipated. It is not a dated
event and it can do nothing unless resistance has stayed high.

WHAT IT IS BASED ON

  - Bichler and Nitzan, "Growing Through Sabotage" (2020), section 8.1. Resistance "takes two
    forms: power-replacing and power-negating. The two forms can coexist in actual struggles,
    but they are clearly distinct conceptually. The first form is internal to the power
    struggle itself". "The second type of resistance is external to the power struggle
    proper. It originates not from a quest for power, but from its very negation - namely,
    the desire to undo hierarchy altogether in favour of autonomy and cooperation. This
    latter drive is often latent, buried under the dead weight of hierarchical power, but it
    is always there". The resistance module is the first form. This module is the second.
  - The same paper, section 11.1. "Most of the time, this quest for autonomy is latent and
    largely invisible. But occasionally it erupts, usually unpredictably, to stir society, if
    only for a brief historical moment, toward greater creativity, cooperation and
    self-rule." A footnote lists eruptions from the English Civil War to the Arab Spring.
    The same section says that after such a shift "the ever-present Machiavellian force is
    likely to kick back". Part 3 is based on the words "brief historical moment" and "kick back".
  - Capital as Power (2009), chapter 17, the last page before the postscript. The patterns
    of accumulation "show the conviction of the rulers that they are in command - and that
    those whom they command cannot resist. This conviction, though, is never certain.
    Confronted with sufficient opposition, whether explicit or implicit, it can crumble. And
    when it does crumble, the result is to shatter the 'determinism' of the rulers, the
    patterns of their differential accumulation and, possibly, the entire state of capital
    that defines their rule." Parts 1 and 2 are based on "sufficient opposition". Part 4 is
    based on "shatter ... the patterns of their differential accumulation": both of the model's
    regimes, buying and concerted price rises, are suspended.
  - Chapter 17, postscript. "Power is confidence in obedience: it represents the certainty of
    the rulers in the submissiveness of the ruled. In modern capitalism, this certainty is
    manifested in the ability of capitalists to control and systematize the upward movement
    of prices." The first two numbers of part 4 are based on this sentence: when the certainty
    goes, the control over prices goes with it.
  - Chapter 1, "The capitalist creorder and humane society". The humane society "exists
    mostly as an unknown potential. Usually, it is dormant and therefore invisible.
    Occasionally, though, it erupts, often without warning, to challenge and sometimes
    threaten the institutions of capitalist power. These eruptions - and their consequences
    - do not follow a pre-set pattern. They cannot be systematically theorized." The
    language of capitalist power "can never anticipate when and how they will erupt". The
    determinism of capitalization "works only insofar as the ruling class rules", and when
    people see that the rules are imposed by other people, "determinism disappears, replaced
    - if only for a historical instant - by the humane promise of
    autonomy-democracy-philosophy". This passage is the reason for the random draw of part 2,
    and it is also a warning against this whole module, which is repeated below.
  - Bichler and Nitzan, "Systemic Fear, Modern Finance and the Future of Capitalism" (2010).
    "When the ruling class is no longer certain of its ability to govern, it becomes
    indecisive; indecision inhibits ruthlessness; lack of ruthlessness fuels opposition; and
    effective opposition is the other side of disintegrating rule." The fourth number of
    part 4 is the lack of ruthlessness. "Under the surface, redistribution requires greater
    sabotage and larger doses of force, and as social stress builds up, the stage is set for
    the crucial inversion." Part 1 is that building up. Of the 1930s the paper says that
    "the rulers were no longer confident in the obedience of the ruled", and that "the very
    institution of capitalization was put into question, so even if future earnings could
    somehow be predicted, it didn't seem certain that future ownership claims on these
    earnings could be priced and transacted". The third number of part 4, the stop to the
    buying of firms, is based on the last sentence.
  - Chapter 11, "The degree of confidence". The risk coefficient expresses, inversely, "the
    degree of confidence capitalists have in their own predictions", and "when capitalists
    are fully confident" it is 1. Part 5 is based on this.

RULES MADE FOR THIS MODEL

The literature says that eruptions happen, that they are brief, that sufficient opposition
can make the confidence of the rulers crumble, and that the patterns of accumulation are then
shattered. It gives no rule and no rate, and it says that there can be none. Every number
below and the form of every part are this model's own choice. Three choices go against the
sources or stretch them:

  - The book says that eruptions "cannot be systematically theorized" and that nobody can
    anticipate "when and how" they come. A rule that makes an eruption likely after some years
    of high resistance goes against the letter of that passage. The rule keeps the timing open
    by a random draw. It is based on the other passages, which tie the crumbling of confidence
    to "sufficient opposition" and to stress that "builds up".
  - The module measures the latent drive toward autonomy by the same number that measures
    resistance inside the rules. The 2020 paper says that the two forms are "clearly distinct
    conceptually" and "can coexist in actual struggles". The model holds only one level of
    popular resistance.
  - The book says that the population is "impartial to breadth". The rule still stops the
    buying of firms during an eruption, because of the 2010 paper.

WHAT IS MISSING

The module says nothing about what people do while the rules are suspended. It closes no
boundary and breaks up no firm. It does not let an eruption end the rule of capital: the old
rules always return, and they return unchanged. The 2020 paper expects the returning
hierarchy to be higher than before. The module does not let an eruption be put down by
force before it has run its course. It does not let the fear of an eruption act on the rulers
before one begins. The 2016 paper measures systemic fear by the way owners price shares, and
this module only sets the number "systemic_fear" equal to the level of the eruption.
"""
import numpy as np
from core import Scale, Publish


class Eruptions:
    name = "eruptions"
    reads = ("resistance",)
    supplies = ("eruption", "eruption_frees_markups", "eruption_stops_price_rises", "eruption_stops_buying",
                "eruption_stays_force", "systemic_fear", "eruption_strain", "eruption_count")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "eruption": ("Eruption", "index", "Level of the eruption, from 0 to 1."),
        'eruption_frees_markups': ('Grip on markups removed', 'index', "Part of the top 100's grip on target markups removed by the eruption."),
        "eruption_stops_price_rises": ("Price rises stopped", "index", "Part of the intensity of stagflation removed by the eruption."),
        "eruption_stops_buying": ("Buying stopped", "index", "Part of the buying of firms stopped by the eruption."),
        "eruption_stays_force": ("Repression stayed", "index", "Part of repression stayed by the eruption."),
        "systemic_fear": ("Systemic fear", "index", "The level of the eruption, as the hype and risk shaping modules read it."),
        "eruption_strain": ("Years of strain", "number", "Years in a row with popular resistance at or above the threshold."),
        "eruption_count": ("Eruptions so far", "number", ""),
    }

    def __init__(self, threshold=0.4, chance=0.1, lasts=3, restore=0.5, least=0.05,
                 frees_markups=1.0, stops_price_rises=1.0, stops_buying=1.0, stays_force=1.0, fear_risk=0.5):
        self.threshold = threshold    # level of popular resistance that counts as very high (in the basic set of 10 modules in registry.py, periods of high resistance reach 0.4 to 0.5)
        self.chance = chance          # yearly chance of an eruption for each year in a row that resistance has been at or above the threshold
        self.lasts = lasts            # years an eruption stays at full strength: the "brief historical moment"
        self.restore = restore        # part of the level that is lost each year after that, as the old rules return
        self.least = least            # a level below this is put to zero
        self.frees_markups = frees_markups          # part of dominant capital's grip on its target markup that a full eruption removes (sabotage module)
        self.stops_price_rises = stops_price_rises  # part of the intensity of stagflation that a full eruption removes (stagflation module)
        self.stops_buying = stops_buying            # part of the buying of firms that a full eruption stops (merger module)
        self.stays_force = stays_force              # part of repression that a full eruption stays (resistance module, with module 17, war and the armed forces)
        self.fear_risk = fear_risk    # rise in the risk of every firm at a full eruption
        self.level = 0.0              # the level of the eruption, from 0 to 1
        self.years_high = 0           # years in a row with resistance at or above the threshold
        self.years_left = 0           # years of full strength still to come
        self.count = 0                # eruptions so far
        self.count_before = 0         # eruptions in the years before a historical start (replay)
        self._seed_strain = None      # set by a historical start: gives the replayed levels of resistance before the first year
        self.risk_applied = 1.0       # the factor currently applied to the risk of the firms

    def readouts(self):
        x = self.level
        out = {"eruption": x,
               "eruption_frees_markups": self.frees_markups * x,
               "eruption_stops_price_rises": self.stops_price_rises * x,
               "eruption_stops_buying": self.stops_buying * x,
               "eruption_stays_force": self.stays_force * x,
               "systemic_fear": x,
               "eruption_strain": float(self.years_high),
               "eruption_count": float(self.count)}
        return [Publish(k, float(v), self.name) for k, v in out.items()]

    def start(self, L):
        if callable(self._seed_strain):
            self.replay(self._seed_strain(), np.random.default_rng([len(L), 5501]))
        return {c.key: c.value for c in self.readouts()}

    def replay(self, past, rng):
        """Run parts 1 to 3 over the levels of resistance that the resistance module gives the years before a
        historical start (Resistance.replay), with draws from a stream of their own. An eruption still going on at the
        start goes on, and the count of years of strain carries over. The risk a historical start takes from the data
        already holds the fear of such an eruption, so part 5 starts from it. `count` counts only the eruptions of the
        run; `count_before` keeps those of the years before."""
        for resistance in past:
            draw = rng.random()
            if self.level > 0.0:
                if self.years_left > 0:
                    self.years_left -= 1
                else:
                    self.level *= 1.0 - self.restore
                    if self.level < self.least:
                        self.level = 0.0
            else:
                self.years_high = self.years_high + 1 if resistance >= self.threshold else 0
                if draw < min(1.0, self.chance * self.years_high):
                    self.level, self.years_left, self.years_high = 1.0, self.lasts - 1, 0
                    self.count_before += 1
        self.risk_applied = 1.0 + self.fear_risk * self.level

    def propose(self, L, rng):
        resistance = float(L.accounts["resistance"])
        draw = rng.random()                         # drawn every year, so that the stream does not depend on the state
        if self.level > 0.0:                        # part 3: the course of an eruption
            if self.years_left > 0:
                self.years_left -= 1
            else:
                self.level *= 1.0 - self.restore
                if self.level < self.least:
                    self.level = 0.0
        else:
            self.years_high = self.years_high + 1 if resistance >= self.threshold else 0   # part 1
            if draw < min(1.0, self.chance * self.years_high):                             # part 2
                self.level, self.years_left, self.years_high = 1.0, self.lasts - 1, 0
                self.count += 1
        changes = self.readouts()                   # parts 4 and 6
        wanted = 1.0 + self.fear_risk * self.level  # part 5
        if wanted != self.risk_applied:
            changes.append(Scale("risk", wanted / self.risk_applied, self.name))
            self.risk_applied = wanted
        return changes
