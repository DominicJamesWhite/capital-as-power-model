"""Module 7: the choice between buying firms and raising prices (Capital as Power, chapters 14, 16 and 17).

It can run in place of the version that waits for a consensus among the largest firms (module 15),
which runs by default.

Dominant capital aims to beat the average. Merger is its usual route. The book says that
"temporary declines in mergers and acquisitions typically were 'compensated' for by sharp
increases in stagflation", and that stagflation "promptly abated" when amalgamation resumed.
So when the volume of mergers falls below the volume of recent decades, dominant capital turns
toward raising prices, as far as it is able to act in concert. When mergers resume, it lets
prices rest. The book names the decline of mergers as the trigger, so the rule compares volumes
of mergers and does not compare differential accumulation with its own past.

The module supplies two numbers: cohesion (how far dominant capital can act in concert) and the
intensity of stagflation. It never switches merger off.

The book describes this conduct and gives no rule. This whole rule is this model's own.
"""
import numpy as np
from core import Publish


class Regime:
    name = "regime"
    replaces = ("regime by targets", "regime by lead", "regime by consensus")   # only one module that makes this choice runs
    reads = ("in_concert", "merger_volume", "unemployment")
    supplies = ("cohesion", "stagflation_intensity")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "cohesion": ("Cohesion", "index", "How far the firms that act together can act in concert, from 0 to 1."),
        "stagflation_intensity": ("Intensity of stagflation", "index", "How hard the firms that act together push prices up, from 0 to 1."),
    }

    def __init__(self, recent_years=5, past_years=20, rise_per_year=0.15, fall_per_year=0.10, limit_per_cohesion=4.0,
                 cohesion_from_unemployment=20.0, usual_unemployment=0.05, top=100):
        self.recent_years = recent_years   # the years over which recent mergers are measured
        self.past_years = past_years       # the years that set the level of mergers the top 100 are used to
        self.rise_per_year = rise_per_year # how much the intensity of stagflation rises in a year when recent mergers fall short
        self.fall_per_year = fall_per_year # how much the intensity of stagflation falls in a year when they do not
        self.limit_per_cohesion = limit_per_cohesion   # the intensity cannot be more than this many times cohesion
        self.cohesion_from_unemployment = cohesion_from_unemployment   # the rise in cohesion for each unit of unemployment above usual
        self.usual_unemployment = usual_unemployment   # unemployment above this level raises cohesion
        self.top = top
        self.lndk = []
        self.intensity = 0.0
        self._seed_lndk = None
        self._seed_intensity = None   # set by a historical start: the opening intensity, from inflation in the year before the first

    def cohesion(self, L):
        # "Consolidation makes it easier for firms to collude", though "that facilitation doesn't imply
        # that collusion and fusion will actually take place" (chapter 15, note to "Differential advantage"
        # on how mergers bear on depth). Crises "enable a consensus to emerge within dominant
        # capital" (chapter 16, "The stagflation norm"), and growth undermines "the ability to coordinate"
        # (chapter 16, "The imperative of crisis"), so cohesion rises with slack and falls without it.
        # Under resistance "the ruling class itself starts to bicker" over whether to stop (chapter 16,
        # "The politics of inflation"), so resistance lowers cohesion. Consolidation is measured by the employees'
        # average concert (the sabotage module's in_concert): for each industry, the Herfindahl-Hirschman index with
        # each body that firms join and pay for counted as one seller. So cohesion follows how far firms have come
        # to act together, and no count of firms. Measuring it so, and each effect as a proportion, are this model's
        # own choices.
        A = L.accounts
        slack = 1 + self.cohesion_from_unemployment * (A["unemployment"] - self.usual_unemployment)
        loosened = A.get("breadth_cohesion", 1.0)   # proletarianization loosens cohesion while it lasts (another module); 1 without it
        return float(np.clip(A["in_concert"] * max(slack, 0.0), 0, 1) * (1 - min(1.0, A.get("resistance", 0.0))) * loosened)


    def opening_intensity(self, c):
        """A historical start (starts.py) begins with the intensity that the last year's consumer price inflation
        gives, as a part of the stagflation module's `max_rise`, within the limit that cohesion sets. Inflation stands
        in for the concerted price rise. The stated start begins at 0."""
        if self._seed_intensity is None:
            return 0.0
        self.intensity = float(np.clip(float(self._seed_intensity), 0.0, min(1.0, self.limit_per_cohesion * c)))
        return self.intensity

    def start(self, L):
        if self._seed_lndk:
            self.lndk = [float(x) for x in self._seed_lndk]
        c = self.cohesion(L)
        return {"cohesion": c, "stagflation_intensity": self.opening_intensity(c)}

    def propose(self, L, rng):
        self.lndk.append(L.accounts["merger_volume"])
        c = self.cohesion(L)
        h = self.lndk
        if len(h) > self.past_years:
            recent, used_to = np.mean(h[-self.recent_years:]), np.mean(h[-self.past_years:])
            self.intensity += self.rise_per_year if recent < used_to else -self.fall_per_year
        self.intensity = float(np.clip(self.intensity, 0.0, min(1.0, self.limit_per_cohesion * c)))   # no cohesion, no inflation
        return [Publish("cohesion", c, self.name),
                Publish("stagflation_intensity", self.intensity, self.name)]
