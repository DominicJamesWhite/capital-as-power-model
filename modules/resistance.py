"""Module 8: resistance (Capital as Power, chapters 11, 14, 16 and 17).

"Power means the ability to impose order, and imposition presupposes resistance." The book
describes two kinds. The population is "impartial to breadth" and "almost always hostile to
depth", so inflation and unemployment meet popular resistance. Merger meets "roadblocks,
contradictions and counter-forces" of another kind: institutions that cannot adapt quickly.

The module holds one level of each. Popular resistance rises under stagflation, when unemployment
is above its usual level, and when working households lose a larger share of their wages to net
taxes, benefit cuts and debt interest (`wage_earners_net`; Nitzan and Bichler 2002; Di Muzio and
Robbins 2016; Ponticelli and Voth 2020). With `cushion_income` on, net performing household credit
(`household_debt_placation`) cushions accumulated real-wage and purchasing-power grievance (Hager
2016, chapter 5) without erasing resistance driven by unemployment, bailouts or externalised
burdens. Popular resistance lets wages keep up with prices, lowers the cohesion
of dominant capital, and raises the risk of each firm in proportion to its concert (the part of its
industry with which it sets its price, from the sabotage module's bodies). Roadblocks rise with the volume of mergers: "as
amalgamation builds up momentum, it also generates higher and higher roadblocks" (chapter 15,
"Three transformations"). They slow mergers and hold boundaries closed. Both fade when their
causes are absent.

Popular resistance also rises a little with the employees' average concert (from_power; the
sabotage module's `in_concert`). The book does not support this: it calls the population "impartial to breadth", and
says that few find reason to resist consolidation (chapter 16, "The politics of inflation").
Unemployment here only adds to resistance, though the book also says crises "undermine the ability
of most people to resist price increases" (chapter 16, "The stagflation norm").

Two numbers for a whole society is the largest simplification in the model. No rate has a source.
"""
import numpy as np
from core import Scale, Publish, concert_of


