"""Module 14: opening and closing merger boundaries. Module 9 (envelope.py) can run in its place.

HOW THE MODULE WORKS

Two boundaries limit which acquisition targets a firm can buy: one around its two-digit sector
and one around the national economy. Firms acting in concert, backed by the government agencies
tied to them, push to open those boundaries as acquisition targets run low. Regulatory and
institutional roadblocks push to keep them shut or close them again.

Each year the push to open a boundary is the product of three factors between 0 and 1:

  1. Target exhaustion (`need`): excess of the share of reachable employment already held by firms
     acting in concert (`1 - pool_open`, supplied by the merger module) above `threshold` (0.5, as
     in modules 9 and 35), scaled to `[0, 1]`. Module 9 publishes `1 - pool_open` as `pressure`.
  2. Corporate sway over government (`sway`): how closely firms acting in concert and government
     agencies act together. Measured by the concert-weighted share of public debt held by firms
     (from the debt module), reaching 1.0 once that weighted share reaches `full_sway`. No firm
     gains sway from its size rank.
  3. Commitment to mergers (`commitment`): `1 - hesitation * stagflation_intensity`. While firms
     acting in concert are gaining through inflationary price hikes, they are "often half-hearted
     about indiscriminate deregulation" (`hesitation = 0.3`), slowing deregulation without halting
     pressure once an envelope is exhausted.

Opposition to opening (`hold`) comes from `roadblocks`, which the resistance module raises as
merger volume builds up, reduced by any divestiture bargain (`barrier_bargain` from the barriers
module). Popular resistance plays no direct role here, following the book's argument that the
general population is "impartial to breadth".

Net movement each year (`net = push - hold`):

  - When `push > hold`, the nearest incomplete boundary opens in proportion to `net`: first the
    sector boundary (`perm_sector`), and once `perm_sector == 1`, the national boundary
    (`perm_nation`).
  - When `hold - push > close_margin`, the widest open boundary closes in proportion to the
    excess: first `perm_nation`, then `perm_sector`.
  - Whenever a boundary opens, wider competition trims existing markups: each firm loses a
    fraction `rival_cost * opened * concert` of its markup (`ScaleComponent` on `"rival cost"`).

THEORETICAL BASIS (Capital as Power, 2009, unless another source is named)

  - Chapter 14, Proposition 5: "For amalgamation to run ahead of overall growth, dominant
    capital must successively break its 'envelopes', spreading from the industry, to the
    sector, to the national economy, and ultimately to the world as a whole." An "envelope" is
    a boundary around an industry, sector, or country; "amalgamation" means growth through
    mergers and acquisitions.
  - Chapter 15, "Three transformations": dominant capital "is bound to reach its 'envelope',
    namely the boundaries of its own corporate universe with few or no takeover targets to
    speak of". Amalgamation "is restricted by the ability of broader state institutions to
    quickly accommodate the new corporate formations", and "as amalgamation builds up momentum,
    it also generates higher and higher roadblocks, contradictions and counter-forces".
  - Footnote on regulatory reversals: "The 1933 Glass-Steagall Act, for instance, barred US banks
    from making industrial investments", alongside "the post-war dismantling of the Japanese
    Zaibatsu". Nitzan (2001) notes that Glass-Steagall "reversed an earlier diversification
    trend", motivating reversible boundaries.
  - Chapter 15, "Breaking the envelope": mergers "create a strong drive toward 'jurisdictional
    integration', to use Olson's terminology (1982). Yet this very integration pits dominant
    capital against new rivals under new circumstances".
  - Footnote on South Africa: "With capital trapped at home, they gobbled up all available
    companies in their industries before acquiring companies in other sectors and becoming
    conglomerates." This motivates opening the sector boundary before the national boundary.
  - Chapter 14 ("Dominant capital"), Chapter 15 ("Differential advantage"), and Chapter 17:
    mergers intertwine large firms with government bodies in setting policies and deregulation.
  - Sandy Brian Hager, "What Happened to the Bondholding Class?" (2013), citing Henry Carter
    Adams: "Through concentrated ownership of government bonds, the bondholding class exerts
    control over the government apparatus." This motivates measuring government sway via
    concert-weighted public-debt holdings.
  - Chapter 15 ("Globalization") and Chapter 17: "dominant capital is often half-hearted about
    indiscriminate deregulation, particularly when such deregulation allows competitors to
    undermine its differential margins", and "the power processes that support one type of
    differential accumulation tend to undermine the other". These motivate the `commitment`
    term and the `rival_cost` markup loss upon opening.

MODELLING CHOICES AND LIMITATIONS

  - The literature identifies who pushes to open boundaries, why they hesitate, and what resists
    them, without specifying a functional form or parameter values. Multiplying the three push
    factors, subtracting `roadblocks`, and choosing the default rates below are modelling choices
    specific to this simulation.
  - Because the ledger does not record which boundary past acquisitions crossed, re-closing a
    boundary blocks further cross-boundary mergers rather than forcing divestitures of prior
    acquisitions.
"""
from core import ScaleComponent, Set, Publish, concert_of

