"""Three modules alone: sabotage, green-field growth and mergers.

This file makes 4 runs from the same starting firms, to show what each module adds. Each run of
80 years takes about 2 minutes with 300,000 firms at the start.
  A. Green-field growth (firms growing by hiring) and sabotage only.
  B. Green-field growth, sabotage and mergers. Firms can buy only within their own industry.
  C. B, with the boundary around each sector opened by hand in year 40 (a what-if run).
  E. B, with the modules listed in the opposite order. The results must be identical.

Run from the folder that holds this file:
    python stage2.py [firms]
"""
import numpy as np
from core import Ledger, Model, LedgerError
from modules.sabotage import Sabotage
from modules.greenfield import Greenfield
from modules.mergers import Mergers
import starts

YEARS = 80
COLUMNS = [("firms", "firms", "{:>7.0f}"), ("unemployment", "unemp", "{:>6.1%}"),
           ("capital_share", "share", "{:>6.1%}"), ("dk", "dk", "{:>7.1f}"),
           ("breadth", "breadth", "{:>7.1f}"), ("depth", "depth", "{:>6.2f}"),
           ("d_risk", "d_risk", "{:>6.2f}"), ("top_share_employees", "top_emp", "{:>7.1%}"),
           ("price_level", "prices", "{:>6.3f}")]


COUNT = starts.COUNT


def starting_ledger(seed=0, count=None, industries=400, sectors=None):
    """The firms of the stated start in starts.py, in a fixed 400 industries whatever their number, as the
    checks in checks.py are built on. A run of the model has starts.industries_for(count) industries."""
    return starts.starting_ledger(seed, count or COUNT, industries, sectors)


def run(label, modules, events=None, seed=0):
    m = Model(starting_ledger(seed), modules, seed=seed)
    print(f"\n{label}")
    print("year " + " ".join(f"{h:>7}" if "7" in f else f"{h:>6}" for _, h, f in COLUMNS)
          + "  mergers/hires  gain by source over the last ten years")
    window = {}
    for year in range(1, YEARS + 1):
        for key, value in (events or {}).get(year, {}).items():
            m.L.shared[key] = value
        try:
            r = m.step()
        except LedgerError as stop:      # core.py found an impossible value; report it and end this run
            print(f"  The run ended in year {year}. {stop}")
            break
        for s, v in r["attribution"].items():
            window[s] = window.get(s, 0.0) + v
        if year % 10 == 0:
            pub = r["published"]
            hires = pub.get("new_hires", 0.0)
            ratio = pub.get("merger_volume", 0.0) * r["employment"] / hires if hires > 0 else float("nan")
            parts = ", ".join(f"{s} {v:+.2f}" for s, v in sorted(window.items()) if abs(v) >= 0.005)
            print(f"{year:>4} " + " ".join(f.format(r[k]) for k, _, f in COLUMNS)
                  + f"  {ratio:>12.2f}   {parts}")
            window = {}
    return m


def mods(order=(0, 1, 2), **merger_settings):
    made = [Sabotage(), Greenfield(), Mergers(**merger_settings)]
    return [made[i] for i in order]


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        COUNT = int(sys.argv[1])
    run("A. Green-field growth and sabotage", mods()[:2])
    b = run("B. With mergers, closed at the industry", mods())
    run("C. As B, with the sector boundary opened by hand in year 40 (what-if)", mods(),
        events={40: {"perm_sector": 1.0}})
    if COUNT <= 50_000:        # check the order only with 50,000 firms or fewer, where it is quick
        e = run("E. As B, modules listed in the opposite order", mods(order=(2, 1, 0)))
        same = all(x["dk"] == y["dk"] for x, y in zip(b.history, e.history))
        print()
        print(f"B and E give identical differential capitalization in every year: {same}")