class Resistance:
    name = "resistance"
    reads = ("unemployment", "in_concert", "wage_earners_net")
    supplies = ("resistance", "roadblocks")
    figures = {                   # what the workbench calls each published number: label, unit, note
        "resistance": ("Popular resistance", "index", "Resistance to rising prices, unemployment, income losses and firms acting in concert, from 0 to 1."),
        "roadblocks": ("Roadblocks to mergers", "index", "How strongly institutions slow mergers and keep boundaries closed, from 0 to 1."),
    }

    def __init__(self, from_inflation=0.6, from_mergers=3.0, from_unemployment=0.5, from_power=0.02, usual_unemployment=0.05,
                 fade=0.08, risk=0.5, start=0.0, from_income_loss=0.6, cushion_income=True):
        self.from_inflation = from_inflation        # rise per unit of dominant capital's yearly price rise
        self.from_income_loss = from_income_loss    # rise per unit yearly fall in the part of wages kept after net taxes, transfers and household interest (matched to from_inflation on purchasing power; Ponticelli and Voth 2020; 0 switches it off)
        self.cushion_income = cushion_income        # True: net performing household credit cushions real-wage / purchasing-power grievance only; False: legacy multiplicative placation on total resistance
        self.from_mergers = from_mergers            # rise per unit of merger volume
        self.from_unemployment = from_unemployment  # rise per unit of unemployment above its usual level
        self.usual_unemployment = usual_unemployment
        self.from_power = from_power                # rise per unit of the employees' average concert (sabotage module, in_concert)
        self.fade = fade                            # yearly decay
        self.risk = risk                            # rise in the risk of a firm acting with its whole industry per unit rise in resistance; a firm with less concert, in proportion
        self.level = start
        self.roadblocks = 0.0
        self.last_kept = 1.0
        self.wage_grievance = 0.0
        self.past = []              # the levels of the years before a historical start, from replay()
        self._seed_history = None   # set by a historical start (starts.py): US years before the first, to run this module's rule over

    def start(self, L):
        self.last_kept = L.kept_wage_share()
        self.wage_grievance = 0.0
        if self._seed_history:
            self.replay(L, self._seed_history)
        return {"resistance": self.level, "roadblocks": self.roadblocks}

    def replay(self, L, past):
        """Run this module's own rule over the US years before a historical start, so that resistance and roadblocks
        start at the level those years leave rather than at 0.

        Each year adds `from_inflation` times consumer price inflation (standing in for dominant capital's price rise),
        `from_income_loss` times the fall in the real wage that wage earners keep, `from_unemployment` times
        unemployment above its usual level, and `from_power` times the concert of the first year. Military force
        represses as the force module does, from defence spending in years with data. Roadblocks rise with merger
        volume, taken as the buy-to-build indicator times 0.02 as for the regime module. Bailouts, energy, burdens
        shifted onto communities and the cushion of household credit have no series, so they add nothing."""
        concert = float(L.accounts.get("in_concert", (L.n * concert_of(L)).sum() / max(float(L.n.sum()), 1e-300)))
        level, blocks, grievance = float(self.level), float(self.roadblocks), 0.0
        self.past = []
        for infl, kept_drop, u, repress, merged in zip(past["inflation"], past["kept_drop"], past["unemployment"],
                                                       past["repression"], past["mergers"]):
            wage_loss = self.from_inflation * max(float(infl), 0.0) + self.from_income_loss * max(float(kept_drop), 0.0)
            rise = wage_loss + self.from_unemployment * max(0.0, float(u) - self.usual_unemployment) + self.from_power * concert
            grievance = grievance * (1.0 - self.fade) + wage_loss
            level = float(np.clip(level + rise - self.fade * level - float(repress) * level, 0.0, 1.0))
            blocks = float(np.clip(blocks + self.from_mergers * float(merged) - self.fade * blocks, 0.0, 1.0))
            self.past.append(level)
        self.level, self.roadblocks, self.wage_grievance = level, blocks, grievance

    def propose(self, L, rng):
        A = L.accounts
        kept = L.kept_wage_share()
        income_drop = max(0.0, min(self.last_kept, 1.0) - kept) if self.from_income_loss > 0 else 0.0
        self.last_kept = kept
        wage_loss_rise = self.from_inflation * A.get("inflation_push", 0.0) + self.from_income_loss * income_drop
        rise = (wage_loss_rise
                + self.from_unemployment * max(0.0, A["unemployment"] - self.usual_unemployment)
                + self.from_power * A["in_concert"]
                + A.get("protection_anger", 0.0)                # anger at bailouts of dominant capital (another module); 0 without it
                + A.get("energy_grievance", 0.0)                # a fall in livelihood energy per head (another module); 0 without it
                + A.get("externalisation_grievance", 0.0))      # burdens shifted off the books onto employees and communities (another module); 0 without it
        repressed = A.get("repression", 0.0) * self.level       # the armed forces wear resistance down (another module)
        repressed = repressed * (1 - A.get("eruption_stays_force", 0.0))   # an eruption stays the hand of force (another module); 0 without it
        if self.cushion_income:
            avail_grievance = self.wage_grievance * (1.0 - self.fade) + wage_loss_rise
            credit_cushion = min(A.get("household_debt_placation", 0.0) * self.level, avail_grievance)
            self.wage_grievance = avail_grievance - credit_cushion
            repressed = repressed + credit_cushion
        else:
            repressed = repressed + A.get("household_debt_placation", 0.0) * self.level   # legacy multiplicative placation
        new = float(np.clip(self.level + rise - self.fade * self.level - repressed, 0.0, 1.0))
        self.roadblocks = float(np.clip(self.roadblocks + self.from_mergers * A.get("merger_volume", 0.0)
                                        - self.fade * self.roadblocks
                                        # a government agency that owns shares and trails the average wears roadblocks down (another module); 0 without it
                                        - A.get("sovereign_relief", 0.0) * self.roadblocks, 0.0, 1.0))
        changes = [Publish("resistance", new, self.name), Publish("roadblocks", self.roadblocks, self.name)]
        if new > self.level:
            # Resistance falls on firms as far as they act in concert: "to rein in the leading corporations" (chapter 16,
            # "The politics of inflation"). A firm alone with a small share of its industry is hardly touched.
            changes.append(Scale("risk", 1 + self.risk * (new - self.level) * concert_of(L), self.name))
        self.level = new
        return changes