COST = "rival cost"    # multiplicative markup component capturing margin erosion from new rivals when boundaries open


class BoundaryContest:
    name = "boundary contest"
    replaces = ("envelope",)      # both govern sector and national merger boundaries, so only one runs
    reads = ("pool_open", "in_concert")
    supplies = ("pressure", "boundary_push", "boundary_hold")
    figures = {
        "pressure": ("Pressure on merger boundaries", "share", "Share of reachable employment already held by firms acting in concert."),
        "boundary_push": ("Push to open boundaries", "index", "Combined corporate push for deregulation (target exhaustion × government sway × commitment), from 0 to 1."),
        "boundary_hold": ("Hold against opening", "index", "Regulatory roadblocks resisting boundary opening, net of any divestiture bargain."),
    }

    def __init__(self, full_sway=0.25, hold=1.0, speed=0.5, close_margin=0.3, rival_cost=0.10,
                 threshold=0.5, hesitation=0.3, top=100):
        self.full_sway = full_sway        # concert-weighted share of public debt at which corporate sway over government reaches 1
        self.hold = hold                  # weight on regulatory roadblocks opposing boundary opening
        self.speed = speed                # annual change in boundary openness per unit of net push or excess hold
        self.close_margin = close_margin  # margin by which hold must exceed push before an open boundary begins closing
        self.rival_cost = rival_cost      # fraction of markup lost by a fully concerted firm when a boundary opens from 0 to 1
        self.threshold = threshold        # share of reachable employment held in concert before deregulation push begins (as in modules 9 and 35)
        self.hesitation = hesitation      # fraction of deregulation push held back at stagflation_intensity = 1
        self.top = top                    # kept so that saved runs still load; no rule uses it

    def start(self, L):
        L.add_component(COST, self.name, market_wide=False)
        return {"pressure": 0.0, "boundary_push": 0.0, "boundary_hold": 0.0}

    def sway(self, L):
        """Corporate sway over government agencies, from 0 to 1."""
        accounts = L.accounts
        public_debt = accounts.get("government_debt", 0.0)
        if public_debt > 0:
            concert_debt_share = accounts.get("government_debt_dominant", 0.0) / public_debt
        else:
            concert_debt_share = accounts["in_concert"]
        return float(min(1.0, concert_debt_share / self.full_sway))

    def propose(self, L, rng):
        accounts = L.accounts
        target_exhaustion = 1.0 - accounts["pool_open"]
        need = (max(0.0, (target_exhaustion - self.threshold) / max(1.0 - self.threshold, 1e-6))
                if self.threshold > 0.0 else target_exhaustion)
        commitment = 1.0 - self.hesitation * min(1.0, accounts.get("stagflation_intensity", 0.0))
        push = need * self.sway(L) * commitment

        roadblocks = self.hold * accounts.get("roadblocks", 0.0)
        bargain_relief = accounts.get("barrier_bargain", 0.0)   # concessions won via forced domestic divestitures (barriers module)
        hold = roadblocks * (1.0 - bargain_relief)
        net_push = push - hold

        sector_open = L.shared.get("perm_sector", 0.0)
        nation_open = L.shared.get("perm_nation", 0.0)
        changes = [
            Publish("pressure", target_exhaustion, self.name),
            Publish("boundary_push", push, self.name),
            Publish("boundary_hold", hold, self.name),
        ]

        opened = 0.0
        if net_push > 0:                                   # open the inner (sector) boundary before the national one
            if sector_open < 1.0:
                updated = min(1.0, sector_open + self.speed * net_push)
                opened = updated - sector_open
                changes.append(Set("perm_sector", updated, self.name))
            elif nation_open < 1.0:
                updated = min(1.0, nation_open + self.speed * net_push)
                opened = updated - nation_open
                changes.append(Set("perm_nation", updated, self.name))
        elif -net_push > self.close_margin:                # re-close the outer (national) boundary before the sector one
            rollback = self.speed * (-net_push - self.close_margin)
            if nation_open > 0.0:
                changes.append(Set("perm_nation", max(0.0, nation_open - rollback), self.name))
            elif sector_open > 0.0:
                changes.append(Set("perm_sector", max(0.0, sector_open - rollback), self.name))

        if opened > 0 and self.rival_cost > 0:             # wider boundaries expose concerted markups to outside rivals
            factor = 1.0 - self.rival_cost * opened * concert_of(L)
            changes.append(ScaleComponent(COST, factor, self.name))
        return changes
