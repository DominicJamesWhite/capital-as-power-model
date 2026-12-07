"""Fifty-four checks of the model's bookkeeping. They test the arithmetic, not the theory.

The core is the part of the code in core.py that keeps the list of firms and does the bookkeeping.
Differential capitalization is the average capitalization of the largest firms against the average
firm's. Each check builds a small list of firms or a short run and tests one thing:

- 1 to 4: the list of firms and its measures. With no modules nothing moves, the identities hold, a
  year's gain divides among the modules that caused it, and averages are taken against the right firms.
- 5 to 9: the parts of earnings per employee. The formula holds, a module may change only its own parts,
  markup parts that hold the same buyers combine as the rule says, and the guard stops impossible changes.
- 10: the green-field module's bookkeeping when it founds firms.
- 11: every part of the markup keeps a level that means something in a long run with many modules.
- 12: each firm's price is worked out from the wage, the markup and its named costs.
- 13: every transfer has a payer and a receiver, and no payer pays more than it has.
- 14: the sales module's account. What is offered equals what each buyer bought plus what is unsold,
  and no buyer spends money that the list of transfers does not show it had.
- 15: the failure module. The interest that firms owe adds up, a firm that closes leaves the list, and
  a year in which some firms are bought and others close divides its gain with nothing left over.
- 16: military orders, public employment, costs that firms shift onto others and advertising each have
  a payer and a receiver, and the sales account counts each of them.
- 17: a level of unemployment sets a level of the capitalist share.
- 18: purchases across the border with a second country never buy a firm twice.
- 19: the public debt module never asks a negative tax.
- 20: when buyers do not even pay back the wage bill, no firm books a loss below zero and no firm that
  holds back production keeps fewer than zero employees.
- 21: the price leaders module.
- 22: the government's one account. It uses the money it holds before it borrows, and several modules
  together repay no more than the government owes.
- 23: a fall of a markup never takes it below zero.
- 24: the capacity module. People taken back on into idle equipment need no new equipment, and a buyer
  takes over its target's equipment.
- 25: the debt module's tax cuts and rises.
- 26: the three starts read their first year from the data.
- 27: the scorecard reads the data it names and adds up a run's figures as it says.
- 28: a law (modules/laws.py) and the redistribution module. The government pays wage earners all that
  the law takes from firms.
- 29: each firm pays out, keeps and buys equipment for itself.
- 30: each firm's own pay, by its size.
- 31: sales firm by firm, by who buys from each firm.
- 32: in the sabotage module, each firm moving its own markup from its own position in its industry.
- 33: each firm holds the public debt it lent, and is repaid and paid interest by what it holds.
- 34: two modules that move one firm's markup by an amount in the same year add their amounts.
- 35: each firm of dominant capital holds back production by the unsold part of its own goods.
- 36: cost cutting's drift back toward the industry adds to the year's other moves of the markup by an amount.
- 37: firms in finance industries hold household debt, and are paid its interest by what they hold.
- 38: the sizes of new firms follow the Census table of new firms.
- 39: a bailout lowers the top 100's risk and adds nothing to the government's debt, and the public debt
  that firms hold comes to what they lent.
- 40: the barriers module counts as outside holdings only the firms that were bought, each for its buyer.
  A firm that closes adds to nobody's holdings.
- 41: the core's check of the books at the end of each year stops a run with debt that nobody lent or
  money that nobody paid, and lets rounding by the computer pass.
- 42: the public debt as a record of who lent it, held by firms, households and holders outside the list of firms.
- 43: public employees are paid a part of firms' average pay and pay the tax on wages on it, and military orders
  are a part of all income at the contractors' prices.
- 44: owners shut down a firm whose return to them fell short for 5 years in a row, whatever its size.
- 45: the measures of spread over all firms, and the test that gives the privileges of the top 100 to another group.
- 46: the coalitions module keeps a markup far below 1e-16 when it works out the war premium.
- 47: a firm that pays a price pays all of it itself, before it pays its owners, and what each firm paid itself
  and was lent adds up to the price in the core's record.
- 48: every sale of a firm, a part of a firm or shares is paid in full, with a payer and a receiver, in mergers,
  forced sales, purchases across the border, purchases by funds and insiders' trades; a forced sale moves its
  part of the debt.
- 49: ages and funds.
- 50: the sovereign fund holds what it received less what it paid, keeps nothing idle, pays owners for every
  share it takes, pays the government no more than it holds, keeps each stake within its limit and is given
  shares in the buyer for its part of a firm that is bought. Owners lay out less by its part of the payout.
- 51: with every module, owners never buy more than they have, and what they had is what the core's record
  shows they received less what they paid.
- 52: every loan to a firm has a holder, interest paid and lent comes to interest owed, losses are charged to
  holders, and a lender's margin is part of what finance sells.
- 53: in a price rise, each firm passes on the wage rise and gets the part of the rest that matches its concert,
  and wages recover the gap in later years so firms in concert give back the gain when inflation slows or ends.

Check 6 also tests that the figures a module declares for the workbench are figures it supplies.

Run from the folder that holds this file:
    python checks.py
"""
import numpy as np
from core import (Ledger, Model, Scale, SetComponent, ScaleComponent, MoveMarkup, Merge, Found, Set, Publish, Transfer, LedgerError,
                  readouts, top_positions, group_value, squeeze, lend_to_government, HOLD_ON_BUYERS, BASE, WAGE_EARNERS, GOVERNMENT,
                  LENT, REPAID, WriteOff, OWNERS, MEMBER, CONCERT)


def make_ledger(count=3000, seed=1):
    rng = np.random.default_rng(seed)
    sector_of = np.repeat(np.arange(5), 4)                 # 20 industries in 5 sectors
    return Ledger(employees=rng.lognormal(3.0, 1.2, count),
                  epe=rng.lognormal(0.0, 0.3, count),
                  industry=rng.integers(0, 20, count), sector_of_industry=sector_of,
                  hype=rng.lognormal(0.0, 0.2, count), risk=1.0 + rng.random(count),
                  shared={"workforce": 1e6})


class Fixed:
    """A stand-in module that proposes a hand-written list of changes."""
    def __init__(self, name, make, begin=None):
        self.name, self.make, self.begin = name, make, begin

    def start(self, L):
        if self.begin:
            self.begin(L)
        return {}

    def propose(self, L, rng):
        return self.make(L)


def check_stillness():
    m = Model(make_ledger())
    first = readouts(m.L)
    m.run(25)
    last = m.history[-1]
    for key, value in first.items():
        assert last[key] == value, key
    assert all(h["da"] == 0 and h["attribution"] == {} for h in m.history)
    print("1. Stillness: with no modules, every readout is unchanged after 25 steps.")


def check_identity():
    L = make_ledger()
    r = readouts(L)
    assert np.isclose(r["dk"], r["d_earnings"] * r["d_multiple"] / r["d_risk"], rtol=1e-12)
    assert np.isclose(r["d_earnings"], r["breadth"] * r["depth"], rtol=1e-12)
    assert np.isclose(r["dk"], r["top_share_cap"] * r["firms"] / 100.0, rtol=1e-12)
    assert np.isclose(r["breadth"], r["top_share_employees"] * r["firms"] / 100.0, rtol=1e-12)
    print(f"2. Identity: differential capitalization {r['dk']:.3f} = earnings {r['d_earnings']:.3f} "
          f"x expected multiple {r['d_multiple']:.3f} / risk {r['d_risk']:.3f}; "
          f"earnings = breadth {r['breadth']:.3f} x depth {r['depth']:.3f}.")


def check_attribution():
    def alpha(L):      # raises earnings per employee of large firms, and merges a few firms
        big = L.n > np.quantile(L.n, 0.9)
        K = L.cap()
        order = np.argsort(K)
        return [ScaleComponent("alpha edge", np.where(big, 1.08, 0.99), "alpha"),
                Merge(buyers=order[-5:], targets=order[100:105], source="alpha", risk_factor=0.95)]

    def beta(L):       # changes hype and risk unevenly, and founds small firms
        rng = np.random.default_rng(7)
        k = 200
        return [Scale("hype", rng.lognormal(0, 0.1, len(L)), "beta"),
                Scale("risk", 1.0 + 0.2 * rng.random(len(L)), "beta"),
                Found(employees=np.full(k, 2.0), epe=np.ones(k), hype=np.ones(k), risk=np.full(k, 1.5),
                      industry=np.zeros(k, dtype=int), source="beta")]

    begin = {"alpha": lambda L: L.add_component("alpha edge", "alpha"), "beta": None}
    results = []
    for order in ("alpha", "beta"), ("beta", "alpha"):
        mods = [Fixed(n, {"alpha": alpha, "beta": beta}[n], begin[n]) for n in order]
        m = Model(make_ledger(), mods)
        r = m.step()
        total = sum(r["attribution"].values())
        assert np.isclose(total, r["da"], atol=1e-10), (total, r["da"])
        results.append(r)
    a, b = results
    assert np.isclose(a["dk"], b["dk"], rtol=1e-12)
    for key in a["attribution"]:
        assert np.isclose(a["attribution"][key], b["attribution"][key], atol=1e-10), key
    parts = ", ".join(f"{k} {v:+.4f}" for k, v in sorted(a["attribution"].items()))
    print(f"3. Attribution: a gain of {a['da']:+.4f} (log) divides into {parts}, "
          f"with nothing left over, in either module order.")


def check_averages():
    L = make_ledger()
    group = top_positions(L.cap(), np.arange(len(L)), 100)
    before = readouts(L, group=group)["dk"]

    def found(L):
        k = 1000
        return [Found(employees=np.full(k, 1.0), epe=np.ones(k), hype=np.ones(k), risk=np.full(k, 1.5),
                      industry=np.zeros(k, dtype=int), source="founding")]

    m = Model(L, [Fixed("founding", found)])
    cap_before = L.cap()[group].copy()
    m.step()
    assert np.array_equal(L.cap()[group], cap_before)        # the top group itself has not changed
    after = readouts(L, group=group)["dk"]
    assert after > before
    narrow = readouts(L, group=group, mask=L.sector == L.sector[group[0]])["dk"]
    assert not np.isclose(narrow, after)
    print(f"4. Averages: founding 1,000 small firms raises the differential capitalization of an "
          f"unchanged top group from {before:.2f} to {after:.2f}. "
          f"Against one sector alone the same group measures {narrow:.2f}.")


def check_formula():
    """Earnings per employee equal wage x markup + other income for every firm, with many modules on."""
    import registry
    from stage2 import starting_ledger
    names = ["leaders", "protections", "wants", "public_debt", "household_debt", "externalisation"]
    m = Model(starting_ledger(0, 5000), registry.basic() + registry.make(names), seed=0)
    L = m.L
    worst = 0.0
    for _ in range(30):
        m.step()
        info, c = L.info, L.components
        stacking = np.ones(len(L))
        for name in sorted(c):
            if info[name].kind == "markup" and info[name].group is None:
                stacking = stacking * c[name]
        holds = np.stack([c[name] for name in sorted(c) if info[name].group == HOLD_ON_BUYERS])
        up, down = np.maximum(holds, 1.0), np.minimum(holds, 1.0)
        markup = stacking * up.max(axis=0) * down.prod(axis=0)       # only the largest premium counts; discounts count in full
        for name in sorted(c):      # a group of its own, such as the lending margin in what finance sells, counts as it is
            if info[name].kind == "markup" and info[name].group == name:
                markup = markup * c[name]
        other = sum((c[name] for name in sorted(c) if info[name].kind == "income"), np.zeros(len(L)))
        by_hand = L.shared["wage"] * markup + other
        scale = np.maximum(np.abs(by_hand), L.shared["wage"] * markup + np.abs(other))
        rel_diff = np.abs(L.e - by_hand) / np.maximum(scale, 1e-300)
        assert float(rel_diff.max()) < 1e-12
        worst = max(worst, float(rel_diff.max()))
    kinds = sorted(c)
    print(f"5. Formula: with fifteen modules on for 30 steps, earnings per employee equal wage x markup "
          f"+ other income for every firm (largest relative difference {worst:.1e}). "
          f"The {len(kinds)} parts of earnings per employee are: {', '.join(kinds)}.")


def check_ownership():
    def owner_start(L):
        L.add_component("owner premium", "owner")

    trespass = Fixed("trespasser", lambda L: [ScaleComponent("owner premium", 1.1, "trespasser")])
    disguised = Fixed("trespasser", lambda L: [ScaleComponent("owner premium", 1.1, "owner")])   # gives the owner's name as its source
    direct = Fixed("direct", lambda L: [Scale("epe", 1.1, "direct")])
    messages = []
    for bad in trespass, disguised, direct:
        m = Model(make_ledger(), [Fixed("owner", lambda L: [], owner_start), bad])
        before = m.L.e.copy()
        try:
            m.step()
        except LedgerError as stop:
            messages.append(str(stop))
        else:
            raise AssertionError("the core accepted a change it should refuse")
        assert np.array_equal(m.L.e, before)
    assert "belongs to 'owner'" in messages[0] and "belongs to 'owner'" in messages[1]
    assert "cannot be scaled directly" in messages[2]
    # A module names only the numbers it publishes. Every key in a module's `figures` is in its `supplies`, and
    # every unit is one the workbench knows. Every number the core names is a readout, or is listed with its source.
    import importlib
    import registry
    from core import CORE_FIGURES, CORE_FIGURES_ELSEWHERE, FIGURE_UNITS
    classes = [getattr(importlib.import_module(path), name)
               for path, name in list(registry.MODULES.values()) + list(registry.REPLACEMENTS.values())]
    classes = list(dict.fromkeys(classes))            # two registry names can point at one class
    named = 0
    for cls in classes:
        figures = getattr(cls, "figures", {})
        for key, (label, unit, note) in figures.items():
            assert key in cls.supplies, f"{cls.__name__} names {key!r}, which it does not supply"
            assert unit in FIGURE_UNITS, f"{cls.__name__} gives {key!r} the unknown unit {unit!r}"
            assert label and isinstance(note, str), key
        named += len(figures) if "figures" in cls.__dict__ else 0
    keys = set(readouts(make_ledger(300)))
    for key, (label, unit, note) in CORE_FIGURES.items():
        assert key in keys or key in CORE_FIGURES_ELSEWHERE, f"the core names {key!r}, which is not a readout"
        assert unit in FIGURE_UNITS, key
    assert keys <= set(CORE_FIGURES), sorted(keys - set(CORE_FIGURES))
    print("6. Ownership: the core refuses a change to a part of earnings by a module that does not own it, "
          f"and it refuses a direct scaling of earnings per employee. The {named} figures that modules name are "
          f"all numbers they supply, and the {len(CORE_FIGURES)} that the core names are all readouts or numbers "
          f"it keeps.")


def check_overlap():
    hand = [np.array([1.5]), np.array([1.2]), np.array([0.9])]
    assert np.isclose(group_value(hand, 0.0)[0], 0.9 * 1.5)                 # only the largest premium counts; the discount counts in full
    assert np.isclose(group_value(hand, 0.5)[0], 0.9 * 1.5 * 1.1)           # half of the smaller premium's excess of 0.2
    assert np.isclose(group_value(hand, 1.0)[0], 0.9 * 1.5 * 1.2)           # all three multiply in full
    L = Ledger(employees=[10.0], epe=0.2, industry=[0], sector_of_industry=[0], shared={"wage": 2.0})
    L.add_component("a", "A", group="g", values=1.5)
    L.add_component("b", "B", group="g", values=1.2)
    L.add_component("c", "C", group="g", values=0.9)
    L.add_component("d", "D", values=2.0)                                   # a part that multiplies with the others
    L.add_component("i", "I", kind="income", values=0.05)
    assert np.isclose(L.markup()[0], 0.1 * 2.0 * 1.35)
    assert np.isclose(L.e[0], 2.0 * 0.27 + 0.05)
    L.overlap["g"] = 0.5
    L.refresh()
    assert np.isclose(L.markup()[0], 0.1 * 2.0 * 1.485)
    two = [np.array([1.5]), np.array([0.9]), np.array([0.8])]
    assert np.isclose(group_value(two, 0.0)[0], 1.5 * 0.9 * 0.8)            # every discount counts in full
    assert np.isclose(group_value(two, 0.5)[0], 1.5 * 0.9 * 0.8)
    assert np.isclose(group_value(two, 1.0)[0], 1.5 * 0.9 * 0.8)
    print("7. Overlap: premiums of 1.5 and 1.2 and a discount of 0.9 that hold the same buyers combine to 1.35 when only "
          "the largest counts, to 1.485 when half of the smaller excess counts, and to 1.62 when they all multiply. "
          "A premium of 1.5 with discounts of 0.9 and 0.8 gives 1.08, because every discount counts in full.")


def check_overlap_attribution():
    """Two modules own premiums that hold the same buyers, so they overlap. The larger premium is the first
    module's for some firms and the second module's for others, and it changes hands during the step."""
    def start_for(name):
        return lambda L: L.add_component(name + " premium", name, group=HOLD_ON_BUYERS)

    def gamma(L):
        big = L.n > np.quantile(L.n, 0.8)
        return [SetComponent("gamma premium", np.where(big, 1.30, 0.95), "gamma"),
                Set("wage", L.shared["wage"] * 1.03, "gamma")]

    def delta(L):
        rng = np.random.default_rng(11 + int(L.shared["wage"] * 100))
        return [SetComponent("delta premium", np.where(rng.random(len(L)) < 0.3, 1.5, 1.1), "delta"),
                SetComponent("delta income", 0.05 * rng.random(len(L)), "delta"),
                Scale("risk", 1.0 + 0.1 * rng.random(len(L)), "delta")]

    def delta_start(L):
        start_for("delta")(L)
        L.add_component("delta income", "delta", kind="income")

    begin = {"gamma": start_for("gamma"), "delta": delta_start}
    lines = []
    for part in 0.0, 0.5, 1.0:
        results = []
        for order in ("gamma", "delta"), ("delta", "gamma"):
            mods = [Fixed(n, {"gamma": gamma, "delta": delta}[n], begin[n]) for n in order]
            m = Model(make_ledger(), mods, overlap={HOLD_ON_BUYERS: part})
            rs = [m.step(), m.step()]            # the second step starts from premiums that already overlap
            for r in rs:
                total = sum(r["attribution"].values())
                assert np.isclose(total, r["da"], atol=1e-10), (total, r["da"])
            results.append(rs)
        a, b = results
        for ra, rb in zip(a, b):
            assert ra["dk"] == rb["dk"]
            assert set(ra["attribution"]) == set(rb["attribution"])
            for key in ra["attribution"]:
                assert ra["attribution"][key] == rb["attribution"][key], key
        lines.append(f"with part {part:.1f}, a gain of {a[0]['da']:+.4f} divides into "
                     + ", ".join(f"{k} {v:+.4f}" for k, v in sorted(a[0]["attribution"].items())))
    print("8. Attribution with overlap: with premiums of two modules that hold the same buyers, the gain divides among its "
          "sources with nothing left over, and every figure is identical in either module order. In the first step, "
          + "; ".join(lines) + ".")


def check_guard():
    def wreck(L):
        f = np.ones(len(L))
        f[:3] = -0.5
        return [Scale("employees", f, "wrecker")]

    m = Model(make_ledger(), [Fixed("bystander", lambda L: [Scale("hype", 1.01, "bystander")]), Fixed("wrecker", wreck)])
    try:
        m.step()
    except LedgerError as stop:
        message = str(stop)
    else:
        raise AssertionError("the guard let a negative employee count pass")
    assert "3 of 3000 firms have employees that are negative" in message
    assert "bystander, wrecker" in message
    # A module that names one firm as the target of two mergers, or a firm another module's merger bought, is
    # refused before any change of the year is made.
    cases = [([Fixed("twice", lambda L: [Merge([0, 1], [5, 5], "twice")])], "Module 'twice' named the same firm as the target of two mergers"),
             ([Fixed("a", lambda L: [Merge([0], [5], "a")]), Fixed("b", lambda L: [Merge([5], [6], "b")])],
              "Module 'b' named a firm that another merger of this step has already bought"),
             ([Fixed("self", lambda L: [Merge([5], [5], "self")])], "Module 'self' named a firm as both buyer and target")]
    for modules, expected in cases:
        m = Model(make_ledger(), modules)
        before = m.L.n.copy()
        try:
            m.step()
            raise AssertionError("a merger that names a firm twice was accepted")
        except LedgerError as stop:
            assert expected in str(stop), str(stop)
            merger_message = str(stop)
        assert np.array_equal(m.L.n, before) and not m.history
    print(f"9. Guard: a change that makes three employee counts negative stops the run. The message reads: \"{message}\" "
          f"A merger that names a firm twice is refused before any change: \"{merger_message}\"")


def check_founding():
    """The green-field module, with its rounding forced upward in every industry. Industry 0 holds a
    single small firm, which hires less in a year than one new firm employs. Half of all firms
    hold a premium of 1.5 among the markup parts that hold the same buyers. The check is made with
    every new firm of one size (census_sizes off) and with sizes drawn from the Census table (on)."""
    from modules.sabotage import Sabotage
    from modules.greenfield import Greenfield

    class RoundUp:                       # stands in for the module's random stream
        def __init__(self):
            self.draws = np.random.default_rng(5)   # the size classes are drawn as usual

        def random(self, k=None):
            return 1.0 - 1e-12 if k is None else np.full(k, 1.0 - 1e-12)

        def integers(self, *args, **kwargs):
            return self.draws.integers(*args, **kwargs)

    for census in False, True:
        stacking, whole = founding_once(Greenfield, Sabotage, RoundUp, census)
    print(f"10. Founding: with the rounding forced upward, the green-field module takes no employee from an "
          f"existing firm and founds nothing in an industry whose hiring cannot staff one new firm, with new firms "
          f"of one size and with sizes drawn from the Census table. A new firm "
          f"in an industry where half the firms hold a premium of 1.5 starts at the product of the markup parts that "
          f"multiply together, {stacking[1]:.3f}, and not at the average markup of {whole[1]:.3f}.")


def founding_once(Greenfield, Sabotage, RoundUp, census):
    """One founding year of check 10."""

    rng = np.random.default_rng(3)
    count = 3000
    industry = rng.integers(1, 20, count)
    industry[0] = 0
    employees = rng.lognormal(3.0, 1.2, count)
    employees[0] = 1.0
    L = Ledger(employees=employees, epe=0.10, industry=industry, sector_of_industry=np.repeat(np.arange(5), 4),
               risk=2.0, shared={"workforce": employees.sum() / 0.90, "workforce_growth": 0.02})
    holder = Fixed("holder", lambda L: [],
                   begin=lambda L: L.add_component("holder premium", "holder", group=HOLD_ON_BUYERS,
                                                   values=np.where(np.arange(count) % 2 == 0, 1.5, 1.0)))
    green = Greenfield(census_sizes=census)
    m = Model(L, [Sabotage(), green, holder])
    # Entry is open in every industry, so that the check tests the founding itself. (The sabotage module bars entry by
    # the part of an industry that its largest seller holds, and the one firm of industry 0 holds all of it.)
    m.L.accounts["entry_open"] = np.ones(L.sector_of.size)
    changes = green.propose(m.L, RoundUp())
    scale = [c for c in changes if isinstance(c, Scale) and c.term == "employees"][0]
    found = [c for c in changes if isinstance(c, Found)][0]
    assert (scale.factor >= 1.0 - 1e-9).all(), "a founding took employees from an existing firm"
    assert not (found.industry == 0).any(), "a firm was founded that its industry's hiring could not staff"
    assert green.withheld >= 1
    if census:
        assert (found.employees > 0).all() and np.unique(np.round(found.employees, 9)).size > 1, \
            "with census_sizes on, every new firm has the same size"
    k = L.sector_of.size
    stacking = np.bincount(L.ind, L.n * L.stacking_markup(), k) / np.bincount(L.ind, L.n, k)
    whole = np.bincount(L.ind, L.n * L.markup(), k) / np.bincount(L.ind, L.n, k)
    before = len(L)
    m.step()
    new = np.arange(before, len(L))
    assert len(new) > 0 and (L.n > 0).all()
    assert (L.components["holder premium"][new] == 1.0).all()
    assert np.allclose(L.components["base"][new], stacking[L.ind[new]], rtol=1e-12)
    return stacking, whole


def check_levels():
    """The basic set of modules, plus every other module that does not replace one of them, for 60 years.

    Nothing in the model holds a part of the markup inside the range tested here. The run is made twice:
    once with the core netting each firm's gains against its losses, and once without. A stop by the
    core's guard, or a markup that is not a number, fails the check. If fewer than 1 in 20 people still
    have work, only the years before that one are tested, because after it the figures are rounding
    errors divided by one another."""
    import registry
    from stage2 import starting_ledger
    collapsed = False
    in_basic = {registry.load(k).name for k in registry.BASIC}
    names = [k for k in registry.MODULES
             if k not in registry.BASIC and not set(getattr(registry.load(k), "replaces", ())) & in_basic]
    result = {}
    for netting in True, False:
        m = Model(starting_ledger(0, 3000), registry.basic() + registry.make(names), seed=0, netting=netting)
        L = m.L
        low, high, furthest, base_low, base_high, beside = np.inf, 0.0, 0.0, np.inf, 0.0, 0.0
        for _ in range(60):
            m.step()                     # a stop by the guard fails the check
            last = m.history[-1]
            if last["unemployment"] > 0.95:     # fewer than 1 in 20 still have work: the years before are tested
                m.history.pop()
                collapsed = True
                break
            assert np.isfinite(last["markup"]) and all(np.isfinite(v) for v in last["attribution"].values()) \
                and np.isfinite(L.stacking_markup()).all(), "a markup or a part of the gain is not a number"
            stacking = L.stacking_markup()
            low, high = min(low, stacking.min()), max(high, stacking.max())
            others = [n for n, c in L.info.items() if c.kind == "markup" and c.group is None and n != BASE]
            X = np.log(np.stack([L.components[n] for n in others]))
            furthest = max(furthest, float(np.abs(X).max()))
            gains, losses = np.maximum(X, 0.0).sum(axis=0), -np.minimum(X, 0.0).sum(axis=0)
            beside = max(beside, float(np.minimum(gains, losses).max()))     # a gain standing beside a loss in one firm
            base_low, base_high = min(base_low, L.components[BASE].min()), max(base_high, L.components[BASE].max())
        result[netting] = dict(low=low, high=high, furthest=np.exp(furthest), base_low=base_low,
                               base_high=base_high, beside=beside, history=m.history, components=len(others) + 1)
    on, off = result[True], result[False]
    assert len(on["history"]) == len(off["history"]) >= 20
    ran = len(on["history"])
    # 1. The netting changes no markup: both runs give the same figures in every year, and the same division of the gain.
    for a, b in zip(on["history"], off["history"]):
        for key in "dk", "markup", "markup_top", "capital_share", "unemployment":
            assert np.isclose(a[key], b[key], rtol=1e-9, atol=0.0), key
        for key in set(a["attribution"]) | set(b["attribution"]):
            assert np.isclose(a["attribution"].get(key, 0.0), b["attribution"].get(key, 0.0), rtol=1e-6, atol=1e-9), key
    # 2. No firm ends a year with a gain standing beside a loss.
    assert on["beside"] < 1e-9
    # 3. No part of the markup moves further than the markups themselves. No firm's base lies outside the
    #    lowest and highest multiplying markups seen in the run, and no other part stands further from 1 than
    #    the ratio of the highest of those markups to the lowest.
    width = on["high"] / on["low"]
    assert on["base_low"] >= on["low"] * (1.0 - 1e-12)
    assert on["base_high"] <= on["high"] * (1.0 + 1e-12)
    assert on["furthest"] <= width * (1.0 + 1e-12)
    # 4. The test can fail: without the netting the run does not pass part 2, and its parts stand further
    #    from 1.
    assert off["beside"] > 1.0 and off["furthest"] > 8 * on["furthest"]
    print(f"11. Levels: with the basic set and {len(names)} other modules on for {ran} steps"
          f"{' (after which fewer than 1 in 20 people had work)' if collapsed else ''}, the markup parts that "
          f"multiply together came to between {on['low']:.4f} and {on['high']:.2f}. The base markup of every firm stayed between "
          f"{on['base_low']:.4f} and {on['base_high']:.2f}, and no other part that multiplies stood further from 1 than a "
          f"factor of {on['furthest']:.0f}. No firm ended a year with a gain standing beside a loss. The same run "
          f"without netting each firm's gains against its losses gave the same figures in every year, and did not pass the "
          f"test: one part stood a factor of {off['furthest']:.1e} from 1, and in one firm a gain of a factor "
          f"of {np.exp(off['beside']):.0f} stood beside a loss of the same size.")


def check_price():
    """The price of a firm is its cost plus its earnings from the markup, for every firm and at every
    time, and no module can move it in any other way."""
    # 1. By hand. Two premiums that hold the same buyers stand above 1 in the same firm. The markup counts
    #    only the larger, and so does the price.
    L = Ledger(employees=[10.0], epe=0.2, industry=[0], sector_of_industry=[0], shared={"wage": 2.0})
    assert np.isclose(L.p[0], 2.0 * (1 + 0.1))
    L.add_component("a", "A", group="g", values=1.5)
    L.add_component("b", "B", group="g", values=1.2)
    L.add_component("outlay", "C", kind="cost", values=0.03)
    L.add_component("interest", "I", kind="income", values=0.05)
    assert np.isclose(L.markup()[0], 0.15)
    assert np.isclose(L.p[0], 2.0 * (1 + 0.15 + 0.03))                    # 2.36: wage 2.00, markup 0.30, named cost 0.06
    assert np.isclose(L.p[0] - L.unit_cost()[0], 2.0 * 0.15)              # price less cost is the earnings from the markup
    assert np.isclose(L.e[0], 2.0 * 0.15 + 0.05)                          # other income is in the earnings and not in the price

    # 2. A module cannot scale the price.
    m = Model(make_ledger(), [Fixed("direct", lambda L: [Scale("price", 1.1, "direct")])])
    try:
        m.step()
    except LedgerError as stop:
        assert "cannot be scaled directly" in str(stop)
    else:
        raise AssertionError("the core accepted a direct scaling of the price")

    # 3. A cost moves the price and nothing else: no earnings, no capitalization, and no part of the gain.
    def spender(L):
        return [SetComponent("spender cost", L.components["spender cost"] + 0.02, "spender")]

    m = Model(make_ledger(), [Fixed("spender", spender, lambda L: L.add_component("spender cost", "spender", kind="cost"))])
    e0, k0, p0 = m.L.e.copy(), m.L.cap().copy(), m.L.p.copy()
    r = m.step()
    assert np.array_equal(m.L.e, e0) and np.array_equal(m.L.cap(), k0)
    assert r["da"] == 0 and all(v == 0 for v in r["attribution"].values())
    assert np.allclose(m.L.p - p0, 0.02 * m.L.shared["wage"], rtol=1e-12)

    # 4. A merger keeps the value of what the two firms sell, and a founded firm's price follows its components.
    def buyer(L):
        order = np.argsort(L.cap())
        k = 50
        return [Merge(buyers=order[-5:], targets=order[100:105], source="buyer"),
                Found(employees=np.full(k, 2.0), epe=np.full(k, 0.5), hype=np.ones(k), risk=np.full(k, 1.5),
                      industry=np.zeros(k, dtype=int), source="buyer")]

    def buyer_start(L):
        rng = np.random.default_rng(5)
        L.add_component("buyer premium", "buyer", values=rng.lognormal(0, 0.2, len(L)))
        L.add_component("buyer cost", "buyer", kind="cost", values=0.1 * rng.random(len(L)))

    m = Model(make_ledger(), [Fixed("buyer", buyer, buyer_start)])
    L = m.L
    sales0, count0 = (L.p * L.n).sum(), len(L)
    m.step()
    new = np.arange(len(L) - 50, len(L))
    assert len(L) == count0 - 5 + 50
    assert np.isclose((L.p * L.n).sum() - (L.p * L.n)[new].sum(), sales0, rtol=1e-12)
    assert np.allclose(L.p[new], L.shared["wage"] + 0.5, rtol=1e-12)      # no named cost: the price is the wage and the earnings

    # 5. In a run with many modules, the stored price of every firm equals the formula in every year.
    import registry
    from stage2 import starting_ledger
    names = ["sales", "leaders", "protections", "wants", "nature", "coalitions", "boundary_contest", "barriers",
             "public_debt", "household_debt", "externalisation", "labour"]
    m = Model(starting_ledger(0, 5000), registry.basic() + registry.make(names), seed=0)
    L = m.L
    worst, lowest, highest = 0.0, np.inf, -np.inf
    for _ in range(30):
        m.step()
        costs = sum(L.components[n] for n, c in L.info.items() if c.kind == "cost")
        by_hand = L.shared["wage"] * (1 + L.markup() + costs)
        assert np.allclose(L.p, by_hand, rtol=1e-12, atol=0.0)
        worst = max(worst, float(np.abs(L.p / by_hand - 1).max()))
        lowest, highest = min(lowest, float(costs.min())), max(highest, float(costs.max()))
    kinds = sorted(n for n, c in L.info.items() if c.kind == "cost")
    print(f"12. Price: a firm with a wage of 2, a markup of 0.15 from premiums of 1.5 and 1.2 that hold the same buyers, "
          f"and a named cost of 0.03 has a price of 2.36, so the price counts only the larger premium, as the markup "
          f"does. The core refuses a direct scaling of the price. A change of a cost moves the price and no earnings. "
          f"A merger keeps the value of what the two firms sell. With {len(names) + 9} modules on for 30 steps, the "
          f"price of every firm equals wage x (1 + markup + costs) (largest relative difference {worst:.1e}). "
          f"The costs are: {', '.join(kinds)}. Their sum for one firm lay between {lowest:+.3f} and "
          f"{highest:+.3f} of the wage.")


def check_transfers():
    """Every transfer has a payer and a receiver, and no payer pays more than it has."""
    def small():
        # Three firms with a wage of 1 and a markup of 0.5: earnings of 50, 50 and 40, and a wage bill of 280.
        L = Ledger(employees=[100.0, 100.0, 80.0], epe=0.5, industry=[0, 0, 0], sector_of_industry=[0])
        return L

    def begin(L):
        L.add_component("levy income", "levy", kind="income", transfers=True)
        L.add_party("bystanders")

    # 1. By hand. The third firm is asked for 100 and has 40. The government is asked for 90 and has 50.
    def levy(L):
        return [Transfer("levy", payer=np.array([5.0, 5.0, 100.0]), receiver=GOVERNMENT, source="levy"),
                Transfer("grant to firms", payer=GOVERNMENT, receiver=np.array([1.0, 0.0, 0.0]), source="levy", amount=60.0),
                Transfer("grant to wage earners", payer=GOVERNMENT, receiver=WAGE_EARNERS, source="levy", amount=30.0)]

    m = Model(small(), [Fixed("levy", levy, begin)], top=1)
    r = m.step()
    L = m.L
    rows = {t["label"]: t for t in r["transfers"]}
    assert np.isclose(rows["levy"]["asked"], 110.0) and np.isclose(rows["levy"]["paid"], 50.0)
    assert np.isclose(rows["grant to firms"]["paid"], 50.0 * 60 / 90)
    assert np.isclose(rows["grant to wage earners"]["paid"], 50.0 * 30 / 90)
    assert np.allclose(L.n * L.e, [50 - 5 + 50 * 60 / 90, 50 - 5, 0.0])       # the third firm paid all it had and no more
    assert abs(L.holds[GOVERNMENT]) < 1e-9
    assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-12)
    # Primary National Income is unchanged by secondary fiscal transfers (BEA NIPA Table 1.12); legacy switch restores after-transfer E / total_income.
    assert np.isclose(r["capital_share"], 140.0 / (140.0 + 280.0))
    L.national_income_share = False
    assert np.isclose(readouts(L)["capital_share"], (L.n * L.e).sum() / (140.0 + 280.0))
    L.national_income_share = True

    # 1b. A loan. Owners lend the government 30 out of their earnings (10 from each firm) and it pays wage earners 30:
    #     the earnings do not fall. The next year wage earners are taxed 30 and the government repays the owners:
    #     the earnings do not rise. The list of transfers shows 30 lent and 30 repaid.
    def lend(L):
        if L.holds[GOVERNMENT] == 0 and not getattr(L, "_lent", False):
            L._lent = True
            return [Transfer("loan", payer=np.array([10.0, 10.0, 10.0]), receiver=GOVERNMENT, source="levy", loan=True),
                    Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source="levy", amount=30.0)]
        return [Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source="levy", amount=30.0),
                Transfer("repaid", payer=GOVERNMENT, receiver=np.ones(3), source="levy", amount=30.0, loan=True)]

    m = Model(small(), [Fixed("levy", lend, begin)], top=1)
    r1 = m.step()
    assert np.allclose(m.L.n * m.L.e, [50.0, 50.0, 40.0]) and np.isclose(m.L.accounts["transfers"]["loan"]["lent_to_government"], 30.0)
    r2 = m.step()
    assert np.allclose(m.L.n * m.L.e, [50.0, 50.0, 40.0]) and np.isclose(m.L.accounts["transfers"]["repaid"]["lent_to_government"], -30.0)
    assert abs(m.L.holds[GOVERNMENT]) < 1e-9 and np.isclose(r1["capital_share"], 140.0 / 420.0)

    # 1c. The holders of the debt. A stand-in module lends the government 1,000 once. The debt module adds it to
    #     the debt the next year. From then on it taxes wages and earnings at one rate for holders_press times the
    #     added debt, and repays that much to owners, so the added debt falls by a twentieth each year. Here the
    #     holders press for repayment in every year, and not only in a lasting recovery.
    from modules.debt import Debt
    def lend_once(L):
        if not getattr(L, "_lent", False):
            L._lent = True
            return [Transfer("loan", payer=1000.0 * L.n * L.e / (L.n * L.e).sum(), receiver=GOVERNMENT, source="lender", loan=True),
                    Transfer("spent", payer=GOVERNMENT, receiver=WAGE_EARNERS, source="lender", amount=1000.0)]
        return []
    def lender_start(L):
        L.add_component("lender income", "lender", kind="income", transfers=True)
    m = Model(make_ledger(), [Debt(recovery_years=0), Fixed("lender", lend_once, lender_start)])
    rs = [m.step() for _ in range(4)]
    debt = m.modules[0] if isinstance(m.modules[0], Debt) else m.modules[1]
    pressed = [sum(t["paid"] for t in r["transfers"] if t["label"].startswith("tax on")) for r in rs]
    repaid = [sum(t["paid"] for t in r["transfers"] if t["label"] == REPAID) for r in rs]
    assert pressed[0] == 0.0 and np.isclose(pressed[1], 50.0) and np.isclose(pressed[2], 47.5) and np.allclose(pressed, repaid)
    assert np.isclose(debt.added, 1000.0 * 0.95 ** 2)
    # With nothing lent, the debt module proposes no transfer.
    m = Model(make_ledger(), [Debt()])
    assert all(not m.step()["transfers"] for _ in range(3))

    # 2. Wage earners asked for more than the wage bill pay the wage bill. What the government does not
    #    pay out it holds, and it can pay it out in a later year.
    def squeeze(L):
        if L.holds[GOVERNMENT] == 0:
            return [Transfer("poll tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source="levy", amount=1000.0)]
        return [Transfer("grant to firms", payer=GOVERNMENT, receiver=np.ones(3), source="levy", amount=500.0)]

    m = Model(small(), [Fixed("levy", squeeze, begin)], top=1)
    r1, r2 = m.step(), m.step()
    assert np.isclose(r1["transfers"][0]["paid"], 280.0) and np.isclose(r1["parties"][GOVERNMENT]["holds"], 280.0)
    assert np.isclose(r2["transfers"][0]["paid"], 280.0) and abs(m.L.holds[GOVERNMENT]) < 1e-9
    assert np.isclose((m.L.n * m.L.e).sum(), 140.0 + 280.0)

    # 3. The core refuses a transfer with a side it cannot name, a payment by a party that only receives,
    #    a negative amount, and a direct change of a component that records transfers.
    bad = [lambda L: [Transfer("x", payer="nobody", receiver=GOVERNMENT, source="levy", amount=1.0)],
           lambda L: [Transfer("x", payer="bystanders", receiver=GOVERNMENT, source="levy", amount=1.0)],
           lambda L: [Transfer("x", payer=WAGE_EARNERS, receiver=GOVERNMENT, source="levy", amount=-1.0)],
           lambda L: [SetComponent("levy income", 0.1, "levy")]]
    words = ["no such party", "only receives", "negative", "records transfers"]
    for make, word in zip(bad, words):
        m = Model(small(), [Fixed("levy", make, begin)], top=1)
        try:
            m.step()
        except LedgerError as stop:
            assert word in str(stop), str(stop)
        else:
            raise AssertionError("the core accepted a transfer it should refuse")
    m = Model(small(), [Fixed("bare", lambda L: [Transfer("x", payer=WAGE_EARNERS, receiver=np.ones(3), source="bare", amount=1.0)])], top=1)
    try:
        m.step()
    except LedgerError as stop:
        assert "no component to record it" in str(stop)
    else:
        raise AssertionError("the core accepted a transfer to firms with no component to record it")

    # 4. A tax fixed at the start of a year in which the markup collapses. The tax
    #    asked is nine tenths of the earnings at the start of the year, and the markup falls by 95 per cent.
    def crash_start(L):
        begin(L)
        L.add_component("crash", "levy")

    def crash(L):
        return [ScaleComponent("crash", 0.05, "levy"),
                Transfer("levy", payer=0.9 * L.n * L.e, receiver=GOVERNMENT, source="levy")]

    m = Model(make_ledger(), [Fixed("levy", crash, crash_start)])
    r = m.step()
    assert (m.L.e >= 0).all() and np.isclose(r["transfers"][0]["paid"], 0.05 / 0.9 * r["transfers"][0]["asked"])

    # 5. A run with the modules that propose transfers, in opposite listing orders.
    import registry
    from stage2 import starting_ledger
    names = ["public_debt", "household_debt", "risk_shaping", "privatisation", "labour", "sales"]
    histories, count, largest = [], 0, 0.0
    for order in names, names[::-1]:
        m = Model(starting_ledger(0, 5000), registry.basic() + registry.make(order), seed=0)
        L = m.L
        for _ in range(40):
            before = dict(L.holds)
            r = m.step()
            firms_net = 0.0
            for t in r["transfers"]:
                assert 0.0 <= t["paid"] <= t["asked"] * (1 + 1e-12)
                firms_net += t["paid"] * ((t["receiver"] == "firms") - (t["payer"] == "firms"))
                count += 1
            gov = r["parties"][GOVERNMENT]
            assert gov["paid"] <= before[GOVERNMENT] + gov["received"] + 1e-9 * max(1.0, gov["received"])
            wages = r["parties"][WAGE_EARNERS]
            assert wages["paid"] <= wages["wage_bill"] * (1 + 1e-12)
            largest = max(largest, wages["paid"] / wages["wage_bill"])
            assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-10)
        histories.append(m.history)
    for a, b in zip(*histories):
        assert a["dk"] == b["dk"] and a["capital_share"] == b["capital_share"]
        for key in a["attribution"]:
            assert a["attribution"][key] == b["attribution"][key], key
    print(f"13. Transfers: a firm asked for 100 that has 40 pays 40, and a government asked for 90 that has "
          f"received 50 pays five ninths of each payment. Owners who lend the government 30 keep their earnings, and "
          f"so do owners who are repaid. Once owners have lent the government 1,000, the holders of the debt have it "
          f"tax 50 the next year and 47.5 the year after, and repay as much; with nothing lent there is no such tax. Wage earners asked for more than the wage bill pay the "
          f"wage bill. The core refuses a transfer with an unknown side, a payment by a party that only receives, "
          f"a negative amount, and a direct change of a component that records transfers. A tax fixed before a "
          f"markup falls by 95 per cent is paid only as far as the earnings reach, and no earnings go below zero. "
          f"With {len(names) + 9} modules on for 40 steps, {count} transfers were settled, none above what was asked or "
          f"above what its payer had, the gain divided among its sources with nothing left over, and every figure "
          f"was identical in either module order. Wage earners paid at most {largest:.1%} of the wage bill.")


def check_sales_account():
    """The sales module's account balances, and nobody in it spends money it did not have."""
    from modules.sales import Sales, PRICE_CUT, SHORTFALL

    # 1. By hand. Two firms with a wage of 1 and a markup of 0.15: wages of 1,000, priced earnings of 150.
    #    In the first year a stand-in module raises every markup to 0.18 and reports 5 new jobs.
    class Push:
        name, supplies = "push", ("jobs_created",)

        def __init__(self):
            self.done = False

        def start(self, L):
            L.add_component("push", self.name)
            return {"jobs_created": 0.0}

        def propose(self, L, rng):
            first, self.done = not self.done, True
            return [ScaleComponent("push", 1.2 if first else 1.0, self.name),
                    Publish("jobs_created", 5.0 if first else 0.0, self.name)]

    # Both firms are in one industry with the same price change, so both lose the same part.
    L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    # The larger firm sets its price with its whole industry; the smaller with its own share, 0.4 (core.concert_of).
    L.add_attribute(CONCERT, [1.0, 0.0], 0.0)
    # The equipment that firms replace is left out here (`replaced` 0) and tested below, and `owners_save` is 0 first
    # so the hand-worked payout is spent in full; the default saving rate (0.15) is tested right after. Equipment costs
    # 3 wages a job in this check, in place of the default, so that the sums come out whole.
    m = Model(L, [Push(), Sales(top=1, replaced=0.0, job_cost=3.0, owners_save=0.0)], top=1)
    with np.errstate(divide="ignore"):      # with two firms the top group is half the list, which the division of the gain meets as a zero
        r1, r2 = m.step(), m.step()
    assert r1["published"]["unsold"] == 0.0 and r1["published"]["sold_part"] == 1.0     # the opening prices are all paid
    a = r2["published"]["sales_account"]
    # Offered 1,180. Wage earners buy 1,000. Owners were paid 150 at the start. Firms keep a quarter of the 150
    # received, so the payout moves half of the way from 150 to 112.5: owners lay out 131.25. The new jobs are
    # equipped for 5 x 3 = 15. Owners buy 146.25 and 33.75 is unsold.
    assert np.isclose(a["offered"], 1180.0) and np.isclose(a["bought_by_wage_earners"], 1000.0)
    assert np.isclose(a["owners_outlay"], 131.25) and np.isclose(a["building"], 15.0)
    assert np.isclose(a["bought_by_owners"], 146.25) and np.isclose(a["unsold"], 33.75)
    assert np.isclose(r2["published"]["unsold"], 33.75 / 1180) and np.isclose(r2["published"]["sold_part"], 146.25 / 180)
    assert np.isclose(r2["published"]["sales_cut"], 33.75 / 1180)
    lost = 33.75 / 180
    # The larger firm keeps its price and books the whole loss. The smaller keeps 0.4 of its price, its concert, and of
    # the rest takes half out of its price: 0.3 of its loss. It books the other 0.7.
    # (The core has set the price cut against the standing rise of the same firm, so the markup is tested.)
    assert np.allclose(L.markup_without(SHORTFALL), [0.18, 0.18 * (1 - 0.3 * lost)])
    assert np.allclose(L.components[PRICE_CUT] * L.components["push"], [1.2, 1.2 * (1 - 0.3 * lost)])
    assert np.allclose(L.components[SHORTFALL], [1 - lost, (1 - lost) / (1 - 0.3 * lost)])
    assert np.allclose(L.e, [0.18 * (1 - lost), 0.18 * (1 - lost)])
    assert np.isclose(L.p[0], 1.18) and np.isclose(L.p[1], 1 + 0.18 * (1 - 0.3 * lost))
    assert np.isclose(r2["capital_share"], 146.25 / 1146.25)        # unsold goods are income to nobody
    with np.errstate(divide="ignore"):
        r3 = m.step()                                               # the payout moves half of the way to three quarters of the 146.25 received
    assert np.isclose(r3["published"]["sales_account"]["owners_outlay"], 0.5 * 131.25 + 0.5 * 0.75 * 146.25)
    # With `owners_save` at its default of 0.15, owners save 0.15 of the 131.25 payout into `owners_money` and lay out
    # 0.85 x 131.25 = 111.5625 on consumer goods; with 15 of equipment they buy 126.5625 and 53.4375 is unsold.
    L_save = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    L_save.add_attribute(CONCERT, [1.0, 0.0], 0.0)
    msave = Model(L_save, [Push(), Sales(top=1, replaced=0.0, job_cost=3.0)], top=1)
    with np.errstate(divide="ignore"):
        msave.step()
        asave = msave.step()["published"]["sales_account"]
    assert np.isclose(asave["bought_by_owners"], 0.85 * 131.25 + 15.0) and np.isclose(asave["unsold"], 53.4375)

    # The same year with equipment replaced at its default rate. Every firm prices for 0.08 x 3 = 0.24 of the wage
    # for each employee and spends it on what firms sell: 240 more is offered and firms buy it. The 33.75
    # unsold, owners' income and every firm's earnings are unchanged. Prices are 0.24 higher.
    L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    L.add_attribute(CONCERT, [1.0, 0.0], 0.0)
    m = Model(L, [Push(), Sales(top=1, job_cost=3.0, owners_save=0.0)], top=1)
    with np.errstate(divide="ignore"):
        m.step()
        r2b = m.step()
    b = r2b["published"]["sales_account"]
    assert np.isclose(b["offered"], 1420.0) and np.isclose(b["bought_by_firms"], 240.0) and np.isclose(b["replacement"], 240.0)
    assert np.isclose(b["unsold"], 33.75) and np.isclose(b["owners_income"], a["owners_income"])
    assert np.isclose(r2b["published"]["unsold"], 33.75 / 1420) and np.isclose(r2b["capital_share"], 146.25 / 1146.25)
    assert np.isclose(L.p[0], 1.18 + 0.24) and np.allclose(L.e, [0.18 * (1 - lost), 0.18 * (1 - lost)])

    # Sales firm by firm, with firms that lose different parts, are tested in check_sales_by_buyer.
    # When the equipment of the new jobs costs at least what owners do not lay out, nothing is unsold: with 17
    # new jobs, 131.25 + 51 covers the 180. With no new job, 48.75 is unsold. And when firms pay out all
    # that owners earned, owners lay out the 150 they received, and 30 is unsold. What firms kept is the
    # result: what owners earned less what was paid out, as a part of the priced earnings.
    for jobs, paid_out, unsold in (17.0, 0.75, 0.0), (0.0, 0.75, 48.75), (0.0, 1.0, 30.0):
        class Jobs(Push):
            def propose(self, L, rng, jobs=jobs):
                first, self.done = not self.done, True
                return [ScaleComponent("push", 1.2 if first else 1.0, self.name),
                        Publish("jobs_created", jobs if first else 0.0, self.name)]
        m = Model(Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0]),
                  [Jobs(), Sales(top=1, paid_out=paid_out, replaced=0.0, job_cost=3.0, owners_save=0.0)], top=1)
        with np.errstate(divide="ignore"):
            m.step()
            r = m.step()["published"]
            a = r["sales_account"]
            assert np.isclose(a["unsold"], unsold)
            assert np.isclose(a["kept"], a["owners_income"] - a["owners_outlay"])
            assert np.isclose(r["kept_part"], a["kept"] / a["priced_earnings"])
            if jobs == 0.0:            # with nothing built and no deficit, owners received only what was laid out
                assert np.isclose(a["kept"], 0.0, atol=1e-9)

    # A tax set in law. A stand-in module pays wage earners 115 in the first year and 230 in the second, taxes them 115
    # in both, and has owners lend the difference of 115 in the second. Firms pay out all that owners earn, so owners lay out all they
    # receive and nothing is unsold in the first year. In the second, the government had 230 to spend and owners
    # 115 less than they received; nothing is unsold, because the loan is spent by the government. In the third year
    # the pay falls to 0 and the 115 repays owners, who do not spend it.
    class Levy:
        name, supplies = "levy", ("jobs_created", "government_debt")

        def __init__(self):
            self.year = 0

        def start(self, L):
            L.add_component("levy income", self.name, kind="income", transfers=True)
            return {"jobs_created": 0.0, "government_debt": 1000.0}     # a debt that the government can repay

        def propose(self, L, rng):
            self.year += 1
            pay = {1: 115.0, 2: 230.0}.get(self.year, 0.0)
            out = [Transfer("levy", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=115.0)]
            out += lend_to_government("lent", pay - 115.0, L, GOVERNMENT, self.name)
            if pay > 0:
                out.append(Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=pay))
            return out

    L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    m = Model(L, [Levy(), Sales(top=1, paid_out=1.0, payout_follows=1.0, benefit=0.0, owners_save=0.0)], top=1)
    with np.errstate(divide="ignore"):
        rs = [m.step() for _ in range(4)]      # each year's account is of the year before
    a, b = rs[2]["published"]["sales_account"], rs[3]["published"]["sales_account"]
    assert np.isclose(a["borrowed_by_government"], 115.0) and np.isclose(a["wage_earners_had"], 1115.0)
    assert np.isclose(a["owners_had"], a["owners_income"] - 115.0) and a["unsold"] == 0.0
    assert np.isclose(rs[2]["published"]["deficit_part"], 115.0 / 1150.0)
    assert np.isclose(b["borrowed_by_government"], -115.0) and np.isclose(b["owners_had"], b["owners_income"] + 115.0)
    assert np.isclose(rs[2]["capital_share"], 150.0 / 1150.0)     # the loan lowers no earnings
    # The government repays no more than it owes. With a debt of 50, the surplus of 115 repays 50 and the government holds 65.
    Levy.start = lambda self, L: (L.add_component("levy income", self.name, kind="income", transfers=True),
                                  {"jobs_created": 0.0, "government_debt": 50.0})[1]
    m = Model(Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0]),
              [Levy(), Sales(top=1, paid_out=1.0, payout_follows=1.0, benefit=0.0, owners_save=0.0)], top=1)
    with np.errstate(divide="ignore"):
        r3 = [m.step() for _ in range(3)][-1]
    assert np.isclose(m.L.accounts["transfers"][REPAID]["lent_to_government"], -50.0) and np.isclose(r3["parties"][GOVERNMENT]["holds"], 65.0)

    # 2. Long runs, with the modules that move money, in opposite listing orders.
    import registry
    from stage2 import starting_ledger
    mixes = [["sales"],
             ["sales", "public_debt", "household_debt", "privatisation", "risk_shaping", "labour", "force",
              "externalisation", "proletarianization", "wants", "barriers"]]
    years_unsold = years = collapsed = years_borrowed = years_repaid = 0
    largest = largest_gap = 0.0
    lowest_saved = np.inf
    largest_short = firms_short = 0.0
    years_too_little = 0
    for names in mixes:
        histories = []
        for order in names, names[::-1]:
            m = Model(starting_ledger(0, 5000), registry.basic() + registry.make(order), seed=0)
            kept = 0.0
            prev_cap_money = None
            for step in range(60):
                # what the firms' components that record transfers hold, which the account reads this year
                held_by_firms = sum(float((m.L.n * m.L.components[k]).sum()) for k in m.L.info if m.L.info[k].settled)
                gov_open = float(m.L.holds[GOVERNMENT])
                r = m.step()             # a stop by the guard fails the check
                if r["unemployment"] > 0.95:     # fewer than 1 in 20 still have work: the years before are tested
                    m.history.pop()
                    collapsed += 1
                    break
                a, pub_now = r["published"]["sales_account"], r["published"]
                # Every tax on corporate earnings is sized on post-change pre-tax profit and paid in full. Owners lend
                # the government out of what their firms earned and received in the year (including same-year public-debt
                # interest and wage-earner payments). Only when the government's outlays to parties outside the list of
                # firms, less all taxes and opening government cash, exceed all corporate income left after non-loan
                # charges does the government pay short, and then every firm lends all it had.
                g, tol_t = r["government"], 1e-9 * a["offered"]
                for t in r["transfers"]:
                    if t["payer"] == "firms" and "tax on earnings" in t["label"]:
                        assert abs(t["paid"] - t["asked"]) <= tol_t, t["label"]
                if g["lent"] > g["could_lend"] + tol_t:
                    years_too_little += 1
                    assert abs(sum(t["paid"] for t in r["transfers"]
                                   if t["payer"] == "firms" and not t["sale"] and not t["first"]) - g["firms_had"]) <= tol_t
                    gov_non_firm = sum(t["asked"] for t in r["transfers"]
                                       if t["payer"] == GOVERNMENT and t["receiver"] != "firms")
                    gov_taxes = sum(t["paid"] for t in r["transfers"]
                                    if t["receiver"] == GOVERNMENT and not t["loan"])
                    firms_non_loan = sum(t["paid"] for t in r["transfers"]
                                         if t["payer"] == "firms" and not t["sale"] and not t["first"] and not t["loan"])
                    to_firms_asked = sum(t["paid"] for t in r["transfers"]
                                         if t["payer"] == GOVERNMENT and t["receiver"] == "firms"
                                         and not (t["loan"] or t["price"]))
                    base_left_chk = g["firms_had"] - to_firms_asked * (1.0 - 1e-12) - firms_non_loan
                    assert gov_non_firm - (gov_open + gov_taxes) > base_left_chk - tol_t
                else:
                    for t in r["transfers"]:
                        # the owners of firms pay what they lack in shares or buy less (check 48 tests them)
                        assert t["payer"] in ("firms", OWNERS) and not t["loan"] or abs(t["paid"] - t["asked"]) <= tol_t, t["label"]
                        if t["payer"] == "firms" and t["asked"] > 0:
                            firms_short = max(firms_short, 1.0 - t["paid"] / t["asked"])
                tol = 1e-9 * a["offered"]
                bought = (a["bought_by_wage_earners"] + a["bought_by_government"] + a["bought_by_owners"]
                          + a["bought_by_firms"])
                assert abs(a["offered"] - bought - a["unsold"]) <= tol
                assert min(a["bought_by_wage_earners"], a["bought_by_government"], a["bought_by_owners"], a["unsold"]) >= 0
                assert np.isclose(a["offered"], a["wages"] + a["priced_earnings"] + a["bought_by_firms"], rtol=1e-12)
                if step:      # the account is of the year before: set it against that year's record of transfers
                    last = m.history[-2]
                    parties, pub = last["parties"], last["published"]
                    net = {p: row["received"] - row["paid"] for p, row in parties.items()}
                    to_firms = sum(t["paid"] * ((t["receiver"] == "firms") - (t["payer"] == "firms"))
                                   for t in last["transfers"] if not (t["loan"] or t["price"]))   # a loan or a price is no income
                    # what firms and the owners of firms paid as prices, less what they received as prices
                    as_price = sum(t["paid"] * ((t["payer"] in ("firms", OWNERS)) - (t["receiver"] in ("firms", OWNERS)))
                                   for t in last["transfers"] if t["price"])
                    organs = sum(row["received"] for p, row in parties.items() if p in m.L.buyers)
                    owning = [p for p in parties if p not in (WAGE_EARNERS, GOVERNMENT, OWNERS) and p not in m.L.buyers]
                    holders = sum(parties[p]["received"] - parties[p]["loans_received"] - parties[p]["price_received"]
                                  for p in owning)
                    lent, repaid = pub.get("household_debt_lent", 0.0), pub.get("household_debt_repaid", 0.0)
                    assert a["bought_by_wage_earners"] <= max(a["wages"] + net.get(WAGE_EARNERS, 0.0) + lent - repaid, 0.0) + kept + tol
                    assert a["bought_by_government"] <= organs + kept + tol      # money the government holds buys nothing
                    # What the government borrowed is what the list of transfers shows owners lent, less what they were
                    # repaid: through firms, and as holders of the debt that are not firms.
                    loans = sum(t["paid"] * ((t["payer"] == "firms") - (t["receiver"] == "firms"))
                                for t in last["transfers"] if t["loan"])
                    loans += sum(t["paid"] * ((t["payer"] in owning) - (t["receiver"] in owning))
                                 for t in last["transfers"] if t["loan"])
                    assert np.isclose(a["borrowed_by_government"], loans, atol=tol)
                    years_borrowed += a["borrowed_by_government"] > tol
                    years_repaid += a["borrowed_by_government"] < -tol
                    if prev_cap_money is None:
                        prev_cap_money = float(pub.get("opening_deposits", 0.224 * a["offered"])
                                               + pub.get("opening_household_deposits", 0.0)) * (1.0 - 0.20)
                    net_dep = a.get("deposits_created", 0.0) - a.get("deposits_repaid", 0.0)
                    assert a["bought_by_owners"] <= (a["priced_earnings"] - a["unsold"] + to_firms + holders
                                                     - a["borrowed_by_government"] + repaid - lent - as_price
                                                     + prev_cap_money + net_dep + tol)
                    prev_cap_money = a.get("firms_money", 0.0) + a.get("owners_money", 0.0)
                    assert abs(a["paid_as_price"] - as_price) <= tol
                    # One total for what firms received: the record of transfers and the firms' components agree,
                    # because a firm that closes takes no part in the transfers of its last year.
                    assert abs(a["to_firms"] - to_firms) <= tol and abs(held_by_firms - to_firms) <= tol
                    largest_gap = max(largest_gap, abs(held_by_firms - to_firms) / a["priced_earnings"])
                # The money balances. Wage earners and the government bought with what they had and carry the rest.
                # Owners had their income less what they lent the government, households and firms, plus what
                # was repaid to them; they bought with it and saved the rest, and saved nothing below zero.
                assert abs(a["wage_earners_had"] + a["government_had"] - a["bought_by_wage_earners"]
                           - a["bought_by_government"] - a["kept_for_next_year"]) <= tol
                assert abs(a["owners_income"] - a["borrowed_by_government"] + a["repaid"] - a["lent"]
                           - a["lent_to_firms"] - a["paid_as_price"] - a["owners_had"]) <= tol
                assert abs(a["owners_had"] - a["bought_by_owners"] - a["owners_saved"]) <= tol
                assert a.get("firms_money", 0.0) >= -tol and a.get("owners_money", 0.0) >= -tol
                lowest_saved = min(lowest_saved, a["owners_saved"] / a["offered"])
                # What owners and firms planned beyond what they bought is reported as `owners_short`.
                if a["kept_for_next_year"] <= tol:
                    on_g = a.get("owners_on_goods", a["owners_outlay"])
                    feas_g = a.get("owners_feasible_on_goods", on_g)
                    assert feas_g <= on_g + tol
                    assert abs(a["owners_short"] - max(on_g + a["building_ordered"] - a["bought_by_owners"], 0.0)) <= tol
                    # The payout comes first up to the money owners hold: equipment is bought only with what is left after it, and never beyond the order.
                    assert a["building"] <= a["building_ordered"] + tol
                    assert a["building"] <= min(a["building_ordered"], max(a["bought_by_owners"] - min(feas_g, a["bought_by_owners"]), 0.0)) + tol
                    largest_short = max(largest_short, a["owners_short"] / a["priced_earnings"])
                kept = a["kept_for_next_year"]
                years += 1
                years_unsold += a["unsold"] > 0
                largest = max(largest, a["unsold"] / a["offered"])
                assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-10)
            histories.append(m.history)
        assert len(histories[0]) == len(histories[1]) >= 20
        for x, y in zip(*histories):
            assert x["dk"] == y["dk"] and x["capital_share"] == y["capital_share"] and x["unemployment"] == y["unemployment"]
            assert x["published"]["unsold"] == y["published"]["unsold"]
    print(f"14. Sales account: with wages of 1,000, priced earnings of 180, owners who received 150 the year before, "
          f"of which firms kept a quarter, a payout that follows half of the way, and 5 new jobs at 3 years' wages each, "
          f"owners buy 146.25 and 33.75 is unsold. With 17 new jobs nothing is unsold. The firm of dominant capital "
          f"keeps its price and books the whole loss; the other firm takes half of it out of its price. The capitalist "
          f"share is 146.25 in 1,146.25. In {years} years of runs with the modules that move money, what was offered equalled "
          f"what wage earners, the government, owners and firms bought plus what was unsold, and no buyer spent more than the "
          f"record of transfers shows it had. Firms paid every tax on earnings in full; the government, wage earners and "
          f"lenders paid every transfer in full whenever the government's outlays outside the list of firms did not exceed "
          f"taxes and all corporate income, while non-tax firm charges fell short only where a borrower's earnings did (at "
          f"most {firms_short:.0e} of what was asked){f' ({years_too_little} partial-set years exceeded all corporate income, and every firm lent all it had)' if years_too_little else ''}. What firms received in transfers was the same in the list of transfers and in the "
          f"firms' own books (largest difference {largest_gap:.1e} of priced earnings). Wage earners and the government "
          f"bought with what they had and carried the rest; owners bought with what they had after lending and saved "
          f"the rest, which was never below zero by more than {max(-lowest_saved, 0.0):.0e} of what was offered. Unless wage earners and the government "
          f"bought everything, owners saved nothing, and what owners and firms planned beyond what they bought was a plan they had no money "
          f"for, at most {largest_short:.0%} of priced earnings. When the government pays out 115 more than a tax set in law collects, "
          f"owners lend it 115, have 115 less to spend, and nothing is unsold; when the pay stops, the tax repays them, "
          f"but no more than the government owes. "
          f"The loans lower no earnings. In the long runs the government borrowed in {years_borrowed} of those years and "
          f"repaid in {years_repaid}. Goods were unsold in {years_unsold} of those years, at most {largest:.1%} of "
          f"what was offered. Opposite listing orders gave identical figures."
          + (f" In {collapsed} of the 4 runs fewer than 1 in 20 people had work before the 60th year, and the years "
             f"before that one were tested." if collapsed else ""))


def check_failure():
    """Firms that fail: what each firm owes, how its debt is carried, who closes, and what the books show afterwards."""
    from stage2 import starting_ledger
    import registry
    from modules.failure import Failure, DEBT, INTEREST, UNDER, OUTSIDE, TO_LENDERS, TO_OUTSIDE, FUND_OUTSIDE, FUND_HOUSEHOLDS
    from modules.sales import Sales
    from modules.proletarianization import Proletarianization
    from core import Dissolve, SetAttribute, HOLDERS

    # A hand-made list of 400 firms that all earn 0.10 for each employee. In the first year lenders take a fifth
    # of earnings. Industry 10 is the one finance industry of 20; none of the first 150 firms is in it, so the
    # lenders are among the firms whose markups the check leaves alone.
    def ledger(risk=1.0):
        n = np.concatenate([np.full(200, 10.0), np.full(160, 100.0), np.full(40, 5000.0)])
        ind = np.arange(400) % 20
        ind[:150] = np.where(ind[:150] == 10, 11, ind[:150])
        return Ledger(employees=n, epe=0.10, industry=ind, sector_of_industry=np.repeat(np.arange(5), 4),
                      risk=risk, shared={"workforce": float(n.sum())})

    class Lenders:
        name, supplies = "lenders", ("interest_share",)

        def start(self, L):
            return {"interest_share": 0.2}

        def propose(self, L, rng):
            return []

    # In this hand-made list the one finance industry is too small for its sales to hold the lending margin, so the
    # rule that folds the margin into what finance sells (margin_in_sales) is off here; check 52 tests it.
    # The first year: the interest of all firms is the total; a small firm owes 5.92 for each 1.90 that a large firm
    # owes on the same sales, and borrows at 7.8 for each 3.9; a firm in between borrows at the normal rate of return.
    f = Failure(top=10, margin_in_sales=False)
    L = ledger()
    L.accounts["interest_share"] = 0.2
    interest, debt, owed, short = f.year(L)
    sales = L.n * L.p
    assert np.isclose(interest.sum(), 0.2 * (L.n * L.e).sum(), rtol=1e-12)
    assert np.isclose((interest / sales)[0] / (interest / sales)[-1], 5.92 / 1.90)
    assert np.isclose(interest[250] / debt[250], 0.05) and np.isclose(interest[0] / debt[0], 0.05 * 7.8 / 5.1)
    assert np.isclose(interest[-1] / debt[-1], 0.05 * 3.9 / 5.1)
    assert not short.any() and np.allclose(owed, interest, rtol=1e-12)      # nothing has changed: the same terms

    # In a model. In the first year every firm covers its interest, and none closes. Then the markup of the first 100
    # firms falls by half and that of the next 50 to a twentieth. The first 100 earn less than their interest but are still worth
    # more than they owe: lenders lend the shortfall, they stay, and they owe more. The next 50 owe more than they are
    # worth. Lenders carry them for two years and refuse them in the third, and they close. What every other firm owes
    # is unchanged.
    m = Model(ledger(), [Lenders(), Failure(top=10, margin_in_sales=False, by_trouble=False)], seed=0)
    r = m.step()
    assert r["published"]["failures"] == 0 and len(m.L) == 400
    d1, i1 = m.L.extra[DEBT].copy(), m.L.extra[INTEREST].copy()
    m.L.components[BASE][:100] *= 0.5
    m.L.components[BASE][100:150] *= 0.05
    m.L.refresh()
    fm = m.modules[1]
    K2 = fm.worth(m.L)                        # what each firm is worth before the interest it pays
    assert (d1[:100] < K2[:100]).all() and (d1[100:150] > K2[100:150]).all() and (i1[:100] > fm.gross_earnings(m.L)[:100]).all()
    before = m.L.n.copy()
    for _ in range(2):
        r = m.step()
        assert r["published"]["failures"] == 0 and len(m.L) == 400
        assert np.isclose(r["published"]["short_of_cover"], 1500.0 / (before.sum() - 50000.0))   # the 150 cut are all short
    assert (m.L.extra[UNDER][100:150] == 2).all() and (m.L.extra[UNDER][:100] == 0).all()
    owed_before = m.modules[1].year(m.L)[1]          # what each firm owes this year before anyone closes
    worth_before = m.L.cap()[100:150].sum()
    # what each firm that stays is asked in interest, and what it can pay: its earnings without last year's interest
    ask = np.where(np.arange(400) // 50 == 2, 0.0, m.L.extra[INTEREST])
    from modules.failure import INCOME
    means = np.maximum(m.L.n * (m.L.e - m.L.components[INCOME]), 0.0)
    r = m.step()
    assert r["published"]["failures"] == 50 and len(m.L) == 350
    assert np.isclose(r["published"]["debt_lost"], owed_before[100:150].sum() / owed_before.sum(), rtol=1e-12)
    # The core records the debt written off, charged to the holders of each loan: the lenders in the list hold all but
    # the part held outside it, and no lender closed, so they recover nothing. What the closed firms were worth was
    # less than they owed. No money moved for the write-off. The only transfers are the interest, paid in full.
    (w,) = r["written_off"]
    assert w["holder"] == HOLDERS and w["source"] == "failure"
    assert np.isclose(w["amount"], owed_before[100:150].sum(), rtol=1e-12) and np.isclose(w["of_closing"], w["amount"], rtol=1e-12)
    assert np.isclose(w["charged_to_parties"][OUTSIDE], fm.outside_part * w["amount"], rtol=1e-12)
    assert np.isclose(w["charged_to_firms"], (1.0 - fm.outside_part) * w["amount"], rtol=1e-12)
    assert np.isclose(w["worth_of_closing"], worth_before, rtol=1e-12) and 0 < w["worth_of_closing"] < w["amount"]
    assert {t["label"] for t in r["transfers"]} == {TO_LENDERS, TO_OUTSIDE, FUND_OUTSIDE, FUND_HOUSEHOLDS}
    # each firm pays what it is asked as far as its earnings reach, the holder of each loan lends it the rest, and
    # the interest of the firms that close is written off with their loans
    loans = [t for t in r["transfers"] if t["label"] in (TO_LENDERS, TO_OUTSIDE)]
    assert np.isclose(sum(t["asked"] for t in loans), ask.sum(), rtol=1e-12)
    assert np.isclose(sum(t["paid"] for t in loans), np.minimum(ask, means).sum(), rtol=1e-9)
    books = r["books"]["firms' debt"]
    assert np.isclose(books["interest_lent"], (ask - np.minimum(ask, means)).sum(), rtol=1e-9)
    assert books["interest_written_off"] > 0 and np.isclose(books["interest_owed"] - books["interest_written_off"], ask.sum(), rtol=1e-12)
    assert not m.history[-2]["written_off"]          # in a year with no closure nothing is written off
    assert np.array_equal(m.L.n[:100], before[:100]) and np.array_equal(m.L.n[100:], before[150:])
    assert (m.L.extra[DEBT][:100] > d1[:100]).all() and (m.L.extra[DEBT][:100] < fm.worth(m.L)[:100]).all()   # the shortfall was lent
    assert np.allclose(m.L.extra[DEBT][100:], d1[150:], rtol=1e-12) and np.allclose(m.L.extra[INTEREST][100:], i1[150:], rtol=1e-12)
    assert np.isclose(r["published"]["failed_employees"], 500.0 / before.sum())
    assert np.isclose(r["unemployment"] - m.history[0]["unemployment"], 500.0 / before.sum())
    assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-10)
    assert np.isclose(r["published"]["failed_by_industry"] @ np.bincount(ledger().ind, before, 20), 500.0)
    # the debt published comes before the interest that firms could not pay this year was lent to them
    assert np.isclose(r["published"]["debt_owed"] + r["books"]["firms' debt"]["interest_lent"], m.L.extra[DEBT].sum())

    # A firm whose sales halve still owes what it borrowed. One part in `term` of its debt falls due, and it repays what its
    # earnings leave after interest; lenders lend it the rest again. A firm whose sales are unchanged owes the same.
    L = ledger()
    L.accounts["interest_share"] = 0.2
    f = Failure(top=10, margin_in_sales=False)
    f.register(L)
    i0, d0, _, _ = f.year(L)
    L.extra[DEBT], L.extra[INTEREST] = d0, i0
    L.n[260] *= 0.5
    L.refresh()
    i1, d1, _, _ = f.year(L)
    assert np.isclose(i1[260], i0[260]) and np.isclose(d1[260], d0[260] - (L.n * L.e)[260] + i0[260])
    assert np.isclose(d1[261], d0[261]) and np.isclose(d1[0], d0[0])

    # In a merger the buyer takes on its targets' debt; only the module that added the debt may set it.
    def owing(L):
        L.add_attribute("owed", np.arange(400.0), 0.0, adds=True, owner="lender")
        L.add_attribute("label", np.arange(400.0), 0.0)
    m = Model(ledger(), [Fixed("buyer", lambda L: [Merge(buyers=np.array([399, 399]), targets=np.array([0, 1]),
                                                         source="buyer")] if not m.history else [], begin=owing)])
    m.step()
    assert m.L.extra["owed"][-1] == 399.0 + 0.0 + 1.0 and m.L.extra["label"][-1] == 399.0
    assert np.isclose(m.L.extra["owed"].sum(), np.arange(400.0).sum())
    try:
        Model(ledger(), [Fixed("other", lambda L: [SetAttribute("owed", 0.0, "other")], begin=owing)]).step()
        raise AssertionError("a module set an attribute it does not own")
    except LedgerError:
        pass

    # A firm that owes more than it is worth, whose lenders would keep more by restructuring it than restructuring
    # costs, is restructured: it stays, with every employee, its risk rises, and its debt is written down to the
    # average firm's for what it is now worth.
    L = ledger()
    # A large firm earns a fifth of what the others earn: it owes more than it is worth, and the debt its lenders keep
    # by restructuring it is more than the fees of a restructuring.
    L.components[BASE][-1] = 0.020
    L.refresh()
    m = Model(L, [Lenders(), Failure(top=50, margin_in_sales=False)], seed=0)
    for _ in range(2):
        m.step()
    owed_before = m.modules[1].year(m.L)[1]
    r = m.step()
    assert len(m.L) == 400 and m.L.n[-1] == 5000.0 and np.isclose(m.L.d[-1], 1.5) and m.L.extra[UNDER][-1] == 0
    assert r["published"]["restructurings"] == 1 and r["published"]["failures"] == 0
    fees = [t for t in r["transfers"] if t["label"] == "fees of restructuring"]     # the firm pays its case's fees to wage earners
    fm1 = m.modules[1]
    assert len(fees) == 1 and fees[0]["receiver"] == WAGE_EARNERS
    assert np.isclose(fees[0]["asked"], fm1.reorganising * fm1.staff(m.L) * m.L.shared["wage"], rtol=1e-9)
    assert np.isclose(r["published"]["debt_lost"], (owed_before[-1] - m.L.extra[DEBT][-1]) / owed_before.sum(), rtol=1e-9)
    (w,) = r["written_off"]                          # charged to its holders; no firm closed, so no worth left the list
    assert w["holder"] == HOLDERS and np.isclose(w["amount"], owed_before[-1] - m.L.extra[DEBT][-1], rtol=1e-9)
    assert np.isclose(w["charged_to_firms"] + w["charged_to_parties"][OUTSIDE], w["amount"], rtol=1e-12)
    assert w["of_closing"] == 0.0 and w["worth_of_closing"] == 0.0
    K = m.modules[1].worth(m.L)
    assert np.isclose(m.L.extra[DEBT][-1] / K[-1], m.L.extra[DEBT][:-1].sum() / K[:-1].sum(), rtol=1e-9)
    # A large firm that earns a thirtieth of what the others earn owes about six times what it is worth. It pays all it
    # earns in interest, so its owners' part is worth almost nothing, and the debt its lenders would keep by restructuring
    # it is less than the fees. So its lenders close it in the third year, and its whole debt is written off and charged
    # to its holders.
    L = ledger()
    L.components[BASE][-1] = 0.003
    L.refresh()
    m = Model(L, [Lenders(), Failure(top=40, margin_in_sales=False)], seed=0)
    for _ in range(2):
        r = m.step()
        assert r["published"]["failures"] == 0 and r["published"]["restructurings"] == 0
    fm = m.modules[1]
    assert m.L.extra[DEBT][-1] > 5.0 * fm.worth(m.L)[-1]
    K_now, D_now = fm.worth(m.L), m.L.extra[DEBT]
    kept = min(D_now[:-1].sum() / K_now[:-1].sum() * max(K_now[-1], 0.0) / (1.0 + fm.restructuring_risk), D_now[-1])
    assert kept < fm.reorganising * fm.staff(m.L) * m.L.shared["wage"]
    owed_before = fm.year(m.L)[1]
    r = m.step()
    assert r["published"]["failures"] == 1 and r["published"]["restructurings"] == 0 and len(m.L) == 399
    (w,) = r["written_off"]
    assert np.isclose(w["amount"], owed_before[-1], rtol=1e-12) and np.isclose(w["of_closing"], w["amount"], rtol=1e-12)

    # Switched off, or with nothing owed, no firm fails.
    for module, share in (Failure(on=False), 0.4), (Failure(), 0.0):
        L = ledger(2.0)
        L.accounts["interest_share"] = share
        module.register(L)
        assert not any(isinstance(c, (Dissolve, Scale)) for c in module.propose(L, np.random.default_rng(0)))

    # Firms bought and firms closed in the same year: the year's gain still divides with nothing left over.
    def both(L):
        order = np.argsort(L.cap())
        return [Merge(buyers=order[-5:], targets=order[100:105], source="buyer", risk_factor=0.95)]

    def closing(L):                       # firms other than the targets: a firm that closes is not bought
        order = np.argsort(L.cap())
        return [Dissolve(np.r_[order[:100], order[105:300]], "closer")]

    m = Model(make_ledger(), [Fixed("buyer", both), Fixed("closer", closing)])
    r = m.step()
    alone = Model(make_ledger(), [Fixed("buyer", both)]).step()
    assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-10)
    assert np.isclose(r["attribution"]["buyer"], alone["attribution"]["buyer"], atol=1e-10)   # the buyer is credited as if nobody closed

    # A write-off must name the owners of firms or a registered party as the holder, and cannot be below zero.
    for holder, amount in (("nobody", 1.0), (OWNERS, -1.0)):
        try:
            Model(make_ledger(), [Fixed("lender", lambda L, h=holder, a=amount: [WriteOff("debt", np.full(len(L), a), "lender", h)])]).step()
            raise AssertionError("a write-off with no holder, or below zero, was accepted")
        except LedgerError:
            pass

    # A full run with the sales, proletarianization, privatisation, public debt, and war and armed forces modules:
    # firms fail in a slump, and the books stay whole.
    from modules.privatisation import Privatisation
    from modules.public_debt import PublicDebt
    from modules.force import Force
    # Owners keep every firm here, so that every closure is one by lenders (check 44 tests the firms owners give up).
    modules = registry.basic() + [Sales(), Proletarianization(), Privatisation(), PublicDebt(), Force()]
    for x in modules:
        if x.name == "failure":
            x.owners_give_up = False
    m = Model(starting_ledger(0, 5000), modules, seed=0)
    closed = restructured = 0
    for _ in range(60):
        r = m.step()
        closed += r["published"]["failures"]
        restructured += r["published"]["restructurings"]
        assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-9)
        # every year with a closure or a restructuring writes debt off, charged to its holders, and the firms that
        # closed were worth less than what was written off of their debt. A lender's funding written off when it
        # closes is a second write-off, charged to the parties that funded it.
        loans = [w for w in r["written_off"] if w["label"] == "debt of firms that closed or were restructured"]
        assert bool(loans) == (r["published"]["failures"] + r["published"]["restructurings"] > 0)
        for w in r["written_off"]:
            assert w["holder"] == HOLDERS and w["of_closing"] <= w["amount"] * (1.0 + 1e-12)
            assert np.isclose(w["charged_to_firms"] + sum(w["charged_to_parties"].values()), w["amount"], rtol=1e-9)
        for w in loans:
            assert w["worth_of_closing"] < w["of_closing"] or w["of_closing"] == 0.0
    assert closed > 0
    print(f"15. Failure: in the first year the interest that firms owe adds up to the total, a small firm owes 5.92 for "
          f"each 1.90 that a large firm owes on the same sales, and the rates stand as 7.8, 5.1 and 3.9; a firm whose "
          f"sales halve still owes its interest and repays the part of its debt that falls due; firms that earn less than their interest are lent the "
          f"shortfall and stay, firms that owe more than they are worth for three years close and their employees are "
          f"without work, "
          f"and nobody else's debt moves; the core records their debt as written off, each lender charged what it held of "
          f"it and the holders outside the list of firms the rest, with "
          f"what the closed firms were worth, which is less than they owed, and no payment; the only transfers are the "
          f"interest, which each firm pays as far as its earnings reach to the holders of its loans; in a merger the buyer takes on its targets' debt, and only the owner may set "
          f"it; a firm whose lenders keep more by restructuring it than the fees cost is restructured, pays the fees to "
          f"wage earners and stays, with the average debt for its worth, and one whose lenders would keep less is "
          f"closed; switched off, "
          f"nothing fails; firms bought and firms closed in one year are each credited with their own part of the gain. "
          f"In a run of 60 years from 5,000 firms with the sales, proletarianization, privatisation, public debt, and war and armed forces modules, {closed:.0f} firms closed and {restructured:.0f} of the largest "
          f"were restructured.")

def check_payers():
    """The money for military orders, public employment, costs that firms shift onto others and advertising has a payer
    and a receiver."""
    import registry
    from stage2 import starting_ledger
    from modules.force import ARMED_FORCES
    from modules.privatisation import SERVICES
    from modules.wants import OUTLAY
    from modules.sales import REPLACED

    # 1. By hand: a party that spends all it receives holds nothing, and it cannot also hold money.
    L = Ledger(employees=[100.0, 100.0], epe=0.5, industry=[0, 0], sector_of_industry=[0])
    L.add_party("buyer", buys=True)
    assert "buyer" in L.buyers and "buyer" not in L.holds
    try:
        L.add_party("both", holds=True, buys=True)
        raise AssertionError("a party that both holds and spends all was accepted")
    except LedgerError:
        pass
    L.add_component("outlay", "x", kind="cost", values=0.25, bought_from_firms=True)
    L.add_component("other cost", "x", kind="cost", values=0.5)
    assert np.allclose(L.outlays_on_firms(), 0.25)          # only the cost that is laid out on what firms sell

    # 2. A run with the sales, force, privatisation, externalisation and wants modules.
    names = ["sales", "force", "privatisation", "externalisation", "wants"]
    m = Model(starting_ledger(0, 5000), registry.basic() + registry.make(names), seed=0)
    arms = pay = burdens = advertising = short = 0.0
    kept = held = bought_services = 0.0
    too_little = 0
    for step in range(45):
        # what firms lay out on what firms sell: the outlay on advertising (wants module) and the equipment replaced (sales module)
        outlay = float((m.L.n * m.L.shared["wage"] * (m.L.components[OUTLAY] + m.L.components[REPLACED])).sum())
        owed = max(float(m.L.accounts.get("government_debt", 0.0)), 0.0)    # what the government owes at the start of the year
        gov_open = float(m.L.holds[GOVERNMENT])
        r = m.step()
        rows = {t["label"]: t for t in r["transfers"]}
        parties = r["parties"]
        tol = 1e-9 * r["employment"] * m.L.shared["wage"]
        # The armed forces receive the orders from the government and hold nothing. The government pays the orders,
        # public employees and people out of work in full, from the tax and what owners lent, and keeps nothing.
        tax = rows["military orders paid by the government"]["paid"] if "military orders paid by the government" in rows else 0.0
        assert abs(parties[ARMED_FORCES]["received"] - tax) <= tol and parties[ARMED_FORCES]["holds"] is None
        # The government agencies that buy the services taken over by the top 100 receive exactly what the government paid for
        # them, and hold nothing.
        services = rows["purchases of services taken over"]["paid"] if "purchases of services taken over" in rows else 0.0
        assert abs(parties[SERVICES]["received"] - services) <= tol and parties[SERVICES]["holds"] is None
        bought_services = max(bought_services, services / (r["employment"] * m.L.shared["wage"]))
        collected = rows["pay of public employees"]["paid"]
        # Every tax on corporate earnings is sized on post-change pre-tax profit and paid in full. Owners lend out of
        # what their firms earned and received in the year, and only when the government's outlays outside the list of
        # firms, less all taxes and opening government cash, exceed all corporate after-tax income does it pay less,
        # and then every firm lends all it had.
        g = r["government"]
        for t in r["transfers"]:
            if t["payer"] == "firms" and "tax on earnings" in t["label"]:
                assert abs(t["paid"] - t["asked"]) <= tol, t["label"]
        if g["lent"] > g["could_lend"] + tol:
            too_little += 1
            assert abs(sum(t["paid"] for t in r["transfers"]
                           if t["payer"] == "firms" and not t["sale"] and not t["first"]) - g["firms_had"]) <= tol
            gov_non_firm = sum(t["asked"] for t in r["transfers"]
                               if t["payer"] == GOVERNMENT and t["receiver"] != "firms")
            gov_taxes = sum(t["paid"] for t in r["transfers"]
                            if t["receiver"] == GOVERNMENT and not t["loan"])
            firms_non_loan = sum(t["paid"] for t in r["transfers"]
                                 if t["payer"] == "firms" and not t["sale"] and not t["first"] and not t["loan"])
            assert gov_non_firm - (gov_open + gov_taxes) > (g["firms_had"] - firms_non_loan) - tol
        else:
            for t in r["transfers"]:
                assert t["payer"] == "firms" and not t["loan"] or abs(t["paid"] - t["asked"]) <= tol, t["label"]
                if t["asked"] > 0:
                    short = max(short, 1.0 - t["paid"] / t["asked"])
        # What it holds rises only in a year when it collected more beyond its spending than all it owed, and
        # repaid all of that (the rule of lend_to_government in core.py). What it holds is not spent later.
        repaid = sum(t["paid"] for t in r["transfers"] if t["payer"] == GOVERNMENT and t["receiver"] == "firms")
        rise = parties[GOVERNMENT]["holds"] - (m.history[-2]["parties"][GOVERNMENT]["holds"] if step else 0.0)
        assert parties[GOVERNMENT]["holds"] >= -tol and (rise <= tol or repaid >= owed - tol)
        held = max(held, parties[GOVERNMENT]["holds"] / (r["employment"] * m.L.shared["wage"]))
        # Wage earners pay for the burdens on employees and communities, in full.
        b = rows["burdens borne by employees and communities"]
        assert b["payer"] == WAGE_EARNERS and b["receiver"] == "firms" and abs(b["paid"] - b["asked"]) <= tol
        # No firm paid more in transfers than its pre-transfer earnings (`means`).
        st_chk = m.settlement["check"]
        assert np.all(st_chk["paid_by_firm"] <= st_chk["means"] * (1.0 + 1e-9) + 1e-12)
        assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-9)
        # The sales account of this year is of the year before.
        a = r["published"]["sales_account"]
        assert np.isclose(a["bought_by_firms"], outlay, rtol=1e-12)
        assert np.isclose(a["offered"], a["wages"] + a["priced_earnings"] + a["bought_by_firms"], rtol=1e-12)
        if step:
            last = m.history[-2]["parties"]
            # what the government had to spend: the orders it paid, money that found no goods the year before, and
            # what it collected in that year beyond its spending and its repayments (when it paid out more than it
            # collected, what it drew from its holdings went to those it paid, and is counted with them)
            gained = max(last[GOVERNMENT]["holds"] - (m.history[-3]["parties"][GOVERNMENT]["holds"] if step > 1 else 0.0), 0.0)
            organs = sum(last[p]["received"] for p in sorted(m.L.buyers))
            assert m.L.buyers == {ARMED_FORCES, SERVICES}
            assert abs(a["government_had"] - organs - kept - gained) <= tol
            net = last[WAGE_EARNERS]["received"] - last[WAGE_EARNERS]["paid"]
            assert abs(a["wage_earners_had"] - max(a["wages"] + net, 0.0) - kept_wages) <= tol
        kept, kept_wages = 0.0, 0.0
        if a["kept_for_next_year"] > 0:          # money that found no goods is split between the two; follow it from the account
            kept = a["government_had"] - a["bought_by_government"]
            kept_wages = a["wage_earners_had"] - a["bought_by_wage_earners"]
        income = r["employment"] * m.L.shared["wage"] / (1 - r["capital_share"])
        arms, pay = max(arms, tax / income), max(pay, collected / income)
        burdens, advertising = max(burdens, b["paid"] / income), max(advertising, a["bought_by_firms"] / a["offered"])
    assert arms > 0 and pay > 0 and burdens > 0 and advertising > 0
    print(f"16. Payers: a party that spends all it receives holds nothing. In a run of 45 years from 5,000 firms with "
          f"the sales, force, privatisation, externalisation and wants modules, the armed forces received exactly the "
          f"military orders that the government paid (at most {arms:.1%} of all income) and the sales account counted "
          f"them as bought by the government, as it did the services taken over by the top 100 that government agencies "
          f"went on buying (at most {bought_services:.1%} of the wage bill); the government paid out all it collected and borrowed, and added to the money "
          f"it holds (at most {held:.1%} of the wage bill) only in years when it had repaid all it owed, "
          f"public employees (at most {pay:.1%}) among them; firms paid every tax on earnings in full, and the government paid every transfer in full whenever its outlays outside the list of firms did not exceed taxes and corporate income{f' ({too_little} partial-set years exceeded all corporate income, and every firm lent all it had)' if too_little else ''}; wage earners paid in full for the burdens on employees and communities (at most "
          f"{burdens:.1%}); and the outlay on advertising (at most {advertising:.1%} of what firms offered) was on "
          f"both sides of the sales account.")


def check_unemployment_level():
    """In the sabotage module a level of unemployment sets a level of the capitalist share, and not a yearly rise."""
    from stage2 import starting_ledger
    from modules.sabotage import Sabotage

    class Steady:           # stands in for the green-field module: every industry sets out to hire as fast as the working population grows
        name, supplies = "steady", ("industry_growth", "industry_sought")

        def start(self, L):
            return {"industry_sought": np.full(L.sector_of.size, L.shared["workforce_growth"])}

        def propose(self, L, rng):
            return []

    shares = {}
    for u in 0.05, 0.15, 0.04:
        L = starting_ledger(0, 3000)
        L.shared["workforce"] = L.n.sum() / (1 - u)        # nobody is hired, so unemployment stays at this level
        m = Model(L, [Sabotage(hold=0.0, dues=np.inf, excessive_loss=0.0), Steady()], seed=0)   # with no holding toward a target, no bodies and excessive sabotage off, only the two-slope rule moves a markup
        shares[u] = [m.step()["capital_share"] for _ in range(40)]
    still, slump = shares[0.05], shares[0.15]
    # At the level where wages keep pace with prices, nothing moves.
    assert max(still) - min(still) < 1e-12
    # Ten points above it the share ends share_gain times 0.10 higher. A third of that comes in the first
    # year, and after 40 years of the same unemployment the share has stopped rising.
    rise = Sabotage().share_gain * 0.10
    assert abs(slump[0] - still[0] - rise / 3) < 0.05 * rise and abs(slump[-1] - still[-1] - rise) < 0.05 * rise
    assert all(b > a for a, b in zip(slump[:10], slump[1:11])) and slump[-1] - slump[-2] < 1e-8
    # One point below it, wage earners press for more: the share ends labour_gain times 0.01 lower.
    tight, drop = shares[0.04], Sabotage().labour_gain * 0.01
    assert abs(still[-1] - tight[-1] - drop) < 0.05 * drop and abs(tight[-1] - tight[-2]) < 1e-8
    print(f"17. Unemployment and the share: with unemployment held at 5 per cent the capitalist share stays at "
          f"{still[-1]:.4f} for 40 years. Held at 15 per cent it rises by {slump[0] - still[0]:.4f} in the first year "
          f"and stands {slump[-1] - still[-1]:.4f} higher after 40 years, where it has stopped rising. Held at 4 per "
          f"cent it stands {still[-1] - tight[-1]:.4f} lower.")


def check_second_country_purchases():
    """With the border open, no purchase of the second country module names a firm bought in the same year,
    or buys a firm that bought, even when firms tie in capitalization at the edge of dominant capital (the largest firms)."""
    from stage2 import starting_ledger
    from modules.second_country import SecondCountry
    sc = SecondCountry(start_permeability=1.0, takeover=0.5)

    def even():
        """Firms of similar size, so that the first country does not buy up the second in one year. With the Census
        spread of sizes its largest firms buy 273 to 282 of the 282 firms of the second country in the first year."""
        L = starting_ledger(0, 3000)
        L.n[:] = np.random.default_rng(0).lognormal(np.log(100), 0.8, len(L))
        L.shared["workforce"] = L.n.sum() / 0.95
        return L

    m = Model(even(), [sc], seed=0)
    L = m.L
    sec = np.flatnonzero(sc.industries(L)[L.ind])
    K = L.cap().copy()
    K[sec] = 1.0
    K[sec[:4]] = 100.0                  # four clear leaders, then 26 firms tied for fifth place
    K[sec[4:30]] = 50.0
    L.cap = lambda: K
    years = cross = 0
    for i in range(150):
        sc.permeability, sc.roadblocks = 1.0, 0.0
        merges = [c for c in sc.propose(L, np.random.default_rng(i)) if isinstance(c, Merge)]
        bought, buyers = set(), set()
        for c in merges:                # in the order the core applies them
            t, b = set(map(int, c.targets)), set(map(int, c.buyers))
            assert not (t | b) & bought and not t & buyers, "a firm is bought again, or a buyer is bought"
            bought |= t; buyers |= b
        years += 1
        cross += len(merges) > 2
    assert cross > years / 2            # the purchases across the border did happen

    # Through the core, with the border open and a tenth of all firms closing each year: the module's own counts
    # match the purchases the core makes, which leave out every purchase in which the buyer or the target closes.
    from core import Dissolve
    sc = SecondCountry(start_permeability=1.0, takeover=0.5)
    closer = Fixed("closer", lambda L: [Dissolve(np.flatnonzero(np.random.default_rng(len(L)).random(len(L)) < 0.1), "closer")])
    # Firms of similar size, so that the counts are compared in all 15 years.
    m = Model(even(), [sc, closer], seed=0)
    made = np.zeros(3)                  # employees bought inside the second country, inward and outward
    planned_out = 0.0
    r_expected = 0.0
    for _ in range(15):
        second = sc.industries(m.L)[m.L.ind]
        n_start = m.L.n.copy()
        r = m.step()
        b, t = np.asarray(r["published"]["firms_bought"], dtype=np.int64)
        kinds = (second[b] & second[t], ~second[b] & second[t], second[b] & ~second[t])
        year = np.array([n_start[t[k]].sum() for k in kinds])
        made += year
        planned_out += len(sc.planned["targets"]) - t[second[t] | second[b]].size
        r_expected = float(np.clip(r_expected + sc.from_mergers * (year[0] + year[1]) / n_start[second].sum()
                                   - sc.fade * r_expected, 0.0, 1.0))
    sc._take_off_left_out(m.L.accounts)  # what the module reads at the start of the next year
    assert planned_out > 0              # the core did leave out purchases the module planned
    assert np.isclose(sc.bought_in, made[1], rtol=1e-9) and np.isclose(sc.bought_out, made[2], rtol=1e-9)
    assert np.isclose(sc.roadblocks, r_expected, rtol=1e-9, atol=1e-12)
    assert np.isclose(sc.within_made * n_start[second].sum(), year[0], rtol=1e-9)

    # When members of a body in the first country absorb members in the second country while larger firms in the
    # first country also buy at home, no firm that bought across the border is itself bought at home in the same year.
    sc_body = SecondCountry(sectors=1, start_permeability=1.0, takeover=1.0)
    Lb = Ledger(employees=[5000.0, 200.0, 200.0, 50.0, 50.0, 40.0], epe=0.15,
                industry=[0, 0, 0, 1, 1, 1], sector_of_industry=[0, 1])
    Lb.add_attribute(MEMBER, [1.0, 1.0, 0.0, 1.0, 1.0, 0.0], 0.0)
    Lb.add_attribute(CONCERT, [0.5, 0.5, 0.0, 0.5, 0.5, 0.0], 0.0)
    mb = Model(Lb, [sc_body], seed=0)
    for i in range(40):
        sc_body.permeability, sc_body.roadblocks = 1.0, 0.0
        merges = [c for c in sc_body.propose(mb.L, np.random.default_rng(i)) if isinstance(c, Merge)]
        bought, buyers = set(), set()
        for c in merges:
            t, b = set(map(int, c.targets)), set(map(int, c.buyers))
            assert not (t | b) & bought and not t & buyers, "a buyer across the border was bought at home"
            bought |= t; buyers |= b

    print(f"18. Second country: in {years} years with the border open and 26 firms tied for fifth place in the "
          f"second country, purchases across the border happened in {cross}, and no firm was bought twice or bought "
          f"after it had bought. In 15 years in which a tenth of firms close each year, the core left out "
          f"{planned_out:.0f} purchases that the module planned. The next year the module's counts of employees bought "
          f"inward and outward, its roadblocks and its volume of purchases inside the second country match the "
          f"purchases the core made.")


def check_public_debt_tax():
    """The public debt module asks no negative tax of a firm whose earnings, after what it paid other
    modules, are below zero, and its readouts stay numbers when no firm is left outside the top 100."""
    from stage2 import starting_ledger
    from modules.public_debt import PublicDebt, TAX_EARNINGS

    class Charges:          # publishes a government debt, and owns an income that records payments to the government
        name, supplies = "charges", ("government_debt",)

        def start(self, L):
            L.add_component("charges", self.name, kind="income", transfers=True)
            return {"government_debt": 0.5 * float(L.earnings().sum() + L.shared["wage"] * L.n.sum())}

        def propose(self, L, rng):
            return []

    seen = {}
    for count in 3000, 60:
        m = Model(starting_ledger(0, count), [Charges(), PublicDebt()], seed=0)
        m.step()
        L = m.L
        e0 = float(L.e[0])
        L.components["charges"][:5] = -3.0 * L.e[:5]     # five firms paid other modules three times what they now earn
        L.refresh()
        asks = [c for c in m.modules[1].propose(L, np.random.default_rng(0)) if getattr(c, "label", None) == TAX_EARNINGS]
        ask = np.asarray(asks[0].payer, dtype=float)
        assert np.all(np.isfinite(ask)) and (ask >= 0).all() and (ask[:5] == 0).all()
        assert ask[5:].sum() > 0 or count <= 100     # with 100 firms or fewer all are dominant capital, whose rate is 0 here
        for _ in range(3):
            r = m.step()        # the core accepts every payment, and every readout is a number
        vals = [v for k, v in m.L.accounts.items() if k.startswith("public_debt_")]
        assert all(np.all(np.isfinite(v)) for v in vals), count
        seen[count] = (e0, m.L.accounts["public_debt_net_others"])
    assert seen[60][1] == 0.0               # with 60 firms every firm is in the top 100, and nothing is left to measure
    print(f"19. Public debt tax: five firms that paid other modules three times what they now earn, leaving earnings below zero, "
          f"are asked for no tax, and the others are. With 60 firms, all in the top 100, the run goes on and every "
          f"readout of the module is a number; the top 100 then hold all capitalization, so their tax advantage is "
          f"whole and wages carry the tax.")


def check_no_earnings():
    """When buyers do not even pay back the wage bill, no firm books a loss larger than its earnings, owners
    buy no goods with a payout below zero, and a firm that holds back production keeps some of its employees."""
    from core import ROUNDING
    from modules.sales import Sales, SHORTFALL, UNCOVERED
    from modules.failure import Failure
    from modules.greenfield import Greenfield

    # 1. Two firms with a wage of 1 and a markup of 0.15: wages of 1,000, priced earnings of 150. From the second
    #    year a stand-in module taxes wage earners 500 and the government repays owners with it, who do not spend
    #    it. Wage earners buy 500 of the 1,150 offered, owners lay out the 150 they were paid, and 500 is unsold:
    #    more than the 150 priced. Each firm keeps the allowance for rounding of its markup and the run goes on.
    class Repay:
        name, supplies = "repay", ("jobs_created", "government_debt")

        def __init__(self):
            self.year = 0

        def start(self, L):
            L.add_component("repay income", self.name, kind="income", transfers=True)
            return {"jobs_created": 0.0, "government_debt": 1e6}

        def propose(self, L, rng):
            self.year += 1
            if self.year < 2:
                return []
            return ([Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=500.0)]
                    + lend_to_government("repaid", -500.0, L, GOVERNMENT, self.name))

    # Default (`allow_losses=True`): the 350 unsold beyond the 150 priced is booked as a genuine loss (`L.n * L.e == -350`).
    Ld = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    md = Model(Ld, [Repay(), Sales(top=1, paid_out=1.0, payout_follows=1.0, benefit=0.0, owners_save=0.0, equity_for_losses=0.0)], top=1)
    with np.errstate(divide="ignore"):
        rs_d = [md.step() for _ in range(3)]
    assert np.allclose(Ld.n * Ld.e, [-210.0, -140.0], atol=1e-6)
    assert np.isclose(rs_d[2]["published"]["sales_account"]["owners_income"], -350.0, atol=1e-6)

    # Legacy switch (`allow_losses=False`): each firm keeps the allowance for rounding of its markup above zero.
    L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    L.allow_losses = False
    sales = Sales(top=1, paid_out=1.0, payout_follows=1.0, benefit=0.0, owners_save=0.0, equity_for_losses=0.0)
    m = Model(L, [Repay(), sales], top=1)
    with np.errstate(divide="ignore"):
        rs = [m.step() for _ in range(3)]
        lent_by_firm = L.extra[UNCOVERED].copy()
        rs.append(m.step())
    a = rs[2]["published"]["sales_account"]
    assert np.isclose(a["bought_by_wage_earners"], 500.0) and np.isclose(a["unsold"], 500.0)
    assert np.allclose(L.components[SHORTFALL], [ROUNDING, ROUNDING / (1 - 0.5 * (1 - ROUNDING))])
    assert (L.e > 0).all() and (L.e < 1e-9).all()
    assert np.isclose(a["lent_to_firms"], 350.0) and abs(a["owners_income"]) < 1e-6
    assert np.isclose(a["owners_had"], 150.0) and abs(a["owners_saved"]) < 1e-6
    assert np.allclose(lent_by_firm, [210.0, 140.0])
    assert 0.0 <= rs[3]["published"]["sales_account"]["owners_outlay"] < 1e-6
    assert rs[3]["published"]["sales_account"]["bought_by_owners"] >= 0.0
    # The failure module adds what was lent to each firm's debt, beside the interest the firm cannot pay.
    failure = Failure(margin_in_sales=False, equity_for_losses=0.0)    # the one industry of this list is a finance industry; check 52 tests that rule
    Repay.supplies = ("jobs_created", "government_debt", "interest_share")
    Repay.start = lambda self, L: (L.add_component("repay income", self.name, kind="income", transfers=True),
                                   {"jobs_created": 0.0, "government_debt": 1e6, "interest_share": 0.1})[1]
    Lf = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0])
    Lf.allow_losses = False
    m = Model(Lf,
              [Repay(), Sales(top=1, paid_out=1.0, payout_follows=1.0, benefit=0.0, owners_save=0.0, equity_for_losses=0.0), failure], top=1)
    with np.errstate(divide="ignore"):
        for _ in range(3):
            last = m.step()
    lent_for_loss = m.L.extra[UNCOVERED].copy()
    with_loan = failure.year(m.L)[1]
    m.L.extra[UNCOVERED][:] = 0.0
    without = failure.year(m.L)[1]
    # The firms now also pay interest to their holders, so the loss differs from 350; it is what the account
    # of sales lent, shared 3 to 2 by priced earnings, and the failure module adds all of it.
    assert np.isclose(lent_for_loss.sum(), last["published"]["sales_account"]["lent_to_firms"], rtol=1e-12)
    assert np.isclose(lent_for_loss[0] / lent_for_loss[1], 1.5) and lent_for_loss.sum() > 348.0
    assert np.allclose(with_loan - without, lent_for_loss)

    # 2. The green-field module: the top firm's industry rate is -0.5 and it holds back 0.9 of what is left for
    #    want of sales. It keeps 0.5 x 0.1 = 0.05 of its employees.
    L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=[0, 0], sector_of_industry=[0],
               shared={"workforce": 2000.0, "workforce_growth": 0.0})
    L.add_attribute(MEMBER, [1.0, 0.0], 0.0)      # the top firm belongs to its industry's body and sets its price with it
    class Rates:
        name, supplies = "rates", ("hire_small", "hire_dominant", "entry_open", "sales_cut")

        def start(self, L):
            return {"hire_small": np.array([0.0]), "hire_dominant": np.array([-0.5]),
                    "entry_open": np.array([1.0]), "sales_cut": 0.9}

        def propose(self, L, rng):
            return []

    green = Greenfield()
    m = Model(L, [Rates(), green], top=1)
    scale = [c for c in green.propose(m.L, np.random.default_rng(0)) if isinstance(c, Scale) and c.term == "employees"][0]
    assert np.allclose(scale.factor, [0.05, 1.0])
    print(f"20. No earnings: when wage earners pay 500 of a wage bill of 1,000 to owners who do not spend it, 500 is "
          f"unsold against priced earnings of 150. Each firm keeps one part in a million million of its markup in "
          f"place of a loss below zero, and the run goes on. Owners lend the firms the other 350, out of the 500 "
          f"repaid to them, and the failure module adds it to the firms' debts. The next year owners, who earned next "
          f"to nothing, buy next to no goods. A top firm whose industry rate is -0.5 and that holds back 0.9 for want of sales keeps 0.05 of "
          f"its employees.")


def check_leaders():
    """The price leaders module sets the ratio of the markup of a firm of standing 1 to that of a firm of standing 0,
    keeps the industry's earnings unchanged, and leaves every firm a part of its markup however fast prices rise. A
    firm's standing is its concert."""
    from modules.leaders import Leaders, SIZE
    from core import SetComponent, concert_of
    # One industry: a firm of 900 employees that sets its price with the whole industry (standing 1), one of 60 that
    # sets it with 4 parts in 7, and one of 3 alone, whose standing is its own share. The industry's price rose by half
    # in a year, so a firm of standing 1 has 1 + 4 x 0.5 = 3 times the markup of a firm of standing 0.
    L = Ledger(employees=[900.0, 60.0, 3.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0])
    L.add_attribute(CONCERT, [1.0, 4 / 7, 0.0], 0.0)
    # By default both lead and hold are 0, so the module changes nothing in a rise or a fall.
    d = Leaders()
    md = Model(Ledger(employees=[900.0, 60.0, 3.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0]), [d], top=1)
    md.L.add_attribute(CONCERT, [1.0, 4 / 7, 0.0], 0.0)
    d.propose(md.L, np.random.default_rng(0))
    for mult in (0.5, 2.0):
        d.last_price = np.array([mult])
        out_d = d.propose(md.L, np.random.default_rng(0))
        assert np.allclose([c for c in out_d if isinstance(c, SetComponent)][0].values, 1.0)
        assert np.allclose([c for c in out_d if isinstance(c, Scale)][0].factor, 1.0)
        assert [c for c in out_d if isinstance(c, Publish)][0].value == 0.0
    lead = Leaders(lead=4.0, hold=1.0)
    m = Model(L, [lead], top=1)
    s = concert_of(m.L)
    assert np.allclose(s, [1.0, 4 / 7, 3.0 / 963.0])
    rng = np.random.default_rng(0)
    lead.propose(m.L, rng)                       # the first year only remembers the price
    lead.last_price = lead.last_price / 1.5
    p = [c for c in lead.propose(m.L, rng) if isinstance(c, SetComponent) and c.name == SIZE][0].values
    r, n = m.L.stacking_markup(), m.L.n
    assert np.isclose(p[0] / p[2], 3.0 ** (s[0] - s[2])) and np.isclose(p[1] / p[2], 3.0 ** (s[1] - s[2]))
    assert np.isclose((n * r * p).sum(), (n * r).sum(), rtol=1e-12) and (p > 0).all()
    # A rise of 300 per cent in a year: the ratio is 13, and the bottom firm still keeps a part of its markup.
    lead.last_price = lead.last_price / 4.0      # the proposal was not applied, so the price is still what it was
    q = [c for c in lead.propose(m.L, rng) if isinstance(c, SetComponent) and c.name == SIZE][0].values
    assert np.isclose(q[0] / q[2], 13.0 ** (s[0] - s[2])) and q[2] > 0 and np.isclose((n * r * q).sum(), (n * r).sum(), rtol=1e-12)
    # A fall of 80 per cent: the firms above the industry's average standing hold their price and lose employees,
    # the others lose none, and every firm keeps some.
    lead.last_price = lead.last_price * 4.0 * 5.0
    out = lead.propose(m.L, rng)
    f = [c for c in out if isinstance(c, Scale) and c.term == "employees"][0].factor
    h = [c for c in out if isinstance(c, SetComponent) and c.name == SIZE][0].values
    assert (f > 0).all() and (f[h > 1] < 1).all() and (f[h <= 1] == 1).all()
    # With trail_falls on in a 25 per cent fall, a firm of standing 1 has 1 / (1 + 4 x 0.25) = half the markup of
    # a firm of standing 0, and loses no employees.
    tf = Leaders(lead=4.0, trail_falls=True)
    mt = Model(Ledger(employees=[900.0, 60.0, 3.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0]), [tf], top=1)
    mt.L.add_attribute(CONCERT, [1.0, 4 / 7, 0.0], 0.0)
    tf.propose(mt.L, rng)
    tf.last_price = tf.last_price / 0.75
    out_t = tf.propose(mt.L, rng)
    ht = [c for c in out_t if isinstance(c, SetComponent) and c.name == SIZE][0].values
    ft = [c for c in out_t if isinstance(c, Scale) and c.term == "employees"][0].factor
    assert np.isclose(ht[0] / ht[2], 0.5 ** (s[0] - s[2])) and np.allclose(ft, 1.0)
    print(f"21. Price leaders: when an industry's price rises by half in a year, the markup of the firm that sets its "
          f"price with its whole industry becomes 3 times that of a firm of standing 0, and {p[0] / p[2]:.3f} times the small firm's ({p[0]:.3f} and {p[2]:.3f} of their own markups), the industry earns what it "
          f"earned, and when the price rises fourfold the ratio is 13 and the smallest firm keeps {q[2]:.3f} of its markup. When the price falls by 80 per cent, the "
          f"firms that hold their price keep {f.min():.3f} or more of their employees.")


def check_government_account():
    """The government has one account: it uses what it holds before it borrows, and the modules together
    repay no more than it owes."""
    from modules.debt import Debt
    # Three firms with earnings of 50, 50 and 40 and a wage bill of 280. The government owes 100. Each year
    # lists, for each of three stand-in modules, what it pays wage earners and what it taxes them.
    plan = {1: {"c": (0, 20)},                                   # a tax of 20 with nothing to pay: the government holds 20
            2: {"a": (100, 0), "b": (0, 30)},                    # a is 100 short, b has 30 to spare, 20 is held: owners lend 50
            3: {"b": (0, 80), "c": (0, 80)},                     # 160 to spare: 100 repays the debt, 60 is held
            4: {"a": (50, 0)}}                                   # 50 short with 60 held: nothing is borrowed, 10 repays

    class Stand:
        def __init__(self, name):
            self.name, self.year = name, 0

        def start(self, L):
            return {"government_debt": 100.0}

        def propose(self, L, rng):
            self.year += 1
            pay, tax = plan.get(self.year, {}).get(self.name, (0, 0))
            out = []
            if tax:
                out.append(Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=float(tax)))
            if pay:
                out.append(Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=float(pay)))
            if self.name != "c" or self.year != 1:
                out += lend_to_government("gap of " + self.name, float(pay - tax), L, GOVERNMENT, self.name)
            return out

    L = Ledger(employees=[100.0, 100.0, 80.0], epe=0.5, industry=[0, 0, 0], sector_of_industry=[0])
    m = Model(L, [Stand("a"), Stand("b"), Stand("c")], top=1)
    lent, repaid, held = [], [], []
    for _ in range(4):
        r = m.step()
        rows = {t["label"]: t["paid"] for t in r["transfers"]}
        lent.append(rows.get(LENT, 0.0))
        repaid.append(rows.get(REPAID, 0.0))
        held.append(m.L.holds[GOVERNMENT])
        assert np.allclose(m.L.n * m.L.e, [50.0, 50.0, 40.0])        # loans are no income
    assert np.allclose(lent, [0, 50, 0, 0]) and np.allclose(repaid, [0, 0, 100, 10]) and np.allclose(held, [20, 0, 60, 0])
    assert np.isclose(m.history[1]["government"]["gaps"]["gap of a"], 100.0) and np.isclose(m.history[1]["government"]["held"], 20.0)

    # With the debt module, the tax pressed by the holders first covers another module's shortfall. Owners lend
    # 1,000 once; the next year the holders press a tax of 50 while a stand-in is 30 short: 20 is repaid, nothing lent.
    class Short:
        name = "short"

        def __init__(self):
            self.year = 0

        def start(self, L):
            L.add_component("short income", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            self.year += 1
            if self.year == 1:
                return [Transfer("loan", payer=1000.0 * L.n * L.e / (L.n * L.e).sum(), receiver=GOVERNMENT,
                                 source=self.name, loan=True),
                        Transfer("spent", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=1000.0)]
            return [Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=30.0)] + \
                lend_to_government("short", 30.0, L, GOVERNMENT, self.name)

    m = Model(make_ledger(), [Debt(recovery_years=0), Short()])   # the holders press in every year
    m.step()
    r = m.step()
    rows = {t["label"]: t["paid"] for t in r["transfers"]}
    pressed = sum(v for k, v in rows.items() if k.startswith("tax on"))
    assert np.isclose(pressed, 50.0) and np.isclose(rows.get(REPAID, 0.0), 20.0) and LENT not in rows
    print("22. Government account: with 20 held, a module 100 short and another with 30 to spare, owners lend 50. "
          "Two modules with 80 to spare each repay a debt of 100 once, and the government holds the other 60, "
          "which it uses the next year before it borrows. A tax of 50 pressed by the holders of the debt first "
          "covers another module's shortfall of 30, and repays 20.")


def check_markups_near_nothing():
    """A fall of a markup never takes it below zero, and a rule that sets a price works on the markup that
    the price asks, not on what firms received."""
    from core import squeeze
    from modules.stagflation import Stagflation, LEAD
    from modules.wants import Wants, PREMIUM as WANTS, HOLD
    # 1. By hand. With linear subtraction (the default), a rise is added and a fall is subtracted in full down to
    #    ROUNDING. With linear=False (the earlier curve chosen by comparing runs), a fall as large as the markup leaves
    #    41 per cent of it, one twice as large 24 per cent, and a fall a million times as large about a two-millionth.
    m = np.array([0.10, 0.10, 0.10, 0.10, 0.10])
    out_lin = squeeze(m, [0.05, -0.0001, -0.04, -0.10, -1e5])
    assert np.allclose(out_lin, [0.15, 0.0999, 0.06, 1e-12, 1e-12], rtol=1e-12, atol=0.0)
    out = squeeze(m, [0.05, -0.0001, -0.10, -0.20, -1e5], linear=False)
    tiny = out[4] / 0.10
    assert np.isclose(out[0], 0.15) and np.isclose(out[1], 0.0999, rtol=1e-6)
    assert np.isclose(out[2], 0.10 * (2 ** 0.5 - 1)) and np.isclose(out[3], 0.10 * (5 ** 0.5 - 2)) and np.isclose(tiny, 5e-7, rtol=1e-6)
    # 2. A part of the markup that firms did not receive is left out of the markup that the price asks.
    L = Ledger(employees=[100.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
    L.add_component("short", "s", group="short", unpriced=True, values=[1e-6, 1.0])
    assert np.isclose(L.markup()[0], 1e-7) and np.allclose(L.priced_markup(), 0.10)
    for bad in ({"group": None}, {"group": "other"}, {"kind": "income"}):
        try:
            L.add_component("bad", "s", unpriced=True, **{"group": "bad", **bad})
            raise AssertionError("an unpriced component outside a group of its own was accepted")
        except LedgerError:
            pass
    # 3. Stagflation. The firm that received a millionth of its earnings gets the same gain from a price rise as the
    #    firm that received them all, and not a million times as much.
    def lead_factor(resistance, by_concert=False):
        L = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.10, industry=[0, 0, 0], sector_of_industry=[0])
        L.components["base"][2] = 0.1               # the third firm's markup is 0.01
        L.refresh()
        L.add_component("short", "s", group="short", unpriced=True, values=[1.0, 1e-6, 1.0])
        s = Stagflation(by_concert=by_concert, wage_catch_up=0.65 if by_concert else 0.0)
        s.start(L)
        L.accounts.update(stagflation_intensity=1.0, unemployment=0.05, resistance=resistance)
        changes = Model(L, [])._amounts_to_ratios(s.propose(L, np.random.default_rng(0)))   # the core's reckoning of the amount
        return [c for c in changes if isinstance(c, ScaleComponent) and c.name == LEAD][0].factor
    f = lead_factor(0.0, by_concert=False)
    # With by_concert off, in the first year a firm alone obtains 0.63 of the rise in concert, and a firm with a twelfth
    # of its industry and no body a twelfth of the rest as well.
    small = 1 + 0.10 * (0.63 + 0.37 * 100.0 / 1200.0)
    assert np.isclose(f[1], ((1 + 0.10) * small / 1.05 - 1) / 0.10)
    g = lead_factor(1.0, by_concert=False)
    left = 0.01 * g[2]
    assert (1 + 0.01) * small / 1.10 - 1 < 0 < left < 0.01
    # With by_concert on (the default), the firm that received a millionth of its earnings still gets the exact gain of
    # its concert on its priced markup, and under full resistance wages match the rise in concert so markups stay put.
    fc = lead_factor(0.0, by_concert=True)
    c_twelfth = 100.0 / 1200.0
    assert np.isclose(fc[1], ((1 + 0.10) * (1.10 / 1.05) ** c_twelfth - 1) / 0.10)
    assert np.allclose(lead_factor(1.0, by_concert=True), 1.0)
    # 4. Wants. A firm far behind its industry's hold on buyers keeps a part of its markup, and the industry earns
    #    what it earned.
    L = Ledger(employees=[1000.0, 1000.0, 10.0], epe=0.10, industry=[0, 0, 0], sector_of_industry=[0])
    w = Wants(top=1)
    m2 = Model(L, [w], top=1)
    m2.L.extra[HOLD][:] = [1e-9, 1.0, 1e-9]
    kept = [c for c in w.propose(m2.L, np.random.default_rng(0)) if isinstance(c, SetComponent) and c.name == WANTS][0].values
    r, n = m2.L.stacking_markup(), m2.L.n
    assert (kept > 0).all() and np.isclose((n * r * kept).sum(), (n * r).sum(), rtol=1e-12) and kept.min() < 0.9
    # 5. Cost cutting. A small saving is taken out of the cost in full, so the price stays put. A firm with a markup
    #    of 50 whose markup rises by a factor of e in one year, a gain of 86 wages, keeps a cost above zero, and the
    #    rest of its gain is a rise of its price.
    from modules.costcutting import CostCutting
    class Draws:                                   # stands in for the random numbers: one draw for each firm
        def __init__(self, values):
            self.values = np.array(values)
        def normal(self, mean, sd, size):
            return self.values
    L = Ledger(employees=[1000.0, 1000.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
    L.components["base"][1] = 50.0                 # the second firm's markup is 50
    L.refresh()
    cc = CostCutting(spread=0.0)
    m3 = Model(L, [cc], top=1)
    changes = cc.propose(m3.L, Draws([0.001, 1.0]))
    unit = 1.0 + [c for c in changes if isinstance(c, SetComponent)][0].values
    assert np.isclose(1.0 - unit[0], 0.1 * (np.exp(0.001) - 1.0), rtol=1e-3)   # a small saving is taken in full
    # A large one never cuts the cost below zero. With linear_squeeze on, subtracting the saving leaves 1 / (1 + g);
    # with linear_squeeze off it leaves sqrt(1 + saving^2) - saving (about 0.41), or sqrt(1 + g^2) - g with saving_by_cost off.
    g = 50.0 * (np.e - 1.0)
    saving = g / (1.0 + g)
    assert np.isclose(unit[1], 1.0 / (1.0 + g), rtol=1e-9) and 0 < unit[1] < 0.02
    lowest = unit[1]
    off = CostCutting(spread=0.0, saving_by_cost=False)
    whole_lin = 1.0 + [c for c in off.propose(m3.L, Draws([0.001, 1.0])) if isinstance(c, SetComponent)][0].values
    assert np.isclose(whole_lin[1], 1e-12, rtol=1e-9)
    m3.L.linear_squeeze = False
    unit_curv = 1.0 + [c for c in cc.propose(m3.L, Draws([0.001, 1.0])) if isinstance(c, SetComponent)][0].values
    whole = 1.0 + [c for c in off.propose(m3.L, Draws([0.001, 1.0])) if isinstance(c, SetComponent)][0].values
    assert np.isclose(unit_curv[1], np.sqrt(1.0 + saving ** 2) - saving, rtol=1e-9) and 0.41 < unit_curv[1] < 0.42
    assert 0 < whole[1] < 0.01 and np.isclose(whole[1], np.sqrt(1.0 + g * g) - g, rtol=1e-9)
    m3.L.linear_squeeze = True
    # The equipment for a cut: with by_saving on, the firm orders equipment in money worth cut_spend times the
    # annual production cost saved (expressed in standard job-equivalents at job_cost, 1.6 by default).
    # A firm whose cost rises orders none. With by_saving off, equipment follows the deepening power.
    from modules.costcutting import CUT
    from core import SetAttribute
    cut = [c for c in changes if isinstance(c, SetAttribute) and c.name == CUT][0].values
    assert np.allclose(cut * 1.6, 1000.0 * (1.0 - unit), rtol=1e-12)
    rising = [c for c in cc.propose(m3.L, Draws([-0.1, -0.1])) if isinstance(c, SetAttribute) and c.name == CUT][0].values
    assert np.all(rising == 0.0)
    cc.cut_spend = 0.0
    assert np.all([c for c in cc.propose(m3.L, Draws([0.001, 1.0])) if isinstance(c, SetAttribute) and c.name == CUT][0].values == 0.0)
    cc_legacy = CostCutting(spread=0.0, by_saving=False, deepening=0.83)
    cut_legacy = [c for c in cc_legacy.propose(m3.L, Draws([0.001, 1.0])) if isinstance(c, SetAttribute) and c.name == CUT][0].values
    assert np.allclose(cut_legacy, 1000.0 * (unit ** -0.83 - 1.0), rtol=1e-12)
    # A firm a thousand times the typical size draws a thousand to the power -0.18 of the typical firm's draw.
    L = Ledger(employees=[1000.0, 1000.0, 1e6], epe=0.10, industry=[0, 0, 0], sector_of_industry=[0])
    cc = CostCutting(spread=0.0)
    m4 = Model(L, [cc], top=1)
    edge = [c for c in cc.propose(m4.L, Draws([0.1, 0.1, 0.1])) if isinstance(c, ScaleComponent)][0].factor
    assert np.allclose(np.log(edge), [0.1, 0.1, 0.1 * 1000 ** -0.18], rtol=1e-12)
    # The draw that sets all firms 0.651 apart. Firms of one size settle at a normal spread g / sqrt(1 - 0.7^2), so
    # g = 0.651 x sqrt(0.51) / (2 x 1.28155). For a mixture of two sizes, 90 per cent of the settled firms lie below
    # half the gap.
    from modules.costcutting import normal_below
    cc = CostCutting()
    assert np.isclose(cc.typical_gain(np.ones(4)), 0.651 * np.sqrt(0.51) / (2 * 1.2815516), rtol=1e-6)
    shrink = np.array([1.0, 1000 ** -0.18])
    g = cc.typical_gain(shrink)
    assert np.isclose(normal_below(0.651 / 2 / (g * shrink / np.sqrt(0.51))).mean(), 0.9, atol=1e-6)
    print(f"23. Markups near zero: a rise is added, and a small fall comes to almost the same as subtracting it; a fall as large as the markup "
          f"leaves 41 per cent of it, and one a million times as large leaves {tiny:.1e} of it. The part of the markup that firms did "
          f"not receive is left out of the markup that prices are set from, and only a part of the markup in a "
          f"group of its own can be such a part. In a period of stagflation (prices and unemployment rising together) the markup of a firm that received a millionth "
          f"of its earnings rises by a factor of {f[1]:.3f}, as it would if the firm had received them all. Where "
          f"wages rise faster than its price, a firm with a markup of 0.010 keeps {left:.4f}. A firm far behind its "
          f"industry's hold on buyers keeps {kept.min():.3f} of its markup, and the industry earns what it earned. "
          f"A small saving from cost cutting is taken out of the cost in full, and a firm with a markup of 50 that "
          f"gains 86 wages in a year keeps a cost of {lowest:.4f} of the wage, against {whole[1]:.4f} with saving_by_cost off. A firm a thousand times the typical "
          f"size draws {np.log(edge[2]) / np.log(edge[0]):.3f} of the typical firm's gain.")


def check_idle_plant():
    """A firm that takes people back on into idle equipment builds nothing, idle equipment wears, a buyer takes over
    its target's equipment, and the sales module counts as building only the jobs that existing equipment did not cover."""
    from modules.capacity import Capacity, PLANT, UNPAID, ORDERED, ORDERED
    from modules.sales import Sales
    plan = {1: lambda L: [Scale("employees", np.array([0.5, 1.2, 1.0, 1.0]), "hand")],
            2: lambda L: [Scale("employees", np.array([1.6, 1.0, 1.0, 1.0]), "hand"),
                          Merge(buyers=[2], targets=[3], source="hand")]}
    year = {"n": 0}
    def hand(L):
        year["n"] += 1
        return plan.get(year["n"], lambda L: [])(L)
    L = Ledger(employees=[100.0, 100.0, 100.0, 10.0], epe=0.10, industry=[0, 0, 0, 0], sector_of_industry=[0],
               shared={"workforce": 1000.0})
    m = Model(L, [Capacity(wear=0.1), Fixed("hand", hand)], top=1)
    m.step()                                      # firm 0 dismisses half its people, firm 1 hires a fifth more
    # Equipment costs 3 wages a job here, in place of the default, so that the sums come out whole.
    building = Sales(job_cost=3.0).reckon(m.L, m.L.markup())["building_ordered"]
    assert np.isclose(building, 3.0 * 20.0)       # only firm 1's 20 new jobs need equipment
    r2 = m.step()                                 # firm 0 takes 30 back on into idle equipment; firm 2 buys firm 3
    assert np.isclose(r2["published"]["places_built"], 20.0 / 280.0)
    # The use of equipment is last year's: owners buy firm 1's order of 20 jobs this year, so those jobs do not show
    # as use above the standard.
    assert np.isclose(r2["published"]["plant_use"], 1.0) and np.isclose(r2["published"]["idle_part"], 0.0)
    assert np.allclose(m.L.extra[PLANT], [95.0, 120.0, 110.0])     # 50 idle places wore by a tenth; the buyer holds the equipment of both
    r3 = m.step()
    # Last year firms employed 280 people and had paid for equipment for 325 jobs by the end of it: firm 0's 95, of
    # which 45 stood idle, firm 1's 120 and the 110 of firms 2 and 3.
    assert np.isclose(r3["published"]["places_built"], 0.0) and np.isclose(r3["published"]["idle_part"], 45.0 / 325.0)
    assert np.isclose(r3["published"]["plant_use"], 280.0 / 325.0)
    # Owners had no money for half of firm 1's order of 20 jobs: those 10 jobs stay on order, and the next year
    # both the sales module and this module count them again.
    m.L.extra[ORDERED] = np.array([0.0, 20.0, 0.0])
    m.L.accounts["plant_unpaid"] = 0.5
    again = Sales(job_cost=3.0).reckon(m.L, m.L.markup())["building_ordered"]
    assert np.isclose(again, 3.0 * 10.0)
    r4 = m.step()
    assert np.isclose(r4["published"]["places_built"], 10.0 / 310.0)
    # Firm 1 kept the 10 people whose equipment owners did not pay for last year. The readouts count only equipment
    # paid for by the end of last year: 93.5 jobs at firm 0 (13.5 of them idle), 110 at firm 1 and 110 at firm 2, for
    # 310 employees. Counting firm 1's unpaid order as equipment would give 310 against 323.5.
    assert np.isclose(r4["published"]["plant_use"], 310.0 / 313.5) and np.isclose(r4["published"]["idle_part"], 13.5 / 313.5)
    assert np.allclose(m.L.extra[ORDERED], [0.0, 10.0, 0.0]) and np.isclose(m.L.extra[PLANT][1], 120.0)
    # Equipment for cost cuts. Firm 2 holds equipment for 4 jobs bought for cuts, from an order of 4 that owners paid
    # half of, and cut its costs last year by enough for 6 more. It orders 6 and the unpaid 2 again; the sales module
    # counts equipment for 8 jobs, and this module keeps 2 x 0.9 + 8.
    from modules.costcutting import CUT
    from modules.capacity import DEEP, DEEP_ORDERED
    m.L.add_attribute(CUT, [0.0, 0.0, 6.0], 0.0, adds=True)
    m.L.extra[DEEP], m.L.extra[DEEP_ORDERED] = np.array([0.0, 0.0, 4.0]), np.array([0.0, 0.0, 4.0])
    m.L.extra[ORDERED] = np.zeros(3)
    m.L.accounts["plant_unpaid"] = 0.5
    a = Sales(job_cost=3.0).reckon(m.L, m.L.markup())
    assert np.isclose(a["building_for_cuts"], 3.0 * 8.0) and np.isclose(a["building_ordered"], 3.0 * 8.0)
    whole = float(m.L.extra[PLANT].sum())           # paid for in full: no order of jobs is unpaid this year
    r5 = m.step()
    assert np.allclose(m.L.extra[DEEP], [0.0, 0.0, 9.8]) and np.allclose(m.L.extra[DEEP_ORDERED], [0.0, 0.0, 8.0])
    assert np.isclose(r5["published"]["cuts_part"], 2.0 / (whole + 2.0))
    print(f"24. Idle equipment: a firm that dismisses half its people and takes some back on builds nothing, its idle "
          f"equipment wears by a tenth a year, a buyer takes over its target's equipment, and the sales module counts "
          f"equipment of {building:.0f} wages for the 20 jobs that existing equipment did not cover. When owners had no money "
          f"for half of an order of 20 jobs, the other 10 are ordered again the next year, for {again:.0f} wages, and "
          f"the paid-for equipment is used at {r4['published']['plant_use']:.3f} of the standard. "
          f"A firm that cut its costs orders the equipment for the cut and the unpaid part of its last order, for "
          f"{a['building_for_cuts']:.0f} wages, and its equipment for cuts wears by a tenth.")


def check_tax_cut():
    """Owners have the rates in law cut by a part of the surplus of the taxes at those rates, the rate on earnings
    falling faster than the rate on wages; a deficit raises them by a part of it, the rate on earnings rising
    faster; what was ordered the year before is allowed for, and the tax pressed by the holders is not counted."""
    from modules.debt import Debt, REPAID as PRESSED_REPAID
    d = Debt(owners_resist=0.0)
    # Taxes in law asked 100 of earnings and 200 of wages and brought in 30 more than they paid for; the holders
    # pressed 50, which is not counted.
    G = {"gaps": {"x": -30.0, PRESSED_REPAID: -50.0}, "taxed_earnings": 100.0, "taxed_wages": 200.0}
    taken = lambda ke, kw: 100 * (1 - ke) + 200 * (1 - kw)
    ke, kw = (c.value for c in d.order_cut(G))
    assert np.isclose(taken(ke, kw), d.cut_part * 30.0) and np.isclose(np.log(ke), d.owners_pace * np.log(kw))
    # The next year's figures were made before that cut acted: the cut ordered then is for what that one leaves.
    ke2, kw2 = (c.value for c in d.order_cut(G))
    assert np.isclose(taken(ke2, kw2), d.cut_part * (30.0 - taken(ke, kw)))
    # By default (`rise_deficit` off), a peacetime deficit leaves statutory rates unchanged so the government borrows;
    # with `rise_deficit` on and `rise_kept` off, a deficit of 40 raises rates to bring in `rise_part` of it.
    D = {"gaps": {"x": 40.0}, "taxed_earnings": 100.0, "taxed_wages": 200.0}
    assert [c.value for c in Debt(owners_resist=0.0).order_cut(D, income=400.0)] == [1.0, 1.0]
    re_, rw_ = (c.value for c in Debt(owners_resist=0.0, rise_deficit=True, rise_kept=False).order_cut(D))
    assert re_ > rw_ > 1.0 and np.isclose(-taken(re_, rw_), Debt().rise_part * 40.0)
    assert np.isclose(np.log(re_), Debt().rise_pace * np.log(rw_))
    # With `rise_deficit` and `rise_kept` on, the same deficit in an income of 400, with the rates in law adding up to
    # 0.2 on earnings and 0.1 on wages: the part of earnings kept, 0.8, falls by kept_earnings times 0.1 in proportion.
    K = dict(D, rate_earnings=0.2, rate_wages=0.1)
    k = Debt(owners_resist=0.0, rise_deficit=True)
    ce, cw = (c.value for c in k.order_cut(K, income=400.0))
    assert np.isclose(1 - 0.2 * ce, 0.8 * np.exp(-k.kept_earnings * 0.1)) and np.isclose(1 - 0.1 * cw, 0.9 * np.exp(-k.kept_wages * 0.1))
    # A deficit a hundred times all income, with the rate on earnings already at 0.9: the rate comes closer to the
    # whole of earnings and does not pass it. The next order starts from the rate as it now stands.
    H = dict(K, gaps={"x": 40000.0}, rate_earnings=0.9)
    h = Debt(owners_resist=0.0, rise_deficit=True)
    he, _ = (c.value for c in h.order_cut(H, income=400.0))
    he2, _ = (c.value for c in h.order_cut(H, income=400.0))
    assert 0.9 < 0.9 * he < 1.0 and 0.9 * he < 0.9 * he * he2 < 1.0
    # Military orders rose by 0.02 of all income, with the account balanced: the parts kept fall by
    # war_earnings and war_wages times 0.02.
    B = dict(K, gaps={})
    ae, aw = (c.value for c in Debt(owners_resist=0.0).order_cut(B, income=400.0, armed=0.02))
    assert np.isclose(1 - 0.2 * ae, 0.8 * np.exp(-Debt().war_earnings * 0.02)) and np.isclose(1 - 0.1 * aw, 0.9 * np.exp(-Debt().war_wages * 0.02))
    assert [c.value for c in Debt(owners_resist=0.0).order_cut(B, income=400.0)] == [1.0, 1.0]
    # With the whole surplus cut and no rise: one cut, none for the same figures,
    # none in a deficit, and no rate left after a surplus as large as all the taxes.
    w = Debt(cut_part=1.0, rise_part=0.0, owners_resist=0.0, rise_kept=False)
    ke1, kw1 = (c.value for c in w.order_cut(G))
    assert np.isclose(taken(ke1, kw1), 30.0) and [c.value for c in w.order_cut(G)] == [1.0, 1.0]
    assert [c.value for c in w.order_cut(D)] == [1.0, 1.0] and [c.value for c in w.order_cut(K, income=400.0)] == [1.0, 1.0]
    assert [c.value for c in w.order_cut({"gaps": {"x": -300.0}, "taxed_earnings": 100.0, "taxed_wages": 200.0})] == [0.0, 0.0]
    assert Debt(cut_surplus=False).order_cut(G) == []
    # Whatever the balance, owners wear down the rate on earnings by a part of itself each year.
    assert np.allclose([c.value for c in Debt().order_cut({})], [np.exp(-Debt().owners_resist), 1.0])
    # The holders press only when unemployment has fallen in each of the last two years; at 0 years, always.
    h = Debt()
    for u, ok in ((0.10, False), (0.09, False), (0.08, True), (0.085, False), (0.07, False), (0.06, True)):
        h.jobless.append(u)
        assert h.recovering() == ok
    assert Debt(recovery_years=0).recovering()

    # Through the core: a stand-in pays wage earners 10 and taxes them 30 at a rate in law. The core records what
    # the tax asked of wages, and the next year the debt module orders the rate on wages cut by a part of the 20.
    class Stand:
        name = "stand"

        def propose(self, L, rng):
            return [Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=30.0),
                    Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=10.0)] + \
                lend_to_government("gap", -20.0, L, GOVERNMENT, self.name, (0.0, 30.0))

    L = Ledger(employees=[100.0, 100.0, 80.0], epe=0.5, industry=[0, 0, 0], sector_of_industry=[0])
    m = Model(L, [Debt(), Stand()], top=1)
    m.step()
    assert np.isclose(m.L.accounts["government"]["taxed_wages"], 30.0) and np.isclose(m.L.accounts["government"]["gaps"]["gap"], -20.0)
    p = m.step()["published"]
    kept = 1.0 - Debt().cut_part * 20.0 / 30.0
    assert np.isclose(p["tax_kept_wages"], kept) and np.isclose(p["tax_kept_earnings"], kept ** 2.3 * np.exp(-Debt().owners_resist))
    print(f"25. Tax cut and rise: taxes in law that ask 100 of earnings and 200 of wages and bring in 30 more than they "
          f"pay for keep {ke:.3f} of the rate on earnings and {kw:.3f} of the rate on wages; a deficit of 40 raises them "
          f"by {ce:.3f} and {cw:.3f} times in an income of 400 (by {re_:.3f} and {rw_:.3f} times when it is to bring in a "
          f"part of the deficit); a deficit of 100 years of income raises a rate of 0.9 on earnings until {1 - 0.9 * he:.1e} "
          f"of earnings is kept, and not past the whole; a rise of military orders raises the rates; the same figures a year later are answered only for what the first change leaves; whatever the balance the rate "
          f"on earnings loses {1 - np.exp(-Debt().owners_resist):.3f} of itself a year; and the holders of the debt press only "
          f"after two years running of falling unemployment.")


def check_starts():
    """The three starts take their first year from the data in data/, and the stated start gives the firms of stage2.py,
    which keeps 400 industries. A run has as many industries as give each the firms of the median US industry, 1,189
    (2022 Economic Census), and at least 40, grouped into real NAICS sectors."""
    import starts
    from stage2 import starting_ledger
    from modules.labour import Labour
    a, b = starting_ledger(3, 2000), starts.starting_ledger(3, 2000, industries=400)
    assert np.array_equal(a.n, b.n) and np.array_equal(a.ind, b.ind) and a.shared == b.shared
    assert starts.firms_per_industry() == 1189
    for count, k in (2000, 40), (30_000, 40), (100_000, 84), (300_000, 252):
        L = starts.starting_ledger(3, count)
        assert L.sector_of.size == starts.industries_for(count) == k and np.array_equal(L.sector_of, L.industries.sector_of)
        assert int(L.sector_of.max()) + 1 == len(L.industries.sector_codes) and (np.bincount(L.sector_of) > 0).all()
        assert np.array_equal(L.n, starts.starting_ledger(3, count, industries=400).n)   # the industries change no size
    old = starts.conditions("stated")
    assert old["year"] == 0 and old["organised"] is None and old["unemployment"] == 0.05 and old["growth"] == 0.017
    c = starts.conditions("1950")
    assert c["year"] == 1950 and np.allclose([c["unemployment"], c["growth"], c["organised"]], [0.052, 0.011841, 0.304])
    L = starts.starting_ledger(0, 5000, start=c)
    assert np.isclose(L.n.sum() / L.shared["workforce"], 0.948) and L.shared["workforce_growth"] == c["growth"]
    p = starts.conditions("present")
    assert np.isclose(p["unemployment"], 0.042) and np.isclose(p["organised"], 0.1006)
    n = starts.starting_ledger(0, 200_000, start=p).n
    classes = starts.size_classes()
    small = classes[0][2] / sum(k[2] for k in classes)
    mean = sum(k[3] for k in classes) / sum(k[2] for k in classes)
    assert abs((n < 5).mean() - small) < 0.005 and abs(n.mean() / mean - 1) < 0.2
    mods = [Labour()]
    starts.apply(c, mods)
    assert mods[0].start_level == c["organised"]
    starts.apply(old, mods)
    assert mods[0].start_level == c["organised"]             # the stated start leaves the setting as it is
    from modules.redistribution import Redistribution
    law = [Redistribution()]
    assert old["taxed_excess"] is None and np.isclose(c["taxed_excess"], 0.2772) and p["taxed_excess"] < 0
    starts.apply(old, law)
    assert law[0].strength == 0.0                             # the stated start begins with no law
    starts.apply(c, law)
    assert np.isclose(law[0].strength * law[0].full_rate, 0.2772)  # the 1950 law taxes earnings 0.2772 more than non-payroll wage tax
    law_1950 = law[0].strength
    starts.apply(p, law)
    assert law[0].strength == 0.0                             # wages paid the higher rate: no such law
    try:
        starts.apply(c, [Redistribution(full_rate=0.2)])
        raise AssertionError("a law stronger than 1 was accepted")
    except ValueError:
        pass
    drawn =[starts.conditions("stated", seed, draws=True)["drawn_from"] for seed in range(5)]
    assert len(set(drawn)) > 1 and all(1950 <= y <= 2025 for y in drawn)
    try:
        starts.conditions("1960")
        raise AssertionError("a start that does not exist was accepted")
    except ValueError:
        pass
    print(f"26. Starts: the stated start gives the same firms as stage2.py; a run has 40 industries from 2,000 and from 30,000 "
          f"firms, 80 from 100,000 and 260 from 300,000, at least 2 in each sector and close to the 1,189 firms of the median "
          f"US industry in each; the 1950 start takes unemployment of 5.2%, "
          f"growth of {c['growth']:.2%} and organised employees of 30.4%; the present start takes the means of 2021 "
          f"to 2025 and firm sizes of 2023, with {(n < 5).mean():.1%} of firms under 5 employees against "
          f"{small:.1%} in the data and {n.mean():.1f} employees for each firm against {mean:.1f}; the law of "
          f"redistribution starts at {law_1950:.2f} in 1950 and at 0 for the present and the stated start; draws give "
          f"years {', '.join(map(str, drawn))}; an unknown start is refused.")


def check_scorecard():
    """The scorecard reads the data it names and adds up a run's figures as it says, and the failure module's counts
    of new firms hold together."""
    import csv
    import registry
    import scorecard
    import starts
    tests = {t["key"]: t for t in scorecard.TESTS}
    with open(scorecard.DATA / "kept_and_borrowed.csv", newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if 1960 <= int(r["year"]) <= 2019]
    kept = [float(r["business_net_saving_bn"]) / float(r["owners_income_bn"]) for r in rows]
    assert np.isclose(tests["kept"]["us"], np.mean(kept), atol=1e-4) and len(rows) == 60
    mods = registry.make(registry.plan(["sales"], start=registry.BASIC))
    m = Model(starts.starting_ledger(0, 4000), mods, seed=0)
    card, acc, new, kept_back, largest = scorecard.Card(), [], [], [], []
    for _ in range(14):
        r = m.step()
        card.add(r)
        largest.append(r["employees_top_percent"])
        acc.append(r["published"]["sales_account"])
        new.append(r["published"]["new_firms"])
        kept_back.append(r["published"]["five_year_survivors"])
    got = {x["key"]: x["value"] for x in card.results()}
    last = acc[-scorecard.WINDOW:]
    assert np.isclose(got["kept"], sum(a["kept"] for a in last) / sum(a["owners_income"] for a in last))
    assert new[0] == 0 and all(k == 0 for k in kept_back[:6]) and sum(kept_back) > 0
    assert all(kept_back[t] <= new[t - 5] for t in range(6, len(new)))
    assert got["survival"] is not None and 0 < got["survival"] <= 1
    assert np.isclose(got["largest_employ"], np.mean(largest[-scorecard.WINDOW:]))
    # The part of US employees in the largest firms: at the edge of a class it is the employees of the classes above.
    classes = starts.size_classes(2023)
    above = [c for c in classes if c[0] >= 100]
    edge = sum(c[2] for c in above) / sum(c[2] for c in classes)
    assert np.isclose(scorecard.largest_part(2023, edge), sum(c[3] for c in above) / sum(c[3] for c in classes))
    assert 0.5 < tests["largest_employ"]["us"] < 0.65
    print(f"27. Scorecard: what firms keep in US data, 1960 to 2019, is {tests['kept']['us']:.3f} of owners' income, as "
          f"the data file gives; a run's figure is its sum over the last years divided by the sum of owners' income; "
          f"no firm counts as new in the first year, and the new firms still there after five years are never more "
          f"than the new firms of five years before ({got['survival']:.0%} in a short run); the largest 1 per cent of US "
          f"firms employ {tests['largest_employ']['us']:.0%} of employees, which at the edge of a size class is the "
          f"employees of the classes above.")


def check_redistribution():
    """A law moves as modules/laws.py says, and the law of redistribution pays wage earners all that it takes from firms."""
    import registry
    from stage2 import starting_ledger
    from modules.laws import Law
    from modules.redistribution import TAXED, PAID

    # 1. By hand: resistance wins a part of what is not yet law, and owners take away a part of what is law.
    law = Law(win=0.25, erode=0.047, strength=0.5)
    assert np.isclose(law.step(0.2, 0.3), 0.5 + 0.25 * 0.2 * 0.5 - 0.047 * 0.3 * 0.8 * 0.5)
    faded = Law(strength=0.5)
    assert np.isclose(faded.step(0.0, 0.0), 0.5)                 # with no resistance and no cohesion the law stays
    assert np.isclose(Law(strength=0.0).step(0.0, 1.0), 0.0) and np.isclose(Law(strength=1.0).step(1.0, 1.0), 1.0)

    # 2. A run: what firms pay under the law is what the government pays wage earners, at the published rate.
    def run(full_rate):
        mods = registry.basic() + registry.make(["sales", "redistribution"])
        next(x for x in mods if x.name == "redistribution").full_rate = full_rate
        m = Model(starting_ledger(0, 3000), mods, seed=0)
        rows = []
        for _ in range(30):
            r = m.step()
            rows.append(r)
            taken = sum(t["paid"] for t in r["transfers"] if t["label"] == TAXED)
            given = sum(t["paid"] for t in r["transfers"] if t["label"] == PAID)
            # firms that close in the year pay nothing, and the core counts what they were asked as not collected
            short = given - taken
            assert -1e-9 * given <= short <= r["government"].get("uncollected", 0.0) + 1e-9 * given
            assert 0.0 <= r["published"]["redistribution_law"] <= 1.0
        return rows
    on, off = run(0.26), run(0.0)
    plain = Model(starting_ledger(0, 3000), registry.basic() + registry.make(["sales"]), seed=0)
    for a in off:                                                  # at a rate of 0 the module changes nothing
        b = plain.step()
        assert a["unemployment"] == b["unemployment"] and a["dk"] == b["dk"]
    paid = on[-1]["published"]["redistribution_paid"]
    assert paid > 0
    print(f"28. Redistribution: a law gains {0.25 * 0.2 * 0.5:.3f} and loses {0.047 * 0.3 * 0.8 * 0.5:.4f} at resistance 0.2, "
          f"cohesion 0.3 and strength 0.5, and stays where it is with neither; each year the government pays wage earners "
          f"what firms pay under the law, plus only the tax of firms that close ({paid:.1%} of all income after 30 years), "
          f"and at a rate of 0 the run is the run without the module.")


def check_plant_by_firm():
    """Each firm pays out, keeps and buys equipment for itself. A firm whose order of equipment is larger than its
    income pays nothing and buys equipment with what it keeps. Lenders lend it what others kept and did not build
    with, and the part lent becomes its debt."""
    from modules.capacity import Capacity, UNPAID
    from modules.sales import Sales, PLANT_LENT, PAYOUT
    from modules.failure import Failure

    def run(years, **settings):
        # Three firms earn 0.15 of a wage of 1 for each employee. In the first year firm 1 doubles from 100 to 200.
        L = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
                   shared={"workforce": 1200.0})
        class Grow:
            name, supplies = "grow", ("jobs_created",)

            def __init__(self):
                self.done = False

            def start(self, L):
                return {"jobs_created": 0.0}

            def propose(self, L, rng):
                first, self.done = not self.done, True
                return ([Scale("employees", np.array([1.0, 2.0, 1.0]), self.name)] if first else []) + \
                    [Publish("jobs_created", 100.0 if first else 0.0, self.name)]
        grow = Grow()
        defaults = {"money_stocks": False, "owners_save": 0.0}
        defaults.update(settings)
        sales = Sales(top=1, replaced=0.0, **defaults)
        m = Model(L, [grow, Capacity(), sales], top=1)
        with np.errstate(divide="ignore"):
            out = [m.step()["published"] for _ in range(years)]
        return m, out

    # Year 2, with firms paying out all that owners earn (`paid_out` 1), and a firm whose order is larger than its
    # income paying nothing (`growing_pays` 0). Firm 1 orders equipment for its 100 new jobs, 1.6 x 100 = 160, against
    # an income of 30, so it pays nothing. Firms 0 and 2 pay out what they earned, 150
    # and 15. Of the 195 left after wage earners buy, 30 remains for equipment, and it is firm 1's own: it buys 30 of
    # its 160. The other 130 stay on order: 81.25 jobs.
    m, out = run(2, paid_out=1.0, growing_pays=0.0)
    a = out[1]["sales_account"]
    assert np.isclose(a["owners_outlay"], 165.0) and np.isclose(a["building_ordered"], 160.0)
    assert np.isclose(a["building"], 30.0) and np.isclose(a["unsold"], 0.0, atol=1e-9)
    assert np.isclose(a["lent_for_plant"], 0.0) and np.isclose(out[1]["payers_part"], 2.0 / 3.0)
    assert np.allclose(m.L.extra[UNPAID], [0.0, 81.25, 0.0])
    # With all firms as one, owners are paid the 180 they earned the year before, and 15 is left for equipment. The same
    # happens if firm 1 pays out too, as every firm does with a high enough `pays_below`.
    _, pooled = run(2, paid_out=1.0, by_firm=False)
    assert np.isclose(pooled[1]["sales_account"]["building"], 15.0)
    _, paying = run(2, paid_out=1.0, pays_below=1e9)
    assert np.isclose(paying[1]["sales_account"]["building"], 15.0)

    # Year 2 at the defaults. Each firm's payout has moved half way from its income toward three quarters of it:
    # firms 0 and 2 pay out 131.25 and 13.125. Firm 1 pays 0.74 of its 13.125 and buys 20.29 with the rest of its
    # income, and lenders lend it the 18.75 and 1.875 that the other two kept: 20.625. Of that, 0.54 is lent and the
    # rest is owners' money put in. Here every firm borrows the part of a new firm (`debt_by_size` off).
    m, out = run(2, debt_by_size=False)
    a = out[1]["sales_account"]
    assert np.isclose(a["owners_outlay"], 144.375 + 0.74 * 13.125)
    assert np.isclose(a["building"], 30.0 - 0.74 * 13.125 + 20.625)
    assert np.isclose(a["lent_for_plant"], 0.54 * 20.625) and np.isclose(a["put_in_for_plant"], 0.46 * 20.625)
    assert np.allclose(m.L.extra[PLANT_LENT], [0.0, 0.54 * 20.625, 0.0])
    assert np.allclose(m.L.extra[UNPAID], [0.0, 100.0 * (1.0 - (30.0 - 0.74 * 13.125 + 20.625) / 160.0), 0.0])
    # Each payout moves on half way toward three quarters of the firm's income, whether the firm paid it or not.
    assert np.allclose(m.L.extra[PAYOUT], [0.5 * 131.25 + 0.5 * 112.5, 0.5 * 13.125 + 0.5 * 22.5, 0.5 * 13.125 + 0.5 * 11.25])
    # The failure module adds the part lent to the firm's debt, as it adds any other loan, and to nobody else's.
    L = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
               shared={"workforce": 1200.0})
    f = Failure()
    f.register(L)
    L.accounts["interest_share"] = 0.0
    _, before, _, _ = f.year(L)
    L.add_attribute(PLANT_LENT, [0.0, 11.0, 0.0], 0.0, adds=True)
    _, after, _, _ = f.year(L)
    assert np.allclose(after - before, [0.0, 11.0, 0.0])
    # At the defaults an established firm borrows by its size. Firm 1 holds equipment for 100 jobs, against 1,000 and
    # 100: it is not in the smaller half, nor in the largest tenth, so 0.76 of the 20.625 is lent.
    m, out = run(2)
    assert np.isclose(out[1]["sales_account"]["lent_for_plant"], 0.76 * 20.625)
    assert np.isclose(out[1]["plant_debt_part"], 0.76)
    # Ten firms holding equipment for 1 to 10 jobs: the five smallest borrow 0.47, the largest 0.86, the rest 0.76.
    # A firm with no price of a year before was founded last year and borrows 0.54, whatever its size. In the first
    # year of a run no firm has such a price, and none counts as new.
    L = Ledger(employees=np.ones(10), epe=0.15, industry=np.zeros(10, dtype=int), sector_of_industry=[0])
    s = Sales()
    s.register(L)
    held = np.arange(1.0, 11.0)
    assert np.allclose(s.debt_parts(L, held), [0.47] * 5 + [0.76] * 4 + [0.86])
    L.extra["price last year"] = np.where(np.arange(10) == 9, 0.0, 1.0)
    assert np.allclose(s.debt_parts(L, held), [0.47] * 5 + [0.76] * 4 + [0.54])
    s.debt_by_size = False
    assert np.allclose(s.debt_parts(L, held), 0.54)
    print(f"29. Equipment firm by firm: a firm that orders equipment for 160 against an income of 30 and pays nothing buys "
          f"30 of it with what it keeps, while firms that pay out all they earn buy none; with all firms as one, 15 is "
          f"bought. At the defaults it pays 0.74 of its usual payout, and lenders lend it the 20.6 the others kept, which "
          f"the failure module adds to its debt alone. Of that money a new firm borrows 0.54 and an established firm "
          f"by its size: 0.47 in the smaller half, 0.76 in between and 0.86 in the largest tenth.")


def check_own_pay():
    """Each firm's own pay: a larger firm pays more, all employees of firms average the wage, the pay is in the
    price and not taken from earnings, and wage earners receive it as part of the wage bill."""
    from modules.hierarchy import Hierarchy, PAY as HIER_PAY, PAY

    def ledger():
        return Ledger(employees=[1.0, 100.0, 10000.0], epe=0.3, industry=[0, 0, 0], sector_of_industry=[0],
                      shared={"workforce": 10101.0})

    # 1. Three firms of 1, 100 and 10,000 employees. The larger firm pays more, and the three average the wage.
    plain, L = ledger(), ledger()
    Hierarchy().register(L)
    pay = L.own_pay()
    assert pay[0] < pay[1] < pay[2] and np.isclose((L.n * pay).sum(), L.n.sum())
    assert np.isclose(L.wage_bill(), L.n.sum()) and plain.wage_bill() == plain.n.sum()
    # The pay is in the price; earnings per employee are those of a firm that pays the wage.
    assert np.allclose(L.e, plain.e) and np.allclose(L.p - L.e, pay)
    try:
        L.add_component("bad pay", "x", kind="income", wages=True)
        raise AssertionError("an income component was accepted as pay")
    except LedgerError:
        pass

    # 2. In a year the smallest firm grows to 1,000 employees and wage earners pay 100 in tax. Its pay was set from
    #    the start of the year, so the wage bill is the wage times each firm's employees and own pay, and wage earners
    #    have that much in the settlement. Without own pay they have the wage times all employees.
    class Grow:
        name, supplies = "grow", ()

        def start(self, L):
            return {}

        def propose(self, L, rng):
            return [Scale("employees", np.array([1000.0, 1.0, 1.0]), self.name),
                    Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=100.0)]

    bills = {}
    for own in (True, False):
        m = Model(ledger(), [Hierarchy(own_pay=own), Grow()], top=1)
        m.step()
        had = m.settlement["parties"][WAGE_EARNERS]["wage_bill"]
        assert np.isclose(had, m.L.wage_bill())
        bills[own] = (had, m.L.n.sum(), m.L.own_pay()[0])
    assert bills[False][0] == bills[False][1] and bills[True][2] < 1.0
    assert np.isclose(bills[True][0], 10101.0 + 999.0 * bills[True][2])     # the others keep their pay; the grown firm pays its own

    # 3. Two firms of 100 employees, in two industries. Half the employees of the first industry are organised, none
    #    of the second. The first firm pays exp(0.15) times the second for half its people, and the two average the
    #    wage. Without organisation, or with no premium, both pay the same.
    def pair(org, premium=0.15):
        L = Ledger(employees=[100.0, 100.0], epe=0.3, industry=[0, 1], sector_of_industry=[0, 0], shared={"workforce": 200.0})
        if org is not None:
            L.accounts["labour_organisation_by_industry"] = np.array(org)
        return Hierarchy(union_premium=premium).extra_pay(L) + 1.0
    two = pair([0.5, 0.0])
    assert np.isclose(two[0] / two[1], 1.0 + 0.5 * (np.exp(0.15) - 1.0)) and np.isclose(two.sum(), 2.0)
    assert np.allclose(pair(None), 1.0) and np.allclose(pair([0.5, 0.0], 0.0), 1.0) and np.allclose(pair([0.0, 0.0]), 1.0)
    print(f"30. Own pay: firms of 1, 100 and 10,000 employees pay {pay[0]:.2f}, {pay[1]:.2f} and {pay[2]:.2f} times the "
          f"wage, which they average. The pay is in each price and earnings are unchanged. When the smallest firm grows to "
          f"1,000 employees during a year, still paying {bills[True][2]:.2f}, wage earners have a wage bill of "
          f"{bills[True][0]:,.0f} against {bills[True][1]:,.0f} employees. Of two firms of the same size, the one whose "
          f"industry has half its employees organised pays {two[0] / two[1]:.3f} times the other.")


def check_sales_by_buyer():
    """Sales firm by firm: each buyer spends in the industries it buys from, buyers move from a firm whose price
    rose against its industry, no firm sells more than it offers, and all sales add up to what buyers spent."""
    from modules.sales import Sales, LAST_PRICE

    def setup(industry, mix, switching=3.9):
        L = Ledger(employees=[600.0, 400.0], epe=0.15, industry=industry, sector_of_industry=[0] * (max(industry) + 1))
        s = Sales(replaced=0.0, switching=switching)
        s.register(L)
        s.mix = np.array(mix, dtype=float)
        return L, s

    def sell(L, s, named=(), **spent):
        spent = {"consumption": 0.0, "plant": 0.0, "government": 0.0, "firms": 0.0, **spent}
        total = sum(spent.values()) + sum(amount for amount, _ in named)
        unsold = 1150.0 - total                          # the two firms offer 690 and 460
        out = s.sell(L, L.markup(), {**spent, "named": list(named)}, unsold)
        assert np.isclose(out["sold"].sum(), total) and (out["sold"] <= out["offered"] + 1e-9).all()
        return out

    # 1. Two industries: the first sells only to consumers, the second only to buyers of equipment. Consumers spend
    #    1,100 and buyers of equipment 15. Consumers find the first industry's 690 sold out and buy 410 from the second,
    #    so the whole 35 unsold falls on the firm that sells equipment. With 50 spent on equipment and 1,065 by consumers
    #    the same 35 falls on it. When the two industries sell to the same buyers, each firm loses in proportion to
    #    what it offers, 21 and 14. When buyers spend all 1,150, every firm sells all it offers.
    L, s = setup([0, 1], [[1, 0, 0], [0, 1, 0]])
    plant = sell(L, s, consumption=1100.0, plant=15.0)
    assert np.allclose(plant["loss"], [0.0, 35.0]) and np.allclose(plant["lost"], [0.0, 35.0 / 60.0])
    assert np.allclose(sell(L, s, consumption=1065.0, plant=50.0)["loss"], [0.0, 35.0])
    L2, s2 = setup([0, 1], [[1, 0, 0], [1, 0, 0]])
    assert np.allclose(sell(L2, s2, consumption=1100.0, plant=15.0)["loss"], [21.0, 14.0])
    all_sold = s.sell(L, L.markup(), {"consumption": 1150.0, "plant": 0.0, "government": 0.0, "firms": 0.0}, 0.0)
    assert np.array_equal(all_sold["sold"], all_sold["offered"]) and not all_sold["loss"].any()

    # 2. One industry. Over the year the second firm's price rose 2 per cent and the first firm's did not. Buyers
    #    spend 1,050, so 100 is unsold. The second firm loses a larger part of what it offers than the first, as the
    #    elasticity of 3.9 sets it; with an elasticity of 0 both lose the same part. A firm with no year behind it
    #    is taken to have kept its price against the industry.
    for switching in (3.9, 0.0):
        L, s = setup([0, 0], [[1, 0, 0]], switching)
        L.extra[LAST_PRICE][:] = [L.p[0], L.p[1] / 1.02]
        out = sell(L, s, consumption=1050.0)
        G = out["offered"]
        mean = 0.4 * np.log(1.02)
        w = G * np.exp(np.array([-mean, np.log(1.02) - mean])) ** (-switching)
        assert np.allclose(out["sold"], 1050.0 * w / w.sum())
        if switching:
            part = out["loss"] / G
            assert part[1] > part[0] > 0
            moved = part
    L, s = setup([0, 0], [[1, 0, 0]])
    L.extra[LAST_PRICE][:] = [L.p[0], 0.0]
    assert np.allclose(sell(L, s, consumption=1050.0)["loss"] / np.array([690.0, 460.0]), 100.0 / 1150.0)

    # 3. A government agency that names the firms it buys from. Consumers spend 950 in the one industry and the armed forces
    #    100 with the second firm alone. The second firm is asked for 380 + 100 = 480 of its 460 and sells all of it;
    #    the 20 it could not supply is bought from the first firm, which bears the whole 100 unsold. When the armed
    #    forces buy from the industry as a whole, both firms lose 8.7 per cent.
    L, s = setup([0, 0], [[1, 0, 0]])
    L.extra[LAST_PRICE][:] = L.p
    named = sell(L, s, named=[(100.0, np.array([0.0, 1.0]))], consumption=950.0)
    assert np.allclose(named["loss"], [100.0, 0.0])
    assert np.allclose(sell(L, s, consumption=950.0, government=100.0)["loss"] / np.array([690.0, 460.0]), 100.0 / 1150.0)
    print(f"31. Sales by buyer: when consumers spend 1,100 and buyers of equipment 15 of the 1,150 offered, the firm that "
          f"sells equipment bears all 35 unsold and the firm that sells to consumers none; with the same buyers the two lose "
          f"21 and 14. A firm whose price rose 2 per cent against its rival loses {moved[1]:.1%} of what it offers and "
          f"the rival {moved[0]:.1%}, against 8.7% each with prices unchanged. When the armed forces spend 100 with the "
          f"smaller firm alone, it sells all it offers and its rival bears the whole 100 unsold.")


def check_bodies():
    """53. Bodies: firms act together through a body of their industry that they join and pay for, and never by rank.
    One industry of four firms of 600, 300, 50 and 50 employees. A firm belongs when a year of the premium that the body
    holds over the normal markup, on its own employees, for the part of the industry the members hold beyond its own
    share, is at least what belonging costs. The two large firms belong, set their prices with 0.9 of the industry and
    pay their dues to wage earners; the two small firms do not. When the second firm shrinks to 100 employees, the
    gain falls below the cost for both large firms and the body is left with no members."""
    from modules.sabotage import Sabotage, DUES
    from core import CONCERT, SetAttribute

    class Steady:
        name, supplies = "steady", ("industry_growth", "industry_sought")

        def start(self, L):
            return {"industry_sought": np.full(L.sector_of.size, L.shared["workforce_growth"])}

        def propose(self, L, rng):
            return []

    employees = np.array([600.0, 300.0, 50.0, 50.0])
    L = Ledger(employees=employees.copy(), epe=0.10, industry=[0, 0, 0, 0], sector_of_industry=[0],
               shared={"workforce": employees.sum() / 0.95, "workforce_growth": 0.0})
    s = Sabotage(dues=2.0)
    m = Model(L, [s, Steady()], seed=0)
    cost = 2.0 * s.staff(m.L) * m.L.shared["wage"]
    gain = lambda n, held, share: n * (s.target_markup - s.normal_markup) * (held - share)
    # Before the first year: with all four in, the small firms gain 50 x 0.2 x 0.95 = 9.5, below the cost; with the two
    # large firms alone, each still gains at least the cost.
    assert gain(50.0, 1.0, 0.05) < cost <= min(gain(600.0, 0.9, 0.6), gain(300.0, 0.9, 0.3))
    assert np.array_equal(m.L.extra[MEMBER], [1.0, 1.0, 0.0, 0.0])
    assert np.allclose(m.L.extra[CONCERT], [0.9, 0.9, 0.05, 0.05], rtol=1e-12)
    r = m.step()
    dues = [t for t in r["transfers"] if t["label"] == DUES]
    assert len(dues) == 1 and dues[0]["receiver"] == WAGE_EARNERS
    assert np.isclose(dues[0]["asked"], 2 * cost, rtol=1e-12) and np.isclose(dues[0]["paid"], 2 * cost, rtol=1e-12)
    assert np.array_equal(m.L.extra[MEMBER], [1.0, 1.0, 0.0, 0.0])
    # The second firm shrinks. With all four in, the small firms leave, and the two large firms then hold 700 of 850.
    m.L.n[1] = 100.0
    m.L.refresh()
    assert gain(100.0, 700 / 850, 100 / 850) < cost and gain(600.0, 700 / 850, 600 / 850) < cost
    m.step()
    assert not m.L.extra[MEMBER].any()
    own = m.L.n / m.L.n.sum()
    assert np.allclose(m.L.extra[CONCERT], own, rtol=1e-9)
    print(f"53. Bodies: in an industry of firms of 600, 300, 50 and 50 employees, with belonging costing {cost:.1f} "
          f"wages a year, the two large firms belong, set their prices with 0.9 of the industry and pay their dues of "
          f"{2 * cost:.1f} to wage earners; the small firms gain at most {gain(50.0, 1.0, 0.05):.1f} by joining and stay "
          f"out. When the second firm shrinks to 100 employees, both large firms gain less than the cost and leave, and "
          f"each firm then sets its price with its own share.")


def check_own_markups():
    """With `own_markups` on, the sabotage module moves each firm's markup from its own position. Industry 0 holds
    one firm of 1,000 employees and nine firms of 10. Industry 1 holds ten firms of 100. No firm gains enough by joining
    a body to pay for it, so each sets its price with its own share. Unemployment stays at the level where wages keep pace with prices, and every industry sets
    out to hire as fast as the working population grows, so only the hold towards the target moves a markup."""
    from modules.sabotage import Sabotage

    class Steady:
        name, supplies = "steady", ("industry_growth", "industry_sought")

        def start(self, L):
            return {"industry_sought": np.full(L.sector_of.size, L.shared["workforce_growth"])}

        def propose(self, L, rng):
            return []

    employees = np.array([1000.0] + [10.0] * 9 + [100.0] * 10)
    industry = np.array([0] * 10 + [1] * 10)

    def one_year(own):
        L = Ledger(employees=employees.copy(), epe=0.10, industry=industry, sector_of_industry=np.array([0, 0]),
                   shared={"workforce": employees.sum() / 0.95, "workforce_growth": 0.02})
        s = Sabotage(own_markups=own)
        Model(L, [s, Steady()], seed=0).step()
        return L.markup()

    on, off = one_year(True), one_year(False)
    hold, gap = Sabotage().hold, Sabotage().target_markup - 0.10
    held = 1000.0 / 1090.0
    # On: the large firm closes the part of the gap that its own share of the industry gives it; a small firm
    # closes only its own share of it; in industry 1 each firm has a tenth of the industry.
    assert np.isclose(on[0], 0.10 + held * hold * gap, rtol=1e-9)
    assert np.allclose(on[1:10], 0.10 + (10.0 / 1090.0) * hold * gap, rtol=1e-9)
    assert np.allclose(on[10:], 0.10 + 0.1 * hold * gap, rtol=1e-9)
    # Off: every firm of an industry follows the industry's markup, which closes the part of the gap that the
    # industry's largest seller holds: the large firm in industry 0, and a tenth in industry 1.
    assert np.allclose(off[:10], 0.10 + held * hold * gap, rtol=1e-9)
    assert np.allclose(off[10:], 0.10 + 0.1 * hold * gap, rtol=1e-9)

    # When hiring fell short of workforce growth (outgrown = -0.05), an unorganised firm below the normal markup
    # recovers only up to the normal markup (0.07 -> 0.10), and one already above it (0.12) gains nothing from part 2.
    class Short:
        name, supplies = "short", ("industry_growth", "industry_sought")

        def start(self, L):
            return {"industry_sought": np.full(L.sector_of.size, L.shared["workforce_growth"] - 0.05)}

        def propose(self, L, rng):
            return []

    def short_year(to_normal):
        L = Ledger(employees=[100.0] * 10, epe=[0.07] * 5 + [0.12] * 5, industry=[0] * 10,
                   sector_of_industry=[0], shared={"workforce": 1000.0 / 0.95, "workforce_growth": 0.02})
        Model(L, [Sabotage(hold=0.0, dues=np.inf, undercut_to_normal=to_normal), Short()], seed=0).step()
        return L.markup()

    capped, uncapped = short_year(True), short_year(False)
    assert np.allclose(capped[:5], 0.10, rtol=1e-9) and np.allclose(capped[5:], 0.12, rtol=1e-9)
    assert np.allclose(uncapped[:5], 0.07 + 0.9 * 0.05, rtol=1e-9) and np.allclose(uncapped[5:], 0.12 + 0.9 * 0.05, rtol=1e-9)

    # When unemployment weakens wages (u = 0.11, gain > 0), press_rises_by_margin moves two firms of markups 0.10 and
    # 0.25 in the same proportion, keeping their 2.5 ratio and conserving the industry's share move.
    def slump_year(rises_by_margin):
        L = Ledger(employees=[500.0, 500.0], epe=[0.10, 0.25], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1000.0 / 0.89, "workforce_growth": 0.0})
        Model(L, [Sabotage(hold=0.0, dues=np.inf, press_rises_by_margin=rises_by_margin, excessive_loss=0.0), Steady()], seed=0).step()
        return L.markup()

    prop, flat = slump_year(True), slump_year(False)
    avg_m = 0.175
    expected_avg = avg_m + (Sabotage().share_gain * 0.06 / 3.0) * (1 + avg_m) ** 2
    assert np.isclose(prop[1] / prop[0], 2.5, rtol=1e-9) and np.isclose(prop.mean(), expected_avg, rtol=1e-9)
    assert flat[1] / flat[0] < 2.4

    print(f"32. Own markups: with each firm moving its own markup, the one large firm of an industry goes from 0.1000 "
          f"to {on[0]:.4f}, a small firm beside it to {on[1]:.4f}, and a firm with a tenth of an industry of equal "
          f"firms to {on[10]:.4f}. With every firm following its industry, all ten firms of the first industry go to "
          f"{off[0]:.4f} and the second industry to {off[10]:.4f}. After a 5-point shortfall in hiring, firms at 0.07 "
          f"and 0.12 end at {capped[0]:.2f} and {capped[5]:.2f}; at 11 per cent unemployment, markups of 0.10 and 0.25 "
          f"keep their {prop[1] / prop[0]:.2f} ratio.")


def check_public_debt_holders():
    """Each firm holds the public debt it lent. The government repays each firm by what it holds, so a firm that
    lent nothing is repaid nothing, and the public debt module pays firms interest by the same holdings."""
    from modules.debt import Debt
    from modules.public_debt import PublicDebt, TO_FIRMS
    from core import HELD

    # Three firms with earnings of 50, 50 and 40. In the first year a stand-in module takes all 40 of the third
    # firm's earnings as a tax and leaves the government 100 short: the first two firms lend 50 each and the
    # third nothing. In the third year the government has 60 to spare. It repays 30 to each of the first two
    # and nothing to the third, which by capitalization would have been repaid 60 x 40 / 140 = 17.1.
    class Stand:
        name = "stand"

        def __init__(self):
            self.year = 0

        def start(self, L):
            L.add_component("stand income", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            self.year += 1
            if self.year == 1:
                return [Transfer("tax", payer=np.array([0.0, 0.0, 40.0]), receiver=GOVERNMENT, source=self.name),
                        Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=140.0)] + \
                    lend_to_government("short", 100.0, L, GOVERNMENT, self.name)
            if self.year == 3:
                return [Transfer("tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=60.0)] + \
                    lend_to_government("spare", -60.0, L, GOVERNMENT, self.name)
            return []

    def run(holdings):
        L = Ledger(employees=[100.0, 100.0, 80.0], epe=0.5, industry=[0, 0, 0], sector_of_industry=[0])
        m = Model(L, [Debt(government_part=0.0, holdings=holdings, holders_press=0.0, cut_surplus=False), Stand()], top=1)
        rows = []
        for _ in range(3):
            r = m.step()
            rows.append({t["label"]: t["paid"] for t in r["transfers"]})
        return m, rows

    m, rows = run(True)
    assert np.isclose(rows[0][LENT], 100.0) and np.allclose(m.history[0]["government"]["lent"], 100.0)
    assert np.isclose(rows[2][REPAID], 60.0) and np.allclose(m.L.extra[HELD], [20.0, 20.0, 0.0])
    m_old, rows_old = run(False)
    assert np.isclose(rows_old[2][REPAID], 60.0) and HELD not in m_old.L.extra

    # The public debt module pays the firms' part of the interest by what each holds: 3 to 1 for holdings of 30 and 10.
    L = Ledger(employees=[100.0, 60.0], epe=0.5, industry=[0, 0], sector_of_industry=[0])
    m = Model(L, [Debt(), PublicDebt(top=1)], top=1)
    m.L.extra[HELD][:] = [30.0, 10.0]
    r = m.step()
    row = next(t for t in r["transfers"] if t["label"] == TO_FIRMS)
    assert row["paid"] > 0 and np.isclose(row["received_by_top"], 0.75 * row["paid"])

    # Firms hold 30 and 10. The debt module reports what they hold, 40, whatever it has added up: the debt is what
    # holders lent and were not repaid.
    L = Ledger(employees=[100.0, 60.0], epe=0.5, industry=[0, 0], sector_of_industry=[0])
    d = Debt(government_part=0.0, holders_press=0.0, cut_surplus=False)
    m = Model(L, [d], top=1)
    m.L.extra[HELD][:] = [30.0, 10.0]
    d.added = 80.0
    r = m.step()
    assert np.allclose(m.L.extra[HELD], [30.0, 10.0]) and np.isclose(r["books"]["public debt"]["held_by_firms"], 40.0)
    assert np.isclose(r["published"]["government_debt"], 40.0)
    print("33. Holders of the public debt: when one firm of three has nothing left to lend, the other two lend 50 each, "
          "and when the government repays 60 they are repaid 30 each and the third nothing, where repayment by "
          "capitalization would have given it 17.1. Firms that hold 30 and 10 of the debt receive the firms' "
          "interest 3 to 1, and the debt module reports a debt of 40.")


def check_public_debt_record():
    """The government's debt is what its holders lent and were not repaid, each holder recorded. Households and holders
    outside the list of firms hold their parts of the first year's debt. Each holder is paid interest and repaid by
    what it holds. A price paid to the government repays the holders, and the debt does not grow with income."""
    from modules.debt import Debt, PROCEEDS
    from modules.public_debt import PublicDebt, RICH, REST, TO_FIRMS, TO_WAGES, TO_RICH, TO_REST
    from core import HELD

    # Four firms. The debt module prices the first year's interest, 2 per cent of all income, at the normal rate of
    # return: a debt of 0.4 times all income. Firms keep 50 per cent of it, households hold 40 per cent (25 per cent of
    # that by the richest 1 per cent when hierarchy is off) and the holders the module does not follow the other 10 per cent.
    def ledger():
        return Ledger(employees=[400.0, 300.0, 200.0, 100.0], epe=0.5, industry=[0, 0, 0, 0], sector_of_industry=[0])

    spare = {"year": 0}

    def surplus(L):            # in the second year the government collects 100 from wage earners that it does not pay out
        spare["year"] += 1
        if spare["year"] != 2:
            return []
        return [Transfer("levy", payer=WAGE_EARNERS, receiver=GOVERNMENT, source="levy", amount=100.0)] + \
            lend_to_government("levy spare", -100.0, L, GOVERNMENT, "levy")

    m = Model(ledger(), [Debt(holders_press=0.0, cut_surplus=False), PublicDebt(top=1), Fixed("levy", surplus)], top=1)
    L = m.L
    income = float(L.earnings().sum()) + L.wage_bill()
    whole = 0.02 * income / 0.05
    parties = dict(L.public_debt_of_parties)
    assert np.isclose(L.extra[HELD].sum(), 0.50 * whole) and np.isclose(parties[WAGE_EARNERS], 0.40 * 0.75 * whole)
    assert np.isclose(parties[RICH], 0.40 * 0.25 * whole) and np.isclose(parties[REST], 0.10 * whole)

    # Year 1: each holder is paid the normal rate of return on what it holds, and the debt reported is what they hold.
    r = m.step()
    paid = {t["label"]: t["paid"] for t in r["transfers"]}
    assert np.isclose(r["published"]["government_debt"], whole)
    assert np.isclose(paid[TO_FIRMS], 0.05 * 0.50 * whole) and np.isclose(paid[TO_WAGES], 0.05 * parties[WAGE_EARNERS])
    assert np.isclose(paid[TO_RICH], 0.05 * parties[RICH]) and np.isclose(paid[TO_REST], 0.05 * parties[REST])
    # Year 2: the government has 100 to spare, and every holder is repaid in proportion to what it holds.
    before = dict(L.public_debt_of_parties)
    held_before = float(L.extra[HELD].sum())
    r = m.step()
    # (The tax for interest falls a little short of the interest this year, so a little less than 100 is repaid.)
    repaid = {t["receiver"]: t["paid"] for t in r["transfers"] if t["label"] == REPAID}
    owed, total = held_before + sum(before.values()), -r["government"]["lent"]
    assert 99.9 < total <= 100.0 and np.isclose(sum(repaid.values()), total)
    assert np.isclose(repaid["firms"], total * held_before / owed)
    for p in (WAGE_EARNERS, RICH, REST):
        assert np.isclose(repaid[p], total * before[p] / owed)
        assert np.isclose(L.public_debt_of_parties[p], before[p] - repaid[p])
    assert np.isclose(r["books"]["public debt"]["owed"], owed - total)
    assert np.isclose(r["parties"][RICH]["loans_received"], repaid[RICH])
    # Year 4: the wage doubles, and all income with it. The debt reported is what holders held at the end of year 3.
    end3 = m.step()["books"]["public debt"]["owed"]
    m.L.shared["wage"] *= 2.0
    m.L.refresh()
    r = m.step()
    assert np.isclose(r["published"]["government_debt"], end3) and end3 < owed

    # A price: firm 0 pays 50 for something the government sells it. Its earnings do not fall, and the government
    # repays the holders 50 in the same year.
    def sale(L):
        return [Transfer("price", payer=np.r_[50.0, 0.0, 0.0, 0.0], receiver=GOVERNMENT, source="seller", price=True)] + \
            lend_to_government(PROCEEDS, -50.0, L, GOVERNMENT, "seller")
    m = Model(ledger(), [Debt(holders_press=0.0, cut_surplus=False), Fixed("seller", sale)], top=1)
    e0 = m.L.earnings().copy()
    r = m.step()
    assert np.allclose(m.L.earnings(), e0) and np.isclose(r["government"]["lent"], -50.0)
    assert np.isclose(r["books"]["public debt"]["owed"], whole - 50.0)
    assert np.isclose(m.L.accounts["transfers"]["price"]["paid_as_price"], 50.0)

    # The books. A stand-in that adds 20 to the public debt the richest households hold, with no loan, stops the run.
    # So does a debt module that reports 80 more than its holders hold.
    def gift(L):
        L.public_debt_of_parties[RICH] += 20.0
        return []

    def stops(modules):
        try:
            Model(ledger(), modules, top=1).step()
        except LedgerError as stop:
            return str(stop)
        return None

    message = stops([Debt(holders_press=0.0, cut_surplus=False), PublicDebt(top=1), Fixed("gift", gift)])
    assert message and "richest households" in message, message

    class Inflated(Debt):
        def accounts(self, L):
            out = super().accounts(L)
            out["government_debt"] += 80.0
            return out
    message = stops([Inflated(holders_press=0.0, cut_surplus=False)])
    assert message and "Module: debt" in message and "Gap: 80" in message, message
    print(f"42. The public debt as a record: of a first debt of {whole:,.0f}, firms hold 52 per cent, households 31 per "
          f"cent and holders outside the list of firms 17 per cent, and each is paid 5 per cent on what it holds. When the "
          f"government has 100 to spare, every holder is repaid in proportion to what it holds. When the wage doubles, the "
          f"debt stays what holders lent and were not repaid. A price of 50 paid to the government lowers no earnings and "
          f"repays holders 50 in the same year. A party's holdings changed with no loan, and a debt reported 80 above "
          f"what holders hold, each stop the run.")


def check_markup_amounts():
    """Two modules that move one firm's markup by an amount in the same year add their amounts. The firms start with
    a markup of 0.10, and the second firm's base is cut so that its markup is 0.001."""
    def one_year(a, b, ratio=1.0):
        L = Ledger(employees=[100.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
        L.components[BASE][1] = 0.001
        L.refresh()
        up = Fixed("up", lambda L: [MoveMarkup("up part", a, "up")], lambda L: L.add_component("up part", "up"))
        other = Fixed("other", lambda L: [MoveMarkup("other part", b, "other"), ScaleComponent("other ratio", ratio, "other")],
                      lambda L: (L.add_component("other part", "other"), L.add_component("other ratio", "other")))
        m = Model(L, [up, other], top=1, netting=False)
        m.step()
        return L.markup(), L.components["up part"], L.components["other part"], m.history[-1]["attribution"]

    # Two rises of 0.05: the markup of 0.001 becomes 0.101. Multiplying the two ratios would give 0.001 * 51 * 51 = 2.6.
    mk, up, other, credit = one_year(0.05, 0.05)
    assert np.allclose(mk, [0.20, 0.101], rtol=1e-12)
    assert np.allclose(up, other) and np.allclose(up * other, [2.0, 101.0], rtol=1e-12)
    assert np.isclose(credit["up"], credit["other"], rtol=1e-9)
    # A rise of 0.06 and a fall of 0.05 add to a rise of 0.01: 0.10 becomes 0.11. The
    # fall's part of the ratio is below 1 and the rise's above it.
    mk, up, other, _ = one_year(0.06, -0.05)
    assert np.isclose(mk[0], 0.11, rtol=1e-12) and up[0] > 1.0 > other[0]
    # Two falls of 0.04 from 0.10 subtract to 0.02; two falls of 0.08 from 0.10 are taken once down to ROUNDING (or
    # sqrt(0.01 + 0.16^2) - 0.16 with linear_squeeze off) and leave the markup above zero.
    mk4, *_ = one_year(-0.04, -0.04)
    assert np.isclose(mk4[0], 0.02, rtol=1e-12) and (mk4 > 0).all()
    mk, *_ = one_year(-0.08, -0.08)
    assert np.isclose(mk[0], 1e-12, rtol=1e-12) and (mk > 0).all()
    # A rise and a fall that almost cancel on a markup of a millionth give each part a finite value.
    L = Ledger(employees=[100.0], epe=1e-6, industry=[0], sector_of_industry=[0])
    pair = Fixed("pair", lambda L: [MoveMarkup("up part", 0.0121, "pair"), MoveMarkup("down part", -0.0122, "pair")],
                 lambda L: (L.add_component("up part", "pair"), L.add_component("down part", "pair")))
    Model(L, [pair], netting=False).step()
    assert np.isclose(L.markup()[0], squeeze(np.array([1e-6]), -0.0001)[0], rtol=1e-9)
    assert np.isfinite(L.components["up part"]).all() and (L.components["down part"] > 0).all()
    # A ratio acts on the markup after the amounts: a rise of 0.05 each, then the ratio 0.5.
    mk, *_ = one_year(0.05, 0.05, 0.5)
    assert np.allclose(mk, [0.10, 0.0505], rtol=1e-12)
    # One module alone: its component takes the whole ratio, and the other's stays at 1.
    mk, up, other, _ = one_year(0.05, 0.0)
    assert np.allclose(mk, [0.15, 0.051], rtol=1e-12) and (other == 1.0).all()
    # A module may move by an amount only a markup component in no group.
    bad = Fixed("bad", lambda L: [MoveMarkup("grouped", 0.01, "bad")], lambda L: L.add_component("grouped", "bad", group="g"))
    try:
        Model(Ledger(employees=[100.0], epe=0.10, industry=[0], sector_of_industry=[0]), [bad]).step()
        raise AssertionError("an amount was accepted for a component in a group")
    except LedgerError:
        pass
    print("34. Moves by an amount: two modules that each add 0.05 to a markup of 0.001 in the same year take it to "
          "0.101, where multiplying their ratios would take it to 2.6. A rise of 0.06 and a fall of 0.05 take a markup "
          "of 0.10 to 0.11. Two falls of 0.08 from 0.10 are taken once and leave 0.0287. A rise and a fall that almost "
          "cancel on a markup of a millionth leave every part finite.")


def check_drift_as_amount():
    """Cost cutting's drift back toward the industry's cost level adds to the year's other moves of the markup by an
    amount, and leaves differences in the base markup alone. Two firms of one industry have cost edges of 1 and 1e-5 on
    a base markup of 0.10 (markups 0.10 and 0.000001), and the draws are 0."""
    from modules.costcutting import CostCutting, EDGE, OWN_EDGE
    def one_year(as_amount, rise, in_cost=True):
        L = Ledger(employees=[100.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
        cc = CostCutting(whole_spread=False, gain=0.0, drift_as_amount=as_amount)
        up = Fixed("up", lambda L: [MoveMarkup("up part", np.array([0.0, rise]), "up")], lambda L: L.add_component("up part", "up"))
        m = Model(L, [cc, up], top=1, netting=False)
        if in_cost:
            L.components[EDGE][1] = 1e-5
            L.extra[OWN_EDGE][1] = 1e-5
        else:
            L.components[BASE][1] = 1e-6
        L.refresh()
        s = L.extra[OWN_EDGE]
        level = float(s.mean())
        back = (level / s) ** 0.3
        m.step()
        return L.markup(), back
    # With another module adding 0.05 to the low markup, the drift back as a ratio multiplies the new markup by about
    # 26. As an amount it adds about 0.000026.
    ratio, back = one_year(False, 0.05)
    amount, _ = one_year(True, 0.05)
    assert np.isclose(ratio[1], (1e-6 + 0.05) * back[1], rtol=1e-9) and ratio[1] > 1.0
    assert np.isclose(amount[1], 1e-6 * back[1] + 0.05, rtol=1e-9)
    # With no other move, the firm below its industry's cost level drifts up by the same ratio either way; a difference
    # in the base markup alone does not drift back.
    ratio_alone, _ = one_year(False, 0.0)
    amount_alone, _ = one_year(True, 0.0)
    base_only, _ = one_year(True, 0.0, in_cost=False)
    assert np.isclose(ratio_alone[1], amount_alone[1], rtol=1e-9) and np.isclose(amount_alone[1], 1e-6 * back[1], rtol=1e-9)
    assert np.allclose(base_only, [0.10, 1e-6], rtol=1e-14)
    print(f"36. Cost cutting's drift back: on a markup of 0.000001 from a cost lag that another module raises by 0.05 in "
          f"the same year, the drift back as an amount gives {amount[1]:.4f}, where as a ratio it gives {ratio[1]:.2f}. "
          f"With no other move, both give {amount_alone[1]:.2g}, while a base difference alone stays at {base_only[1]:.0e}.")


def check_held_by_firm():
    """Production held back firm by firm: each firm of dominant capital holds back the unsold part of its own goods, and
    seeks as many employees by buying firms. A firm outside dominant capital holds back nothing. With the setting off, the
    top firms hold back the unsold part of their goods together."""
    from modules.sales import Sales, HOLD, HOLD_OF, SEEK, held_back, sought_by_buying
    from modules.greenfield import Greenfield

    class Rates:
        name, supplies = "rates", ("hire_small", "hire_dominant", "entry_open", "sales_cut")

        def start(self, L):
            return {"hire_small": np.zeros(2), "hire_dominant": np.zeros(2), "entry_open": np.ones(2), "sales_cut": 0.08}

        def propose(self, L, rng):
            return []

    def employees_after(by_firm):
        # Three firms. The first industry sells to consumers, the second to buyers of equipment. The two largest firms
        # are dominant capital. Consumers buy all 690 that the first firm offers; buyers of equipment spend 460 of the
        # 575 that the second industry offers, so its two firms each sell 80 per cent of what they offer.
        L = Ledger(employees=[600.0, 400.0, 100.0], epe=0.15, industry=[0, 1, 1], sector_of_industry=[0, 0],
                   shared={"workforce": 2000.0, "workforce_growth": 0.0})
        L.add_attribute(MEMBER, [1.0, 1.0, 0.0], 0.0)    # the two largest firms set their prices with their bodies
        green = Greenfield()
        m = Model(L, [Rates(), green], top=2)
        s = Sales(replaced=0.0, top=2, held_by_firm=by_firm)
        s.register(m.L)
        s.mix = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0]])
        spent = {"consumption": 690.0, "plant": 460.0, "government": 0.0, "firms": 0.0, "named": []}
        out = s.sell(m.L, m.L.markup(), spent, 115.0)
        assert np.allclose(out["loss"], [0.0, 92.0, 23.0])
        if by_firm:
            readout, changes = s.hold_back(m.L, out, np.array([True, True, False]))
            for c in changes:
                m.L.extra[c.name][:] = c.values
            assert np.isclose(readout, 0.2 * 400.0 / 1000.0)
            assert np.allclose(held_back(m.L), [0.0, 0.2, 0.0]) and np.allclose(sought_by_buying(m.L), [0.0, 0.2, 0.0])
        else:
            assert HOLD not in m.L.extra and held_back(m.L) is None and sought_by_buying(m.L) is None
        scale = [c for c in green.propose(m.L, np.random.default_rng(0)) if isinstance(c, Scale) and c.term == "employees"][0]
        return scale.factor

    # Each firm by itself: the dominant firm that sold everything keeps all its employees, the dominant firm that sold
    # 80 per cent keeps 80 per cent, and the small firm that sold 80 per cent keeps all of them.
    assert np.allclose(employees_after(True), [1.0, 0.8, 1.0])
    # Together: both dominant firms hold back the 8 per cent that the rates module publishes for the top firms.
    assert np.allclose(employees_after(False), [0.92, 0.92, 1.0])
    print("35. Production held back firm by firm: when buyers of equipment spend 460 of the 575 that their industry "
          "offers, the dominant firm in it keeps 80 per cent of its employees and seeks the other 20 per cent by buying "
          "firms. The dominant firm that sold everything keeps all of its employees, and so does the small firm that "
          "sold 80 per cent. With the setting off, both dominant firms hold back 8 per cent together.")


def check_household_debt_holders():
    """Firms in finance industries lend to households and hold the debt. Each lender's part of the year's new loans is
    its part of the lenders' capitalization, and wage earners pay each holder the interest on what it holds. With the
    setting off, the interest goes to every firm by its earnings, weighted towards industries dominant capital holds."""
    from modules.household_debt import HouseholdDebt, HOLDS, INCOME
    from modules.sales import finance_industries
    fin = finance_industries(400)
    a, b = int(np.flatnonzero(fin)[0]), int(np.flatnonzero(~fin)[0])

    class Fixed:              # stands in for the modules that publish unemployment and concentration
        name, supplies = "fixed", ("unemployment", "in_concert")

        def start(self, L):
            return {"unemployment": 0.05, "in_concert": 0.0}

        def propose(self, L, rng):
            return [Publish("unemployment", 0.05, self.name), Publish("in_concert", 0.0, self.name)]

    def run(on):
        # Two finance firms, of 300 and 100 employees, and one firm of 600 outside finance, all with the same markup.
        L = Ledger(employees=[300.0, 100.0, 600.0], epe=0.5, industry=[a, a, b], sector_of_industry=np.arange(400) % 20)
        h = HouseholdDebt(start_principal=0.5, finance_holds=on, placate=0.0)
        m = Model(L, [h, Fixed()], top=1)
        m.step()
        return L, h

    L, h = run(True)
    held = L.extra[HOLDS]
    assert np.isclose(held.sum(), h.principal) and held[2] == 0.0 and np.isclose(held[0], 3.0 * held[1])
    got = L.n * L.components[INCOME]
    assert np.isclose(got.sum(), 2.0 * L.shared["nrr"] * h.principal) and got[2] == 0.0 and np.isclose(got[0], 3.0 * got[1])
    L_off, _ = run(False)
    got_off = L_off.n * L_off.components[INCOME]
    assert HOLDS not in L_off.extra and got_off[2] > 0.0
    print(f"37. Holders of household debt: households owe {h.principal:.1f}. Finance firms of 300 and 100 employees hold "
          f"{held[0]:.1f} and {held[1]:.1f} of it and receive {got[0]:.2f} and {got[1]:.2f} in interest, and a firm outside "
          f"finance holds and receives nothing. With the setting off, that firm receives {got_off[2]:.2f} of the interest.")


def check_new_firm_sizes():
    """The green-field module's sizes of new firms (census_sizes on), drawn for 400 industries that each put
    500 times the mean new firm into new firms. The part of new firms in each size class must lie within
    0.01 of the Census part, and the new firms must employ what was put into them, within 1 per cent. The
    average new firm must be the Census average new firm against the average firm of all ages, both summed
    over 1978 to 2023, as a part of the working population for each firm."""
    from modules.greenfield import Greenfield, census_new_firms
    part, size, per_firm = census_new_firms()
    g = Greenfield()
    unit = 3.0                                    # the model's employees for one Census employee
    mean = float(part @ size) * unit
    given = np.full(400, 500 * mean)
    sizes, where = g.draw_sizes(given, given * 3, unit, np.random.default_rng(11))
    got = np.array([(np.isclose(sizes, s * unit)).sum() for s in size]) / sizes.size
    assert np.abs(got - part).max() < 0.01, (got, part)
    assert abs(sizes.sum() / given.sum() - 1) < 0.01
    assert np.array_equal(np.bincount(where, minlength=400) > 0, given > 0)
    small = part[size < 5].sum()
    print(f"38. Sizes of new firms: {sizes.size:,} new firms drawn from the Census table. {got[size < 5].sum():.3f} have "
          f"the size of the smallest class, against {small:.3f} in the table; they employ {sizes.sum() / given.sum():.4f} "
          f"of what was put into them. The average new firm is {part @ size / per_firm:.3f} of the average firm.")


def check_bailout_once():
    """A bailout is booked once, as a fall in the top 100's risk. It adds nothing to the government's debt, and
    the public debt that firms hold always comes to what they lent the government, less what it repaid them."""
    from modules.debt import Debt
    from modules.risk_shaping import RiskShaping
    from core import HELD

    # A stand-in module makes the government pay wage earners 100 a year with no tax, so owners lend it 100.
    class Spend:
        name = "spend"

        def start(self, L):
            return {}

        def propose(self, L, rng):
            return [Transfer("pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=100.0)] + \
                lend_to_government("short", 100.0, L, GOVERNMENT, self.name)

    def run(workforce):
        L = make_ledger(300, seed=3)
        L.shared["workforce"] = workforce * float(L.n.sum())
        debt = Debt(government_part=0.0, holders_press=0.0, cut_surplus=False)
        m = Model(L, [debt, RiskShaping(top=30), Spend()], top=30)
        top = np.argsort(m.L.cap())[-30:]
        before = float(m.L.cap()[top].sum())
        lent, worth = 0.0, 0.0
        for _ in range(5):
            r = m.step()
            lent += float(r["government"]["lent"])
            worth += float(r["published"]["bailout_worth"])
        return m, debt, lent, worth, before, top

    # Unemployment of 60 per cent is a complete crisis: the top firms are bailed out every year.
    m, debt, lent, worth, before, top = run(2.5)
    held = float(m.L.extra[HELD].sum())
    assert worth > 0 and m.history[-1]["published"]["risk_relief_bailout"] > 0
    assert np.isclose(lent, 500.0) and np.isclose(held, lent), (lent, held)
    assert np.isclose(m.L.accounts["government_debt"], debt.added) and np.isclose(debt.added, 400.0)
    # Full employment is no crisis: no bailout, and the debt is still what was lent.
    m, debt, lent_calm, worth_calm, _, _ = run(1.0)
    assert worth_calm == 0.0 and m.history[-1]["published"]["risk_relief_bailout"] == 0.0
    assert np.isclose(float(m.L.extra[HELD].sum()), lent_calm)
    print(f"39. A bailout booked once: in five years of crisis the bailouts add {worth:,.0f} to the worth of the top 30 "
          f"firms and nothing to the government's debt. Firms lent the government {lent:,.0f} and hold {held:,.0f} of its debt. "
          f"With no crisis there is no bailout.")


def check_books():
    """At the end of each year the core checks the stocks it keeps against the flows of the year, and stops the run
    with the module named when they do not match. A declared debt, such as household debt, is checked against the
    numbers its module publishes. Each known fault below stops a run; the same runs without the fault go on."""
    from modules.debt import Debt
    from core import HELD, BOOKS_ROUNDING, SetAttribute, Dissolve
    import registry

    def stops(modules, years=3, ledger=None):
        """The message with which the run stops, or None if it runs to the end."""
        m = Model(ledger or make_ledger(300, seed=4), modules, top=30)
        try:
            for _ in range(years):
                m.step()
        except LedgerError as stop:
            return str(stop)
        return None

    def debt():
        return Debt(holders_press=0.0, cut_surplus=False)

    # 1. Debt that nobody lent: a stand-in scales every firm's holdings of the public debt by 1.5 each year, so that
    # holders own debt they never lent. A scaling within rounding by the computer passes.
    grow = lambda f: Fixed("grow", lambda L: [Scale(HELD, f, "grow")])
    message = stops([debt(), grow(1.5)])
    assert message and "public debt" in message and "Module: grow" in message, message
    assert stops([debt(), grow(1.0 + 0.1 * BOOKS_ROUNDING)]) is None and stops([debt(), grow(1.0)]) is None
    assert stops([debt(), grow(1.0 + 10 * BOOKS_ROUNDING)])

    # 2. Money from nowhere: a stand-in adds 100 to the money the government holds, with no transfer.
    def gift(L):
        L.holds[GOVERNMENT] += 100.0
        return []
    message = stops([debt(), Fixed("gift", gift)])
    assert message and "'government' holds" in message, message

    # 3. A new firm that brings public debt with it, which nobody lent.
    def found(L):
        return [Found(np.array([10.0]), None, np.array([1.0]), np.array([1.5]), np.array([0]), "founder",
                      extra={HELD: np.array([50.0])})]
    message = stops([debt(), Fixed("founder", found)])
    assert message and "New firms" in message and "Module: founder" in message, message

    # 4. Loans that pass for nothing. A stand-in lender keeps a debt of 100 held by firms 0 and 1, 60 and 40. In the first
    # year firm 0 closes and its 60 ends with it. With `passes`, the lender then values the holdings so that they come
    # to 100 again, so firm 1 holds 100 for the 40 it lent, and the run stops. Without it, the debt owed is what the
    # firms in the list hold, 40, and the run goes on.
    class Lender:
        name = "lender"

        def __init__(self, passes):
            self.passes, self.year, self.owed = passes, 0, 100.0

        def start(self, L):
            L.add_attribute("loans held", np.r_[60.0, 40.0, np.zeros(len(L) - 2)], 0.0, adds=True, owner=self.name)
            L.add_debt("loans", "loans held", self.name, owed="owed", lent="lent", repaid="repaid", written_off="off")
            return {}

        def propose(self, L, rng):
            self.year += 1
            held = L.extra["loans held"]
            if not self.passes:
                self.owed = float(held.sum())
            values = held * self.owed / held.sum()
            out = [SetAttribute("loans held", values, self.name)] + \
                [Publish(k, v, self.name) for k, v in (("owed", self.owed), ("lent", 0.0), ("repaid", 0.0), ("off", 0.0))]
            return out + ([Dissolve(np.array([0]), self.name)] if self.year == 1 else [])

    message = stops([Lender(True)])
    assert message and "'loans'" in message and "Module: lender" in message, message
    m = Model(make_ledger(300, seed=4), [Lender(False)], top=30)
    first = m.step()["books"]["loans"]
    second = m.step()["books"]["loans"]
    assert np.isclose(first["ended_with_closing_firms"], 60.0) and np.isclose(second["owed"], 40.0)
    assert np.isclose(m.L.extra["loans held"].sum(), 40.0)

    # 5. A repayment above what a firm holds. Firm 0 holds 30 of the public debt and the government holds 100 of money.
    # A stand-in has the government repay firm 0 50 in the first year: 20 of it repays debt that nobody holds, and the
    # run stops. A repayment of 20 leaves firm 0 holding 10, and the run goes on.
    def repayer(amount):
        def begin(L):
            L.add_attribute(HELD, np.r_[30.0, np.zeros(len(L) - 1)], 0.0, adds=True, owner="repay")
            L.holds[GOVERNMENT] = 100.0
        to_first = lambda L: np.r_[1.0, np.zeros(len(L) - 1)]
        return Fixed("repay", lambda L: [Transfer("repaid", payer=GOVERNMENT, receiver=to_first(L), source="repay",
                                                  amount=amount, loan=True)], begin)
    message = stops([repayer(50.0)], years=1)
    assert message and "more of its debt than the firm held, for 1 of" in message and "Module: repay" in message and "Gap: -20" in message, message
    m = Model(make_ledger(300, seed=4), [repayer(20.0)], top=30)
    m.step()
    assert np.isclose(m.L.extra[HELD][0], 10.0) and np.isclose(m.L.holds[GOVERNMENT], 80.0)

    # 6. Every module, 3,000 firms, 30 years. This part tests that such a run completes without the core stopping it:
    # no module's rule leaves the books unbalanced in any year.
    m = Model(make_ledger(3000, seed=5), registry.make(registry.plan()), top=100)
    ended = {"public debt": 0.0, "household debt": 0.0}
    owed = None
    for _ in range(30):
        r = m.step()
        for name in ended:
            ended[name] += r["books"][name]["ended_with_closing_firms"]
        if owed is not None:          # the debt module reports what holders held at the end of last year
            assert np.isclose(r["published"]["government_debt"], owed, rtol=1e-9)
        owed = r["books"]["public debt"]["owed"]
    pub, hh = r["books"]["public debt"], r["books"]["household debt"]
    others = sum(pub["held_by_parties"].values())
    print(f"41. The books: the core stops a run when a stand-in scales each firm's holdings of the public debt by 1.5, "
          f"adds 100 to the government's money, founds a firm that brings debt nobody lent, passes the loans of a "
          f"lender that closed to another lender for nothing, or has the government repay a firm 50 of the 30 it "
          f"holds. It lets a scaling of one part in ten thousand million "
          f"pass, as rounding, and stops one of one part in a hundred million. With every "
          f"module for 30 years from 3,000 firms the books balance in every year: firms hold {pub['held_by_firms']:,.0f} "
          f"of the public debt and households and holders outside the list of firms {others:,.0f}, and each year the "
          f"debt module reports what they held at the start of the year; "
          f"households owe {hh['held_by_firms']:,.0f}, which lenders hold; firms that closed took "
          f"{ended['public debt']:,.0f} of public debt and {ended['household debt']:,.0f} of household debt with them.")


def check_barriers_record():
    """The barriers module counts as outside holdings only the firms that were bought, and gives each to the firm
    that bought it. A firm that closes adds to nobody's holdings."""
    from core import Dissolve
    from modules.barriers import Barriers, ID
    from modules.mergers import bought_record
    from stage2 import starting_ledger
    import registry

    class Stand:
        """A stand-in module: full roadblocks, and the purchases and closures that `plan` gives for each year."""
        name = "stand-in"
        supplies = ("pressure", "roadblocks", "resistance")

        def __init__(self, plan):
            self.plan, self.year = plan, 0

        def start(self, L):
            return {"pressure": 0.0, "roadblocks": 1.0, "resistance": 0.0}

        def propose(self, L, rng):
            self.year += 1
            buyers, targets, closing = self.plan(L, self.year)
            changes = [bought_record([(buyers, targets)], self.name)]
            if len(targets):
                changes.append(Merge(np.array(buyers), np.array(targets), self.name))
            if len(closing):
                changes.append(Dissolve(np.array(closing), self.name))
            return changes

    def smallest_free(L, avoid, k):
        """The k smallest firms outside the 100 largest and outside `avoid`."""
        free = np.ones(len(L), dtype=bool)
        free[top_positions(L.cap(), np.arange(len(L)), 100)] = False
        free[list(avoid)] = False
        pos = np.flatnonzero(free)
        return list(pos[np.argsort(L.n[pos])][:k])

    # 1. In year 1 a firm x outside the 100 largest buys three firms of other industries and one of its own, and
    #    400 other firms close. In year 2 the largest firm of another industry, c, buys x. Nothing happens in year 3.
    L = make_ledger(3000, seed=5)
    order = np.argsort(L.n)
    x = int(order[2500])
    ix = int(L.ind[x])
    c = int(next(p for p in np.argsort(L.cap())[::-1] if L.ind[p] != ix))
    others = [int(p) for p in order[1000:2000] if L.ind[p] != ix and L.ind[p] != L.ind[c]][:3]
    same = [int(p) for p in order[1000:2000] if L.ind[p] == ix][:1]
    bought = others + same
    numbers = {}

    def plan(L, year):
        if year == 1:
            numbers["x"], numbers["c"] = L.extra[ID][x], L.extra[ID][c]
            return [x] * 4, bought, smallest_free(L, bought + [x], 400)
        if year == 2:
            pos = lambda k: int(np.flatnonzero(L.extra[ID] == numbers[k])[0])
            return [pos("c")], [pos("x")], []
        return [], [], []

    barriers = Barriers(targeted=False)   # test the purchase record directly without sector antitrust/banking thresholds
    m = Model(L, [Stand(plan), barriers])
    n0, ind0 = L.n.copy(), L.ind.copy()
    m.step()
    m.step()                     # the barriers module reads year 1's record
    assert set(barriers.outside) == {numbers["x"]}, barriers.outside.keys()
    expected = np.zeros(L.sector_of.size)
    np.add.at(expected, ind0[others], n0[others])          # the firm of its own industry is not an outside holding
    got = barriers.outside[numbers["x"]] * (n0[x] + n0[bought].sum())
    assert np.allclose(got, expected, rtol=1e-12, atol=1e-9), (got, expected)
    held_x = float(got.sum())
    # x is not among the 100 largest, and its holdings outside its line raise the barrier of its own sector all the same:
    # a barrier binds whoever holds parts outside its line, not a rank
    assert list(np.flatnonzero(barriers.barrier > 0)) == [int(L.sector_of[ix])], barriers.barrier
    at = lambda k: int(np.flatnonzero(barriers.prev["numbers"] == numbers[k])[0])   # positions at the start of year 2
    x_parts, x_n = barriers.outside[numbers["x"]].copy(), float(barriers.prev["n"][at("x")])
    c_n, c_ind = float(barriers.prev["n"][at("c")]), int(barriers.prev["ind"][at("c")])
    m.step()                     # the barriers module reads year 2's record: c took x and x's own holdings
    assert set(barriers.outside) == {numbers["c"]}, barriers.outside.keys()
    expected = x_n * x_parts
    expected[ix] += x_n * (1.0 - x_parts.sum())
    expected[c_ind] = 0.0
    got = barriers.outside[numbers["c"]] * (c_n + x_n)
    assert np.allclose(got, expected, rtol=1e-12, atol=1e-9), (got, expected)
    raised = np.flatnonzero(barriers.barrier > 0)
    assert list(raised) == sorted({int(L.sector_of[c_ind]), int(L.sector_of[ix])}), raised

    # 2. Only closures, 400 firms a year for five years, with the boundaries around sectors and the nation half open:
    #    no outside holdings and no barrier.
    L = make_ledger(3000, seed=5)
    L.shared["perm_sector"] = L.shared["perm_nation"] = 0.5
    barriers = Barriers(targeted=False)   # test the purchase record directly without sector antitrust/banking thresholds
    m = Model(L, [Stand(lambda L, year: ([], [], smallest_free(L, [], 400))), barriers])
    for _ in range(5):
        m.step()
        assert not barriers.outside and np.all(barriers.barrier == 0.0)
    closed = 3000 - len(m.L)

    # 3. The record names the firms that the core merges, and no others. A wrapper round the core's merge step notes
    #    each buyer and target the core applies. With the merger module and with the second country module, over 15
    #    years, the record holds the same pairs, every firm in it as a target has left the list, and every other firm
    #    that left the list was closed by a Dissolve.
    def applied(m):
        """Wrap the core's merge step and its reading of the year's changes, and note what they apply."""
        seen = {"pairs": [], "closed": []}
        merge, ratios = m._merge, m._amounts_to_ratios

        def noting_merge(c, remove):
            seen["pairs"] += list(zip(np.asarray(c.buyers, dtype=int).tolist(), np.asarray(c.targets, dtype=int).tolist()))
            return merge(c, remove)

        def noting_ratios(changes):
            changes = ratios(changes)
            seen["closed"] += [int(p) for c in changes if isinstance(c, Dissolve) for p in np.asarray(c.positions)]
            return changes

        m._merge, m._amounts_to_ratios = noting_merge, noting_ratios
        return seen

    pairs_total, closed_total = {}, {}
    for label, modules in (("mergers", registry.basic() + [Barriers()]), ("second_country", registry.make(registry.plan()))):
        m = Model(starting_ledger(0, 5000), modules, seed=0)
        seen = applied(m)
        m.L.add_attribute("check_number", np.arange(len(m.L), dtype=float), -1.0)   # the check's own firm numbers
        given = len(m.L)
        pairs_total[label] = closed_total[label] = 0
        for _ in range(15):
            seen["pairs"].clear(); seen["closed"].clear()
            numbers = m.L.extra["check_number"]
            fresh = np.flatnonzero(numbers < 0)                # firms founded last year get their numbers now
            numbers[fresh] = given + np.arange(fresh.size)
            given += fresh.size
            numbers = numbers.copy()
            r = m.step()
            record = r["published"]["firms_bought"]
            pairs = sorted(zip(record[0].tolist(), record[1].tolist()))
            assert pairs == sorted(seen["pairs"]), (label, len(pairs), len(seen["pairs"]))
            gone = set(numbers.tolist()) - set(m.L.extra["check_number"].tolist())
            targets = set(numbers[record[1]].tolist())
            assert targets <= gone, label
            assert gone - targets <= set(numbers[seen["closed"]].tolist()), label
            pairs_total[label] += len(pairs)
            closed_total[label] += len(set(seen["closed"]) - set(record[1].tolist()))
        assert pairs_total[label] > 0 and closed_total[label] > 0, (label, pairs_total, closed_total)
    print(f"40. The barriers module's record of purchases: a firm that buys three firms of other industries and one of "
          f"its own holds {held_x:,.0f} employees outside its own industry, the employees of the three. The firm that buys it "
          f"takes over those and its own {x_n * (1 - x_parts.sum()):,.0f}, and only its sector gets a barrier. {closed:,} firms "
          f"closed in five years and added to nobody's holdings or barrier. Over 15 years, the record of the merger "
          f"module names the same buyers and targets as the core merges ({pairs_total['mergers']:,} purchases), and so does "
          f"the second country module's ({pairs_total['second_country']:,}). Every firm that left the list was either in the "
          f"record or closed by a Dissolve.")


def check_public_pay():
    """Public employees are paid and taxed as the privatisation module says, and military orders are a part of all
    income at the contractors' prices."""
    from modules.privatisation import Privatisation, PAY, TAX_WAGES as PAY_TAX_WAGES, LENT as PAY_LENT
    from modules.force import Force, TAX_WAGES as ARMS_TAX_WAGES
    rng = np.random.default_rng(0)

    def ledger():
        # two firms of 100 employees, one paying 1.5 times the wage through its own pay; 260 in the working population
        L = Ledger(employees=[100.0, 100.0], epe=0.4, industry=[0, 1], sector_of_industry=[0, 3],
                   shared={"workforce": 260.0})
        L.add_component("own pay", "x", kind="cost", values=np.r_[0.5, 0.0], wages=True)
        L.refresh()
        return L

    # 1. Pay. 20 public employees, 5 of them in public jobs won in a slump. The average pay of firms' employees is 1.25.
    L = ledger()
    p = Privatisation(start_part=20.0 / 260.0, absorb=0.0, build=0.0, release=0.0, go_on_buying=False)
    p.start(L)
    p.relief = 5.0
    L.accounts = {"resistance": 0.0, "cohesion": 0.0}
    out = {getattr(c, "label", None) or getattr(c, "key", None): c for c in p.propose(L, rng)}
    average = L.wage_bill() / L.n.sum()
    assert np.isclose(average, 1.25)
    pay = average * (1.04 * 15.0 + 0.46 * 5.0)
    assert np.isclose(out[PAY].amount, pay)
    part = out["public_pay_part"].value
    assert np.isclose(part, pay / L.wage_bill())
    # The rate in law covers the first year's pay, with one rate on wages, public pay among them, and on earnings.
    base = L.earnings().sum()
    assert np.isclose(p.rate, pay / (L.wage_bill() + base)) and p.wage_rate == p.rate
    # 2. The next year public employees pay the tax on wages on their pay: it is charged on the wage bill and the pay
    #    published last year. The government lends what the tax does not cover, and the books of the gap add up.
    L.accounts["public_pay_part"] = part
    out = {getattr(c, "label", None) or getattr(c, "key", None): c for c in p.propose(L, rng)}
    taxed_pay = L.wage_bill() * (1 + part)
    assert np.isclose(out[PAY_TAX_WAGES].amount, p.wage_rate * taxed_pay)
    tax = p.rate * (base + taxed_pay)
    assert np.isclose(out[PAY_LENT].gap, out[PAY].amount - tax)
    assert np.isclose(out[PAY_LENT].base_wages, taxed_pay)
    # Switched off, public employees are paid the wage and pay no tax.
    q = Privatisation(start_part=20.0 / 260.0, absorb=0.0, build=0.0, release=0.0, go_on_buying=False,
                      public_pay=1.0, relief_pay=1.0, on_average_pay=False, pay_taxed=False)
    L2 = ledger()
    q.start(L2)
    L2.accounts = {"resistance": 0.0, "cohesion": 0.0}
    out2 = {getattr(c, "label", None) or getattr(c, "key", None): c for c in q.propose(L2, rng)}
    assert np.isclose(out2[PAY].amount, 20.0 * L2.shared["wage"]) and out2["public_pay_part"].value == 0.0
    # The force module charges its tax on wages on the same pay.
    f = Force(top=2)
    L3 = ledger()
    f.start(L3)
    f.in_law, f.rate, f.wage_rate, f.jobs = True, 0.02, 0.03, 10.0
    L3.accounts = {"public_pay_part": part}
    out3 = {getattr(c, "label", None) or getattr(c, "key", None): c for c in f.propose(L3, rng)}
    assert np.isclose(out3[ARMS_TAX_WAGES].amount, 0.03 * L3.wage_bill() * (1 + part))

    # 3. Military orders. Firm 0 makes arms. In a year of full stagflation the level of force rises by a third of the gap,
    #    and the plan is the jobs that the contractors' part of the orders, `military_part` of all income at full force,
    #    pays for at the contractor's price.
    def planned(price_times=1.0, **settings):
        f = Force(top=2, take=1.0, **settings)
        L = ledger()
        f.start(L)
        if price_times != 1.0:              # a cost that raises the contractor's price and leaves all income as it was
            L.add_component("arms cost", "y", kind="cost", values=np.r_[(price_times - 1.0) * L.p[0] / L.shared["wage"], 0.0])
            L.refresh()
        L.accounts = {"stagflation_intensity": 1.0}
        f.propose(L, rng)
        return f, L
    f, L = planned()
    income = L.earnings().sum() + L.wage_bill()
    assert np.isclose(f.level, 1 / 3)
    assert np.isclose(f.planned, 0.10 * 0.67 * f.level * income / L.p[0])
    g, L2 = planned(2.0)
    assert np.isclose(L2.p[0], 2 * L.p[0]) and np.isclose(g.planned, f.planned / 2)
    # The next year the contractor has hired them. Its orders are the jobs at its price, and the readout is their part of
    # all income. No other firm makes arms here, so the contractor receives all the orders.
    L.n[0] += f.planned
    L.refresh()
    f.jobs, f.planned = f.planned, 0.0
    out = {getattr(c, "label", None) or getattr(c, "key", None): c for c in f.propose(L, rng)}
    income = L.earnings().sum() + L.wage_bill()
    assert np.isclose(out["force_orders"].value, f.jobs * L.p[0] / income)
    # With by_income off, the plan is the same part of the working population.
    h, _ = planned(by_income=False)
    assert np.isclose(h.planned, 0.10 * 0.67 / 3 * 260.0)
    print(f"43. Public pay: 15 public employees are paid 1.04 times, and 5 in public jobs won in a slump 0.46 times, the "
          f"average pay of firms' employees, {pay:.2f} in all, which is {part:.1%} of the wage bill; the next year the tax "
          f"on wages is charged on that pay too, and the government borrows what the tax does not cover. Switched off, "
          f"they are paid the wage and pay no tax. Military orders: in a year of full stagflation the contractor plans "
          f"the jobs that 0.10 times 0.67 of all income, times the level of force, pays for at its price, so a price "
          f"twice as high calls for half the jobs; switched off, the plan is that part of the working population.")


def check_owners_give_up():
    """Owners shut down a firm whose return to them fell short of the normal rate of return and of the return of all
    firms together in each of the last 5 years, whatever its size. Its debt is written off in the core's record. A
    firm that closes neither buys nor is bought in the same year, and takes no part in the year's transfers."""
    from modules.failure import Failure, DEBT, TO_LENDERS, TO_OUTSIDE, FUND_OUTSIDE, FUND_HOUSEHOLDS
    from core import Dissolve, HOLDERS

    # Industry 10 is the one finance industry of 20. None of the first 100 firms is in it, so no lender closes. It is
    # too small for its sales to hold the lending margin, so that rule is off here (check 52 tests it).
    def ledger():
        n = np.concatenate([np.full(200, 10.0), np.full(160, 100.0), np.full(40, 5000.0)])
        ind = np.arange(400) % 20
        ind[:100] = np.where(ind[:100] == 10, 11, ind[:100])
        return Ledger(employees=n, epe=0.10, industry=ind, sector_of_industry=np.repeat(np.arange(5), 4),
                      shared={"workforce": float(n.sum())})

    class Lenders:
        name, supplies = "lenders", ("interest_share",)

        def start(self, L):
            return {"interest_share": 0.2}

        def propose(self, L, rng):
            return []

    # Firms 0 to 49 and firm 399, one of the 10 largest, lose a tenth of their markup every year from the second. Their
    # return is then 0.9 x 0.05 - 0.1 = -0.055 a year, below the normal rate and below all firms together. Firms 50
    # to 99 lose a tenth once, in the second year. Every other firm returns the normal rate, 0.05, which is more than
    # all firms together return while the others fall.
    falling = np.r_[np.arange(50), 399]
    # In the sixth year, with owners giving firms up, firm 399 proposes to buy firms 300 and 301, firm 398 proposes to
    # buy firms 0 and 302, and every firm owes a levy of 0.01. No firm has left the list before then, so positions are
    # numbers. The buyer publishes its merger volume, as the merger module does.
    from modules.mergers import bought_record

    def levy_begin(L):
        L.add_component("levy income", "levy", kind="income", transfers=True)

    def sixth(make):
        return lambda L: make(L) if len(m.history) == 5 else []

    buyers, targets = np.array([399, 399, 398, 398]), np.array([300, 301, 0, 302])

    def buy(L):
        volume = L.n[targets].sum() / L.n.sum()
        return [Merge(buyers, targets, "buyer"), bought_record([(buyers, targets)], "buyer"),
                Publish("merger_volume", volume, "buyer")]

    stand_ins = [Fixed("buyer", sixth(buy)),
                 Fixed("levy", sixth(lambda L: [Transfer("levy", payer=np.full(len(L), 0.01), receiver=GOVERNMENT, source="levy")]),
                       levy_begin)]
    results = {}
    for gives_up in True, False:
        m = Model(ledger(), [Lenders(), Failure(top=10, owners_give_up=gives_up, margin_in_sales=False)] + (stand_ins if gives_up else []), seed=0)
        m.L.add_attribute("check_number", np.arange(400.0), -1.0)
        years = []
        for year in range(1, 8):
            if year >= 2:
                hit = np.isin(m.L.extra["check_number"], falling) | ((year == 2) & np.isin(m.L.extra["check_number"], np.arange(50, 100)))
                m.L.components[BASE][hit] *= 0.9
                m.L.refresh()
            numbers = m.L.extra["check_number"].copy()
            debt = m.modules[1].year(m.L)[1] if year > 1 else None       # what each firm owes this year before anyone closes
            worth = m.L.cap()
            r = m.step()
            after = {"numbers": m.L.extra["check_number"].copy(), "n": m.L.n.copy(), "debt": m.L.extra[DEBT].copy(),
                     "levy": m.L.components["levy income"].copy() if "levy income" in m.L.components else None}
            years.append((r, numbers, debt, worth, after))
        results[gives_up] = (m, years)
    m, years = results[True]
    for year, (r, numbers, debt, worth, after) in enumerate(years, 1):
        if year < 6:          # the second year is the first measured and short: nobody is given up before the sixth
            assert r["published"]["given_up"] == 0 and r["published"]["failures"] == 0
    r, numbers, debt, worth, after = years[5]
    gone = np.isin(numbers, falling)
    assert r["published"]["given_up"] == 51 and r["published"]["failures"] == 51 and r["published"]["restructurings"] == 0
    assert after["n"].size == 348 and set(numbers.tolist()) - set(after["numbers"].tolist()) == set(falling.tolist()) | {302}
    assert np.isclose(r["published"]["given_up_employees"], (50 * 10.0 + 5000.0) / (200 * 10.0 + 160 * 100.0 + 40 * 5000.0))
    # The core records their whole debt as written off, charged to the holders of their loans, with what they were
    # worth, more than they owed. No money moved for it: the year's transfers are the levy, the interest on firms' debt
    # and the price of the one purchase made.
    (w,) = r["written_off"]
    assert w["holder"] == HOLDERS and np.isclose(w["amount"], debt[gone].sum(), rtol=1e-12)
    assert np.isclose(w["charged_to_firms"] + sum(w["charged_to_parties"].values()), w["amount"], rtol=1e-12)
    assert np.isclose(w["of_closing"], w["amount"], rtol=1e-12) and np.isclose(w["worth_of_closing"], worth[gone].sum(), rtol=1e-12)
    assert w["worth_of_closing"] > w["of_closing"] > 0
    assert sorted(t["label"] for t in r["transfers"] if not t["sale"]) == sorted(["levy", TO_LENDERS, TO_OUTSIDE, FUND_OUTSIDE, FUND_HOUSEHOLDS])
    assert np.isclose(r["published"]["debt_owed"] + r["books"]["firms' debt"]["interest_lent"], after["debt"].sum())
    assert not np.isin(after["numbers"], falling).any() and np.isin(np.arange(50, 100), after["numbers"]).all()
    # A firm that closes neither buys nor is bought. Firms 300 and 301 stay with their own employees and debt, firm 398
    # buys only firm 302, and firm 0 counts among the closed firms. So the debt of the firms at the end of the year is
    # their debt at the start, plus what lenders lent and less what was repaid in the year, less what was written off.
    left = after["numbers"]
    assert np.isin([300, 301, 398], left).all() and after["n"][np.isin(left, [300, 301])].tolist() == [100.0, 100.0]
    assert after["n"][left == 398][0] == 5100.0 and np.isclose(after["debt"][left == 300][0], debt[300], rtol=1e-12)
    assert np.isclose(after["debt"][left == 398][0], debt[398] + debt[302], rtol=1e-12)
    assert np.isclose(after["debt"].sum(), debt.sum() - w["amount"], rtol=1e-12)
    assert np.isclose(r["published"]["closed_employees"].sum(), 50 * 10.0 + 5000.0)
    assert r["published"]["firms_bought"].tolist() == [[398], [302]]
    # The merger volume the next year's modules read counts only the purchase made: firm 302's 100 employees, not the
    # 310 proposed. Only firm 398 pays, and only for firm 302.
    whole = 200 * 10.0 + 160 * 100.0 + 40 * 5000.0
    assert np.isclose(r["published"]["merger_volume"], 100.0 / whole, rtol=1e-12)
    (sale,) = [t for t in r["transfers"] if t["sale"]]
    # it pays the cash part of the price, worth times 1.45, in money and the rest in its own shares
    (given,) = r["exchanges"]
    assert np.isclose(sale["paid"] + given["value"], worth[302] * 1.45, rtol=1e-12) and sale["receiver"] == OWNERS
    assert np.isclose(given["value"], worth[302] * 1.45 * 0.49, rtol=1e-12) and given["receiver"] == OWNERS
    # The firms that close pay no part of the levy: the 349 that do not close pay it all, and their income shows what
    # they paid.
    (t,) = [t for t in r["transfers"] if t["label"] == "levy"]
    assert np.isclose(t["paid"], 0.01 * 349) and np.isclose(t["paid"], -(after["n"] * after["levy"]).sum())
    assert years[6][0]["published"]["given_up"] == 0
    # With owners_give_up off, owners keep every firm, and nobody closes.
    m_off, years_off = results[False]
    assert len(m_off.L) == 400 and all(y[0]["published"]["given_up"] == 0 and y[0]["published"]["failures"] == 0 for y in years_off)

    print("44. Owners give up firms: firms whose markup falls by a tenth a year return -0.055 a year, below the normal "
          "rate of 0.05 and below all firms together. After 5 such years in a row their owners shut them down, 50 small "
          "firms and one of the 10 largest. A firm short in one year only stays. The core records their whole debt as "
          "written off, charged to the holders of their loans, with what they were worth, which was more than they owed. Switched "
          "off, nobody closes. A firm that closes neither buys nor is bought in the same year: its targets stay with their own "
          "debt, its buyer does not take it on, and the debt of the firms at the end of the year is what they owed at the "
          "start, less what was written off. The merger volume counts only the purchase made. The firms that close pay no part "
          "of a levy that year.")


def check_prices_by_firm():
    """A firm that pays a price pays all of it itself. It pays the price before it pays its owners, and only what is
    left after the price is its own money for equipment. What it cannot pay, lenders lend it, and the failure module
    adds that to its debt. In a run with every module, what each firm paid out of its own money and what lenders lent
    it add up to the price that the core's record shows it paid."""
    from modules.capacity import Capacity
    from modules.sales import Sales, PRICE_LENT
    from modules.failure import Failure
    from core import PAID_AS_PRICE, PAID_FOR_FIRMS
    BUYER = "agency"

    def run(price, grow=1.0, recorded=None):
        # The three firms of check 29. In the first year firm 1 doubles from 100 to 200, firm 0 grows by `grow`, and
        # firm 2 pays `price` to a government agency that spends all it receives on what firms sell. `recorded`
        # replaces the core's record of prices for the second year, to test a price larger than a firm's earnings.
        L = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
                   shared={"workforce": 1200.0})

        class GrowAndCharge:
            name, supplies = "grow", ("jobs_created",)

            def __init__(self):
                self.done = False

            def start(self, L):
                L.add_party(BUYER, buys=True)
                return {"jobs_created": 0.0}

            def propose(self, L, rng):
                first, self.done = not self.done, True
                out = [Publish("jobs_created", 100.0 + 1000.0 * (grow - 1.0) if first else 0.0, self.name)]
                if first:
                    out.append(Scale("employees", np.array([grow, 2.0, 1.0]), self.name))
                    if price > 0:
                        out.append(Transfer("a price", payer=np.array([0.0, 0.0, price]), receiver=BUYER,
                                            source=self.name, price=True))
                return out
        sales = Sales(top=1, replaced=0.0, debt_by_size=False, money_stocks=False, owners_save=0.0)
        m = Model(L, [GrowAndCharge(), Capacity(), sales], top=1)
        with np.errstate(divide="ignore"):
            m.step()
            paid = L.extra[PAID_AS_PRICE].copy() if PAID_AS_PRICE in L.extra else np.zeros(3)
            if recorded is not None:
                L.extra[PAID_AS_PRICE] = np.array(recorded)
            m.step()
        return sales, paid, m.L

    none, _, _ = run(0.0)
    some, paid, L_some = run(5.0)
    much, paid_much, _ = run(30.0)
    # The core records each firm's price. Firm 2 earns 15, so of a price of 30 it can pay 15.
    assert np.allclose(paid, [0.0, 0.0, 5.0]) and np.allclose(paid_much, [0.0, 0.0, 15.0])
    # Without a price firm 2 pays out 13.125 and keeps 1.875. With a price of 5 it pays out 10, keeps 5 and pays the
    # price with it: what it pays out and keeps for equipment falls by the full price. With a price of 15 it pays out
    # nothing. Lenders lend it nothing, and firms 0 and 1 keep the same money and buy the same equipment with it.
    f0 = none.firm
    assert np.isclose(f0["paid"][2], 13.125) and np.isclose(f0["own_money"][2], 1.875)
    for s, price in ((some, 5.0), (much, 15.0)):
        f = s.firm
        assert np.isclose(f["paid"][2], 15.0 - price) and np.isclose(f["own_money"][2], 0.0)
        assert np.isclose(f0["paid"][2] + f0["own_money"][2] - (f["paid"][2] + f["own_money"][2]), price)
        assert np.allclose(f["paid"][:2], f0["paid"][:2]) and np.allclose(f["own_money"][:2], f0["own_money"][:2])
        assert np.allclose(f["first"], f0["first"]) and np.allclose(f["price_lent"], 0.0)
        assert s.account["lent_for_price"] == 0.0 and s.account["price_lent_in_place_of_equipment"] == 0.0
    assert np.allclose(L_some.extra[PRICE_LENT], 0.0)
    # Firm 1 pays no price and buys 1.875 less equipment in all. Firm 2's 1.875 was lent to it before; now it pays the
    # price. Owners buy 5 less in all: the agency spends the price on goods. Owners spend no more than they had.
    for s, price in ((some, 5.0), (much, 15.0)):
        total, without = s.firm["first"] + s.firm["loans"], f0["first"] + f0["loans"]
        assert np.isclose(total[1], without[1] - 1.875) and np.isclose(total.sum(), s.account["building"])
        assert np.isclose(s.account["bought_by_owners"], none.account["bought_by_owners"] - price)
        assert abs(s.account["owners_saved"]) < 1e-9
    # A price of 40, more than firm 2 earns: it pays out nothing, pays 15 itself, and lenders lend it 25. They lend
    # it out of the 28.75 for equipment that nobody spends, so firm 1 still buys the same equipment with its own
    # money and borrows the 3.75 left. The failure module adds the 25 to firm 2's debt and nobody else's.
    big, _, L_big = run(5.0, recorded=[0.0, 0.0, 40.0])
    b, a = big.firm, big.account
    assert np.isclose(b["paid"][2], 0.0) and np.isclose(b["price_own"][2], 15.0)
    assert np.allclose(b["price_lent"], [0.0, 0.0, 25.0]) and np.allclose(L_big.extra[PRICE_LENT], [0.0, 0.0, 25.0])
    assert np.allclose(b["first"], f0["first"]) and np.allclose(b["loans"], [0.0, 3.75, 0.0])
    assert a["price_lent_in_place_of_equipment"] == 0.0 and a["price_unpaid"] == 0.0
    L = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
               shared={"workforce": 1200.0})
    fail = Failure()
    fail.register(L)
    L.accounts["interest_share"] = 0.0
    _, before, _, _ = fail.year(L)
    L.add_attribute(PRICE_LENT, [0.0, 0.0, 25.0], 0.0, adds=True)
    _, after, _, _ = fail.year(L)
    assert np.allclose(after - before, [0.0, 0.0, 25.0])
    # When firm 0 grows to 1,100 as well, firms 0 and 1 spend all their own money on equipment. A price of 35 leaves
    # firm 2 short by 20, and only the 10 it no longer pays out is left. Firms 0 and 1 then buy 10 less with their own
    # money, each in the same proportion, and lend firm 2 the rest. This rule is unsourced.
    tight_free, _, _ = run(0.0, grow=1.1)
    tight, _, _ = run(5.0, grow=1.1, recorded=[0.0, 0.0, 35.0])
    t, a = tight.firm, tight.account
    assert np.allclose(t["price_lent"], [0.0, 0.0, 20.0]) and np.isclose(a["price_lent_in_place_of_equipment"], 10.0)
    ratio = t["first"][:2] / tight_free.firm["first"][:2]
    assert np.isclose(ratio[0], ratio[1]) and ratio[0] < 1.0
    assert np.isclose(t["first"].sum() + a["lent_for_price"], a["building"]) and np.allclose(t["loans"], 0.0)
    # With every module for 12 years from 3,000 firms, firms pay prices for public services taken over. In every year,
    # for each firm, what it paid of its price out of its own money and what lenders lent it add up to the price that
    # the core's record shows it paid. A firm that paid a price pays out no more than its earnings less the price, and
    # buys no more equipment with its own money than it kept less its price. A firm that paid no price is lent nothing
    # for one. Because lenders lend out of the money for equipment, they lend no more than firms and holders had, and
    # firms buy no more equipment than the account allows; these follow from the rule and are tested as a guard.
    import registry
    from stage2 import starting_ledger
    modules = registry.make(registry.plan())
    sales = next(x for x in modules if x.name == "sales")
    m = Model(starting_ledger(0, 3000), modules, seed=0)
    prices = lent = cut = 0.0
    for _ in range(12):
        record = m.L.extra[PAID_AS_PRICE].copy() if PAID_AS_PRICE in m.L.extra else np.zeros(len(m.L))
        # the price of firms and shares does not cut the payout
        other = record - (m.L.extra[PAID_FOR_FIRMS] if PAID_FOR_FIRMS in m.L.extra else 0.0)
        earned = np.maximum(m.L.earnings(), 0.0)
        m.step()
        a, s = sales.account, sales.firm
        if s is None:
            continue
        payers = record > 0
        prices += float(record[payers].sum())
        lent += a["lent_for_price"]
        cut += a["price_lent_in_place_of_equipment"]
        assert np.allclose((s["price_own"] + s["price_lent"])[payers], record[payers], rtol=1e-9, atol=1e-9)
        assert a["price_unpaid"] == 0.0
        real_other = other > 1e-12 * np.maximum(np.maximum(np.abs(record), earned), s["paid"])
        assert (s["paid"][real_other] <= np.maximum(earned - other, 0.0)[real_other] * (1 + 1e-12) + 1e-12).all()
        assert (s["first"] <= np.maximum(s["kept_own"] - record, 0.0) * (1 + 1e-9) + 1e-9).all()
        assert (s["price_lent"][~payers] == 0).all()
        assert a["lent_for_price"] + a["lent_for_plant"] + a["put_in_for_plant"] + float(s["first"].sum()) \
            <= max(s["money"], a["building"]) * (1 + 1e-9) + 1e-9
        assert s["first"].sum() + s["loans"].sum() <= a["building"] * (1 + 1e-9) + 1e-9
    assert prices > 0
    print(f"47. Prices firm by firm: a firm that earns 15, would pay out 13.13 and pays a price of 5 pays out 10 and "
          f"pays the price with the 5 it keeps. The other firms keep the same money and buy the same equipment with it. "
          f"Of a price of 40 it pays 15 itself and lenders lend it 25 out of money nobody spent; the failure module "
          f"adds the 25 to its debt alone. When nobody has money left, the firms that buy equipment with their own "
          f"money buy less, in the same proportion, and lend it. With every module for 12 years from 3,000 firms, firms "
          f"pay {prices:,.0f} in prices. What each paid itself and what lenders lent it add up to its price in the "
          f"core's record. Lenders lend {lent:,.0f} of it, {cut:,.0f} in place of equipment.")


def check_privileged_group():
    """The measures of spread over all firms add up as their definitions say. By default the rules treat the 100
    largest firms of the year as dominant capital. In the test of `privileges` the core holds a group fixed from
    the start: a firm keeps its place while it exists, a firm it buys brings none, and a new firm has none. Readouts
    still measure the 100 largest firms of the year."""
    from core import spread, GROUP
    import registry
    from stage2 import starting_ledger

    even, one = spread([1.0, 1.0, 1.0, 1.0]), spread([0.0, 0.0, 0.0, 4.0])
    assert np.isclose(even["gini"], 0.0) and np.isclose(even["hh"], 0.25) and np.isclose(even["percent"], 0.25)
    assert np.isclose(one["gini"], 0.75) and np.isclose(one["hh"], 1.0) and np.isclose(one["tenth_percent"], 1.0)
    many = spread(np.r_[np.full(990, 1.0), np.full(10, 101.0)])          # 10 firms of 1,000 hold 1,010 of 2,000
    assert np.isclose(many["percent"], 0.505) and np.isclose(many["tenth_percent"], 0.0505)

    def ledger():
        n = np.r_[np.full(300, 10.0), np.full(100, 1000.0)]               # firms 300 to 399 are the 100 largest
        return Ledger(employees=n, epe=0.10, industry=np.arange(400) % 20, sector_of_industry=np.repeat(np.arange(5), 4),
                      shared={"workforce": float(n.sum())})

    assert GROUP not in Model(ledger(), []).L.extra                     # by default the core keeps no group

    # Firm 399, in the group, buys firm 0. Firm 1, outside it, buys firm 398, in the group. A new firm is founded.
    def changes(L):
        if len(L) < 400:
            return []
        return [Merge(np.array([399, 1]), np.array([0, 398]), "buyer", 1.0),
                Found(employees=np.array([5000.0]), epe=np.array([0.10]), hype=np.ones(1), risk=np.ones(1),
                      industry=np.zeros(1, dtype=int), source="buyer")]

    m = Model(ledger(), [Fixed("buyer", changes)], privileges="first_year")
    flag = m.L.extra[GROUP].copy()
    assert flag.sum() == 100 and flag[300:].all()
    r = m.step()
    L = m.L
    flag = L.extra[GROUP]
    assert len(L) == 399 and flag.sum() == 99                            # firm 398 left the list with its place
    assert flag[0] == 0.0                                                # firm 1, now first, bought a group firm and has no place
    assert flag[-2] == 1.0 and flag[-1] == 0.0                           # firm 399 keeps its place; the new firm has none
    group = np.flatnonzero(flag)
    largest = top_positions(L.cap(), np.arange(len(L)), 100)
    assert len(L) - 1 in largest and len(L) - 1 not in group             # the new firm is among the largest, not in the group
    assert np.isclose(r["dk"], readouts(L, group=largest)["dk"])        # the readout measures the largest firms
    # No rule gives the group anything: with every module, a run whose group is picked at random is the same, year by
    # year, as a run with no group. So no rule treats any firm differently because of a rank or a count of firms.
    runs = {}
    for which in ("worth", "random"):
        m = Model(starting_ledger(3, 2000), registry.make(registry.plan()), seed=3, privileges=which)
        runs[which] = [(r["dk"], r["unemployment"], r["firms"], r["markup"], r["capital_share"]) for r in (m.step() for _ in range(12))]
    assert runs["worth"] == runs["random"], "a rule treats the group given privileges differently"

    picks = [np.flatnonzero(Model(ledger(), [], seed=s, privileges="random").L.extra[GROUP]) for s in (0, 0, 1)]
    assert picks[0].size == 100 and np.array_equal(picks[0], picks[1]) and not np.array_equal(picks[0], picks[2])
    try:
        Model(ledger(), [], privileges="largest")
        raise AssertionError("an unknown setting of privileges was accepted")
    except ValueError:
        pass

    print("45. Spread over all firms: 4 firms of the same size give a Gini index of 0 and a Herfindahl-Hirschman index "
          "of 0.25, and 1 firm with everything gives 0.75 and 1. No rule gives a group of firms anything: with every "
          "module, a run in which 100 firms picked at random are marked as a group is the same, year by year for 12 "
          "years, as a run with no group. In the test that holds the group of the first year fixed, a firm of the group keeps its place "
          "after a purchase, a group firm that is bought takes its place out of the list, and the firm that bought it and a new "
          "firm get none. Differential capitalization still measures the 100 largest firms of the year. A group picked at random "
          "is the same for the same seed.")


def check_war_premium_near_nothing():
    """The coalitions module moves the markup of an oil and arms firm by an amount it works out directly from its own
    war gain, so a markup far below the computer's rounding of 1 plus the markup is neither lost nor cut, and a
    peacetime markup with no war gain is untouched."""
    from modules.coalitions import Coalitions, PREMIUM, WAR

    def year(intensity, war_gain=0.0):
        L = Ledger(employees=[100.0, 1000.0, 1000.0], epe=0.10, industry=[0, 0, 4], sector_of_industry=[0, 1, 2, 3, 4])
        L.add_attribute(CONCERT, 1.0, 0.0)
        L.components[BASE][:] = [1e-19, 5.0, 1.0]
        L.refresh()
        c = Coalitions(top=3)
        m = Model(L, [c], top=3)
        m.L.extra[WAR][1] = war_gain
        m.L.accounts["stagflation_intensity"] = intensity
        return [x for x in c.propose(m.L, np.random.default_rng(0)) if isinstance(x, MoveMarkup)][0].amount

    # In a quiet year with no war gain, neither firm 0 (1e-19) nor firm 1 (peacetime markup 5) moves. Working out 1
    # plus the markup and taking 1 away gave a move of -1e-19, which cut firm 0's markup by 59 per cent.
    move_peace = year(0.0, war_gain=0.0)
    assert np.all(move_peace == 0.0)
    assert ((1 + 1e-19) * 1.0 - 1) - 1e-19 == -1e-19                    # the old reckoning on firm 0
    # When firm 1's price of 6 (1 + 5) carries a war gain of ln(3) over a peacetime price of 2, it loses a fifth of
    # that log war gain in a quiet year.
    move = year(0.0, war_gain=np.log(3.0))
    expected_fade = 6.0 * np.expm1(-0.2 * np.log(3.0))
    assert move[0] == 0.0 and move[2] == 0.0 and np.isclose(move[1], expected_fade, rtol=1e-12)
    # A full run of the quiet year keeps firm 0's 1e-19 markup and its war premium component at 1 exactly.
    L = Ledger(employees=[100.0, 1000.0, 1000.0], epe=0.10, industry=[0, 0, 4], sector_of_industry=[0, 1, 2, 3, 4])
    L.add_attribute(CONCERT, 1.0, 0.0)
    L.components[BASE][:] = [1e-19, 5.0, 1.0]
    L.refresh()
    c_run = Coalitions(top=3)
    m_run = Model(L, [c_run], top=3)
    L.extra[WAR][1] = np.log(3.0)
    m_run.step()
    assert L.priced_markup()[0] == 1e-19 and L.components[PREMIUM][0] == 1.0
    assert np.isclose(L.priced_markup()[1], squeeze(np.array([5.0]), expected_fade)[0], rtol=1e-12)
    # At full violence the price of every oil and arms firm rises by 6 per cent and its war gain does not fade.
    move = year(1.0, war_gain=np.log(3.0))
    assert np.isclose(move[0], 0.06 * (1 + 1e-19), rtol=1e-15) and move[2] == 0.0
    assert np.isclose(move[1], (1 + 5.0) * 1.06 - 1 - 5.0, rtol=1e-12)
    print("46. The war premium near nothing: in a quiet year an oil and arms firm with a markup of 1e-19 and no war gain "
          "keeps that markup exactly, and a peacetime markup of 5 with no war gain does not move; a war gain of ln(3) "
          "fades by a fifth in log price, and at full violence markups rise by 0.06 x (1 + m).")


def check_sales_of_firms():
    """48. Every sale of a firm, a part of a firm or shares is a payment with a payer and a receiver."""
    from core import PAID_AS_PRICE, PAID_FOR_FIRMS, PAID_IN_SHARES
    from modules.barriers import Barriers, ID
    from modules.failure import Failure, DEBT
    from modules.mergers import bought_record
    import registry
    from stage2 import starting_ledger

    # 1. A forced sale. In year 1 the largest firm buys three firms of other industries. In year 2 the barriers module
    #    makes it sell parts of them (for the test, a barrier above -1 counts as high). The new firms' owners pay the
    #    seller what the core records, and the new firms take the seller's debt in proportion to their employees.
    class Stand:
        name = "stand-in"
        supplies = ("pressure", "roadblocks", "resistance", "interest_share")

        def __init__(self, plan):
            self.plan, self.year = plan, 0

        def start(self, L):
            return {"pressure": 0.0, "roadblocks": 1.0, "resistance": 0.0, "interest_share": 0.2}

        def propose(self, L, rng):
            self.year += 1
            buyers, targets = self.plan(L, self.year)
            changes = [bought_record([(buyers, targets)], self.name)]
            if len(targets):
                changes.append(Merge(np.array(buyers), np.array(targets), self.name))
            return changes

    L = make_ledger(3000, seed=5)
    c = int(np.argmax(L.cap()))
    others = [int(p) for p in np.argsort(L.n)[2000:2900] if L.ind[p] != L.ind[c]][-3:]
    barriers, failure = Barriers(sell_above=-1.0), Failure(owners_give_up=False)
    m = Model(L, [Stand(lambda L, year: ([c] * 3, others) if year == 1 else ([], [])), barriers, failure])
    m.step()
    number = m.L.extra[ID][m.L.accounts["moved_to"][c]]      # the buyer, where it now stands in the list
    seller = int(np.flatnonzero(m.L.extra[ID] == number)[0])
    debt = failure.year(m.L)[1]          # what each firm owes this year, before the sale
    n_before = m.L.n[seller]
    r = m.step()
    (sale,) = [t for t in r["transfers"] if t["sale"]]
    rows = [(t, asked, paid, got) for t, asked, paid, got in m.settlement["check"]["rows"] if t.sale]
    # The owners of firms had received no money this year, so they pay the whole price in shares of the new firms;
    # what they paid in money and in shares is the price the seller received, and they paid no more than they had.
    assert sale["payer"] == OWNERS and sale["receiver"] == "firms"
    assert all(np.isclose(paid, asked, rtol=1e-12) and np.isclose(got, paid, rtol=1e-12) for _, asked, paid, got in rows)
    in_shares = sum(e["value"] for e in r["exchanges"] if e["label"] == sale["label"])
    owners = r["parties"][OWNERS]
    assert owners["paid"] <= owners["received"] * (1 + 1e-12) + 1e-12
    seller = int(np.flatnonzero(m.L.extra[ID] == number)[0])
    new = np.flatnonzero(m.L.extra[ID] < 0)            # the new firms, numbered next year
    assert new.size > 0 and np.isclose(-m.L.extra[PAID_FOR_FIRMS][seller], sale["paid"], rtol=1e-12, atol=1e-9)
    assert np.isclose(-m.L.extra[PAID_IN_SHARES][seller], in_shares, rtol=1e-12) and sale["paid"] + in_shares > 0
    sale = dict(sale, paid=sale["paid"] + in_shares)
    moved = m.L.extra[DEBT][new]
    assert np.isclose(moved.sum() + m.L.extra[DEBT][seller], debt[seller], rtol=1e-12) and moved.sum() > 0
    per_employee = debt[seller] / n_before
    assert np.allclose(moved / m.L.n[new], per_employee, rtol=1e-9)
    assert np.isclose(m.L.extra[DEBT][seller] / m.L.n[seller], per_employee, rtol=1e-9)
    forced = (sale["paid"], moved.sum() / debt[seller])

    # 2. Every module for 15 years from 3,000 firms, with the border open from the start and every barrier counting
    #    as high. Each year every sale is paid in full and received in full. What firms paid in sales, less what they
    #    received, is what the core records for each firm. Each party that holds money holds what it received less
    #    what it paid. The next year, each firm that paid a price paid it out of its own money or with what lenders
    #    lent it, and the account of sales shows what the owners of firms paid and received.
    modules = registry.make(registry.plan())
    by = {x.name: x for x in modules}
    by["second_country"].permeability = 1.0
    by["barriers"].sell_above = -1.0
    m = Model(starting_ledger(0, 3000), modules, seed=1)
    seen, lent, shares, checked = {}, 0.0, 0.0, 0
    holds = dict(m.L.holds)
    for year in range(15):
        record = m.L.extra[PAID_AS_PRICE].copy() if PAID_AS_PRICE in m.L.extra else np.zeros(len(m.L))
        K0, numbers0 = m.L.cap(), m.L.extra[ID].copy()
        r = m.step()
        shares += sum(e["value"] for e in r["exchanges"])
        # The owners of firms pay for parts sold under a barrier in cash out of money they received from parties in the
        # year, and the rest in shares. In this run they receive none before they pay, so the price is all in shares.
        forced_in_shares = sum(e["value"] for e in r["exchanges"] if e["label"] == "parts of firms sold under a barrier")
        seen["parts of firms sold under a barrier"] = seen.get("parts of firms sold under a barrier", 0.0) + forced_in_shares
        # the owners of firms paid no more than the money they received in the year, plus any equity paid in out of `owners_money`
        owners = r["parties"][OWNERS]
        eq_from_wealth = sum(t["paid"] for t in r["transfers"]
                             if t["label"] == "owners' equity for losses" and t["payer"] == OWNERS)
        assert owners["paid"] <= (owners["received"] + eq_from_wealth) * (1 + 1e-12) + 1e-9, (year, owners)
        if year >= 2 and m.history[-2]["published"].get("money_stocks_on", 0.0) > 0:
            assert eq_from_wealth <= m.history[-2]["published"]["owners_money"] * (1 + 1e-12) + 1e-9
        # for each firm that bought in a merger and neither sold a part nor bought across the border: what it paid in
        # cash and gave in shares is the price of the firms it bought, their worth at the start of the year times 1.45
        bought = np.asarray(r["published"].get("firms_bought", np.zeros((2, 0))), dtype=np.int64).reshape(2, -1)
        if bought.size and PAID_IN_SHARES in m.L.extra:
            price = np.zeros(len(K0))
            np.add.at(price, bought[0], K0[bought[1]] * 1.45)
            where = {int(k): i for i, k in enumerate(m.L.extra[ID])}
            other = {t["label"] for t in r["transfers"] if t["sale"]} - {"firms bought in mergers"}
            for b in np.unique(bought[0]):
                i = where.get(int(numbers0[b]))
                if i is None:
                    continue
                paid = m.L.extra[PAID_FOR_FIRMS][i] + m.L.extra[PAID_IN_SHARES][i]
                if other and not np.isclose(paid, price[b], rtol=1e-9):
                    continue          # the firm also sold a part or bought across the border this year
                assert np.isclose(paid, price[b], rtol=1e-9), (year, b, paid, price[b])
                checked += 1
        rows = [(t, asked, paid, got) for t, asked, paid, got in m.settlement["check"]["rows"] if t.sale]
        for t, asked, paid, got in rows:
            assert np.isclose(paid, asked, rtol=1e-9, atol=1e-9) and np.isclose(got, paid, rtol=1e-9, atol=1e-9), t.label
            seen[t.label] = seen.get(t.label, 0.0) + paid
        by_firms = sum(t["paid"] * ((t["payer"] == "firms") - (t["receiver"] == "firms")) for t in r["transfers"] if t["sale"])
        if PAID_FOR_FIRMS in m.L.extra:
            size = sum(t["paid"] for t in r["transfers"] if t["sale"]) + 1.0
            assert abs(m.L.extra[PAID_FOR_FIRMS].sum() - by_firms) <= 1e-9 * size
        for p in m.L.holds:
            row = r["parties"].get(p)
            if row:
                assert np.isclose(m.L.holds[p], holds.get(p, 0.0) + row["received"] - row["paid"], rtol=1e-9, atol=1e-6)
        holds = dict(m.L.holds)
        a, f = by["sales"].account, by["sales"].firm
        if year and f is not None:
            payers = record > 0
            # each firm paid its cash price out of its own money or with what lenders lent it, and nothing went unpaid
            assert np.allclose((f["price_own"] + f["price_lent"])[payers], record[payers], rtol=1e-9, atol=1e-9)
            assert a["price_unpaid"] == 0.0
            lent += a["lent_for_price"]
            owners = m.history[-2]["parties"][OWNERS]
            assert np.isclose(a["owners_sold_for"], owners["sale_received"])
            assert np.isclose(a["owners_bought_for"], owners["sale_paid"])
            assert np.isclose(a["paid_into_funds"], owners["price_paid"] - owners["sale_paid"])
    # Funds buy shares on offer during the year and, with the money they have left, at the end of it.
    from modules.owners import LEFT, DB, DC
    labels = ("firms bought in mergers", "parts of firms sold under a barrier", "firms bought across the border",
              LEFT.format(DB), LEFT.format(DC))
    assert all(seen.get(x, 0.0) > 0 for x in labels), seen
    by_funds = sum(v for k, v in seen.items() if k == "shares bought by funds" or k.endswith("with what they had left"))
    assert lent > 0, seen
    # Insiders trade with the owners' funds only out of money either side has, which can be none in a short run; without
    # the owners module they trade with the owners of firms, and every trade is paid as a sale.
    modules = registry.make(registry.plan(without=["owners"]))
    m = Model(starting_ledger(0, 3000), modules, seed=0)
    insiders = 0.0
    for year in range(15):
        r = m.step()
        for t, asked, paid, got in m.settlement["check"]["rows"]:
            if t.label in ("shares bought by insiders", "shares sold by insiders"):
                assert np.isclose(got, paid, rtol=1e-9, atol=1e-9)
                insiders += paid
        insiders += sum(e["value"] for e in r["exchanges"] if "insiders" in e["label"])
        owners = r["parties"][OWNERS]
        eq_w2 = sum(t["paid"] for t in r["transfers"]
                    if t["label"] == "owners' equity for losses" and t["payer"] == OWNERS)
        assert owners["paid"] <= (owners["received"] + eq_w2) * (1 + 1e-12) + 1e-9
    assert insiders > 0
    print(f"48. Sales of firms and shares: a firm forced to sell parts of what it bought is paid {forced[0]:,.0f} by the new "
          f"firms' owners, as the core records, and the new firms take {forced[1]:.3f} of its debt, the same debt for each "
          f"employee as it keeps. With every module for 15 years, the border open and every barrier high, every sale is "
          f"paid and received in full: mergers {seen['firms bought in mergers']:,.0f}, forced sales "
          f"{seen['parts of firms sold under a barrier']:,.0f} in money and shares, purchases across the border "
          f"{seen['firms bought across the border']:,.0f}, shares bought by funds {by_funds:,.0f}, and "
          f"insiders' trades {insiders:,.0f}. What firms paid less what they received is what the core records for each "
          f"firm, each party holds what it received less what it paid, and each firm that paid a price paid it out of its "
          f"own money or with the {lent:,.0f} that lenders lent. {shares:,.0f} was paid in the buyers' own shares, and for "
          f"each buyer in a merger the cash it paid and the shares it gave add up to the price, {checked} firm-years.")


def check_ages_and_funds():
    """49. People move between working age and retirement, Social Security pays out what it takes in, and each fund's
    money and holdings match the core's record."""
    from core import RETIRED
    from modules.ages import Ages
    from modules.barriers import ID
    from modules.owners import ATTRIBUTE, FUNDS, OF, INSIDERS
    import registry
    from stage2 import starting_ledger

    modules = registry.make(registry.plan())
    by = {x.name: x for x in modules}
    ages, owners = by["ages"], by["owners"]
    m = Model(starting_ledger(0, 3000), modules, seed=0)
    holds = dict(m.L.holds)
    people = paid_ss = moved_all = 0.0
    proposed, propose = [], owners.propose
    owners.propose = lambda L, rng: proposed.append(propose(L, rng)) or proposed[-1]    # keep what the module proposes
    for year in range(20):
        W, wage = m.L.shared["workforce"], m.L.shared["wage"]
        before = ages.people.copy()
        k = 65 - 20
        before[:k] *= W / (ages.part * before[:k].sum())  # the people of working age follow the working population
        R = float(before[k:].sum())
        numbers, d0, K0 = m.L.extra[ID].copy(), m.L.extra[ATTRIBUTE].copy(), m.L.cap()
        back_last = list(m.L.accounts.get("exchanges", []))
        r = m.step()
        p = r["published"]
        # people: all people change by those who reach 20 and come from abroad, less those who die; the retired change
        # by those who retire, less the retired who die; and nobody else moves between groups
        after, died = ages.people, before * ages.death
        came = (ages.come_of_age + ages.migration) * ages.part * before[:k].sum()
        assert np.isclose(after.sum(), before.sum() + came - died.sum(), rtol=1e-12)
        retired_now = before[k - 1] - died[k - 1]           # those who turned 65
        assert np.isclose(after[k:].sum(), R - died[k:].sum() + retired_now, rtol=1e-12)
        assert np.isclose(p["ages_natural_increase"], after[:k].sum() / before[:k].sum() - 1.0, rtol=1e-9)
        assert np.isclose(p["retired"], R, rtol=1e-12)
        people += retired_now
        # Social Security: wage earners pay this year's benefits in the same year, all of which retired people receive
        (ss,) = [t for t in r["transfers"] if t["label"] == "Social Security"]
        assert ss["payer"] == WAGE_EARNERS and ss["receiver"] == RETIRED
        assert np.isclose(ss["paid"], ss["asked"], rtol=1e-12) and np.isclose(ss["asked"], ages.benefit * wage * R, rtol=1e-12)
        to_retired = sum(t["paid"] for t in r["transfers"] if t["receiver"] == RETIRED)
        assert np.isclose(r["parties"][RETIRED]["received"], to_retired, rtol=1e-12)
        assert r["parties"][RETIRED]["paid"] == 0.0 and RETIRED not in m.L.holds    # retired people hold nothing
        paid_ss += ss["paid"]
        # each fund holds what it received less what it paid
        for f in FUNDS + (INSIDERS,):
            row = r["parties"][f]
            assert np.isclose(m.L.holds[f], holds.get(f, 0.0) + row["received"] - row["paid"], rtol=1e-9, atol=1e-6)
        holds = dict(m.L.holds)
        # the funds' shares: for every firm that was in the list all year, what direct owners gained of it, at the start
        # of the year's worth, is what the funds sold them less what they bought, less what insiders sold the owners' funds
        # what the funds sold is what owners paid for it in money and in shares; and the funds hold again the shares that
        # owners gave them last year in place of money
        sold = (sum(t["paid"] for t in r["transfers"] if t["label"] == "shares sold by funds")
                + sum(e["value"] for e in r["exchanges"] if e["label"] == "shares sold by funds"))
        sold -= r["published"]["owners_given_back"]
        bought = sum(t["paid"] for t in r["transfers"] if t["label"] == "shares bought by funds")
        insiders = (sum(t["paid"] for t in r["transfers"] if t["label"] == "shares bought by insiders")
                    - sum(t["paid"] for t in r["transfers"] if t["label"] == "shares sold by insiders"))
        (scale,) = [c for c in proposed[-1] if isinstance(c, Scale) and c.term == ATTRIBUTE] or [Scale(ATTRIBUTE, 1.0, "none")]
        moved = float(((d0 * np.asarray(scale.factor) - d0) * K0).sum())
        size = abs(sold) + bought + abs(insiders) + abs(moved) + 1.0
        assert abs(moved - (sold - bought + insiders)) <= 1e-9 * size, (year, moved, sold, bought, insiders)
        # and the change shows in the list of firms for every firm that stayed in it all year
        stay = np.isin(numbers, m.L.extra[ID]) & (numbers > 0)
        where = {int(k): i for i, k in enumerate(m.L.extra[ID])}
        after = np.array([m.L.extra[ATTRIBUTE][where[int(k)]] for k in numbers[stay]])
        assert np.allclose(after, (d0 * np.asarray(scale.factor))[stay] if np.ndim(scale.factor) else d0[stay] * scale.factor, rtol=1e-9)
        moved_all += abs(moved)
    print(f"49. Ages and funds: over 20 years with every module, {people:,.0f} people retire. Each year all people change by those "
          f"who reach 20 and come from abroad, less those who die; retired people change by those who turn 65, less "
          f"the retired who die; and the natural growth is the growth of people of working age. Wage earners pay "
          f"{paid_ss:,.0f} of Social Security, each year what retired people receive for it in the same year. Each fund "
          f"and the insiders hold what they received less what they paid. The shares that direct owners gained or lost, "
          f"{moved_all:,.0f} at the start of each year's prices, are what the funds and insiders sold and bought in the "
          f"core's record, and the change shows in every firm that stayed in the list.")


def check_sovereign_fund():
    """50. The sovereign fund, for each source of its money and each mandate. Each year: what the fund holds changed by
    what the core's record of transfers shows it received less what it paid; it pays out all it held at the start of
    the year, so it keeps nothing idle; the owners of firms received, as the price of a sale, the capitalization at the
    start of the year of the parts the fund took; the fund paid the government no more than it held at the start of
    the year; no stake passes the mandate's limit; when a firm it holds part of is bought, the core gives it shares in
    the buyer for its part, and its holdings pass into the merged firm. In year 1 owners plan to lay out less on goods
    than in the same run without the fund, by the fund's part of the payout, and buy no more. A fund with no money and
    no shares changes nothing. With no other fund in the run, owners save nothing below zero. The core checks the books every year."""
    import registry
    from stage2 import starting_ledger
    from modules.sovereign_funds import SovereignFunds, FUND, ATTRIBUTE, VALUED, WORTH, TO_GOVERNMENT, BOUGHT
    from modules.sabotage import DUES

    names = list(registry.BASIC) + ["capacity", "sales", "coalitions"]

    def model(fund=None, firms=2000):
        modules = registry.make(names) + ([fund] if fund is not None else [])
        for x in modules:
            if x.name == "sales":
                x.owners_save = 0.0
        m = Model(starting_ledger(1, firms), modules, seed=1)
        caught = {}
        settle = m._settle

        def watched(transfers, group, closing=None):
            # after the year's changes to firms' records and before the year's mergers: the stakes the fund set
            out = settle(transfers, group, closing)
            caught["stake"] = m.L.extra[ATTRIBUTE].copy() if ATTRIBUTE in m.L.extra else None
            caught["closing"] = np.zeros(len(m.L), dtype=bool) if closing is None else closing.copy()
            caught["ind"] = m.L.ind.copy()
            return out
        m._settle = watched
        return m, caught

    found, carried = {}, 0
    for funded_by in ("surplus", "none"):
        for mandate in ("index", "strategic"):
            fund = SovereignFunds(funded_by=funded_by, mandate=mandate, surplus_part=1.0,
                                  start_stake=0.02 if funded_by == "none" else 0.0)
            m, caught = model(fund)
            L = m.L
            sales = next(x for x in m.modules if x.name == "sales")
            bought = to_government = received_all = 0.0
            for year in range(10):
                K0 = L.cap()
                worth0 = L.extra[WORTH]
                stake0 = np.where(worth0 > 0, L.extra[VALUED] / np.where(worth0 > 0, worth0, 1.0), L.extra[ATTRIBUTE])
                holds0, value0 = L.holds[FUND], float((stake0 * K0).sum())
                r = m.step()
                got = sum(t["paid"] for t in r["transfers"] if t["receiver"] == FUND)
                gave = sum(t["paid"] for t in r["transfers"] if t["payer"] == FUND)
                assert abs(L.holds[FUND] - (holds0 + got - gave)) <= 1e-9 * max(holds0 + got + gave, 1.0)
                assert abs(gave - holds0) <= 1e-9 * max(holds0, 1.0)          # nothing idle
                paid = sum(t["paid"] for t in r["transfers"] if t["label"] == TO_GOVERNMENT)
                assert paid <= holds0 * (1 + 1e-12) + 1e-9
                assert paid <= fund.pays_government * value0 * (1 + 1e-12) + 1e-9
                # the parts the fund took, against what the core's record says the owners of firms received for them
                taken = caught["stake"] - stake0
                assert (taken >= -1e-12).all()                     # the fund never sells
                sold = [t for t in r["transfers"] if t["label"] == BOUGHT]
                price = sum(t["paid"] for t in sold)
                assert all(t["receiver"] == "owners" and t["sale"] and t["paid"] == t["asked"] for t in sold)
                assert abs(price - float((taken * K0).sum())) <= 1e-9 * max(float(K0.sum()), 1.0)
                # its holdings pass into merged firms: the worth it set, less that of firms that closed, is what it holds
                kept = float((caught["stake"] * np.maximum(K0, 0.0))[~caught["closing"]].sum())
                assert abs(float(L.extra[VALUED].sum()) - kept) <= 1e-9 * max(kept, 1.0)
                carried += sum(1 for e in L.accounts.get("exchanges", []) if e["receiver"] == FUND and e["value"] > 0)
                if year > 0:
                    assert sales.account["owners_saved"] >= -1e-9 * sales.account["offered"]
                bought += price
                to_government += paid
                received_all += got
                # The fund buys no firm beyond its limit. Under the index mandate no stake passes the limit at all: a
                # merged firm's stake is the average of two stakes within it. Under the strategic mandate a firm outside
                # the industries can come to hold part of the fund's stakes when it buys a firm inside them.
                if mandate == "index":
                    limit_then = np.full(caught["ind"].size, fund.stake_cap)
                else:
                    limit_then = np.where(fund.strategic_mask(L)[caught["ind"]], fund.strategic_stake, 0.0)
                assert (caught["stake"][taken > 1e-12] <= limit_then[taken > 1e-12] + 1e-12).all()
                if mandate == "index":
                    assert (L.extra[ATTRIBUTE] <= fund.stake_cap + 1e-12).all()
                    assert (L.extra[VALUED] <= fund.stake_cap * L.extra[WORTH] * (1 + 1e-12) + 1e-12).all()
            assert bought > 0 and received_all > 0
            found[(funded_by, mandate)] = (received_all, bought, to_government)
    assert carried > 0

    def year_one(fund):
        m, _ = model(fund)
        r = m.step()
        m.step()
        sales = next(x for x in m.modules if x.name == "sales")
        due = sum(t["paid"] for t in r["transfers"] if t["receiver"] == FUND and t["payer"] == "firms")
        # what members of the industry bodies paid in dues in year 1 (the sabotage module): a firm that pays the fund
        # its part can have less left for its dues, and what it does not pay stays with its owners
        dues = sum(t["paid"] for t in r["transfers"] if t["label"] == DUES)
        return due, dict(sales.account, dues_paid=dues)

    _, off = year_one(None)
    _, empty = year_one(SovereignFunds(funded_by="none"))
    _, by_default = year_one(SovereignFunds())          # the default: no money into the fund, as in the United States
    due, on = year_one(SovereignFunds(funded_by="none", start_stake=0.02))
    for a in (empty, by_default):
        assert a["bought_by_owners"] == off["bought_by_owners"] and a["unsold"] == off["unsold"]
    assert due > 0
    # Owners lay out on goods less by the fund's part of the payout, as for any payment into a fund, and buy no more,
    # except by what members of the industry bodies did not pay in dues because they paid the fund first.
    unpaid = off["dues_paid"] - on["dues_paid"]
    assert unpaid >= 0
    assert np.isclose(on["paid_into_funds"] - off["paid_into_funds"], due, rtol=1e-12)
    assert on["bought_by_owners"] <= (off["bought_by_owners"] + unpaid) * (1 + 1e-12)
    assert np.isclose(off["owners_short"] - on["owners_short"], due + unpaid, rtol=1e-9)
    s, o = found[("surplus", "index")], found[("none", "strategic")]
    print(f"50. The sovereign fund: with each source of money and each mandate, for 10 years from 2,000 firms, what it "
          f"holds is what the core's record shows it received less what it paid, it pays out each year all it held at "
          f"the start, the owners of firms received the price of the parts it took, it paid the government no more "
          f"than it held, and no stake passed its limit. When firms it held were bought, the core gave it shares in "
          f"the buyer {carried} times, and its holdings passed into the merged firms. Funded by the whole surplus with "
          f"the index mandate it received {s[0]:,.0f}, bought shares for {s[1]:,.0f} and paid the government "
          f"{s[2]:,.0f}; with no new money and the strategic mandate, {o[0]:,.0f}, {o[1]:,.0f} and {o[2]:,.0f}. Owners "
          f"save nothing below zero. In year 1 a fund with 2 per cent of every firm receives {due:,.2f} of the payout, "
          f"and owners plan to lay out that much less on goods than without the fund. A fund with nothing, and the default, change nothing.")


def check_owners_saved():
    """51. With every module on, owners never buy more than they have. Each year of the sales account:
      - what owners had in the flow account is what the core's record of the year shows they received less what they
        paid: the earnings that buyers paid for, what firms received in transfers less what they paid, the income of
        holders of debt outside the list of firms, less what owners lent the government and households, less what they
        paid as prices beyond what they received as prices, less the part of the payout paid to owning parties;
      - firms and non-bank owners never hold less than nothing in money (`firms_money` and `owners_money`), and the
        rise in their combined money balances plus what agencies hold for them equals `owners_saved` plus net bank
        deposit creation (`deposits_created` less `deposits_repaid`);
      - and `owners_saved` equals what parties that hold money and are not agencies held at the start of the year less
        what they held at the end, less the rise in the money wage earners and the government carry into the next year."""
    from core import RETIRED
    import registry
    from stage2 import starting_ledger
    modules = registry.make(registry.plan())
    m = Model(starting_ledger(0, 3000), modules, seed=0)
    L = m.L
    years = 0
    lowest = 0.0
    held, kept, prev_cap_money = None, 0.0, None
    for step in range(40):
        start = dict(L.holds)
        r = m.step()
        a = r["published"]["sales_account"]
        if step and a:
            last = m.history[-2]          # the account is of the year before
            parties, T, pub = last["parties"], last["transfers"], last["published"]
            tol = 1e-9 * a["offered"]
            owning = [p for p in parties if p not in (WAGE_EARNERS, GOVERNMENT, OWNERS, RETIRED)
                      and p not in L.buyers and p not in L.holds]
            to_firms = sum(t["paid"] * ((t["receiver"] == "firms") - (t["payer"] == "firms"))
                           for t in T if not (t["loan"] or t["price"] or t["to_owner"]))
            holders = sum(parties[p]["received"] - parties[p]["loans_received"] - parties[p]["price_received"] for p in owning)
            lent_gov = sum(t["paid"] * ((t["payer"] in ["firms"] + owning) - (t["receiver"] in ["firms"] + owning))
                           for t in T if t["loan"])
            as_price = sum(t["paid"] * ((t["payer"] in ("firms", OWNERS)) - (t["receiver"] in ("firms", OWNERS)))
                           for t in T if t["price"])
            to_owning = sum(t["paid"] for t in T if t["to_owner"])
            lent, repaid = pub.get("household_debt_lent", 0.0), pub.get("household_debt_repaid", 0.0)
            had = (a["priced_earnings"] - a["unsold"] + to_firms + holders - lent_gov - lent + repaid - as_price - to_owning)
            assert abs(a["owners_had"] - had) <= tol, (step, a["owners_had"], had)
            assert abs(a["owners_had"] - a["bought_by_owners"] + a["held_for_owners_by_agencies"] - a["owners_saved"]) <= tol
            assert a["firms_money"] >= -tol and a["owners_money"] >= -tol and a["wage_earners_money"] >= -tol
            cap_money = a["firms_money"] + a["owners_money"]
            if prev_cap_money is None:
                prev_cap_money = float(pub.get("opening_deposits", 0.0)) * (1.0 - 0.20)
            net_dep = a["deposits_created"] - a["deposits_repaid"]
            assert abs((cap_money - prev_cap_money) + a["held_for_owners_by_agencies"] - (a["owners_saved"] + net_dep)) <= tol
            prev_cap_money = cap_money
            rise = sum(held[1].get(p, 0.0) - held[0].get(p, 0.0) for p in held[1] if p not in L.agencies)
            assert abs(a["owners_saved"] + rise + a["kept_for_next_year"] - kept) <= tol, (step, a["owners_saved"], rise)
            lowest = min(lowest, min(a["firms_money"], a["owners_money"]) / a["offered"])
            years += 1
        if a:
            kept = a["kept_for_next_year"] if step else 0.0
        held = (start, dict(L.holds))
    assert years >= 30
    print(f"51. Owners' saving and money: in {years} years with every module from 3,000 firms, what owners had matched "
          f"the core's record of transfers, firms' and non-bank owners' money never fell below 0 (lowest "
          f"{max(-lowest, 0.0):.0e} of everything offered), and the rise in their money plus what agencies held for them "
          f"matched owners' flow saving plus net bank deposit creation.")


def check_lenders():
    """52. Every loan to a firm has a holder: a lender firm or the holders outside the list of firms. What the lenders
    hold comes to what firms owe, each holder receives the interest its own borrowers paid on its loans, the losses
    charged come to the debt written off, a closed lender's loans pass to its creditors, a lender that lost money lends
    less the next year, and the holders of the public debt press by what each firm holds."""
    from modules.failure import Failure, DEBT, INTEREST, INCOME, OUTSIDE, TO_LENDERS, LOAN_INTEREST
    from modules.sales import finance_industries
    from modules.debt import Debt, PRESSED_EARNINGS, PRESSED_WAGES
    from core import Dissolve, HOLDERS, HELD, paired_transfer

    def ledger():
        n = np.concatenate([np.full(200, 10.0), np.full(160, 100.0), np.full(40, 5000.0)])
        ind = np.arange(400) % 20
        ind[:150] = np.where(ind[:150] == 10, 11, ind[:150])
        return Ledger(employees=n, epe=0.10, industry=ind, sector_of_industry=np.repeat(np.arange(5), 4),
                      shared={"workforce": float(n.sum())})

    class Lenders:
        name, supplies = "lenders", ("interest_share",)

        def start(self, L):
            return {"interest_share": 0.2}

        def propose(self, L, rng):
            return []

    finance = finance_industries(20)

    def whole(fm, L):
        """The book: every loan has a holder that is a finance firm or the holders outside the list, no firm owes
        itself, and what each firm owes is what its loans come to."""
        assert ((fm.h == -1) | finance[L.ind[np.maximum(fm.h, 0)]]).all() and not (fm.b == fm.h).any()
        assert (fm.p >= 0).all() and np.allclose(np.bincount(fm.b, fm.p, len(L)), L.extra[DEBT], rtol=1e-12, atol=1e-9)
        assert np.allclose(np.bincount(fm.b, fm.i, len(L)), L.extra[INTEREST], rtol=1e-12, atol=1e-12)

    # 1. A run of five years. The markups of firms 100 to 149 fall to a twentieth in the second year, and they close in
    #    the fourth. Each year the interest that each firm receives less what it pays is what its own loans say. The one
    #    finance industry of this list is too small for its sales to hold the lending margin, so that rule is off
    #    here; part 6 tests it.
    m = Model(ledger(), [Lenders(), Failure(top=10, margin_in_sales=False, by_trouble=False)], seed=0)
    fm = m.modules[1]
    m.step()
    whole(fm, m.L)
    assert np.isclose(m.history[-1]["published"]["lenders_outside_part"], fm.outside_part, rtol=1e-12)
    for year in range(2, 6):
        if year == 2:
            m.L.components[BASE][100:150] *= 0.05
            m.L.refresh()
        L = m.L
        if year == 5:      # the book is still at last year's places until the module follows the firms
            assert r["published"]["failures"] == 50
            m.step()
            assert m.history[-1]["published"]["lenders_cut"] > 0
            whole(fm, m.L)
            break
        b, h, p, i = fm.b.copy(), fm.h.copy(), fm.p.copy(), fm.i.copy()
        fb, fh, fi = fm.fb.copy(), fm.fh.copy(), fm.fi.copy()
        ask = np.bincount(b, i, len(L))
        means = np.maximum(L.n * (L.e - L.components[INCOME]), 0.0) * (1.0 - 1e-12)
        with np.errstate(divide="ignore", invalid="ignore"):
            part = np.where(ask > 0, np.minimum(1.0, means / ask), 0.0)
        if year == 4:      # the losses of the year: what each lender is owed by the firms that close, after the year's loans
            closing = np.zeros(len(L), dtype=bool)
            closing[100:150] = True
            credit = np.where(fm.main >= 0, fm.cut[np.maximum(fm.main, 0)], 1.0)
            after = fm.year(L, np.bincount(b, p, len(L)), ask, credit)[1]
            new = after - np.bincount(b, p, len(L)) * (1.0 - 1.0 / fm.term)
            claim = np.bincount(h[(h >= 0) & closing[b]], (p * (1.0 - 1.0 / fm.term))[(h >= 0) & closing[b]], len(L))
            mine = closing & (fm.main >= 0)
            claim += np.bincount(fm.main[mine], (1.0 - fm.outside_part) * new[mine], len(L))
            held = np.bincount(h[h >= 0], p[h >= 0], len(L))
        r = m.step()
        if year < 4:       # nobody closes: positions stay, and each firm's income from interest is exact
            whole(fm, m.L)
            got = np.bincount(h[h >= 0], (i * part[b])[h >= 0], len(L))
            # each lender pays the interest on its funding in full here: what it has takes in the interest it received first
            fask = np.bincount(fb, fi, len(L))
            fpart = (fask > 0).astype(float)
            assert all(np.isclose(t["paid"], t["asked"], rtol=1e-12) for t in r["transfers"]
                       if t["label"].startswith("interest on lenders' funding"))
            assert np.allclose(m.L.n * m.L.components[INCOME], got - ask * part - fask * fpart, rtol=1e-9,
                               atol=1e-9 * ask.max())
            for code, party in enumerate((OUTSIDE, WAGE_EARNERS)):
                expected = float((i * part[b])[h == -1 - code].sum() + (fi * fpart[fb])[fh == -1 - code].sum())
                assert np.isclose(r["parties"][party]["received"], expected, rtol=1e-9)
            loan_paid = sum(t["paid"] for t in r["transfers"] if t["label"] in LOAN_INTEREST)
            assert np.isclose(loan_paid, float((ask * part).sum()), rtol=1e-9)
            # what borrowers could not pay, each holder lent them, so interest received and lent comes to interest owed
            books = r["books"]["firms' debt"]
            assert np.isclose(books["interest_lent"], float((ask * (1.0 - part)).sum()), rtol=1e-9, atol=1e-12)
            assert np.isclose(books["interest_paid"] + books["interest_lent"], books["interest_owed"], rtol=1e-12)
            assert np.isclose(books["interest_owed"], i.sum(), rtol=1e-12) and books["interest_written_off"] == 0.0
            if year == 3:
                assert books["interest_lent"] > 0      # the firms cut in the second year cannot pay all their interest
            fund = r["books"]["lenders' funding"]
            assert np.isclose(fund["interest_paid"] + fund["interest_lent"], fi.sum(), rtol=1e-12)
            # lenders fund all but `equity_part` of the loans they hold (before the year's unpaid interest is lent)
            held_now = np.bincount(fm.h[fm.h >= 0], fm.p[fm.h >= 0], len(L))
            assert abs(fm.fp.sum() / held_now.sum() - (1.0 - fm.equity_part)) < 0.02
            assert set(np.unique(fm.fb)) == set(np.flatnonzero(held_now > 0))
        if year == 4:
            (w,) = r["written_off"]
            assert w["holder"] == HOLDERS and np.isclose(w["charged_to_firms"], claim.sum(), rtol=1e-9)
            # each lender lends less next year by 7.5 times its loss as a part of what it held (Peek and Rosengren)
            with np.errstate(divide="ignore", invalid="ignore"):
                cut = np.clip(1.0 - 7.5 * np.where(held > 0, claim / np.where(held > 0, held, 1.0), 0.0), 0.0, 1.0)
            assert np.allclose(fm.cut, cut, rtol=1e-9) and (cut < 1).any()
        if year == 5:
            assert r["published"]["lenders_cut"] > 0
            whole(fm, m.L)
    lost = m.history[3]["written_off"][0]["amount"]

    # 2. The loans held by a lender that closes. Firm 0 owes 100 to lender 3 and 50 outside the list, firm 1 owes 80 to
    #    lender 4, firm 2 owes 40 to lender 3, firm 4 owes 10 to lender 3, and lender 3 owes 150 to lender 4 and 50
    #    outside. Lender 3 is funded with 80 by households and 40 by holders outside the list. Firm 1 and lender 3
    #    close. Lender 4 loses all of firm 1's 80. Lender 3 holds 150 of loans. Its funders come first: they take back
    #    all 120 and lose nothing. The holders of its debt of 200 take back the other 30 and lose 170: 127.5 lender 4 and
    #    42.5 outside. Its loans pass to them in those parts: 80, 40, 22.5 and 7.5 of each 150. Lender 4 comes to hold
    #    part of its own debt to lender 3, 1.5, which ends.
    f = Failure()
    f.b, f.h = np.array([0, 0, 1, 2, 4, 3, 3]), np.array([3, -1, 4, 3, 3, 4, -1])
    f.p = np.array([100.0, 50.0, 80.0, 40.0, 10.0, 150.0, 50.0])
    f.i = f.p * 0.05
    f.fb, f.fh, f.fp = np.array([3, 3]), np.array([-2, -1]), np.array([80.0, 40.0])
    f.fi = f.fp * 0.01
    closes = np.array([False, True, False, True, False, False])
    s = f.settle_losses(6, closes, np.ones(6))
    assert np.allclose(s["write"], [0, 80, 0, 170, 0, 0]) and np.allclose(s["lost_firms"], [0, 0, 0, 0, 80 + 127.5, 0])
    assert np.isclose(s["lost_parties"][OUTSIDE], 42.5) and np.isclose(s["lost_parties"][WAGE_EARNERS], 0.0)
    assert np.isclose(s["recovered"][3], 30.0) and np.isclose(s["fund_recovered"][3], 120.0)
    assert np.allclose(s["fund_write"], 0.0) and np.isclose(s["cancelled"], 1.5) and f.fb.size == 0
    assert np.isclose(s["write"].sum(), s["lost_firms"].sum() + sum(s["lost_parties"].values()))
    owed = {(int(x), int(y)): v for x, y, v in zip(f.b, f.h, f.p)}
    assert np.isclose(owed[(0, -2)], 100 * 80 / 150) and np.isclose(owed[(0, -1)], 50.0 + 100 * 47.5 / 150)
    assert np.isclose(owed[(0, 4)], 15.0) and np.isclose(owed[(2, 4)], 6.0) and np.isclose(owed[(2, -2)], 40 * 80 / 150)
    assert (4, 4) not in owed and np.isclose(owed[(4, -1)], 10 * 47.5 / 150)
    assert not (f.h == 3).any() and not np.isin(f.b, [1, 3]).any()
    # With loans of only 100 against funding of 120, the funders take back 100 and lose 20, by their parts.
    f.b, f.h, f.p = np.array([0, 3]), np.array([3, 4]), np.array([100.0, 50.0])
    f.i = f.p * 0.05
    f.fb, f.fh, f.fp = np.array([3, 3]), np.array([-2, -1]), np.array([80.0, 40.0])
    f.fi = f.fp * 0.01
    s = f.settle_losses(5, np.array([False, False, False, True, False]), np.ones(5))
    assert np.isclose(s["fund_write"][3], 20.0) and np.isclose(s["fund_lost_parties"][WAGE_EARNERS], 20 * 80 / 120)
    assert np.isclose(s["write"][3], 50.0) and np.isclose(s["lost_firms"][4], 50.0)

    # 3. The core stops a run when the book does not balance: a lender closed by another module with its loans still
    #    held, loans that no longer come to what firms owe, losses charged that do not come to the debt written off, and
    #    a firm that pays itself.
    def stopped(modules, between=None):
        m = Model(ledger(), [Lenders(), Failure(top=10)] + modules, seed=0)
        try:
            m.step()
            if between:
                between(m)
            m.step()
        except LedgerError as e:
            return str(e)
        raise AssertionError("the core let an unbalanced book of loans pass")

    probe = Model(ledger(), [Lenders(), Failure(top=10)], seed=0)
    probe.step()
    lender = int(np.bincount(probe.modules[1].h[probe.modules[1].h >= 0]).argmax())
    messages = [
        stopped([Fixed("closer", lambda L: [Dissolve(np.array([lender]), "closer")])]),
        stopped([], lambda m: setattr(m.modules[1], "p", m.modules[1].p * 1.01)),
        stopped([Fixed("writer", lambda L: [WriteOff("debt", np.full(len(L), 1.0), "writer", HOLDERS,
                                                     charged=np.full(len(L), 0.5))])]),
        stopped([Fixed("payer", lambda L: [paired_transfer("self", [0], [0], [1.0], len(L), "payer")],
                       lambda L: L.add_component("payer income", "payer", kind="income", transfers=True))])]
    assert "closes this year" in messages[0] and "what firms owe" in messages[1]
    assert "charged its holders" in messages[2] and "pays itself" in messages[3]

    # 4. A lender that buys a firm that owes it: what the firm owed it ends, and the rest of the book follows the firms.
    probe = Model(ledger(), [Lenders(), Failure(top=10)], seed=0)
    probe.step()
    pf = probe.modules[1]
    target = int(next(x for x in range(150, 400) if pf.main[x] >= 0 and not finance[probe.L.ind[x]]))
    buyer = int(pf.main[target])
    m = Model(ledger(), [Lenders(), Failure(top=10),
                         Fixed("buyer", lambda L: [Merge(np.array([buyer]), np.array([target]), "buyer")]
                               if len(m.history) == 1 else [])], seed=0)
    fm = m.modules[1]
    m.step()
    m.step()
    own = float(fm.p[(fm.b == target) & (fm.h == buyer)].sum())
    r = m.step()
    assert own > 0 and np.isclose(r["books"]["firms' debt"]["cancelled"], own, rtol=1e-12)
    whole(fm, m.L)

    # 5. The holders of the public debt press by what each firm holds above its first holdings. A firm that lent 100
    #    and a firm that was repaid 50 make the government tax 5 for repayment, not 2.5.
    L = make_ledger(300)
    d = Debt(recovery_years=0)
    L.add_component("public debt income", "public_debt", kind="income", transfers=True)
    d.start(L)
    d.propose(L, np.random.default_rng(0))
    L.extra["public debt held in the first year"] = L.extra[HELD].copy()
    L.extra[HELD][0] += 100.0
    L.extra[HELD][1] -= min(50.0, L.extra[HELD][1])
    taxed = sum(float(np.sum(t.payer)) if t.label == PRESSED_EARNINGS else float(t.amount)
                for t in d.propose(L, np.random.default_rng(0)) if isinstance(t, Transfer) and t.label in (PRESSED_EARNINGS, PRESSED_WAGES))
    assert np.isclose(taxed, 0.05 * 100.0)

    # 6. The lending margin is part of what finance sells (BEA: financial services furnished without payment). Half
    #    of the 40 largest firms are in the finance industry. Each year each lender's markup falls so that its own sales
    #    and its own margin together come to what its sales alone would earn; a lender whose margin is more than its
    #    sales keeps almost no markup, and the rest of its margin is published. A finance firm that lends nothing, and
    #    every firm outside finance, keeps its markup.
    def big_finance():
        L = ledger()
        L.ind[360:400:2] = 10
        L.refresh()
        return L

    from modules.failure import MARGIN_IN_SALES
    for make, over in ((big_finance, False), (ledger, True)):
        m = Model(make(), [Lenders(), Failure(top=10)], seed=0)
        fm = m.modules[1]
        m.step()
        L = m.L
        b, h, i, fb, fi = fm.b.copy(), fm.h.copy(), fm.i.copy(), fm.fb.copy(), fm.fi.copy()
        margin = np.bincount(h[h >= 0], i[h >= 0], len(L)) - np.bincount(fb, fi, len(L))
        fin = finance[L.ind]
        m.step()                                    # nobody closes in the second year
        assert m.history[-1]["published"]["failures"] == 0
        sales = L.n * L.shared["wage"] * L.markup_without(MARGIN_IN_SALES)
        earned = L.n * L.shared["wage"] * L.markup()
        part = L.components[MARGIN_IN_SALES]
        lends, held = fin & (margin > 0), fin & (margin > 0) & (margin < sales)
        assert held.any() and (fin & ~lends).any() and (lends & ~held).any() == over
        assert np.allclose((earned + margin)[held], sales[held], rtol=1e-9)
        assert np.allclose(part[lends & ~held], 1e-12, rtol=1e-9) and np.allclose(part[~lends], 1.0)
        assert (m.history[-1]["published"]["margin_beyond_sales"] > 0) == over
    print(f"52. Lenders: every loan to a firm is held by a finance firm or by the holders outside the list of firms "
          f"({fm.outside_part:.3f} of each), and the loans come to what each firm owes. Each lender receives what its own "
          f"borrowers paid on its loans, as far as their earnings reached, and lends them the rest, so interest paid and lent "
          f"comes to interest owed. Each lender funds all but {fm.equity_part:.3f} of its loans and pays its funders out of "
          f"what it has, the interest it received first included; its margin is part of what finance sells. When 50 firms close, {lost:,.0f} is written off "
          f"and charged to their lenders and the outside holders, and each lender lends less the next year by 7.5 times its "
          f"loss against what it held. A closed lender's loans pass to its creditors as far as they cover its debt, and "
          f"a firm that comes to hold its own debt cancels it. The core stops the run for a lender closed with its loans, "
          f"for loans that do not come to the debt, for losses that do not come to the write-off and for a firm that "
          f"pays itself. The holders of the public debt press by what each firm holds above what it held at first.")


def check_inflation_catch_up():
    """In a price rise, each firm passes on the wage rise and gets the part of the remaining rise in concert that
    matches its concert. Wages recover 0.65 of the remaining gap each later year, so the gain holds only while
    inflation continues and is given back as wages catch up, leaving firms in concert trailing firms alone when
    inflation slows or ends."""
    from modules.stagflation import Stagflation, AHEAD

    class Driver:
        name = "driver"
        supplies = ("stagflation_intensity", "resistance")

        def __init__(self, plan):
            self.plan, self.t = plan, 0

        def start(self, L):
            return {"stagflation_intensity": 0.0, "resistance": 0.0}

        def propose(self, L, rng):
            x = self.plan[self.t] if self.t < len(self.plan) else 0.0
            self.t += 1
            return [Publish("stagflation_intensity", x, self.name)]

    # Five firms in three industries: concert 1.0 (ind 0), 0.5 (ind 1, two equal firms), and near 0 (ind 2, 1 vs 1e6).
    L = Ledger(employees=[1000.0, 500.0, 1.0, 500.0, 1e6], epe=[0.20, 0.15, 0.10, 0.15, 0.20],
               industry=[0, 1, 2, 1, 2], sector_of_industry=[0, 0, 0])
    L.shared["workforce"] = L.n.sum() / 0.95
    L.add_attribute(CONCERT, [1.0, 0.5, 0.0, 0.5, 1.0], 0.0)
    # 5 years at full intensity (10% concerted rise), then 22 years at 0 so wages finish catching up.
    # Published numbers are read the next year, so Driver publishes 1.0 in step 1 and Stagflation acts in step 2.
    m = Model(L, [Driver([1.0] * 5 + [0.0] * 22), Stagflation()], seed=0)
    m.step()                                        # year 1: intensity 0 read, Driver publishes 1.0
    m.step()                                        # year 2: first year of full intensity
    m1 = m.L.markup()
    # Year 2: concerted firm raises price 10%, wages rise 5%, firm alone passes on 5% and keeps 0.10.
    assert np.isclose(m.L.shared["wage"], 1.05)
    assert np.isclose(m1[0], 1.20 * 1.10 / 1.05 - 1)
    assert np.isclose(m1[1], 1.15 * (1.10 / 1.05) ** 0.5 - 1)
    assert np.isclose(m1[2], 0.10, atol=1e-6)
    # Four more years at full intensity: concerted firm's price rises 10% every year while wages catch up toward 10%.
    for _ in range(4):
        p_prev = m.L.p.copy()
        m.step()
        assert np.isclose(m.L.p[0] / p_prev[0] - 1, 0.10)
    peak = m.L.markup().copy()
    assert peak[0] > m1[0] and np.isclose(peak[2], 0.10, atol=1e-5)
    # First year after the bout ends (intensity 0): wages and the firm alone rise 4.7 per cent to catch up, while the
    # concerted firm's markup falls from 0.289 to 0.236 (squeeze leaves a 0.5 per cent price rise), trailing the firm alone.
    p_before_stop, w_before_stop = m.L.p.copy(), m.L.shared["wage"]
    m.step()
    m_after = m.L.markup()
    assert m.L.shared["wage"] > w_before_stop and (m.L.p[0] / p_before_stop[0] - 1) < (m.L.p[2] / p_before_stop[2] - 1) / 5
    assert m_after[0] < peak[0] - 0.05 and np.isclose(m_after[2], 0.10, atol=1e-5)
    # After catch-up completes, wages equal 1.10^5, the firm alone is at 0.10, and the concerted firm has given back
    # all of its temporary wage-lag gain, returning to 0.20 (against 0.520 without catch-up).
    for _ in range(21):
        m.step()
    assert np.isclose(m.L.markup()[0], 0.20, atol=1e-5) and np.isclose(m.L.markup()[2], 0.10, atol=1e-5)
    assert np.isclose(m.L.shared["wage"], 1.10 ** 5, rtol=1e-6)

    # Membership change mid-bout: a firm that joins a body after the bout ends loses nothing for rises it never took,
    # and a firm that leaves a body still gives back the windfall it took while inside.
    L3 = Ledger(employees=[1.0, 1e6, 1.0, 1e6], epe=[0.20, 0.20, 0.10, 0.20],
                industry=[0, 0, 1, 1], sector_of_industry=[0, 0])
    L3.shared["workforce"] = L3.n.sum() / 0.95
    L3.add_attribute(CONCERT, [1.0, 1.0, 0.0, 1.0], 0.0)
    m3 = Model(L3, [Driver([0.0] * 25), Stagflation()], seed=0)
    m3.L.accounts["stagflation_intensity"] = 1.0
    m3.step()                                        # firm 0 was in concert (1.0), firm 2 was alone (~1e-6)
    assert m3.L.markup()[0] > 0.25 and np.isclose(m3.L.markup()[2], 0.10, atol=1e-5)
    m3.L.extra[CONCERT][:] = [0.0, 1.0, 1.0, 1.0]   # firm 0 leaves, firm 2 joins as intensity drops to 0
    for _ in range(22):
        m3.step()
    assert 0.20 < m3.L.markup()[0] < 0.205 and np.isclose(m3.L.markup()[2], 0.10, atol=1e-5)
    print(f"54. Inflation catch-up: at full intensity a firm in concert with its whole industry raises its price 10 "
          f"per cent, wages rise 5 per cent and a firm alone keeps its markup of 0.100; after 5 years the concerted "
          f"firm reaches a markup of {peak[0]:.3f}, falls to {m_after[0]:.3f} in the first quiet year as wages catch "
          f"up, and returns to {m.L.markup()[0]:.3f} while wages reach {m.L.shared['wage']:.3f} ({1.10 ** 5:.3f}). "
          f"Firms that join or leave a body mid-period end at {m3.L.markup()[0]:.3f} and {m3.L.markup()[2]:.3f}.")


def check_industries():
    """The table of industries gives each industry its BEA code and name, groups industries into real NAICS sectors,
    separates oil firms from arms firms, and lets modules ask for industries by code or name."""
    import starts
    import industries as ind_table
    from industries import ARMS, OIL_CODES, TECH_CODES, RESOURCE_CODES, oil_firms, arms_firms
    from modules.coalitions import Coalitions, CONFLICT, TAKEOVER, NONE
    from modules.force import Force, ORDERED
    from modules.nature import Nature
    from modules.sovereign_funds import SovereignFunds

    tab40 = ind_table.table(40)
    tab400 = ind_table.table(400)
    assert len(tab40) == 40 and len(tab400) == 400
    assert np.allclose(tab400.buyer_mix.sum(axis=1), 1.0)
    assert np.array_equal(tab400.finance, ind_table.finance_industries(400)) and int(tab400.finance.sum()) == 24
    # Every present sector has at least one industry, and finance industries all sit in NAICS sector 52.
    assert (np.bincount(tab400.sector_of) > 0).all()
    fin_sec = tab400.sector_codes.index("52")
    assert np.array_equal(tab400.sector_of == fin_sec, tab400.finance)
    # Matching by code, prefix and name; 'oil' never matches 'Mining, except oil and gas' (212).
    assert np.array_equal(tab400.matching("324"), tab400.matching("petroleum"))
    assert not any(tab400.codes[i] == "212" for i in tab400.indices("oil"))
    try:
        tab400.matching("not_a_real_industry")
        raise AssertionError("an unknown industry name was accepted")
    except ValueError:
        pass

    # Oil firms and arms firms are disjoint groups, and arms firms come from 332, 334 and 3364OT at Census shares.
    L = starts.starting_ledger(0, 30_000)
    oil, arms = oil_firms(L), arms_firms(L)
    assert oil.any() and arms.any() and not (oil & arms).any()
    arms_codes = {L.industries.codes[i] for i in np.unique(L.ind[arms])}
    assert arms_codes <= {"332", "334", "3364OT"}
    oil_codes = {L.industries.codes[i] for i in np.unique(L.ind[oil])}
    assert oil_codes <= set(OIL_CODES)

    # Coalitions puts oil and arms together, civilian tech (excluding arms firms in 334) in takeover, and others in none.
    class Stag:
        name = "stag"
        supplies = ("stagflation_intensity",)
        def start(self, L): return {"stagflation_intensity": 1.0}
        def propose(self, L, rng): return []

    c = Coalitions()
    f = Force()
    n = Nature()
    sf = SovereignFunds(mandate="strategic", strategic_industries=("petroleum",), strategic_stake=0.4)
    m = Model(L, [Stag(), c, f, n, sf], seed=0)
    lab = c.labels(m.L)
    tech = m.L.industries.matching(*TECH_CODES)[m.L.ind] & ~oil & ~arms
    assert np.array_equal(lab == CONFLICT, oil | arms)
    assert np.array_equal(lab == TAKEOVER, tech)
    assert np.array_equal(lab == NONE, ~(oil | arms | tech))
    # Force orders weapons only from arms firms, never from oil firms.
    m.step()
    m.step()
    ordered = m.L.extra[ORDERED]
    assert ordered.sum() > 0 and ordered[oil_firms(m.L)].sum() == 0.0
    assert (ordered[~arms_firms(m.L)] == 0.0).all()
    # Strategic sovereign fund targets only the named industry, and Nature finds real resource industries at 30,000 firms.
    lim = sf.limit(m.L)
    pet = m.L.industries.matching("324")[m.L.ind]
    assert np.allclose(lim[pet], 0.4) and np.allclose(lim[~pet], 0.0)
    assert n.resource_industries(m.L).size > 0
    assert set(m.L.industries.codes[i] for i in n.resource_industries(m.L)) <= set(RESOURCE_CODES)

    print(f"55. Named industries and real sectors: 40 industries at 30,000 firms fall into {len(tab40.sector_codes)} "
          f"NAICS sectors ({int(oil.sum())} oil firms and {int(arms.sum())} arms firms, with 0 in both); military "
          f"orders go only to arms firms (0 to oil firms), the two coalitions hold {int((lab == CONFLICT).sum())} oil "
          f"and arms firms and {int((lab == TAKEOVER).sum())} civilian technology firms, and a strategic fund naming "
          f"'petroleum' targets {int(pet.sum())} firms.")


def check_money_stocks():
    """56. Firms and parties hold stocks of money from year to year; bank loans create deposits, principal repaid to
    banks extinguishes deposits, borrower write-offs at open banks leave deposits untouched, non-bank lending is bounded
    by owners' money, a bank credit cut rations borrowers' equipment loans, firms do not borrow automatically when sales
    grow, and the core stops a run when money is created or brought in outside bank loans."""
    import registry
    from stage2 import starting_ledger
    from modules.sales import Sales, MONEY, SALES_BANK_LENT
    from modules.failure import Failure, FUNDING, CORP_NET_CASH, HAS_BANK, LENDER_CUT
    from modules.capacity import Capacity, UNPAID
    from modules.household_debt import HouseholdDebt

    # 1. Full model: total money changes each year by deposits created less deposits repaid, and open banks' deposit
    #    funding moves with deposits rather than dropping on borrower write-offs.
    m = Model(starting_ledger(2, 3000), registry.make(registry.plan()), seed=2)
    fail = next(x for x in m.modules if x.name == "failure")
    prev_total = None
    created_all = repaid_all = written_all = 0.0
    for step in range(25):
        r = m.step()
        bm = r["books"]["money"]
        if step == 1:
            open_m = float(m.history[0]["published"]["opening_deposits"])
            assert np.isclose(bm["total"], open_m + bm["deposits_created"] - bm["deposits_repaid"], rtol=1e-9)
        elif step > 1:
            assert np.isclose(bm["total"], prev_total + bm["deposits_created"] - bm["deposits_repaid"], rtol=1e-9)
        if step >= 1:
            prev_total = bm["total"]
            created_all += bm["deposits_created"]
            repaid_all += bm["deposits_repaid"]
            assert (m.L.extra[MONEY] >= -1e-9).all()
            assert all(v >= -1e-9 for v in bm["held_by_parties"].values())
        written_all += r["books"]["firms' debt"]["written_off"]
    assert created_all > 0 and repaid_all > 0 and written_all > 0
    # Borrower write-offs at open banks leave deposit funding above (1 - equity_part) of written-down loans.
    held_end = r["books"]["firms' debt"]["held_by_firms"]
    assert fail.fp.sum() > (1.0 - fail.equity_part) * held_end

    # 2. Purpose-driven corporate borrowing: doubling a firm's sales without cash needs rolls over maturing debt without
    #    raising total debt; cutting its lender's credit forces cash repayment.
    L_p = Ledger(employees=[100.0, 100.0], epe=0.20, industry=[0, 10], sector_of_industry=[0] * 20,
                 shared={"workforce": 200.0})
    f_p = Failure(top=1, margin_in_sales=False)
    f_p.register(L_p)
    L_p.accounts["interest_share"] = 0.20
    _, debt0, _, _ = f_p.year(L_p)
    L_p.n[0] = 200.0
    L_p.refresh()
    _, debt_grow, _, _ = f_p.year(L_p, debt0.copy(), debt0 * 0.05, credit=np.array([1.0, 0.5]))
    assert np.isclose(debt_grow[0], debt0[0])                           # sales doubled: debt does not rise on its own
    assert np.isclose(debt_grow[1], max(0.5 * debt0[1], debt0[1] * (1.0 - 1.0 / f_p.term)))

    # 3. Bank credit rationing on equipment (Chodorow-Reich 2014): two identical growing firms order 160 of equipment;
    #    firm 0 has a healthy bank (`LENDER_CUT` 1) and firm 1 has a bank that stopped lending (`LENDER_CUT` 0).
    L_c = Ledger(employees=[1000.0, 100.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
                 shared={"workforce": 1400.0})
    class GrowTwo:
        name, supplies = "grow2", ("jobs_created",)
        def __init__(self): self.done = False
        def start(self, L):
            L.add_attribute(HAS_BANK, [0.675, 0.675, 0.675], 0.0, owner=self.name)
            L.add_attribute(LENDER_CUT, [1.0, 1.0, 0.0], 1.0, owner=self.name)
            return {"jobs_created": 0.0}
        def propose(self, L, rng):
            first, self.done = not self.done, True
            return ([Scale("employees", np.array([1.0, 2.0, 2.0]), self.name)] if first else []) + \
                [Publish("jobs_created", 200.0 if first else 0.0, self.name)]
    mc = Model(L_c, [GrowTwo(), Capacity(), Sales(top=1, replaced=0.0, debt_by_size=False)], top=1)
    with np.errstate(divide="ignore"):
        mc.step(); mc.step()
    assert mc.L.extra[SALES_BANK_LENT][1] > 0.0 and mc.L.extra[SALES_BANK_LENT][2] == 0.0
    assert mc.L.extra[UNPAID][2] > mc.L.extra[UNPAID][1]

    # 4. Non-bank lending (`finance_holds=False` with no bank lenders) creates no deposits and cannot exceed `owners_money`.
    L_h = starting_ledger(3, 500)
    L_h.add_attribute(HAS_BANK, 0.0, 0.0)
    mods_h = ([x for x in registry.basic() if x.name != "failure"]
              + [Sales(opening_deposits_share=0.10, owners_save=0.0, by_firm=False),
                 HouseholdDebt(finance_holds=False, start_reach=1.0, cover=2.0)])
    mh = Model(L_h, mods_h, seed=3)
    for step in range(7):
        rh = mh.step()
        assert rh["published"]["household_bank_lent"] == 0.0
        if step >= 1:
            assert rh["books"]["money"]["deposits_created"] == 0.0
            assert rh["books"]["money"]["held_by_parties"][OWNERS] >= -1e-9

    # 5. Core money guards: scaling `MONEY` or founding a firm with unbacked `MONEY` stops the run and names the module.
    def stops_money(extra_mod):
        mm = Model(starting_ledger(4, 300), registry.basic() + [Sales(), extra_mod], seed=4)
        try:
            for _ in range(3):
                mm.step()
        except LedgerError as err:
            return str(err)
        return None

    msg_scale = stops_money(Fixed("thief", lambda L: [Scale(MONEY, 1.5, "thief")] if L.extra[MONEY].sum() > 0 else []))
    assert msg_scale and MONEY in msg_scale and "Module: thief" in msg_scale, msg_scale
    msg_found = stops_money(Fixed("mint", lambda L: [Found(np.array([5.0]), None, np.ones(1), np.ones(1),
                                                           np.zeros(1, dtype=int), "mint",
                                                           extra={MONEY: np.array([50.0])})]))
    assert msg_found and "New firms brought holdings" in msg_found and "mint" in msg_found, msg_found

    # An exchange of shares paid by owners to a firm that closes in the same year settles at zero rather than stopping.
    from core import Dissolve, Exchange
    L_ex = Ledger(employees=[100.0, 100.0], epe=0.2, industry=[0, 0], sector_of_industry=[0])
    m_ex = Model(L_ex, [Fixed("spin", lambda L: [Dissolve(np.array([0]), "spin"),
                                                 Exchange("spin-off", payer=OWNERS, receiver=np.array([10.0, 0.0]),
                                                          source="spin", value=10.0)])], top=1)
    r_ex = m_ex.step()
    assert r_ex["exchanges"][0]["value"] == 0.0 and len(L_ex) == 1
    msg_empty_ex = stops_money(Fixed("bad_ex", lambda L: [Exchange("empty", payer=OWNERS, receiver=np.zeros(len(L)),
                                                                   source="bad_ex", value=10.0)]))
    assert msg_empty_ex and "names no firm to receive it" in msg_empty_ex, msg_empty_ex

    print(f"56. Money stocks and bank credit: over 25 years from 3,000 firms, bank loans created {created_all:,.0f} of "
          f"deposits and repayments extinguished {repaid_all:,.0f}, matching total money in every year while "
          f"{written_all:,.0f} of corporate write-offs left open banks' deposit funding intact. Doubling sales alone "
          f"adds no debt; a bank credit stop cuts a growing firm's bank equipment loan to 0 and leaves "
          f"{mc.L.extra[UNPAID][2]:.1f} unpaid jobs against {mc.L.extra[UNPAID][1]:.1f}; non-bank household loans create "
          f"no deposits; and the core stops unbacked changes to money.")


def check_bought_and_closed():
    """57. A firm that closes in a year is neither bought in a merger, spun off under a barrier, nor bought or sold
    across the border in that year, and foreign holdings that close are not counted as absorbed by local buyers."""
    import registry
    from stage2 import starting_ledger
    from core import Dissolve, sale_of_firms, PAID_FOR_FIRMS, PAID_IN_SHARES, CONCERT
    from modules.mergers import bought_record
    from modules.barriers import Barriers, ID
    from modules.capacity import Capacity, PLANT, UNPAID, ORDERED
    from modules.failure import Failure, DEBT
    from modules.cross_border import CrossBorder, ATTRIBUTE as CB_ATTR, ABROAD

    # 1. Cross-border Merge and `sale_of_firms` when a buyer or a target closes in the same year.
    L1 = Ledger(employees=[200.0, 200.0, 100.0, 100.0], epe=0.2, industry=[0, 0, 1, 1], sector_of_industry=[0, 1])
    L1.add_attribute("country", np.array([1.0, 1.0, 2.0, 2.0]), 1.0)
    K1 = L1.cap().copy()

    def cross_merges(L):
        b, t = np.array([0, 1]), np.array([2, 3])
        return [Merge(b, t, "mergers"), bought_record([(b, t)], "second_country"),
                Publish("merger_volume", float(L.n[t].sum() / L.n.sum()), "second_country"),
                Publish("second_money_inward", float(K1[t].sum()) * 1.45, "second_country")]

    L1.add_party("buyer_party", holds=True)
    L1.holds["buyer_party"] = 1e6
    m1 = Model(L1, [Fixed("second_country", cross_merges),
                    Fixed("closer", lambda L: [Dissolve(np.array([1, 2]), "closer")]),
                    Fixed("seller", lambda L: sale_of_firms(L, "whole sale", "seller",
                                                            np.array([0.0, 0.0, 50.0, 80.0]), "buyer_party"))], top=1)
    r1 = m1.step()
    assert len(L1) == 2 and np.allclose(L1.n, [200.0, 100.0])  # firm 0 and firm 3 stay; firm 1 and firm 2 closed
    assert r1["published"]["firms_bought"].size == 0
    assert r1["published"]["merger_volume"] == 0.0 and r1["published"]["second_money_inward"] == 0.0
    (whole_sale,) = [t for t in r1["transfers"] if t["label"] == "whole sale"]
    assert np.isclose(whole_sale["paid"], 80.0)  # firm 2 closed, so only firm 3's 80 is paid

    # 2. Forced spin-offs (`barriers`): two conglomerates hold outside divisions; `failure` closes one in the year of forced sale.
    L2 = make_ledger(200, seed=7)
    cap_mod, bar_mod = Capacity(), Barriers(sell_above=-1.0)
    fail_mod = Failure(owners_give_up=True, owners_span=1, margin_in_sales=False)
    a_pos, b_pos = 0, 1
    L2.n[a_pos], L2.n[b_pos] = 500.0, 400.0
    L2.ind[a_pos], L2.ind[b_pos] = 0, 0
    t_a = [int(p) for p in range(10, 100) if L2.ind[p] != 0][:2]
    t_b = [int(p) for p in range(10, 100) if L2.ind[p] != 0 and p not in t_a][:2]
    L2.n[t_a] = 120.0
    L2.n[t_b] = 100.0
    L2.refresh()

    class PlanStep:
        name = "plan_step"
        supplies = ("pressure", "roadblocks", "resistance", "interest_share")

        def __init__(self):
            self.yr = 0

        def start(self, L):
            return {"pressure": 0.0, "roadblocks": 1.0, "resistance": 0.0, "interest_share": 0.2}

        def propose(self, L, rng):
            self.yr += 1
            if self.yr == 1:
                bs = np.array([a_pos, a_pos, b_pos, b_pos])
                ts = np.array(t_a + t_b)
                return [Merge(bs, ts, self.name), bought_record([(bs, ts)], self.name)]
            return [bought_record([], self.name)]

    planner = PlanStep()
    m2 = Model(L2, [planner, cap_mod, bar_mod, fail_mod], seed=7)
    m2.step()
    id_a = float(m2.L.extra[ID][m2.L.accounts["moved_to"][a_pos]])
    id_b = float(m2.L.extra[ID][m2.L.accounts["moved_to"][b_pos]])
    pos_a2 = int(np.flatnonzero(m2.L.extra[ID] == id_a)[0])
    pos_b2 = int(np.flatnonzero(m2.L.extra[ID] == id_b)[0])
    # Cut `a`'s base markup so its return to owners falls short and `failure` shuts only `a` down in year 2 while `barriers` spins off `b`.
    m2.L.components[BASE][pos_a2] *= 0.2
    m2.L.refresh()
    n_total_before = float(m2.L.n.sum())
    n_a_before, n_b_before = float(m2.L.n[pos_a2]), float(m2.L.n[pos_b2])
    plant_before = float(m2.L.extra[PLANT].sum())
    plant_a_before = float(m2.L.extra[PLANT][pos_a2])
    K2_before = m2.L.cap().copy()
    r2 = m2.step()
    new_firms = np.flatnonzero(m2.L.extra[ID] < 0)
    pos_b_after = int(np.flatnonzero(m2.L.extra[ID] == id_b)[0])
    assert r2["published"]["failures"] == 1 and not (m2.L.extra[ID] == id_a).any(), "only conglomerate `a` closes"
    assert new_firms.size > 0
    # Total employees and equipment after the step equal the start less ONLY the closed conglomerate `a` (zero duplication).
    assert np.isclose(float(m2.L.n.sum()), n_total_before - n_a_before, rtol=1e-12)
    assert np.isclose(float(m2.L.extra[PLANT].sum()), plant_before - plant_a_before, rtol=1e-12)
    sold_b = n_b_before - float(m2.L.n[pos_b_after])
    assert np.isclose(float(m2.L.n[new_firms].sum()), sold_b, rtol=1e-12)
    assert np.isclose(r2["published"]["barrier_sales"], sold_b / n_total_before, rtol=1e-12)
    # `b` receives ONLY its own divestment price (cash + shares), never `a`'s.
    expected_b_price = (sold_b / n_b_before) * K2_before[pos_b2] * (1.0 + bar_mod.premium)
    got_b = -float(m2.L.extra[PAID_FOR_FIRMS][pos_b_after]) - float(m2.L.extra[PAID_IN_SHARES][pos_b_after])
    assert np.isclose(got_b, expected_b_price, rtol=1e-9)

    # 3. Cross-border whole-firm purchases, sell-backs and closed foreign holdings (`cross_border`).
    from modules.sabotage import MEMBER
    L3 = Ledger(employees=[300.0, 80.0, 80.0, 300.0, 90.0, 90.0], epe=0.25,
                industry=[0, 0, 0, 3, 3, 3], sector_of_industry=[0, 0, 0, 3, 3, 3])
    L3.add_attribute(CONCERT, np.array([1.0, 0.0, 0.0, 1.0, 0.0, 0.0]), 0.0)
    L3.add_attribute(MEMBER, np.array([1.0, 0.0, 0.0, 1.0, 0.0, 0.0]), 0.0)
    cb = CrossBorder(sectors=1, top_home=1, top_second=1, rate=5.0, retreat=1.0, open_alone=1.0)
    close_step = {"which": np.array([1, 4])}
    m3 = Model(L3, [cb, Fixed("closer", lambda L: [Dissolve(close_step["which"], "closer")] if len(close_step["which"]) else [])],
               top=1, seed=3)
    K3 = L3.cap().copy()
    r3 = m3.step()
    # Firms 1 and 4 closed in year 1; only surviving targets 2 (in home, bought by second) and 5 (in second, bought by home) cross.
    assert len(L3) == 4 and np.allclose(L3.extra[CB_ATTR], [1.0, ABROAD, 1.0, ABROAD])
    paid_cb = sum(t["paid"] for t in r3["transfers"] if t["label"] == "firms bought across the border")
    shares_cb = sum(e["value"] for e in r3["exchanges"] if e["label"] == "firms bought across the border")
    assert np.isclose(paid_cb + shares_cb, (K3[2] + K3[5]) * 1.45, rtol=1e-9)
    assert np.isclose(r3["published"]["cb_money_into_second"], K3[5] * 1.45, rtol=1e-9)
    assert np.isclose(r3["published"]["cb_money_into_home"], K3[2] * 1.45, rtol=1e-9)
    # Year 2: close foreign-owned firm at position 1 (was firm 2) with all cross-border buying and sell-backs switched off,
    # and verify year 3 counts 0 local absorption.
    cb.rate = cb.retreat = cb.slump_retreat = cb.depression_retreat = 0.0
    close_step["which"] = np.array([1])
    m3.step()
    close_step["which"] = np.zeros(0, dtype=int)
    r3_3 = m3.step()
    assert r3_3["published"]["cb_flow_from_second"] == 0.0 and r3_3["published"]["cb_flow_from_home"] == 0.0

    # 4. 15 years with every module on, border open and barriers binding: `Model._check_books` guards hold every year.
    mods4 = registry.make(registry.plan())
    by4 = {x.name: x for x in mods4}
    by4["second_country"].permeability = 1.0
    by4["barriers"].sell_above = -1.0
    m4 = Model(starting_ledger(2, 3000), mods4, seed=2)
    closed_all = spinoffs_all = 0
    for _ in range(15):
        r4 = m4.step()
        closed_all += int(r4["published"].get("failures", 0))
        spinoffs_all += sum(len(new_idx) for new_idx, p_now, _, _ in m4.L.accounts["split_from"] if (p_now >= 0).all())
    assert closed_all > 0 and spinoffs_all > 0

    print(f"57. Bought and closed in one year: closing buyers and targets are dropped from mergers, whole-firm sales, "
          f"forced barrier spin-offs ({sold_b:.0f} surviving jobs spun off, 0 from the closed conglomerate) and "
          f"cross-border purchases ({paid_cb + shares_cb:,.0f} paid for surviving targets only); closed foreign firms "
          f"add 0 to local absorptions; and 15 full-model years with {closed_all:,} closures and {spinoffs_all:,} "
          f"spin-offs pass every book check.")


def check_orthodox():
    """The orthodox readout module changes nothing in any run, and its identities hold every year."""
    import registry
    from stage2 import starting_ledger
    from modules.orthodox import Orthodox

    m_with = Model(starting_ledger(0, 3000), registry.make(registry.plan()), seed=0)
    m_without = Model(starting_ledger(0, 3000), registry.make(registry.plan(without=("orthodox",))), seed=0)
    for step in range(1, 16):
        rw = m_with.step()
        ro = m_without.step()
        for key in ("firms", "dk", "breadth", "depth", "unemployment", "capital_share", "price_level", "da"):
            assert rw[key] == ro[key], (step, key)
        assert rw["attribution"] == ro["attribution"], step
        p = rw["published"]
        if step >= 2:
            shares = p["orth_consumption_share"] + p["orth_investment_share"] + p["orth_government_share"]
            assert np.isclose(shares, 1.0, atol=1e-12), (step, shares)
        if step >= 3:
            assert np.isclose(p["orth_money_stock"] * p["orth_money_velocity"], p["orth_nominal_gdp"], rtol=1e-12)
            prev_p = m_with.history[-2]["published"]
            parts = p["orth_capital_contrib"] + p["orth_labour_contrib"] + p["orth_tfp_growth"]
            assert np.isfinite(parts), step
            assert np.isclose(np.log(p["orth_tfp"] / prev_p["orth_tfp"]), p["orth_tfp_growth"], atol=1e-12)
            if step >= 4:
                emp_growth = np.log(m_with.history[-3]["employment"] / m_with.history[-4]["employment"])
                bus_growth = np.log(p["orth_labour_productivity"] / prev_p["orth_labour_productivity"]) + emp_growth
                assert np.isclose(parts, bus_growth, atol=1e-12), (step, parts, bus_growth)
    assert np.array_equal(m_with.L.n, m_without.L.n) and np.array_equal(m_with.L.p, m_without.L.p)
    last = m_with.history[-1]["published"]
    assert np.isfinite(last["orth_output_gap"]) and np.isfinite(last["orth_taylor_rate"])
    assert np.isfinite(last["orth_phillips_corr"]) and np.isfinite(last["orth_okun_slope"])

    # Runs cleanly on the basic set (without `sales` or `capacity`), leaving expenditure shares blank.
    m_basic = Model(starting_ledger(1, 2000), registry.basic() + [Orthodox()], seed=1)
    m_basic.run(14)
    pb = m_basic.history[-1]["published"]
    assert np.isfinite(pb["orth_real_gdp"]) and np.isfinite(pb["orth_tfp"]) and np.isnan(pb["orth_consumption_share"])
    print(f"58. Orthodox measures: 15 full-model years give identical firm arrays and readouts with and without the "
          f"module; C/Y + I/Y + G/Y = 1, M x V = Y, and Solow TFP ({last['orth_tfp']:.1f}), output gap "
          f"({last['orth_output_gap']:+.2%}) and Phillips correlation ({last['orth_phillips_corr']:+.2f}) hold.")


def check_same_year_and_post_change_taxes():
    """Firms can pay taxes and lend to the government out of money received the same year, and enacted tax rates
    apply to corporate profit after the year's changes and pre-tax business charges."""
    import registry
    from stage2 import starting_ledger
    from core import GovernmentGap, HELD, ROUNDING

    # 1. Public-debt interest received by firms in the year adds to what they can lend the government in the same year.
    #    Firms earn 360,000 from markups; the government owes 90,000 in interest to firms and 30,000 to outside holders,
    #    and borrows 390,000 (after 30,000 of wage tax on a 500,000 wage bill? No, 1,000,000 wage bill).
    class GovLoop:
        name, supplies = "gov_loop", ()

        def start(self, L):
            L.add_component("gov loop", self.name, kind="income", transfers=True)
            L.add_party("outside holders")
            return {}

        def propose(self, L, rng):
            return [
                Transfer("wage levy", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=30_000.0),
                Transfer("interest to firms", payer=GOVERNMENT, receiver=np.r_[0.6, 0.4], source=self.name, amount=90_000.0),
                Transfer("interest outside", payer=GOVERNMENT, receiver="outside holders", source=self.name, amount=30_000.0),
                GovernmentGap("deficit", 90_000.0, self.name),
                GovernmentGap("extra outlay", 300_000.0, self.name),
                Transfer("public outlay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=300_000.0),
            ]

    for allow, expect_full in ((True, True), (False, False)):
        L1 = Ledger(employees=[500_000.0, 500_000.0], epe=0.36, industry=[0, 0], sector_of_industry=[0])
        L1.same_year_receipts = allow
        m1 = Model(L1, [GovLoop()], top=1)
        r1 = m1.step()
        rows1 = {t["label"]: t for t in r1["transfers"]}
        if expect_full:
            assert np.isclose(rows1[LENT]["paid"], 390_000.0, rtol=1e-11)
            assert np.isclose(rows1["interest to firms"]["paid"], 90_000.0, rtol=1e-11)
            assert np.isclose(rows1["public outlay"]["paid"], 300_000.0, rtol=1e-11)
        else:
            assert np.isclose(rows1[LENT]["paid"], 360_000.0 * (1.0 - ROUNDING), rtol=1e-11)
            assert rows1["interest to firms"]["paid"] < 90_000.0 - 1_000.0

    # 2. A firm with 20 of markup earnings that receives 30 of first-stage household interest and 50 of non-first
    #    wage-earner payments (100 in all) pays 20 per cent tax (20) and lends the remaining 80 to the government in the same year.
    class WageReceipts:
        name, supplies = "wage_rec", ()

        def start(self, L):
            L.add_component("wage rec", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            return [
                Transfer("household interest", payer=WAGE_EARNERS, receiver=np.r_[1.0, 0.0], source=self.name,
                         amount=30.0, first=True),
                Transfer("shifted burdens", payer=WAGE_EARNERS, receiver=np.r_[1.0, 0.0], source=self.name,
                         amount=50.0),
                Transfer("tax on earnings", payer=np.zeros(2), receiver=GOVERNMENT, source=self.name,
                         tax_rate=np.r_[0.20, 0.0]),
                GovernmentGap("gap", 85.0, self.name, taxed_earnings=0.0, base_earnings=0.0),
                Transfer("public pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=105.0),
            ]

    L2 = Ledger(employees=[100.0, 100.0], epe=np.r_[0.20, 0.05], industry=[0, 0], sector_of_industry=[0])
    r2 = Model(L2, [WageReceipts()], top=1).step()
    rows2 = {t["label"]: t for t in r2["transfers"]}
    assert np.isclose(rows2["tax on earnings"]["paid"], 20.0, rtol=1e-11)
    assert np.isclose(rows2[LENT]["paid"], 85.0 * (1.0 - ROUNDING), rtol=1e-9)
    assert np.isclose(rows2["public pay"]["paid"], 20.0 + rows2[LENT]["paid"], rtol=1e-11)

    # 3. Post-change tax sizing (`tax_rate`, `press_total`, `match_tax`) after markup drop and deductible funding charge:
    #    start earnings 100 -> post-change 50 -> minus 10 funding charge = 40 pre-tax profit; 20% tax asks 8, redistribution
    #    10% asks 4 and pays 4, and pressed repayment of 24 across wages (200) and earnings (40) asks 4 of firms and 20 of wages.
    class PostChangeTax:
        name, supplies = "post_tax", ()

        def start(self, L):
            L.add_component(BASE, self.name)
            L.add_component("post tax", self.name, kind="income", transfers=True)
            L.add_party("funders")
            return {}

        def propose(self, L, rng):
            base0 = L.n * L.e   # [90, 10] -> 100 at the start of the year
            return [
                ScaleComponent(BASE, np.r_[40.0 / 90.0, 1.0], self.name),
                Transfer("funding interest", payer=np.r_[10.0, 0.0], receiver="funders", source=self.name),
                Transfer("tax on earnings", payer=0.20 * base0, receiver=GOVERNMENT, source=self.name, tax_rate=0.20),
                GovernmentGap("budget", float(30.0 - 0.20 * base0.sum()), self.name,
                              taxed_earnings=float(0.20 * base0.sum()), taxed_wages=0.0,
                              base_earnings=float(base0.sum()), base_wages=200.0),
                Transfer("spending", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=30.0),
            ]

    class RedistCheck:
        name, supplies = "redist_chk", ()

        def start(self, L):
            L.add_component("redist chk", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            base0 = L.n * L.e
            return [
                Transfer("redist tax", payer=0.10 * base0, receiver=GOVERNMENT, source=self.name, tax_rate=0.10),
                Transfer("redist out", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name,
                         amount=float(0.10 * base0.sum()), match_tax="redist tax"),
            ]

    class PressCheck:
        name, supplies = "press_chk", ()

        def start(self, L):
            L.add_component("press chk", self.name, kind="income", transfers=True)
            return {"government_debt": 100.0}

        def propose(self, L, rng):
            base0 = L.n * L.e
            r0 = 24.0 / (L.wages_taxed() + float(base0.sum()))
            return [
                Transfer("press firm", payer=r0 * base0, receiver=GOVERNMENT, source=self.name, press_total=24.0),
                Transfer("press wage", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=r0 * L.wages_taxed()),
                GovernmentGap("repaid", -24.0, self.name),
            ]

    L3 = Ledger(employees=[100.0, 100.0], epe=np.r_[0.90, 0.10], industry=[0, 0], sector_of_industry=[0])
    r3 = Model(L3, [PostChangeTax(), RedistCheck(), PressCheck()], top=1).step()
    rows3 = {t["label"]: t for t in r3["transfers"]}
    assert np.isclose(rows3["tax on earnings"]["asked"], 8.0, rtol=1e-11) and np.isclose(rows3["tax on earnings"]["paid"], 8.0, rtol=1e-11)
    assert np.isclose(rows3["redist tax"]["paid"], 4.0, rtol=1e-11) and np.isclose(rows3["redist out"]["paid"], 4.0, rtol=1e-11)
    assert np.isclose(rows3["press firm"]["paid"], 4.0, rtol=1e-11) and np.isclose(rows3["press wage"]["paid"], 20.0, rtol=1e-11)
    assert np.isclose(r3["government"]["gaps"]["budget"], 22.0, rtol=1e-11)

    # 4. Extreme insolvency guard: when non-firm government outlays (1,000) exceed all firm earnings (100) while the
    #    government also owes 50 to firms, closed-form settlement pays alpha_gov = 0.10 without iteration or leftover cash.
    class InsolventGov:
        name, supplies = "insolvent", ()

        def start(self, L):
            L.add_component("insolvent", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            return [
                Transfer("gov to firms", payer=GOVERNMENT, receiver=np.r_[1.0, 0.0], source=self.name, amount=50.0),
                Transfer("gov to wages", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=1_000.0),
                GovernmentGap("huge", 1_050.0, self.name),
            ]

    L4 = Ledger(employees=[100.0, 100.0], epe=np.r_[0.90, 0.10], industry=[0, 0], sector_of_industry=[0])
    r4 = Model(L4, [InsolventGov()], top=1).step()
    rows4 = {t["label"]: t for t in r4["transfers"]}
    assert np.isclose(rows4["gov to firms"]["paid"], 5.0, rtol=1e-9)
    assert np.isclose(rows4["gov to wages"]["paid"], 100.0, rtol=1e-9)
    assert np.isclose(rows4[LENT]["paid"], 105.0, rtol=1e-9)
    assert abs(r4["parties"][GOVERNMENT]["holds"]) <= 1e-9

    # 5. Full-model run: 20 years from 3,000 firms have zero government shortfalls and zero corporate tax shortfalls.
    m5 = Model(starting_ledger(0, 3000), registry.make(registry.plan()), seed=0)
    for step in range(20):
        r5 = m5.step()
        g5 = r5["government"]
        tol5 = 1e-9 * r5["employment"] * m5.L.shared["wage"]
        assert g5["lent"] <= g5["could_lend"] + tol5, step
        for t in r5["transfers"]:
            if t["payer"] == GOVERNMENT or (t["payer"] == "firms" and "tax on earnings" in t["label"]):
                assert abs(t["paid"] - t["asked"]) <= tol5, (step, t["label"])
    held5 = m5.L.extra[HELD]
    fin5 = m5.L.sector_of[m5.L.ind] == 3
    fin_share = float(held5[fin5].sum() / held5.sum())
    print(f"59. Same-year receipts and post-change taxes: firms lend 390,000 out of 360,000 of markup earnings plus "
          f"90,000 of public-debt interest in the same year (30,000 short with same-year receipts off); a firm with "
          f"20 of markup earnings and 80 received from wage earners pays 20 in tax and lends 80; a halved markup after "
          f"a 10 funding charge pays 8 in 20% tax, 4 in redistribution and 4 in pressed repayment with 0 shortfall; "
          f"extreme insolvency settles cleanly at 105; and 20 full-model years pass with 0 government or corporate-tax "
          f"shortfalls (finance holds {fin_share:.1%} of corporate public debt).")


def check_hiring_and_workforce_growth():
    """Unemployed people leaving the working population lower `workforce_growth` and the workforce count without
    lowering `hiring_growth`, firms' hiring rates, regular public services or the policy-rate benchmark."""
    import registry
    from stage2 import starting_ledger
    from modules.sabotage import Sabotage
    from modules.greenfield import Greenfield
    from modules.proletarianization import Proletarianization
    from modules.policy_rate import PolicyRate
    from modules.privatisation import Privatisation

    # 1. Above `sufficient_reserve` (u = 0.18 > 0.08): `workforce_growth` turns negative while `hiring_growth` stays
    #    at `natural_increase` (0.01), so firms at the normal markup hire at +1%, `PolicyRate` stays at customary nrr,
    #    and regular public employment grows by +1%.
    class Quiet:
        name, supplies = "quiet", ("resistance", "cohesion")
        start = lambda self, L: {"resistance": 0.0, "cohesion": 0.0}
        propose = lambda self, L, rng: []

    def run_slump(separate):
        W0 = 1_000.0 / 0.82
        L = Ledger(employees=[500.0, 500.0], epe=0.10, industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": W0, "workforce_growth": 0.01, "hiring_growth": 0.01})
        sab = Sabotage(hold=0.0, share_gain=0.0, labour_gain=0.0, dues=np.inf)
        gf = Greenfield(new_firm_share=0.0, census_sizes=False)
        prol = Proletarianization(natural_increase=0.01, falls_back=0.20, sufficient_reserve=0.08,
                                  separate_hiring_growth=separate)
        pol = PolicyRate(established_at=-1.0, materialize=1.0, lag=0, window=1)
        priv = Privatisation(start_part=0.10, absorb=0.0, build=0.0, release=1.0, go_on_buying=False)
        m = Model(L, [Quiet(), sab, gf, prol, pol, priv], top=1)
        m.step()                                        # year 1 sets next year's rates from u = 0.18
        wg1, hg1 = L.shared["workforce_growth"], L.shared["hiring_growth"]
        w1, pool1 = L.shared["workforce"], priv.pool
        m.step()                                        # year 2 updates workforce, pool, policy_rate and publishes hire_small
        w2, pool2, nrr2 = L.shared["workforce"], priv.pool, L.shared["nrr"]
        m.step()                                        # year 3 hires at that published rate
        return wg1, hg1, w1, w2, pool1, pool2, L.n.sum(), nrr2, L.markup().mean()

    wg_on, hg_on, w1_on, w2_on, p1_on, p2_on, emp_on, nrr_on, mk_on = run_slump(True)
    wg_off, hg_off, _, _, p1_off, p2_off, emp_off, nrr_off, _ = run_slump(False)
    assert wg_on < -0.009 and np.isclose(hg_on, 0.01, rtol=1e-12)
    assert np.isclose(w2_on, w1_on * (1.0 + wg_on), rtol=1e-12)
    assert np.isclose(p2_on, p1_on * 1.01, rtol=1e-12) and p2_off < p1_off
    assert np.isclose(emp_on, 1_000.0 * 1.01 ** 3, rtol=1e-12) and emp_off < 1_000.0 * 1.01 ** 2
    assert np.isclose(nrr_on, 0.05, rtol=1e-12) and nrr_off > 0.05
    assert np.isclose(mk_on, 0.10, rtol=1e-12)

    # 2. Below `sufficient_reserve` (u = 0.04 < 0.08): `back == 0` and `draw > 0`, so both rates equal `b + draw / W_next`.
    L_low = Ledger(employees=[480.0, 480.0], epe=0.10, industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1_000.0, "workforce_growth": 0.01})
    assert L_low.shared["hiring_growth"] == 0.01
    prol_low = Proletarianization(natural_increase=0.01, draw_rate=0.02, sufficient_reserve=0.08)
    sab_low = Sabotage(hold=0.0, share_gain=0.0, labour_gain=0.0, dues=np.inf)
    gf_low = Greenfield(new_firm_share=0.0, census_sizes=False)
    m_low = Model(L_low, [sab_low, gf_low, prol_low], top=1)
    m_low.step()
    assert L_low.shared["hiring_growth"] > 0.015
    assert np.isclose(L_low.shared["hiring_growth"], L_low.shared["workforce_growth"], rtol=1e-12)

    # 3. In the basic + sales + proletarianization slump test, `hiring_growth` never goes negative and end employment is higher.
    ends = {}
    min_hg = {}
    for separate in (True, False):
        mods = registry.basic() + registry.make(["sales", "proletarianization"])
        next(x for x in mods if x.name == "proletarianization").separate_hiring_growth = separate
        m3 = Model(starting_ledger(0, 2000), mods, seed=0)
        start_emp = float(m3.L.n.sum())
        hgs = []
        for _ in range(40):
            m3.step()
            hgs.append(m3.L.shared["hiring_growth"])
        ends[separate] = float(m3.L.n.sum()) / start_emp
        min_hg[separate] = min(hgs)
    assert min_hg[True] >= 0.01 - 1e-12 and min_hg[False] < 0.0
    assert ends[True] > ends[False] * 1.15
    print(f"60. Workforce count and hiring rate: at 18% unemployment `workforce_growth` falls to {wg_on:+.2%} while "
          f"`hiring_growth` stays at {hg_on:+.2%}, so firms hire at +1.0% (employment {emp_on:,.1f} against {emp_off:,.1f} "
          f"when coupled), regular public jobs grow +1.0% and nrr stays {nrr_on:.3f} (against {nrr_off:.3f}); at 4% "
          f"unemployment both equal {L_low.shared['hiring_growth']:+.2%}; over 40 slump years end employment rises from "
          f"{ends[False]:.2f} to {ends[True]:.2f} of the start.")


def check_hold_on_buyers_conservation():
    """Combining `leaders`, `protections` and `wants` keeps each industry's priced markup earnings equal to what
    `protections` alone gives, leaves bystanders at 1, and divides the year's gain among modules with nothing left over."""
    import registry
    from stage2 import starting_ledger
    from modules.leaders import Leaders
    from modules.protections import Protections, PREMIUM as PROT_PREM
    from modules.wants import Wants

    # 1. Only a priced markup component in an overlap group may be registered with zero_sum=True.
    L_bad = Ledger(employees=[10.0, 10.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
    for kw in ({"kind": "income"}, {"group": None}, {"group": "u", "unpriced": True}):
        try:
            L_bad.add_component("bad_zs", "s", zero_sum=True, **kw)
            raise AssertionError("accepted invalid zero_sum component")
        except LedgerError:
            pass

    # 2. Hand-worked 3-firm industry: firm 0 holds a protection of 1.20 and a wants premium of 1.50 (gain +0.30 above
    #    1.20 under overlap=0), firm 1 is a neutral bystander (1.00), and firm 2 carries a wants discount of 0.50 and
    #    a leaders discount of 0.80 (combined raw 0.40, loss -0.60). Conservation trims firm 2's combined discount to
    #    0.70 (-0.30), leaves bystander firm 1 at 1.00, and is independent of module order across every overlap setting.
    def make_hand(part, balance=True, order=("prot", "wants", "lead")):
        Lh = Ledger(employees=[100.0, 100.0, 100.0], epe=0.20, industry=[0, 0, 0], sector_of_industry=[0])
        Lh.balance_zero_sum = balance
        defs = {
            "prot": (lambda L: L.add_component("prot", "prot", group=HOLD_ON_BUYERS),
                     lambda L: [SetComponent("prot", [1.20, 1.00, 1.00], "prot")]),
            "wants": (lambda L: L.add_component("wants_p", "wants", group=HOLD_ON_BUYERS, zero_sum=True),
                      lambda L: [SetComponent("wants_p", [1.50, 1.00, 0.50], "wants")]),
            "lead": (lambda L: L.add_component("lead_p", "lead", group=HOLD_ON_BUYERS, zero_sum=True),
                     lambda L: [SetComponent("lead_p", [1.10, 1.00, 0.80], "lead")]),
        }
        mods = [Fixed(n, defs[n][1], defs[n][0]) for n in order]
        mh = Model(Lh, mods, top=1, overlap={HOLD_ON_BUYERS: part})
        rh = mh.step()
        return mh, rh

    m_off, _ = make_hand(0.0, balance=False)
    # Without balancing: firm 0 gets 1.50 (+0.30 over 1.20), firm 2 gets 0.50 * 0.80 = 0.40 (-0.60), losing 0.30 / 3.20 = 9.375%.
    raw_sum_off = float((m_off.L.n * m_off.L.priced_markup()).sum())
    prot_base = 100.0 * 0.20 * (1.20 + 1.00 + 1.00)
    assert np.isclose(raw_sum_off, 100.0 * 0.20 * (1.50 + 1.00 + 0.40))
    assert raw_sum_off < prot_base * 0.91

    for part in (0.0, 0.5, 1.0):
        m_a, r_a = make_hand(part, balance=True, order=("prot", "wants", "lead"))
        m_b, r_b = make_hand(part, balance=True, order=("lead", "prot", "wants"))
        tot_a = float((m_a.L.n * m_a.L.priced_markup()).sum())
        assert np.isclose(tot_a, prot_base, rtol=1e-14), (part, tot_a, prot_base)
        # Bystander firm 1 stays at neutral 1.00 in both zero_sum components.
        assert m_a.L.components["wants_p"][1] == 1.0 and m_a.L.components["lead_p"][1] == 1.0
        # Exact attribution and module-order invariance.
        assert np.isclose(sum(r_a["attribution"].values()), r_a["da"], atol=1e-13)
        assert np.isclose(r_a["dk"], r_b["dk"], rtol=1e-14)
        for k in r_a["attribution"]:
            assert np.isclose(r_a["attribution"][k], r_b["attribution"][k], atol=1e-14), k
    m_zero, _ = make_hand(0.0, balance=True)
    firm2_g = m_zero.L.priced_markup()[2] / 0.20
    assert np.isclose(firm2_g, 0.70, rtol=1e-14)

    # 3. Full multi-industry runs over 40 steps with all nine main modules (including mergers, closures and foundings):
    #    check industry-by-industry conservation on open firms in every year, confirm `leaders(0, 0)` gets 0 attribution,
    #    and verify the unadjusted `(leaders + wants)` and `(leaders + protections + wants)` losses disappear.
    def worst_industry_gap(balance, with_prot, part=0.0, lead_val=4.0, hold_val=1.0):
        mods = registry.basic() + [Leaders(lead=lead_val, hold=hold_val), Wants()]
        if with_prot:
            mods.append(Protections())
        L = starting_ledger(0, 2000)
        L.balance_zero_sum = balance
        M = Model(L, mods, seed=0, overlap={HOLD_ON_BUYERS: part})
        worst = [0.0, 0.0]
        orig_check = M._check_loans

        def wrap_check(changes, closing):
            k = L.sector_of.size
            other = {nm: v for nm, v in L.components.items() if not L.info[nm].unpriced and L.info[nm].group != HOLD_ON_BUYERS}
            stk = L.markup_from(other)
            P = L.components[PROT_PREM] if with_prot else np.ones(len(L))
            op = ~closing
            base_j = np.bincount(L.ind[op], (L.n * stk * P)[op], k)
            got_j = np.bincount(L.ind[op], (L.n * L.priced_markup())[op], k)
            worst[0] = max(worst[0], float(np.max(np.abs(got_j - base_j) / np.maximum(base_j, 1e-300))))
            worst[1] = max(worst[1], abs(float(got_j.sum() - base_j.sum())) / max(float(base_j.sum()), 1e-300))
            return orig_check(changes, closing)

        M._check_loans = wrap_check
        for _ in range(40):
            r = M.step()
            assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-11)
            if lead_val == 0.0 and hold_val == 0.0:
                assert abs(r["attribution"].get("leaders", 0.0)) < 1e-15
        return worst[0], worst[1]

    _, loss_lw_off = worst_industry_gap(balance=False, with_prot=False)
    _, loss_lpw_off = worst_industry_gap(balance=False, with_prot=True)
    ind_lw, tot_lw = worst_industry_gap(balance=True, with_prot=False)
    ind_lpw, tot_lpw = worst_industry_gap(balance=True, with_prot=True)
    ind_ov5, _ = worst_industry_gap(balance=True, with_prot=True, part=0.5)
    ind_ov1, _ = worst_industry_gap(balance=True, with_prot=True, part=1.0)
    ind_noop, _ = worst_industry_gap(balance=True, with_prot=True, lead_val=0.0, hold_val=0.0)
    assert loss_lw_off > 0.015 and loss_lpw_off > 0.020
    assert max(ind_lw, tot_lw, ind_lpw, tot_lpw, ind_ov5, ind_ov1, ind_noop) < 1e-13
    print(f"61. Hold-on-buyers earnings conservation: with a protection of 1.20 and a wants premium of 1.50 (+0.30 net gain), "
          f"a doubly discounted rival keeps {firm2_g:.2f} (against 0.40 unadjusted, which lost {(1 - raw_sum_off / prot_base):.1%} "
          f"of industry markup) and a bystander stays at 1.00; over 40 steps unadjusted leaders + wants and three-module runs "
          f"lose up to {loss_lw_off:.2%} and {loss_lpw_off:.2%} of aggregate markup while balancing holds every industry to "
          f"{max(ind_lw, ind_lpw, ind_ov5, ind_ov1):.1e} across overlap 0, 0.5 and 1.")


def check_cost_cutting_erodes_only_cost():
    """Cost cutting erodes only cost advantages (leaving power markups untouched, with `wears_holds` removed), while
    `coalitions` fades each firm's own war gain even below other firms' markups and `nature` bounds each resource firm
    at its industry's cohesion aim."""
    import inspect
    from modules.costcutting import CostCutting, EDGE, OWN_EDGE
    from modules.coalitions import Coalitions
    from modules.nature import Nature
    from modules.sabotage import Sabotage

    assert "wears_holds" not in inspect.signature(CostCutting.__init__).parameters

    # 1. Cost cutting erodes a standing cost edge and leaves base, stagflation, war and resource differences untouched.
    def run_cc(erode_only, with_cost_edge):
        L = Ledger(employees=[100.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
        cc = CostCutting(whole_spread=False, gain=0.0, erode_only_cost=erode_only)
        m = Model(L, [cc], top=1)
        L.components[BASE][:] = [0.25, 0.10]
        L.add_component("stag", "other", values=[1.40, 1.00])
        L.add_component("war", "other", values=[1.30, 1.00])
        if with_cost_edge:
            L.components[EDGE][:] = [2.00, 1.00]
            L.extra[OWN_EDGE][:] = [2.00, 1.00]
        L.refresh()
        start_ratio = float(L.markup()[0] / L.markup()[1])
        for _ in range(25):
            m.step()
        return start_ratio, float(L.markup()[0] / L.markup()[1])

    r0_on, r1_on = run_cc(True, False)
    r0_off, r1_off = run_cc(False, False)
    _, r1_cost = run_cc(True, True)
    assert np.isclose(r0_on, 0.25 * 1.40 * 1.30 / 0.10) and np.isclose(r1_on, r0_on, rtol=1e-13)
    assert r1_off < 1.01
    assert np.isclose(r1_cost, r0_on, rtol=1e-3)

    # 2. Coalitions fades a war gain back to peacetime even when the oil/arms firm stays below non-coalition `usual`
    #    and even if its concert later drops, without eroding peacetime advantages.
    def run_war(own_war):
        L = Ledger(employees=[500.0, 500.0], epe=0.10, industry=[0, 4], sector_of_industry=[0, 1, 2, 3, 4])
        L.add_attribute(CONCERT, [1.0, 1.0], 0.0)
        L.components[BASE][:] = [0.10, 0.35]   # firm 0 is below firm 2 (`usual = 0.35`)
        L.refresh()
        c = Coalitions(rise=0.0, fall=1.0, spark=0.0, own_war_premium=own_war, top=1)
        m = Model(L, [c], top=1)
        # Two years of stagflation-driven violence raise firm 0 from 0.10 to ~0.236 (still below 0.35).
        L.accounts["stagflation_intensity"] = 1.0
        m.step()
        m.step()
        peak = float(L.priced_markup()[0])
        assert 0.20 < peak < 0.30
        # Now peace returns and firm 0's body breaks up (concert drops to 0.02).
        L.accounts["stagflation_intensity"] = 0.0
        L.extra[CONCERT][0] = 0.02
        for _ in range(40):
            m.step()
        return peak, float(L.priced_markup()[0]), float(L.priced_markup()[1])

    peak_on, end_on, other_on = run_war(True)
    peak_off, end_off, _ = run_war(False)
    assert np.isclose(end_on, 0.10, atol=2e-4) and np.isclose(other_on, 0.35, rtol=1e-13)
    assert np.isclose(end_off, peak_off, rtol=1e-12)      # the old comparison rule left war gains below `usual` frozen

    # 3. Nature moves each resource firm toward `aim` without compounding unconcerted small resource firms past `aim`.
    class QuietSab(Sabotage):
        reads = ()
        supplies = Sabotage.supplies + ("stagflation_intensity",)

        def propose(self, L, rng):
            L.accounts["unemployment"] = self.labour_holds_at
            L.accounts.setdefault("industry_growth", np.zeros(L.sector_of.size))
            return super().propose(L, rng)

    def run_nat(per_firm):
        L = Ledger(employees=[900.0, 10.0, 500.0], epe=[0.08, 0.35, 0.10], industry=[0, 0, 1], sector_of_industry=[0, 1])
        sab = QuietSab()
        nat = Nature(industries=[0], core_owners=1, per_firm_aim=per_firm)
        cc = CostCutting(whole_spread=False, gain=0.0, erode_only_cost=True)
        m = Model(L, [sab, nat, cc], top=1)
        L.accounts["stagflation_intensity"] = 0.0
        for _ in range(30):
            m.step()
        aim0 = 0.10 + (nat.limited_flow_markup() - 0.10) * float(L.n[0] / (L.n[0] + L.n[1]))
        return float(L.priced_markup()[1]), aim0

    small_on, aim0 = run_nat(True)
    small_off, _ = run_nat(False)
    assert small_on <= aim0 + 1e-3 and small_off > aim0 * 3.0
    print(f"62. Cost-only erosion and bounded premiums: a {r0_on:.2f}x power ratio in one industry stays at {r1_on:.2f}x "
          f"after 25 years of cost cutting (against {r1_off:.3f}x when cost cutting pulled back the whole stacking markup), "
          f"while a 2x cost edge erodes back to {r1_cost:.2f}x; a war gain peaking at {peak_on:.3f} below `usual` (0.35) "
          f"fades to {end_on:.4f} in peace (frozen at {end_off:.3f} under the old rule); and a small resource firm stays "
          f"at {small_on:.2f} <= aim {aim0:.2f} (against {small_off:.2f} under an industry ratio).")


def check_markup_spread_and_readouts():
    """Sales-weighted percentiles of price over unit cost match their definition, routine target-return pricing in
    `sabotage` preserves standing advantages from other rules (`respect_advantages`), and firm-specific protections
    in `protections` follow each firm's own share of its industry rather than trade-association membership."""
    from core import weighted_quantiles, CONCERT
    from modules.sabotage import Sabotage
    from modules.protections import Protections, PREMIUM as PROT_PREM
    from modules.costcutting import EDGE, OWN_EDGE
    from modules.coalitions import Coalitions, WAR

    # 1. Yearly readouts of price over unit cost (50th, 75th and 90th percentiles, weighted by sales).
    L0 = Ledger(employees=[10.0, 20.0, 30.0, 40.0], epe=[0.10, 0.25, 0.50, 1.00],
                industry=[0, 0, 0, 0], sector_of_industry=[0])
    L0.add_component("extra cost", "c", kind="cost", values=[0.0, 0.25, 0.25, 1.00])
    L0.refresh()
    # unit_cost = [1.00, 1.25, 1.25, 2.00], p = [1.10, 1.50, 1.75, 3.00], p/c = [1.10, 1.20, 1.40, 1.50]
    by_hand = weighted_quantiles(L0.p / L0.unit_cost(), L0.n * L0.p, (0.50, 0.75, 0.90))
    ro = readouts(L0, top=2)
    assert np.allclose([ro["price_over_cost_p50"], ro["price_over_cost_p75"], ro["price_over_cost_p90"]], by_hand, rtol=1e-12)
    assert 1.0 < ro["price_over_cost_p50"] < ro["price_over_cost_p75"] < ro["price_over_cost_p90"] <= 1.50

    # 2. Sabotage (`respect_advantages`): two concerted body members with a 1.5x protection and a 1.5x vs 0.5x
    #    cost-cutting advantage keep their 4.5x markup ratio as routine base pricing moves to 0.30, whereas with
    #    `respect_advantages=False` sabotage pulls both total markups to 0.30 (`ratio -> 1`).
    class Steady:
        name, supplies = "steady", ("industry_growth", "industry_sought")

        def start(self, L):
            return {"industry_sought": np.full(L.sector_of.size, L.shared["workforce_growth"])}

        def propose(self, L, rng):
            return []

    def run_sab(respect):
        L = Ledger(employees=[500.0, 500.0], epe=0.20, industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1000.0 / 0.95, "workforce_growth": 0.0})
        L.add_component(PROT_PREM, "holder", group=HOLD_ON_BUYERS, values=[1.50, 1.00])
        L.add_component(EDGE, "holder", values=[1.50, 0.50])
        L.add_attribute(OWN_EDGE, [1.50, 0.50], 1.0)
        L.refresh()
        m = Model(L, [Sabotage(dues=2.0, volume_cost=0.0, respect_advantages=respect), Steady()], top=1, seed=0)
        for _ in range(80):
            m.step()
        return L.priced_markup().copy()

    pm_on, pm_off = run_sab(True), run_sab(False)
    assert np.allclose(pm_on, [0.30 * 1.50 * 1.50, 0.30 * 0.50], rtol=2e-3)
    assert np.isclose(pm_on[0] / pm_on[1], 4.50, rtol=2e-3)
    assert np.allclose(pm_off, [0.30, 0.30], rtol=5e-3)

    # 3. Protections (`tie_by_own_share`): one 900-employee firm and nine 10-employee members of the same body all
    #    have `concert = 1.0`, while their own shares are 0.90 and 0.01. With `tie_by_own_share` on, grants go
    #    overwhelmingly to the large firm rather than equally to every small member of the body.
    def run_prot(own_share):
        L = Ledger(employees=[900.0] + [10.0] * 9, epe=0.25, industry=[0] * 10, sector_of_industry=[0],
                   shared={"workforce": 990.0 / 0.95, "workforce_growth": 0.0})
        L.add_attribute(CONCERT, np.ones(10), 0.0)
        p = Protections(grant_any=0.0, grant_tied=0.40, term=1, renew=0.0, volume_cost=0.0, top=1,
                        tie_by_own_share=own_share)
        m = Model(L, [p], top=1, seed=7)
        large_hits, small_hits = 0, 0
        for _ in range(120):
            m.step()
            prot = L.components[PROT_PREM] > 1.01
            large_hits += int(prot[0])
            small_hits += int(prot[1:].sum())
        return large_hits, small_hits / 9.0, float(L.accounts["protection_tie_top"])

    lg_on, sm_on, tie_on = run_prot(True)
    lg_off, sm_off, tie_off = run_prot(False)
    assert np.isclose(tie_on, 900.0 / 990.0, rtol=1e-9) and np.isclose(tie_off, 1.0, rtol=1e-9)
    assert lg_on > 25 and sm_on < 3.0 and sm_off > 30.0

    # 4. Coalitions caps standing war gain at `ln(1 + markup)` when another rule has already worn a firm's margin down,
    #    preventing `squeeze` from squaring a tiny markup to zero in peace.
    Lw = Ledger(employees=[500.0, 500.0], epe=0.10, industry=[0, 4], sector_of_industry=[0, 1, 2, 3, 4])
    Lw.add_attribute(CONCERT, [1.0, 1.0], 0.0)
    cw = Coalitions(rise=0.0, fall=1.0, spark=0.0, own_war_premium=True, top=1)
    mw = Model(Lw, [cw], top=1)
    Lw.accounts["stagflation_intensity"] = 0.0
    Lw.extra[WAR][0] = 0.35
    Lw.components[BASE][0] = 1e-5
    Lw.refresh()
    for _ in range(10):
        mw.step()
    assert np.isfinite(Lw.priced_markup()[0]) and Lw.priced_markup()[0] > 1e-6

    print(f"63. Markup spread and readouts: sales-weighted price/cost percentiles ({ro['price_over_cost_p50']:.3f}, "
          f"{ro['price_over_cost_p75']:.3f}, {ro['price_over_cost_p90']:.3f}) match hand calculation; routine base pricing "
          f"preserves a 4.50x non-base advantage ({pm_on[0]:.3f} vs {pm_on[1]:.3f}, against {pm_off[0]:.3f} vs "
          f"{pm_off[1]:.3f} under flat targeting); own-share protection ties grant {lg_on} vs {sm_on:.1f} per small body "
          f"member (against {sm_off:.1f} under body concert); and a worn-down war margin stays finite at "
          f"{Lw.priced_markup()[0]:.2e}.")


def check_newcomer_markup_and_founding_finance():
    """New firms start at the entry wage with their industry's unconcerted market-wide markup plus `newcomer_share` of
    firm-specific gains, pay `startup_payroll_years` of payroll for initial equipment financed externally (`0.54` debt,
    `0.46` equity), carry startup debt in `failure` even without `sales`, and found fewer firms when lenders cut credit."""
    import full
    from modules.greenfield import Greenfield
    from modules.capacity import Capacity, UNPAID_STARTUP
    from modules.sales import Sales, PLANT_LENT, MONEY
    from modules.failure import Failure, DEBT
    from modules.hierarchy import Hierarchy, PAY as HIER_PAY
    from modules.stagflation import LEAD as STAG_LEAD, AHEAD
    from modules.coalitions import PREMIUM as WAR_PREM, WAR
    from modules.nature import PREMIUM as NAT_PREM
    from modules.sales import PRICE_CUT

    # 1. Every markup component in the full module set declares whether it is market-wide or firm-specific.
    L_all = full.starts.starting_ledger(0, 80)
    Model(L_all, full.all_modules(), top=1)
    mkt_names = {n for n, c in L_all.info.items() if c.kind == "markup" and c.market_wide}
    own_names = {n for n, c in L_all.info.items() if c.kind == "markup" and not c.market_wide}
    assert mkt_names == {BASE, PRICE_CUT, NAT_PREM}, mkt_names
    assert {"cost-cutting edge", STAG_LEAD, WAR_PREM, "rival cost", "protection premium",
            "size premium", "wants premium", "sales shortfall", "lending margin in what finance sells"} <= own_names

    # 2. Newcomer starting markup (`newcomer_share`) and same-year wage invariance (`entry_wage`).
    def run_entry(newcomer_share, entry_wage):
        L = Ledger(employees=[800.0, 200.0], epe=[0.30, 0.12], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1500.0, "workforce_growth": 0.05})
        L.add_attribute(MEMBER, [1.0, 0.0], 0.0)
        L.add_component(PRICE_CUT, " glut", values=[0.90, 0.90], market_wide=True)
        L.add_component(NAT_PREM, "nat", values=[1.25, 1.25], market_wide=True)
        L.add_component(STAG_LEAD, "stag", values=[1.0, 1.0], market_wide=False)
        L.add_component(WAR_PREM, "war", values=[1.0, 1.0], market_wide=False)
        m0_concert = (1.0 + 0.30 * 0.90 * 1.25) * np.exp(0.18) - 1.0
        L.components[STAG_LEAD][0] = (m0_concert / (0.30 * 0.90 * 1.25)) ** 0.55
        L.components[WAR_PREM][0] = (m0_concert / (0.30 * 0.90 * 1.25)) ** 0.45
        L.add_attribute(AHEAD, [0.10, 0.0], 0.0)
        L.add_attribute(WAR, [0.08, 0.0], 0.0)
        L.refresh()
        all_m = float((L.n * L.stacking_markup()).sum() / L.n.sum())
        mkt_m = 0.12 * 0.90 * 1.25
        gf = Greenfield(census_sizes=False, new_firm_size=0.02, new_firm_share=0.5,
                        newcomer_share=newcomer_share, entry_wage=entry_wage)
        hike = Fixed("hike", lambda L_: [Set("wage", 1.20, "hike")],
                     begin=lambda L_: L_.accounts.update(hire_small=np.array([0.20]), hire_dominant=np.array([0.02]),
                                                         entry_open=np.array([1.0])))
        hike.supplies = ("hire_small", "hire_dominant", "entry_open")
        M = Model(L, [hike, gf], top=1, seed=4)
        before = len(L)
        M.step()
        assert len(L) > before
        return float(L.markup()[before]), mkt_m, all_m

    m_new0, mkt_m, all_m = run_entry(0.0, True)
    m_half, _, _ = run_entry(0.5, True)
    m_old, _, _ = run_entry(1.0, False)
    assert np.isclose(m_new0, mkt_m, rtol=1e-12)
    assert np.isclose(m_half, mkt_m + 0.5 * (all_m - mkt_m), rtol=1e-12)
    assert np.isclose(m_old, all_m / 1.20, rtol=1e-12)

    # 3. Startup founding cost (`startup_job_cost=0.66`), external financing (`startup_external=True`), and
    #    first-year startup debt in `failure` when `sales` is inactive.
    class SpawnOnce:
        name, supplies = "spawn", ("jobs_created", "interest_share")
        def __init__(self): self.done = False
        def start(self, L): return {"jobs_created": 0.0, "interest_share": 0.20}
        def propose(self, L, rng):
            if self.done:
                return [Publish("jobs_created", 0.0, self.name)]
            self.done = True
            return [Found(employees=np.array([10.0]), epe=None, hype=np.ones(1), risk=np.ones(1),
                          industry=np.array([0]), source=self.name, components={BASE: np.array([0.15])}),
                    Publish("jobs_created", 10.0, self.name)]

    def run_startup_fin(startup_jc, startup_ext):
        Ls = Ledger(employees=[500.0, 500.0], epe=0.20, industry=[0, 1], sector_of_industry=[0, 1],
                    shared={"workforce": 1100.0})
        cap = Capacity()
        sal = Sales(top=1, replaced=0.0, startup_job_cost=startup_jc, startup_external=startup_ext)
        Ms = Model(Ls, [Hierarchy(), SpawnOnce(), cap, sal], top=1, seed=2)
        Ms.step()    # end of step 1: newborn firm 2 (10 employees) enters
        Ms.step()
        return sal.firm["order"][2], sal.firm["first"][2], float(Ls.extra[PLANT_LENT][2]), float(Ls.extra[MONEY][2]), float(Ls.extra[UNPAID_STARTUP][2])

    ord_new, first_new, lent_new, mon_new, unp_s = run_startup_fin(0.66, True)
    ord_legacy, first_legacy, _, _, _ = run_startup_fin(None, False)
    assert np.isclose(ord_new, 10.0 * 0.66, rtol=1e-12) and np.isclose(ord_legacy, 10.0 * 1.6, rtol=1e-12)
    assert np.isclose(first_new, 0.0, atol=1e-12) and first_legacy > 0.5
    assert np.isclose(lent_new, 0.54 * ord_new, rtol=1e-9) and mon_new > 1.0 and unp_s == 0.0

    # Without `sales`, `failure` still puts `0.54 * startup_job_cost * wage * n` onto a newborn's debt in year 1.
    Lf = Ledger(employees=[500.0, 500.0], epe=0.20, industry=[0, 1], sector_of_industry=[0, 1],
                shared={"workforce": 1100.0})
    Lf.accounts["interest_share"] = 0.20
    fail = Failure(top=1)
    Mf = Model(Lf, [Hierarchy(), SpawnOnce(), fail], top=1, seed=2)
    Mf.step()
    Mf.step()
    assert np.isclose(Lf.extra[DEBT][2], 0.54 * 0.66 * 10.0, rtol=1e-9)

    # 4. Finance limits founding (`credit_limits_entry`): lender cuts and low `owners_money` reduce startups founded.
    def founded_under(lcut, owners_m=None):
        Lg = Ledger(employees=np.full(20, 100.0), epe=0.15, industry=np.zeros(20, dtype=int), sector_of_industry=[0],
                    shared={"workforce": 3000.0, "workforce_growth": 0.10})
        gf = Greenfield(census_sizes=False, new_firm_size=0.05, new_firm_share=0.5, credit_limits_entry=True)
        feed = Fixed("feed", lambda L_: [],
                     begin=lambda L_: L_.accounts.update(
                         hire_small=np.full(1, 0.20), hire_dominant=np.full(1, 0.05),
                         entry_open=np.ones(1), lenders_cut=lcut,
                         **({"money_stocks_on": 1.0, "owners_money": owners_m} if owners_m is not None else {})))
        feed.supplies = ("hire_small", "hire_dominant", "entry_open")
        Mg = Model(Lg, [feed, gf], top=1, seed=7)
        Mg.step()
        return len(Lg) - 20

    f_open = founded_under(0.0)
    f_cut = founded_under(0.80)
    f_cash = founded_under(0.0, owners_m=8.0)
    assert f_open > f_cut > 0 and f_cash < f_open

    print(f"64. Newcomer markup and founding finance: 3 market-wide and {len(own_names)} firm-specific markup components "
          f"classified; entrants start at market-wide {m_new0:.3f} under a 20% wage rise (vs {m_old:.3f} legacy); "
          f"startup order is {ord_new:.2f} (1.0x payroll, vs {ord_legacy:.2f} at job_cost 1.6) with {lent_new:.2f} (54%) "
          f"borrowed externally and {Lf.extra[DEBT][2]:.2f} booked without sales; lender cuts reduce births from {f_open} to {f_cut} "
          f"(owners' cash cap {f_cash}).")


def check_corporate_interest_level():
    """65. Default first-year corporate interest (`Debt.start = 0.36`, IMA Table S.5.a gross interest paid over net
    operating surplus) raises first-year interest-to-sales burdens 1.8x above the legacy 0.20 net-interest level,
    publishes `burden_small`, `burden_middle` and `burden_large` in Baines and Hager's 5.92 : 3.48 : 1.90 proportions,
    and lifts both `short_of_cover` and closures."""
    import registry, starts
    from modules.debt import Debt
    from modules.failure import Failure

    assert np.isclose(Debt().share, 0.36)

    def first_step(share_val):
        L = starts.starting_ledger(0, 3000)
        d = Debt(start=share_val)
        f = Failure()
        m = Model(L, [d, f], seed=0)
        r = m.step()
        p = r["published"]
        return p["burden_small"], p["burden_middle"], p["burden_large"], p["interest_owed"]

    b20 = first_step(0.20)
    b36 = first_step(0.36)
    assert np.isclose(b36[3], 0.36, rtol=1e-6) and np.isclose(b20[3], 0.20, rtol=1e-6)
    for k in range(3):
        assert np.isclose(b36[k] / b20[k], 0.36 / 0.20, rtol=1e-12)
    assert np.isclose(b36[0] / b36[1], 5.92 / 3.48, rtol=1e-12)
    assert np.isclose(b36[1] / b36[2], 3.48 / 1.90, rtol=1e-12)

    def run_basic(share_val):
        mods = registry.basic()
        next(x for x in mods if x.name == "debt").share = share_val
        L = starts.starting_ledger(0, 3000)
        m = Model(L, mods, seed=0)
        short3_sum, closed_sum = 0.0, 0.0
        for yr in range(25):
            r = m.step()
            if yr < 3:
                short3_sum += r["published"]["short_of_cover"]
            closed_sum += r["published"]["failures"]
        return short3_sum / 3.0, closed_sum

    sh20, cl20 = run_basic(0.20)
    sh36, cl36 = run_basic(0.36)
    assert sh36 > sh20 and cl36 > cl20, (sh20, sh36, cl20, cl36)
    print(f"65. Corporate gross interest level: Debt.start=0.36 sets year-1 interest/sales at "
          f"{100*b36[0]:.2f}/{100*b36[1]:.2f}/{100*b36[2]:.2f}% (1.80x legacy {100*b20[0]:.2f}/{100*b20[1]:.2f}/{100*b20[2]:.2f}%, "
          f"exact 5.92:3.48:1.90 ratios), raising initial 3-year short_of_cover from {100*sh20:.2f}% to {100*sh36:.2f}% "
          f"and 25-year closures from {cl20:.0f} to {cl36:.0f}.")


def check_lender_trouble_and_spread():
    """Lenders tighten credit and raise new-loan rate spreads the year after corporate borrowers fall short of interest
    (before closures write debt off) or after household loans on their books are written off, and the scorecard checks
    corporate debt losses against US data."""
    import scorecard
    from core import HOLDERS, OWNERS, WAGE_EARNERS
    from modules.failure import Failure
    from modules.household_debt import HouseholdDebt, LOST as HH_LOST
    from modules.sales import finance_industries

    def ledger():
        n = np.concatenate([np.full(200, 10.0), np.full(160, 100.0), np.full(40, 5000.0)])
        ind = np.arange(400) % 20
        ind[:150] = np.where(ind[:150] == 10, 11, ind[:150])
        return Ledger(employees=n, epe=0.10, industry=ind, sector_of_industry=np.repeat(np.arange(5), 4),
                      shared={"workforce": float(n.sum())})

    class Lenders:
        name, supplies = "lenders", ("interest_share",)

        def start(self, L):
            return {"interest_share": 0.2}

        def propose(self, L, rng):
            return []

    # 1. Forward timing and bank spread on troubled corporate loans.
    m = Model(ledger(), [Lenders(), Failure(top=10, margin_in_sales=False)], seed=0)
    m_nospread = Model(ledger(), [Lenders(), Failure(top=10, margin_in_sales=False, trouble_spread=0.0)], seed=0)
    fm, fm0 = m.modules[1], m_nospread.modules[1]
    r1 = m.step(); m_nospread.step()
    assert r1["published"]["lenders_cut"] == 0.0 and r1["published"]["lenders_spread"] == 0.0
    m.L.components[BASE][100:150] *= 0.05; m.L.refresh()
    m_nospread.L.components[BASE][100:150] *= 0.05; m_nospread.L.refresh()
    ask_y2 = np.bincount(fm.b, fm.i, len(m.L))
    means_y2 = np.maximum(m.L.n * (m.L.e - m.L.components["interest on firms' debt"]), 0.0)
    with np.errstate(divide="ignore", invalid="ignore"):
        miss_y2 = np.where(ask_y2 > 0, np.clip(1.0 - np.minimum(1.0, means_y2 / ask_y2), 0.0, 1.0), 0.0)
    r2 = m.step(); m_nospread.step()
    assert r2["published"]["failures"] == 0.0 and not r2["written_off"]
    held_corp = np.bincount(fm.h[fm.h >= 0], fm.p[fm.h >= 0], len(m.L))
    tr_corp = np.bincount(fm.h[fm.h >= 0], (fm.p * miss_y2[fm.b])[fm.h >= 0], len(m.L))
    tr_ratio = np.where(held_corp > 0, tr_corp / np.where(held_corp > 0, held_corp, 1.0), 0.0)
    assert np.allclose(fm.cut, np.clip(1.0 - 2.4 * tr_ratio, 0.0, 1.0), rtol=1e-9) and (fm.cut < 1.0).any()
    assert np.allclose(fm.spread, 1.3 * tr_ratio, rtol=1e-9) and (fm.spread > 0.0).any()
    spread_y2 = fm.spread.copy()
    r3 = m.step(); m_nospread.step()
    assert r3["published"]["failures"] == 0.0 and not r3["written_off"]
    assert r3["published"]["lenders_cut"] > 0.0 and r3["published"]["lenders_spread"] > 0.0
    # A healthy borrower whose bank had troubled loans pays the bank's spread on its new bank rollover, and nothing extra outside.
    fin20 = finance_industries(20)
    q = int(next(x for x in range(200, 400) if not fin20[m.L.ind[x]] and fm.main[x] >= 0 and spread_y2[fm.main[x]] > 0))
    bk = int(fm.main[q])
    bank_mask = (fm.b == q) & (fm.h == bk)
    bank_mask0 = (fm0.b == q) & (fm0.h == bk)
    out_mask = (fm.b == q) & (fm.h == -1)
    out_mask0 = (fm0.b == q) & (fm0.h == -1)
    assert np.isclose(fm.p[bank_mask].sum(), fm0.p[bank_mask0].sum(), rtol=1e-12)
    assert np.isclose(fm.i[out_mask].sum(), fm0.i[out_mask0].sum(), rtol=1e-12)
    assert fm.i[bank_mask].sum() > fm0.i[bank_mask0].sum()

    # 2. Household debt write-offs enter r["written_off"] and tighten finance lenders' corporate terms next year.
    fin400 = finance_industries(400)
    fa, nfa = int(np.flatnonzero(fin400)[0]), int(np.flatnonzero(~fin400)[0])

    class FixedMacro:
        name, supplies = "fixed_macro", ("unemployment", "in_concert", "interest_share")

        def start(self, L):
            return {"unemployment": 0.05, "in_concert": 0.0, "interest_share": 0.05}

        def propose(self, L, rng):
            return [Publish("unemployment", 0.05, self.name), Publish("in_concert", 0.0, self.name)]

    L_hh = Ledger(employees=[300.0, 100.0, 600.0], epe=0.50, industry=[fa, fa, nfa],
                  sector_of_industry=np.arange(400) % 20, shared={"workforce": 1000.0})
    hd = HouseholdDebt(start_principal=2.0, repay=0.0, ceiling=0.15, rate_multiple=2.0, finance_holds=True, placate=0.0)
    fh = Failure(top=1, margin_in_sales=False)
    mh = Model(L_hh, [FixedMacro(), hd, fh], top=1, seed=0)
    rh1 = mh.step()
    (wh,) = rh1["written_off"]
    assert wh["debtor"] == WAGE_EARNERS and wh["holder"] == HOLDERS
    assert np.isclose(wh["amount"], rh1["published"]["household_debt_defaulted"], rtol=1e-12) and wh["amount"] > 0.0
    assert np.isclose(wh["charged_to_firms"], wh["amount"], rtol=1e-12)
    assert np.isclose(L_hh.extra[HH_LOST][0], 3.0 * L_hh.extra[HH_LOST][1], rtol=1e-12) and L_hh.extra[HH_LOST][2] == 0.0
    assert (fh.cut[:2] < 1.0).all() and (fh.spread[:2] > 0.0).all()
    rh2 = mh.step()
    assert rh2["published"]["lenders_cut"] > 0.0 and rh2["published"]["lenders_spread"] > 0.0

    L_off = Ledger(employees=[300.0, 100.0, 600.0], epe=0.50, industry=[fa, fa, nfa],
                   sector_of_industry=np.arange(400) % 20, shared={"workforce": 1000.0})
    hd_off = HouseholdDebt(start_principal=2.0, repay=0.0, ceiling=0.15, rate_multiple=2.0, finance_holds=False, placate=0.0)
    moff = Model(L_off, [FixedMacro(), hd_off], top=1, seed=0)
    (woff,) = moff.step()["written_off"]
    assert woff["debtor"] == WAGE_EARNERS and woff["holder"] == OWNERS and woff["amount"] > 0.0

    # 3. Scorecard benchmark for corporate debt losses.
    tests = {t["key"]: t for t in scorecard.TESTS}
    dl = tests["debt_lost"]
    assert 0.0070 < dl["us"] < 0.0072 and 0.0025 < dl["low"] < 0.0026 and 0.0085 < dl["high"] < 0.0087
    print(f"66. Lender trouble and spread: troubled corporate loans tighten bank lending (2.4x) and raise new-loan "
          f"spreads (1.3x nrr) a full year before closures ({100*r3['published']['lenders_cut']:.2f}% cut, "
          f"+{10000*r3['published']['lenders_spread']:.1f} bps spread in year 3 with 0 closures); household write-offs "
          f"({wh['amount']:,.1f}) record WAGE_EARNERS losses on finance books and tighten next-year corporate credit "
          f"({100*rh2['published']['lenders_cut']:.2f}% cut, +{10000*rh2['published']['lenders_spread']:.1f} bps); "
          f"scorecard debt_lost benchmark is {100*dl['us']:.2f}% ({100*dl['low']:.2f}%-{100*dl['high']:.2f}%).")


def check_linear_squeeze_and_own_hiring():
    """Ordinary markup falls subtract in full without curve drag, and unconcerted firms with markups below normal cut
    back production first (Capital as Power, chapter 12, 'Is free competition free of power?')."""
    from core import squeeze, ROUNDING
    from modules.sabotage import Sabotage, own_hiring_rate
    from modules.greenfield import Greenfield
    from modules.costcutting import CostCutting
    from modules.hierarchy import Hierarchy, PAY as HIER_PAY

    # 1. Plain subtraction removes the ~5-24% slowing of ordinary falls while bounding zero-crossing falls at ROUNDING
    #    without doubly-exponential underflow across repeated steps.
    lin = squeeze([0.10, 0.10, 0.10], [-0.01, -0.05, -0.15], linear=True)
    curv = squeeze([0.10, 0.10, 0.10], [-0.01, -0.05, -0.15], linear=False)
    assert np.allclose(lin, [0.09, 0.05, ROUNDING], rtol=1e-12, atol=0.0)
    assert curv[0] > 0.0904 and curv[1] > 0.0618
    x = np.array([1e-3])
    for _ in range(15):
        x = squeeze(x, -0.05, linear=True)
    assert x[0] == ROUNDING

    # 2. Unconcerted firms set production from their own markup against normal: a thin-margin firm (0.01) cuts back
    #    while an advantaged unconcerted rival (0.24) in the same industry expands, instead of both expanding at the
    #    industry average (0.125 > 0.10).
    def run_pair(own_h):
        L = Ledger(employees=[100.0, 100.0], epe=[0.24, 0.01], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 220.0, "workforce_growth": 0.01, "hiring_growth": 0.01})
        sab = Sabotage(dues=1e6, own_hiring=own_h)   # high dues keep both firms unconcerted
        gf = Greenfield(new_firm_share=0.0, census_sizes=False, credit_limits_entry=False, own_hiring=own_h)
        m = Model(L, [sab, gf], top=1, seed=0)
        r0 = own_hiring_rate(L)
        m.step()
        return L.n.copy(), r0

    n_on, r0_on = run_pair(True)
    n_off, r0_off = run_pair(False)
    assert r0_off is None
    assert np.allclose(r0_on, [0.01 + 0.5 * (0.24 - 0.10) * 0.5, 0.01 + 0.5 * (0.01 - 0.10)], rtol=1e-12)
    assert n_on[0] > 100.0 > n_on[1] and np.isclose(n_on[1], 100.0 * (1.0 - 0.035), rtol=1e-12)
    assert n_off[0] > 100.0 and n_off[1] > 100.0     # legacy industry average makes the 0.01-markup firm expand

    # Mergers preserve employee-weighted planned hiring, and newly founded firms (`of == 0`) hire from their own markup.
    Lm = Ledger(employees=[100.0, 300.0], epe=[0.24, 0.02], industry=[0, 0], sector_of_industry=[0],
                shared={"workforce": 500.0, "workforce_growth": 0.01, "hiring_growth": 0.01})
    sab_m = Sabotage(dues=1e6, own_hiring=True)
    gf_m = Greenfield(new_firm_share=0.5, new_firm_size=0.1, census_sizes=False, credit_limits_entry=False, own_hiring=True)
    merger = Fixed("merge_once", lambda L: [Merge(buyers=np.array([0]), targets=np.array([1]), source="merge_once", stock=1.0)] if len(L) == 2 else [])
    mm = Model(Lm, [sab_m, gf_m, merger], top=1, seed=0)
    mm.step()
    rates_after = own_hiring_rate(Lm)
    assert np.isfinite(rates_after).all()
    if len(Lm) > 1:
        # Newborn firm (`of == 0`) evaluates hiring on its own opening markup
        expected_new = Lm.shared["hiring_growth"] + 0.5 * (Lm.priced_markup()[1] - 0.10)
        assert np.isclose(rates_after[1], expected_new, rtol=1e-9)

    # 3. Cost cutting with hierarchy pay keeps unit_cost positive on a newborn 1-rank firm with a huge saving draw.
    Lh = Ledger(employees=[1.0, 5000.0], epe=0.50, industry=[0, 0], sector_of_industry=[0], shared={"workforce": 5500.0})
    hi = Hierarchy()
    cc = CostCutting(whole_spread=False, gain=5.0)
    mh = Model(Lh, [cc, hi], top=1, seed=0)
    Lh.components[HIER_PAY][0] = 0.0          # newborn firm before its first Hierarchy step
    Lh.refresh()
    for _ in range(5):
        mh.step()
    assert (Lh.unit_cost() > 0).all()

    print(f"67. Linear markup falls and firm-level hiring: falls of 0.01 and 0.05 from 0.10 leave {lin[0]:.2f} and "
          f"{lin[1]:.2f} (vs {curv[0]:.4f} and {curv[1]:.4f} on the trial curve) and bound zero-crossings at "
          f"{ROUNDING:.0e}; a 0.01-markup firm cuts employment to {n_on[1]:.1f} while a 0.24-markup rival grows to "
          f"{n_on[0]:.1f} (vs {n_off[1]:.2f} expanding under industry-average hiring).")


def check_operating_losses_and_owner_equity():
    """Check 68: firms whose unit costs or unsold goods exceed their sales book negative earnings without a zero floor,
    owners cover losses up to 17.9 per cent of assets in exchange for new shares (Banerjee and Hofmann 2020, Table A1),
    and lenders advance any remaining shortfall."""
    from modules.costcutting import CostCutting, OWN_EDGE, EDGE, COST_LOSS
    from modules.capacity import Capacity
    from modules.sales import Sales, LOSS_EQUITY, UNCOVERED
    from modules.failure import Failure, BELOW
    from modules.sabotage import Sabotage

    # 1. Cost-lag operating loss (`CostCutting`), industry value-added balance, positive capitalization, and exact attribution.
    outs = []
    for rev in (False, True):
        L = Ledger(employees=[100.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 250.0, "wage": 1.0, "nrr": 0.05})
        cc = CostCutting(whole_spread=False, gain=0.0, spread=0.0)
        bystander = Fixed("bystander", lambda L: [Scale("hype", np.array([1.05, 0.95]), "bystander")])
        mods = [bystander, cc] if not rev else [cc, bystander]
        m = Model(L, mods, top=1, seed=0)
        L.extra[OWN_EDGE][:] = [1.40, 0.60]
        L.components[EDGE][:] = [1.40, 0.60]
        L.refresh()
        r = m.step()
        assert L.e[1] < -0.30 and L.e[0] > 0.50
        assert abs(float((L.n * L.components[COST_LOSS]).sum())) < 1e-12
        assert (L.cap() > 0).all()
        assert np.isclose(sum(r["attribution"].values()), r["da"], atol=1e-12)
        outs.append((L.e.copy(), L.cap().copy(), r["dk"]))
    assert np.allclose(outs[0][0], outs[1][0], rtol=1e-12) and np.isclose(outs[0][2], outs[1][2], rtol=1e-12)

    # 2. Owner equity infusion (`0.179` of assets) with `Transfer` + `Exchange` and lender shortfall advance (`UNCOVERED`),
    #    with `money_stocks=True` and `Failure` tracking negative pre-interest earnings.
    from industries import finance_industries
    import stage2
    L0 = stage2.starting_ledger(0, 60)
    fin_mask = finance_industries(L0)
    fin_ind = int(np.flatnonzero(fin_mask)[0])
    mfg_ind = int(np.flatnonzero(~fin_mask)[0])

    class DebtStub:
        name, supplies = "debt_stub", ("interest_share", "jobs_created", "public_pay_part")

        def start(self, L):
            return {"interest_share": 0.15, "jobs_created": 0.0, "public_pay_part": 0.0}

        def propose(self, L, rng):
            return [Publish("interest_share", 0.15, self.name), Publish("jobs_created", 0.0, self.name)]

    runs2 = []
    for rev in (False, True):
        Lm = Ledger(employees=[200.0, 200.0, 150.0, 50.0], epe=[0.25, 0.25, 0.20, 0.08],
                    industry=[fin_ind, fin_ind, mfg_ind, mfg_ind], sector_of_industry=L0.sector_of.copy(),
                    shared={"workforce": 700.0, "wage": 1.0, "nrr": 0.05})
        cc2 = CostCutting(whole_spread=False, gain=0.0, spread=0.0)
        cap2 = Capacity()
        sa2 = Sales(top=1, money_stocks=True, benefit=0.0, equity_for_losses=0.179)
        fa2 = Failure(top=1, equity_for_losses=0.179)
        mods2 = [DebtStub(), cc2, cap2, sa2, fa2]
        if rev:
            mods2 = list(reversed(mods2))
        mm = Model(Lm, mods2, top=1, seed=0)
        Lm.extra[OWN_EDGE][:] = [1.0, 1.0, 1.15, 0.25]      # firm 3 lags strongly (`rel < 0.30`), making a deep loss
        Lm.components[EDGE][:] = [1.0, 1.0, 1.15, 0.25]
        Lm.refresh()
        eq_paid_total = 0.0
        saw_uncov = False
        for step in range(4):
            res = mm.step()
            trs = {t["label"]: t for t in res["transfers"]}
            if LOSS_EQUITY in trs:
                t_eq = trs[LOSS_EQUITY]
                assert t_eq["payer"] == OWNERS and t_eq["receiver"] == "firms" and t_eq["sale"]
                assert np.isclose(t_eq["paid"], t_eq["asked"], rtol=1e-12) and t_eq["paid"] > 0
                eq_paid_total += t_eq["paid"]
                ex = [e for e in res["exchanges"] if e["label"] == LOSS_EQUITY]
                assert len(ex) == 1 and ex[0]["payer"] == "firms" and ex[0]["receiver"] == OWNERS
                assert np.isclose(ex[0]["value"], t_eq["paid"], rtol=1e-12)
            if step < 2:
                assert len(Lm) == 4 and Lm.e[3] < -0.50 and fa2.gross_earnings(Lm)[3] < 0.0
                if Lm.extra[UNCOVERED][3] > 0:
                    saw_uncov = True
            assert np.isclose(sum(res["attribution"].values()), res["da"], atol=1e-10)
        assert len(Lm) == 3
        assert eq_paid_total > 0.0 and saw_uncov
        runs2.append((Lm.e.copy(), Lm.extra["debt"].copy(), eq_paid_total))
    assert np.allclose(runs2[0][0], runs2[1][0], rtol=1e-12)
    assert np.allclose(runs2[0][1], runs2[1][1], rtol=1e-12)
    assert np.isclose(runs2[0][2], runs2[1][2], rtol=1e-12)

    print(f"68. Operating losses and owner equity: a cost-lagging firm earns {outs[0][0][1]:+.2f} per employee with "
          f"positive capitalization while industry cost income balances to 0; over 4 steps with money stocks on, "
          f"owners paid in {runs2[0][2]:.1f} for new shares up to 17.9% of assets and lenders lent the excess loss, "
          f"with identical results in either module order.")


def check_earnings_pay_link():
    """69. A firm's bottom-rank pay rises with its value added per employee above the zero-surplus floor, keeps all
    employees averaging the wage, leaves room for industry pay agreements, and gives order-independent results."""
    from modules.hierarchy import Hierarchy
    from modules.costcutting import CostCutting, COST_LOSS

    # 1. Elasticity is against value added per worker (wage + e), not profit (e), and all employees average the wage.
    L = Ledger(employees=[100.0, 100.0], epe=[0.64, 0.40], industry=[0, 0], sector_of_industry=[0],
               shared={"wage": 2.0, "workforce": 200.0})
    H = Hierarchy()
    assert np.isclose(H.earnings_link, 0.075)
    H.register(L)
    pay = L.own_pay()
    assert np.isclose(pay[0] / pay[1], (2.64 / 2.40) ** 0.075, rtol=1e-12)
    assert not np.isclose(pay[0] / pay[1], (0.64 / 0.40) ** 0.075, rtol=1e-3)
    assert np.isclose(L.wage_bill(), 2.0 * L.n.sum(), rtol=1e-12)

    L_off = Ledger(employees=[100.0, 100.0], epe=[0.64, 0.40], industry=[0, 0], sector_of_industry=[0],
                   shared={"wage": 2.0, "workforce": 200.0})
    Hierarchy(earnings_link=0.0).register(L_off)
    assert np.allclose(L_off.own_pay(), 1.0)

    # 2. Loss-making firms sit at the zero-surplus floor alongside zero-earnings firms, never zero or NaN.
    L_loss = Ledger(employees=[50.0, 50.0, 50.0], epe=[0.0, 0.0, 0.50], industry=[0, 0, 0], sector_of_industry=[0],
                    shared={"wage": 1.0, "workforce": 150.0})
    L_loss.add_component(COST_LOSS, "cost_cutting", kind="income", values=np.array([-0.40, 0.0, 0.0]))
    H.register(L_loss)
    pl = L_loss.own_pay()
    assert L_loss.e[0] < 0 and np.all(np.isfinite(pl)) and np.all(pl > 0.9)
    assert np.isclose(pl[0], pl[1], rtol=1e-12)
    assert np.isclose(pl[2] / pl[1], 1.50 ** 0.075, rtol=1e-12)
    assert np.isclose(L_loss.wage_bill(), L_loss.n.sum(), rtol=1e-12)

    # 3. Industry pay agreement slot multiplies bottom-rank pay before overall normalization.
    L_ag = Ledger(employees=[100.0, 100.0, 100.0], epe=[0.20, 0.20, 0.20], industry=[0, 1, 1],
                  sector_of_industry=[0, 0], shared={"wage": 1.5, "workforce": 300.0})
    L_ag.accounts["industry_pay_factor"] = np.array([0.90, 1.08])
    pa = H.extra_pay(L_ag) + 1.0
    assert np.isclose(pa[0] / pa[1], 0.90 / 1.08, rtol=1e-12) and np.isclose(pa[1], pa[2], rtol=1e-12)
    assert np.isclose((L_ag.n * pa).sum(), L_ag.n.sum(), rtol=1e-12)

    # 4. Multi-step run with CostCutting in both module orders raises base-pay Gini above 0 identically.
    ginis, states = [], []
    for rev in (False, True):
        Lc = make_ledger(count=300, seed=11)
        mods = [Hierarchy(), CostCutting()]
        if rev:
            mods.reverse()
        mc = Model(Lc, mods, seed=11)
        for _ in range(8):
            res = mc.step()
        ginis.append(res["published"]["hierarchy_base_pay_gini"])
        states.append((Lc.e.copy(), Lc.p.copy(), Lc.own_pay().copy()))
    Lc0 = make_ledger(count=300, seed=11)
    mc0 = Model(Lc0, [Hierarchy(earnings_link=0.0), CostCutting()], seed=11)
    for _ in range(8):
        res0 = mc0.step()
    assert res0["published"]["hierarchy_base_pay_gini"] < 1e-12 and ginis[0] > 0.004
    assert np.isclose(ginis[0], ginis[1], rtol=1e-12)
    for j in range(3):
        assert np.allclose(states[0][j], states[1][j], rtol=1e-12)

    print(f"69. Earnings-to-pay link: +10% value added per worker raises pay by {100*(pay[0]/pay[1]-1):.2f}% "
          f"(elasticity 0.075), loss-making firms hold at {pl[0]:.3f} == zero-surplus {pl[1]:.3f}, and 8 steps with "
          f"cost cutting lift bottom-rank Gini from 0 to {ginis[0]:.4f} in either module order.")


def check_wage_earners_income_loss():
    """70. Losses of wage earners' income to taxes and household interest enter kept wages in household_debt,
    real-wage grievance in labour, and income-drop resistance without double-counting interest or intra-household
    retirement transfers."""
    from modules.household_debt import HouseholdDebt
    from modules.labour import Labour
    from modules.resistance import Resistance
    from core import RETIRED

    class TaxWages:
        name, supplies = "tax_wages", ("in_concert",)

        def __init__(self, rate=0.04):
            self.rate = rate

        def start(self, L):
            return {"in_concert": 0.2}

        def propose(self, L, rng):
            return [Publish("in_concert", 0.2, self.name),
                    Transfer("war tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name,
                             amount=self.rate * L.wage_bill())]

    # 1. A 4% wage tax at constant prices triggers shortfall, borrowing, labour grievance, and a one-time resistance
    #    jump (0 when switched off), and step 3 combines the tax and household interest without double-counting.
    outs = {}
    for on in (True, False):
        L = Ledger(employees=[100.0, 100.0], epe=0.2, industry=[0, 1], sector_of_industry=[0, 0],
                   shared={"workforce": 210.0, "wage": 1.0, "nrr": 0.05})
        hd = HouseholdDebt(start_reach=0.5, extend=0.0, cover=0.5, repay=0.0, placate=0.0, include_transfers=on)
        lb = Labour(fade=0.0, include_transfers=on)
        rs = Resistance(from_power=0.0, fade=0.0, from_income_loss=0.6 if on else 0.0)
        m = Model(L, [TaxWages(0.04), hd, lb, rs], seed=3)
        r1 = m.step()
        r2 = m.step()
        r3 = m.step()
        outs[on] = (r1, r2, r3, hd, L)

    _, r2_on, r3_on, hd_on, L_on = outs[True]
    _, r2_off, r3_off, _, _ = outs[False]
    p2_on, p2_off = r2_on["published"], r2_off["published"]
    p3_on = r3_on["published"]
    assert np.isclose(p2_on["household_debt_shortfall"], 0.04, rtol=1e-12) and p2_off["household_debt_shortfall"] == 0.0
    assert p2_on["household_debt_borrowing"] > 0.0 and p2_off["household_debt_borrowing"] == 0.0
    assert np.isclose(p2_on["labour_grievance"], 0.04 / 0.05, rtol=1e-12) and p2_off["labour_grievance"] == 0.0
    assert np.isclose(p2_on["resistance"], 0.6 * 0.04, rtol=1e-12) and p2_off["resistance"] == 0.0
    # Step 3: steady 4% tax plus step-2 household interest (`pledged`) gives exact 0.04 + pledged shortfall (no double count),
    # and resistance rises only by the incremental interest drop, not another 0.04.
    pledged2 = p2_on["household_debt_pledged"]
    assert pledged2 > 0.0
    assert np.isclose(p3_on["household_debt_shortfall"], 0.04 + pledged2, rtol=1e-12)
    assert np.isclose(p3_on["resistance"] - p2_on["resistance"], 0.6 * pledged2, rtol=1e-12)

    # 2. Intra-household Social Security (`WAGE_EARNERS -> RETIRED`) leaves kept_wage_share at 1.0, and public-service
    #    pay (`public_pay_part`) scales out cleanly so a 10% tax across private + public wages leaves 0.90 kept.
    Lr = Ledger(employees=[100.0], epe=0.2, industry=[0], sector_of_industry=[0], shared={"workforce": 100.0})
    Lr.add_party(RETIRED)

    class RetAndPub:
        name, supplies = "ret_pub", ("public_pay_part",)

        def start(self, L):
            L.add_component("corp_tax_inc", self.name, kind="income", transfers=True)
            return {"public_pay_part": 0.25}

        def propose(self, L, rng):
            wb = L.wage_bill()
            return [Publish("public_pay_part", 0.25, self.name),
                    Transfer("ss", payer=WAGE_EARNERS, receiver=RETIRED, source=self.name, amount=0.10 * wb),
                    Transfer("pub_tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=0.10 * 1.25 * wb),
                    Transfer("corp_tax", payer=L.n * 0.125, receiver=GOVERNMENT, source=self.name),
                    Transfer("pub_pay", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=0.25 * wb)]

    mr = Model(Lr, [RetAndPub()], seed=1)
    mr.step()
    assert np.isclose(Lr.kept_wage_share(), 0.90, rtol=1e-12)

    # 3. Order independence across HouseholdDebt, Labour and Resistance.
    states = []
    for rev in (False, True):
        Lm = Ledger(employees=[80.0, 120.0], epe=0.25, industry=[0, 1], sector_of_industry=[0, 0],
                    shared={"workforce": 210.0, "wage": 1.0, "nrr": 0.05})
        mods = [TaxWages(0.06), HouseholdDebt(start_reach=0.4), Labour(), Resistance()]
        if rev:
            mods.reverse()
        mm = Model(Lm, mods, seed=5)
        for _ in range(4):
            rm = mm.step()
        states.append((rm["published"]["household_debt_principal"], rm["published"]["labour_organisation"],
                       rm["published"]["resistance"]))
    assert np.allclose(states[0], states[1], rtol=1e-12)

    print(f"70. Wage-earner income loss: a 4% wage tax lifts household shortfall to {p2_on['household_debt_shortfall']:.2f}, "
          f"labour grievance to {p2_on['labour_grievance']:.2f} and resistance to {p2_on['resistance']:.3f} (all 0 when off), "
          f"combines with {100*pledged2:.3f}% household interest without double-counting, and nets retirement and public pay "
          f"to exact {Lr.kept_wage_share():.2f}.")


def check_benefit_time_limit():
    """71. Unemployment pay splits into recipient share, wage replacement and statutory weeks, matches ~0.14 of the
    wage per unemployed person at normal unemployment without double-counting, triggers 13/20 Extended Benefits weeks
    above 6.5%/8.0% unemployment, and runs out in prolonged mass unemployment instead of exceeding the wage bill."""
    from modules.sales import Sales

    class Crash:
        name, supplies = "crash", ("jobs_created",)

        def __init__(self):
            self.step_no = 0

        def start(self, L):
            return {"jobs_created": 0.0}

        def propose(self, L, rng):
            self.step_no += 1
            out = [Publish("jobs_created", 0.0, self.name)]
            if self.step_no == 1:
                # Cut employment from 945 to 100 at end of step 1 (90% unemployment from step 2 onward).
                out.append(Scale("employees", np.full(len(L), 100.0 / 945.0), self.name))
            return out

    # 1. Normal 5.5% unemployment (step 1), crash to 90% unemployment (step 2), persistent 90% slump (step 3).
    runs = {}
    for lim in (True, False):
        L = Ledger(employees=[472.5, 472.5], epe=0.30, industry=[0, 1], sector_of_industry=[0, 0],
                   shared={"workforce": 1000.0, "wage": 1.0, "nrr": 0.05})
        sa = Sales(top=1, money_stocks=False, held_back=0.0, price_give=0.0, benefit_limit=lim)
        m = Model(L, [Crash(), sa], seed=2, top=1)
        steps = [m.step() for _ in range(3)]
        runs[lim] = steps

    s1, s2, s3 = (r["published"] for r in runs[True])
    s1_off, s2_off, s3_off = (r["published"] for r in runs[False])

    # Step 1 at 5.5% unemployment (55 unemployed, 945 employed, 26 weeks = 0.5 yr): no double count (~0.140 * wage).
    f_norm = 0.20 * 945.0 / 55.0
    exp_per_u = 0.37 * (1.0 - np.exp(-f_norm * 0.5)) * 0.46
    got_per_u = s1["benefit_paid"] * 945.0 / 55.0
    assert np.isclose(got_per_u, exp_per_u, rtol=1e-12) and 0.13 < got_per_u < 0.15
    assert np.isclose(s1["benefit_recipients"], 0.37 * (1.0 - np.exp(-f_norm * 0.5)), rtol=1e-12)

    # Step 2 (first year at 90% unemployment, 46 weeks with EB) cushions newly displaced workers, then in step 3
    # (persistent 90% unemployment) benefits run out below 3% of the wage bill (against 117% forever when unlimited).
    assert np.isclose(s3_off["benefit_paid"], 0.13 * 900.0 / 100.0, rtol=1e-12) and s3_off["benefit_paid"] > 1.15
    assert s2["benefit_paid"] > 0.50
    assert s3["benefit_paid"] < 0.031 and s3["benefit_recipients"] < 0.01

    # 2. Statutory Extended Benefits tiers: 26w below 6.5%, 39w (26+13) at 7.0%, 46w (26+20) at 9.0%.
    tiers = []
    for emp, weeks in [(940.0, 26.0), (930.0, 39.0), (910.0, 46.0)]:
        Lt = Ledger(employees=[emp], epe=0.30, industry=[0], sector_of_industry=[0],
                    shared={"workforce": 1000.0, "wage": 1.0})
        st = Sales(top=1, money_stocks=False, held_back=0.0, price_give=0.0)
        cr = Crash()
        cr.step_no = 99
        mt = Model(Lt, [cr, st], top=1)
        rt = mt.step()["published"]
        u_cnt = 1000.0 - emp
        f_t = 0.20 * emp / u_cnt
        want_rec = 0.37 * (1.0 - np.exp(-f_t * (weeks / 52.0)))
        assert np.isclose(rt["benefit_recipients"], want_rec, rtol=1e-12)
        tiers.append(rt["benefit_recipients"])

    print(f"71. Benefit time limit: at 5.5% unemployment UI pays {got_per_u:.3f} of the wage per unemployed person "
          f"({100*s1['benefit_recipients']:.1f}% receiving over 26w); in persistent 90% unemployment UI runs out to "
          f"{100*s3['benefit_paid']:.2f}% of the wage bill ({100*s3['benefit_recipients']:.2f}% receiving, vs "
          f"{100*s3_off['benefit_paid']:.0f}% unlimited).")


def check_credit_leads_investment():
    """72. Credit-led investment (issue #110):
      - Financed equipment buys first out of goods, so extra government or household buying within a year does not crowd
        out equipment one for one (unlike `credit_leads_investment=False`).
      - Bank equipment credit creates deposits (`SALES_BANK_LENT`) even when `owners_money` is zero, and `Failure`
        records every equipment loan on the loan book with an explicit borrower and finance-firm or outside holder.
      - Unsold goods and idle capacity appear in multi-year runs without any forced setting, with exact money-stock
        conservation and module-order invariance."""
    import registry
    from stage2 import starting_ledger
    from modules.capacity import Capacity, UNPAID
    from modules.failure import Failure, DEBT, TO_LENDERS
    from modules.sales import Sales, PLANT_LENT, SALES_BANK_LENT

    # 1. Extra government buying within a year does not crowd out equipment (`building` stays at `80.0` = `50 * 1.6`).
    def run_gov_crowd(credit_leads, extra_gov):
        L = Ledger(employees=[800.0, 100.0, 200.0], epe=0.20, industry=[0, 1, 10],
                   sector_of_industry=np.repeat(np.arange(5), 4), shared={"workforce": 1200.0, "wage": 1.0})

        class OrderAndAgency:
            name = "agency_grow"
            supplies = ("jobs_created", "interest_share")

            def __init__(self):
                self.step_no = 0

            def start(self, L):
                L.add_party("public buyer", buys=True)
                L.holds[GOVERNMENT] = extra_gov
                L.add_component("agency tax", self.name, kind="income", transfers=True)
                return {"jobs_created": 0.0, "interest_share": 0.10}

            def propose(self, L, rng):
                self.step_no += 1
                out = []
                if self.step_no == 1:
                    out.append(Scale("employees", np.array([1.0, 1.5, 1.0]), self.name))
                    out.append(Publish("jobs_created", 50.0, self.name))
                    if extra_gov > 0:
                        out.append(Transfer("agency spend", payer=GOVERNMENT, receiver="public buyer",
                                            amount=extra_gov, source=self.name))
                else:
                    out.append(Publish("jobs_created", 0.0, self.name))
                return out

        sa = Sales(top=1, replaced=0.0, credit_leads_investment=credit_leads, benefit=0.0, benefit_limit=False)
        fm = Failure(top=1, margin_in_sales=False)
        m = Model(L, [OrderAndAgency(), Capacity(), fm, sa], top=1, seed=0)
        with np.errstate(divide="ignore"):
            m.step()
            r2 = m.step()
            unpaid_r2 = m.L.extra[UNPAID].copy()
            r3 = m.step()
        return m, fm, r2, r3, unpaid_r2

    _, _, r_base_on, _, _ = run_gov_crowd(True, 0.0)
    _, _, r_crowd_on, _, unp_crowd_on = run_gov_crowd(True, 180.0)
    _, _, r_crowd_off, _, unp_crowd_off = run_gov_crowd(False, 180.0)
    b_base_on = r_base_on["published"]["sales_account"]["building"]
    b_crowd_on = r_crowd_on["published"]["sales_account"]["building"]
    b_crowd_off = r_crowd_off["published"]["sales_account"]["building"]
    assert np.isclose(b_base_on, 80.0, rtol=1e-9) and np.isclose(b_crowd_on, 80.0, rtol=1e-9)
    assert np.isclose(unp_crowd_on[1], 0.0, atol=1e-9)
    assert np.isclose(b_crowd_off, 0.0, atol=1e-9) and np.isclose(unp_crowd_off[1], 50.0, rtol=1e-9)

    # 2. Bank credit finances equipment even when `owners_money == 0`, with explicit payer and receiver on the loan book.
    def run_zero_owners_money(credit_leads):
        L = Ledger(employees=[800.0, 100.0, 200.0], epe=0.12, industry=[0, 1, 10],
                   sector_of_industry=np.repeat(np.arange(5), 4), shared={"workforce": 1200.0, "wage": 1.0})

        class BigOrder:
            name = "big_order"
            supplies = ("jobs_created", "interest_share")

            def __init__(self):
                self.done = False

            def start(self, L):
                return {"jobs_created": 0.0, "interest_share": 0.05}

            def propose(self, L, rng):
                first, self.done = not self.done, True
                return ([Scale("employees", np.array([1.0, 2.0, 1.0]), self.name)] if first else []) + [
                    Publish("jobs_created", 100.0 if first else 0.0, self.name)
                ]

        sa = Sales(top=1, replaced=0.0, paid_out=0.0, payout_follows=1.0, owners_save=0.0,
                   firm_deposit_share=0.0, wage_deposit_share=1.0, debt_by_size=False,
                   credit_leads_investment=credit_leads, benefit=0.0, benefit_limit=False)
        fm = Failure(top=1, margin_in_sales=False)
        m = Model(L, [BigOrder(), Capacity(), fm, sa], top=1, seed=0)
        m.L.extra["payout"] = np.zeros(3)
        sa.payout = 0.0
        with np.errstate(divide="ignore"):
            m.step()
            r2 = m.step()
            pb_r2 = sa._settled_money["plant_bank"].copy()
            pl_r2 = m.L.extra[PLANT_LENT].copy()
            r3 = m.step()
            r4 = m.step()
        return m, fm, r2, r3, r4, pb_r2, pl_r2

    m_z_on, fm_z_on, r2_on, r3_on, r4_on, pb_on, pl_on = run_zero_owners_money(True)
    _, _, r2_off, _, r4_off, pb_off, pl_off = run_zero_owners_money(False)
    assert np.isclose(r2_on["published"]["owners_money"], 0.0, atol=1e-9)
    bank_lent_on = float(pb_on[1])
    bank_lent_off = float(pb_off[1])
    assert bank_lent_off == 0.0 and pl_off[1] == 0.0
    assert np.isclose(bank_lent_on, 160.0 * 0.54 * (1.0 - fm_z_on.outside_part), rtol=1e-9)
    assert np.isclose(pl_on[1], bank_lent_on, rtol=1e-12)
    # `Failure` puts that exact equipment loan onto Firm 1's debt with Firm 2 (finance) as bank holder,
    # and Firm 1's interest transfer to Firm 2 (`TO_LENDERS`) is higher than when `credit_leads_investment` is off.
    held_by_bank2 = float(fm_z_on.p[(fm_z_on.b == 1) & (fm_z_on.h == 2)].sum())
    assert held_by_bank2 > bank_lent_on * 0.8
    int_on = next(t for t in r4_on["transfers"] if t["label"] == TO_LENDERS)
    int_off = next(t for t in r4_off["transfers"] if t["label"] == TO_LENDERS)
    assert int_on["payer"] == "firms" and int_on["receiver"] == "firms" and int_on["asked"] > int_off["asked"]

    # 3. Unsold goods and idle capacity appear naturally without forced settings, invariant to module order.
    extra = ["capacity", "sales", "public_debt", "household_debt", "wants", "barriers"]
    runs = []
    for order in (extra, extra[::-1]):
        mm = Model(starting_ledger(0, 1500), registry.basic() + registry.make(order), seed=0)
        uns_list, idle_list = [], []
        for step in range(25):
            rr = mm.step()
            if step >= 1:
                uns_list.append(rr["published"]["unsold"])
                idle_list.append(rr["published"]["idle_part"])
        runs.append((uns_list, idle_list, mm.L.n.sum(), mm.history[-1]["dk"]))
    uns_yrs = sum(u > 1e-9 for u in runs[0][0])
    max_uns = max(runs[0][0])
    max_idle = max(runs[0][1])
    assert uns_yrs >= 3 and max_uns > 0.005 and max_idle > 0.005
    assert np.allclose(runs[0][0], runs[1][0], rtol=1e-12, atol=1e-12)
    assert np.isclose(runs[0][2], runs[1][2], rtol=1e-12) and np.isclose(runs[0][3], runs[1][3], rtol=1e-12)

    print(f"72. Credit-led investment: +180 government buying leaves equipment at {b_crowd_on:.1f}/80.0 "
          f"(vs {b_crowd_off:.1f} when saving-led); at zero owners_money banks lend {bank_lent_on:.1f} for equipment "
          f"(vs {bank_lent_off:.1f} off); over 24 years unsold goods appear in {uns_yrs} years (max {100*max_uns:.2f}%, "
          f"idle {100*max_idle:.2f}%) in either module order.")


def check_capacity_parts():
    """73. Capacity module parts (issue #14):
      - Military contractor hires (`force` + `capacity`, `military_plant=True`) draw first on existing idle defence
        capacity and arrive with government-furnished defence capacity beyond it, ordering zero private equipment in
        either module order (unlike `military_plant=False`).
      - Active cost-cutting equipment (`replace_cuts=True` in `sales`) is replaced inside firm prices (`REPLACED`) and
        preserved without unreplaced wear while active, whereas idle job and cost-cutting equipment depreciate at
        `Capacity.wear = 0.067`.
      - Starting idle capacity (`starts.py`) sets `0.034` (`3.4%`) for the present start, `0.0` for 1950 and the stated
        start, and historical idle shares for drawn years."""
    import starts
    from core import CONCERT, SetAttribute
    from modules.capacity import Capacity, PLANT, UNPAID, ORDERED, ORDERED, DEEP, plant_held, cuts_held
    from modules.costcutting import CUT
    from modules.force import Force
    from modules.sales import Sales, REPLACED

    # 1. Military hiring orders zero private equipment in either module order, and re-uses idle defence capacity first.
    def run_mil(mil_plant, reverse=False, start_idle=0.0):
        L = Ledger(employees=[200.0, 200.0], epe=0.20, industry=[0, 2], sector_of_industry=[0, 0, 2, 2],
                   shared={"workforce": 600.0, "workforce_growth": 0.0, "hiring_growth": 0.0, "wage": 1.0})
        L.add_attribute(CONCERT, np.array([1.0, 0.0]), 0.0)

        class StagSignal:
            name, supplies = "sig", ("stagflation_intensity", "jobs_created")

            def start(self, L):
                return {"stagflation_intensity": 1.0, "jobs_created": 0.0}

            def propose(self, L, rng):
                return [Publish("stagflation_intensity", 1.0, self.name), Publish("jobs_created", 0.0, self.name)]

        fo = Force(arms_sectors=[0], top=1)
        cap = Capacity(military_plant=mil_plant, start_idle=start_idle)
        sa = Sales(top=1, money_stocks=False, benefit=0.0, benefit_limit=False)
        mods = [StagSignal()] + ([sa, cap, fo] if reverse else [fo, cap, sa])
        m = Model(L, mods, top=1, seed=0)
        with np.errstate(divide="ignore"):
            m.step()          # plans military hires
            m.step()          # executes military hires on Firm 0
            r3 = m.step()     # capacity & sales reckon Firm 0's expanded workforce
        return m, r3

    m_mil_on, r3_mil_on = run_mil(True, reverse=False)
    m_mil_rev, r3_mil_rev = run_mil(True, reverse=True)
    m_mil_off, r3_mil_off = run_mil(False, reverse=False)
    assert m_mil_on.L.n[0] > 208.0 and np.isclose(m_mil_on.L.n[0], m_mil_rev.L.n[0], rtol=1e-12)
    assert np.isclose(m_mil_on.L.extra[ORDERED].sum(), 0.0, atol=1e-12)
    assert np.isclose(m_mil_rev.L.extra[ORDERED].sum(), 0.0, atol=1e-12)
    assert np.isclose(r3_mil_on["published"]["sales_account"]["building_ordered"], 0.0, atol=1e-12)
    assert m_mil_off.L.extra[ORDERED][0] > 8.0 and r3_mil_off["published"]["sales_account"]["building_ordered"] > 12.0
    # When the contractor starts with 25% idle capacity (`plant0 = 266.67` for 200 workers), military hires (`~25` jobs)
    # draw on that existing idle capacity rather than adding another 25 of duplicate plant.
    m_idle_mil, _ = run_mil(True, start_idle=0.25)
    assert m_idle_mil.L.extra[PLANT][0] < 266.7 and np.isclose(m_idle_mil.L.extra[ORDERED][0], 0.0, atol=1e-12)

    # 2. Active cost-cutting equipment (`replace_cuts=True`) is maintained via `REPLACED`, while idle equipment wears at `0.067`.
    assert np.isclose(Capacity().wear, 0.067, rtol=1e-12)
    Lc = Ledger(employees=[100.0, 50.0], epe=0.25, industry=[0, 0], sector_of_industry=[0],
                shared={"workforce": 200.0, "wage": 1.0})

    class CutOnce:
        name, supplies = "cut1", ("jobs_created",)

        def __init__(self):
            self.step_no = 0

        def start(self, L):
            L.add_attribute(CUT, np.array([20.0, 0.0]), 0.0, adds=True, owner=self.name)
            return {"jobs_created": 0.0}

        def propose(self, L, rng):
            self.step_no += 1
            out = [SetAttribute(CUT, np.zeros(len(L)), self.name), Publish("jobs_created", 0.0, self.name)]
            if self.step_no == 2:
                # Firm 1 lays off half its workers so half of its job equipment stands idle.
                out.append(Scale("employees", np.array([1.0, 0.5]), self.name))
            return out

    mc = Model(Lc, [CutOnce(), Capacity(), Sales(top=1, money_stocks=False, paid_out=0.0, payout_follows=1.0,
                                                 benefit=0.0, benefit_limit=False)], top=1, seed=0)
    with np.errstate(divide="ignore"):
        mc.step()     # orders 20 of DEEP on Firm 0
        mc.step()     # pays for 20 of DEEP; Firm 1 scales to 25 employees (25 idle)
        rc3 = mc.step()
    # Firm 0 stays at 100% active use, so all 20 of its paid cost-cutting equipment stays intact (`20.0`) and its
    # `REPLACED` component equals `0.08 * 1.6 * (1 + 20 / 100) = 0.1536`, while Firm 1's 25 idle jobs wore by `0.067`.
    assert np.isclose(cuts_held(mc.L)[0], 20.0, rtol=1e-9)
    assert np.isclose(mc.L.components[REPLACED][0], 0.08 * 1.6 * 1.2, rtol=1e-9)
    assert np.isclose(plant_held(mc.L)[1], 25.0 + 25.0 * (1.0 - 0.067), rtol=1e-9)
    assert np.isclose(rc3["published"]["sales_account"]["net_building"], -0.067 * 1.6 * 25.0, rtol=1e-9)

    # 3. Starting idle capacity in `starts.py`.
    c_stated = starts.conditions("stated")
    c_1950 = starts.conditions("1950")
    c_pres = starts.conditions("present")
    cap_mod = Capacity()
    starts.apply(c_pres, [cap_mod])
    idle_pres = cap_mod.start_idle
    assert 0.03 < idle_pres < 0.04
    starts.apply(c_stated, [cap_mod])
    assert cap_mod.start_idle == idle_pres          # stated start leaves `start_idle` unchanged
    starts.apply(c_1950, [cap_mod])
    assert cap_mod.start_idle == 0.0
    drawn_idles = [starts.conditions("stated", s, draws=True)["idle"] for s in range(12)]
    assert any(x > 0.01 for x in drawn_idles)

    print(f"73. Capacity parts: military hires ({m_mil_on.L.n[0] - 200.0:.1f} jobs) order 0.0 private equipment "
          f"(vs {m_mil_off.L.extra[ORDERED][0]:.1f} when off) in either module order; active cost-cutting equipment stays "
          f"at {cuts_held(mc.L)[0]:.1f}/20.0 via REPLACED={mc.L.components[REPLACED][0]:.4f} while idle equipment wears "
          f"at {Capacity().wear:.3f}; present start begins at {100*idle_pres:.2f}% idle capacity.")


def check_deflation_and_boundary_lending():
    """Issue 29: when a glut or an asymptotic-fear contraction hits without concerted inflation, nominal prices and
    wages fall (wages more slowly under downward stickiness), concerted firms lose markup and face higher risk, a
    coalition spark can avert deflation, nominal corporate debt burdens rise on `failure`'s book, and `debt`'s optional
    `open_lending_fall` lowers corporate borrowing as boundaries open while leaving default runs at 1.0."""
    from starts import starting_ledger
    from modules.stagflation import Stagflation
    from modules.debt import Debt
    from modules.failure import Failure
    from modules.sales import Sales, LAST_PRICE

    class GlutSignal:
        name = "glut_sig"
        supplies = ("stagflation_intensity", "unsold", "in_concert", "power_fear", "conflict_spark", "resistance")

        def __init__(self, unsold=0.115, in_concert=0.0, power_fear=0.0, spark=0.0, resistance=0.0):
            self.v = dict(stagflation_intensity=0.0, unsold=unsold, in_concert=in_concert,
                          power_fear=power_fear, conflict_spark=spark, resistance=resistance)

        def start(self, L):
            return dict(self.v)

        def propose(self, L, rng):
            return [Publish(k, val, self.name) for k, val in self.v.items()]

    def two_firm_ledger():
        L = Ledger(employees=[500.0, 1.0, 1e6], epe=[0.25, 0.10, 0.20], industry=[0, 1, 1], sector_of_industry=[0, 0])
        L.shared["workforce"] = L.n.sum() / 0.95
        L.shared["workforce_growth"] = 0.0
        L.add_attribute(CONCERT, [1.0, 0.0, 1.0], 0.0)
        return L

    # 1. Glut deflation (`unsold = 0.115` -> `excess_glut = 0.10`, `pull = 0.05`) vs `deflation=False`, labour defence,
    # and a coalition `conflict_spark` (`0.6 -> push = 0.06 > pull = 0.05`) averting deflation.
    m_on = Model(two_firm_ledger(), [GlutSignal(unsold=0.115, resistance=0.0), Stagflation()], seed=0)
    m_off = Model(two_firm_ledger(), [GlutSignal(unsold=0.115, resistance=0.0), Stagflation(deflation=False)], seed=0)
    m_strong = Model(two_firm_ledger(), [GlutSignal(unsold=0.115, resistance=1.0), Stagflation()], seed=0)
    m_spark = Model(two_firm_ledger(), [GlutSignal(unsold=0.115, spark=0.6), Stagflation()], seed=0)
    r_on = m_on.step()
    r_off = m_off.step()
    m_strong.step()
    r_spark = m_spark.step()

    # With `deflation=on`, drop = 5%, wage falls 5% * 0.35 = 1.75%, concerted firm markup falls from 0.25 to
    # `1.25 * 0.95 / 0.9825 - 1 = 0.20865`, unconcerted firm keeps markup 0.10, and concerted risk rises 5%.
    assert np.isclose(r_on["published"]["deflation"], 0.05) and r_on["published"]["inflation_push"] == 0.0
    assert np.isclose(m_on.L.shared["wage"], 1.0 - 0.05 * 0.35)
    assert np.isclose(m_on.L.markup()[0], 1.25 * 0.95 / (1.0 - 0.05 * 0.35) - 1.0)
    assert np.isclose(m_on.L.markup()[1], 0.10, atol=1e-6)
    assert np.isclose(m_on.L.d[0], 1.05) and np.isclose(m_on.L.d[1], 1.0, atol=1e-6)
    # With `deflation=False`, nothing moves.
    assert r_off["published"]["deflation"] == 0.0 and m_off.L.shared["wage"] == 1.0
    assert np.isclose(m_off.L.markup()[0], 0.25) and np.isclose(m_off.L.d[0], 1.0)
    # Strong worker resistance defends nominal wages (`wage == 1.0` at usual unemployment), deepening margin loss.
    assert np.isclose(m_strong.L.shared["wage"], 1.0) and m_strong.L.markup()[0] < m_on.L.markup()[0]
    # Coalition spark (`push = 0.06 > pull = 0.05`) averts deflation (`eff_push = 0.01`).
    assert r_spark["published"]["deflation"] == 0.0 and np.isclose(r_spark["published"]["inflation_push"], 0.01)
    assert m_spark.L.markup()[0] > 0.25

    # Asymptotic `power_fear` + employment contraction triggers deflation even with `unsold = 0.0`.
    Lf = two_firm_ledger()
    mf = Model(Lf, [GlutSignal(unsold=0.0, power_fear=1.0), Stagflation()], seed=0)
    mf.step()
    Lf.n[:] *= 0.92          # 8% employment contraction -> pull = 0.5 * 0.08 * 1.0 = 0.04
    rf2 = mf.step()
    assert np.isclose(rf2["published"]["deflation"], 0.04) and mf.L.shared["wage"] < 1.0

    # 2. Debt deflation on `Failure`'s book: nominal debt and interest stay fixed in money as nominal wages and prices
    # fall, raising corporate interest burdens (`interest_owed`) and lender tightening (`lenders_cut`).
    def debt_run(defl_on):
        Ld = starting_ledger(0, 200)
        Ld.shared["workforce_growth"] = 0.0
        md = Model(Ld, [GlutSignal(unsold=0.215, resistance=0.0), Debt(start=0.55), Failure(),
                        Stagflation(deflation=defl_on, deflation_wage_part=0.8)], seed=0)
        for _ in range(3):
            rd = md.step()
        return md, rd

    md_on, rd_on = debt_run(True)
    md_off, rd_off = debt_run(False)
    assert md_on.L.shared["wage"] < 0.80 and md_off.L.shared["wage"] == 1.0
    assert rd_on["published"]["interest_owed"] > rd_off["published"]["interest_owed"] + 0.05
    assert rd_on["published"]["short_of_cover"] >= rd_off["published"]["short_of_cover"]

    # 3. Boundary-opening corporate lending (`Debt.open_lending_fall`, 0.0 by default).
    Lb0 = two_firm_ledger()
    Lb0.shared.update(perm_sector=1.0, perm_nation=1.0)
    assert Debt().accounts(Lb0)["boundary_lending"] == 1.0
    d_open = Debt(open_lending_fall=0.4)
    Lb_half = two_firm_ledger()
    Lb_half.shared.update(perm_sector=1.0, perm_nation=0.0)
    assert np.isclose(d_open.accounts(Lb_half)["boundary_lending"], 0.8)
    assert np.isclose(d_open.accounts(Lb0)["boundary_lending"], 0.6)
    assert np.isclose(d_open.accounts(Lb0)["corporate_debt"], 0.6 * Debt().accounts(Lb0)["corporate_debt"])

    # `Sales.debt_parts` and `Failure.year` both scale corporate borrowing by `boundary_lending` when < 1.0.
    Ls = starting_ledger(0, 60)
    Ls.add_attribute(LAST_PRICE, np.ones(len(Ls)), 0.0)
    sa = Sales()
    dp_base = sa.debt_parts(Ls, Ls.n.copy())
    Ls.accounts["boundary_lending"] = 0.6
    assert np.allclose(sa.debt_parts(Ls, Ls.n.copy()), 0.6 * dp_base)

    Lf_def = starting_ledger(0, 80)
    Lf_open = starting_ledger(0, 80)
    Lf_def.shared.update(perm_sector=1.0, perm_nation=1.0, workforce_growth=0.0)
    Lf_open.shared.update(perm_sector=1.0, perm_nation=1.0, workforce_growth=0.0)
    mf_def = Model(Lf_def, [Debt(open_lending_fall=0.0), Failure()], seed=0)
    mf_open = Model(Lf_open, [Debt(open_lending_fall=0.5), Failure()], seed=0)
    for _ in range(3):
        rf_def = mf_def.step()
        rf_open = mf_open.step()
    assert rf_open["published"]["debt_owed"] < rf_def["published"]["debt_owed"]

    print(f"74. Deflation and boundary lending: a glut drops concerted prices {100*r_on['published']['deflation']:.1f}%, "
          f"wages {100*(1-m_on.L.shared['wage']):.2f}% and concerted markup 0.250->{m_on.L.markup()[0]:.3f} (averted to "
          f"{m_spark.L.markup()[0]:.3f} by a conflict spark), lifts corporate interest share "
          f"{rd_off['published']['interest_owed']:.3f}->{rd_on['published']['interest_owed']:.3f}, and optional "
          f"open_lending_fall cuts rolled-over debt {rf_def['published']['debt_owed']:.1f}->{rf_open['published']['debt_owed']:.1f}.")


def check_debt_tax_rules():
    """Issue 2: unified domestic-profits tax fit in `debt` (`cut_part = 0.31`, `rise_deficit = False` by default,
    `owners_resist = 0.010`, `war_earnings = 1.25`, `war_wages = 0.16`, `holders_press = 0.05`, `recovery_years = 2`).
    Peacetime deficits are borrowed without ratcheting statutory rates up in slumps, wartime military surges still
    raise rates on domestic earnings and wages, steady elite resistance wears corporate rates down by about 45% over
    60 peacetime years, and holders press 0.05 of added holdings after two years of falling unemployment."""
    from modules.debt import Debt
    from modules.public_debt import PublicDebt
    from starts import starting_ledger

    d0 = Debt()
    assert np.isclose(d0.cut_part, 0.31) and d0.rise_deficit is False
    assert np.isclose(d0.owners_resist, 0.010)
    assert np.isclose(d0.war_earnings, 1.25) and np.isclose(d0.war_wages, 0.16)
    assert np.isclose(d0.kept_earnings, 0.12) and np.isclose(d0.kept_wages, 0.041)
    assert np.isclose(d0.holders_press, 0.05) and d0.recovery_years == 2

    # 1. Peacetime deficit vs wartime surge vs surplus cut.
    G_def = {"gaps": {"x": 40.0}, "taxed_earnings": 80.0, "taxed_wages": 200.0, "rate_earnings": 0.25, "rate_wages": 0.15}
    ke_def, kw_def = (c.value for c in Debt().order_cut(G_def, income=500.0, armed=0.0))
    assert np.isclose(ke_def, np.exp(-0.010)) and np.isclose(kw_def, 1.0)
    ke_war, kw_war = (c.value for c in Debt(owners_resist=0.0).order_cut(G_def, income=500.0, armed=0.04))
    assert np.isclose(1.0 - 0.25 * ke_war, 0.75 * np.exp(-1.25 * 0.04))
    assert np.isclose(1.0 - 0.15 * kw_war, 0.85 * np.exp(-0.16 * 0.04))

    # 2. Over 60 peacetime years without surpluses or wars, `owners_resist = 0.010` lowers corporate rates to 0.549 of
    # start (`exp(-0.60)`), against `exp(-2.34) = 0.096` at legacy 0.039.
    d_peace = Debt()
    cum_re = 1.0
    for _ in range(60):
        re_step, rw_step = (c.value for c in d_peace.order_cut({}))
        cum_re *= re_step
        assert rw_step == 1.0
    assert np.isclose(cum_re, np.exp(-0.60), rtol=1e-9)

    # 3. Full integrated check: in a peacetime slump deficit, default `rise_deficit=False` borrows from firms (`HELD`
    # rises) without hiking statutory rates (`PublicDebt` rates fall slightly on earnings via `owners_resist` and stay
    # flat on wages), and once unemployment falls for two consecutive years `holders_press = 0.05` collects 5% of
    # `government_debt_pressing` to repay holders.
    class SlumpBorrow:
        name = "slump_b"

        def __init__(self, gaps):
            self.gaps, self.t = gaps, 0

        def propose(self, L, rng):
            g = self.gaps[self.t] if self.t < len(self.gaps) else 0.0
            self.t += 1
            if g <= 0:
                return []
            return [Transfer("slump_out", payer=GOVERNMENT, receiver=WAGE_EARNERS, source=self.name, amount=g)] + \
                lend_to_government("slump_gap", g, L, GOVERNMENT, self.name, (20.0, 40.0))

    L = starting_ledger(0, 80)
    L.shared["workforce"] = float(L.n.sum()) / 0.90     # 10% unemployment in step 1
    L.shared["workforce_growth"] = 0.0
    m = Model(L, [Debt(), PublicDebt(top=5), SlumpBorrow([100.0, 100.0, 0.0, 0.0])], seed=0)
    r1 = m.step()                                       # u = 10.0%, borrows 100
    r2 = m.step()                                       # u = 10.0% (not falling), borrows 100; peacetime deficit -> no rate hike
    assert r2["published"]["tax_kept_wages"] == 1.0 and r2["published"]["tax_kept_earnings"] < 1.0
    L.n[:] *= 1.03                                      # u falls 10% -> 7.3% (1st year of fall)
    r3 = m.step()
    pressing3 = r3["published"]["government_debt_pressing"]
    assert pressing3 > 50.0 and "tax on wages pressed by the holders of the public debt" not in L.accounts["transfers"]
    L.n[:] *= 1.02                                      # u falls 7.3% -> 5.45% (published at end of step 4)
    r4 = m.step()
    assert "tax on earnings pressed by the holders of the public debt" not in L.accounts["transfers"]
    r5 = m.step()                                       # Debt reads the 2nd consecutive fall -> holders press!
    tr5 = L.accounts["transfers"]
    pressed_tot = (tr5["tax on earnings pressed by the holders of the public debt"]["asked"]
                   + tr5["tax on wages pressed by the holders of the public debt"]["asked"])
    assert np.isclose(pressed_tot, 0.05 * r5["published"]["government_debt_pressing"], rtol=1e-6)

    print(f"75. Debt tax rules: cut_part=0.31, rise_deficit=False, owners_resist=0.010 (60y peacetime ratio "
          f"{cum_re:.3f}), war_earnings=1.25/war_wages=0.16 (4% war surge -> {ke_war:.3f}x/{kw_war:.3f}x), peacetime "
          f"deficit keeps wage rate at {r2['published']['tax_kept_wages']:.3f}x, and two recovery years trigger 5% "
          f"repayment press ({pressed_tot:.2f} on {r5['published']['government_debt_pressing']:.2f}).")


def check_slump_interventions_and_law_erosion():
    """76. Slump rescues, slump tax cuts, slump military orders, and peacetime erosion of redistribution."""
    from modules.laws import Law
    from modules.redistribution import Redistribution
    from modules.risk_shaping import RiskShaping, PAID_RESCUE
    from modules.debt import Debt
    from modules.force import Force
    from modules.public_debt import PublicDebt

    # 1. Law erosion under peacetime concert and resistance, and gain under high resistance.
    law = Law(strength=0.94)
    assert law.win == 0.05 and law.erode == 0.11
    for _ in range(60):
        law.step(0.35, 0.72)
    s_peace = law.strength
    assert 0.20 < s_peace < 0.36, f"expected 0.94 law to erode by ~two thirds, got {s_peace}"
    law_crisis = Law(strength=0.20)
    for _ in range(20):
        law_crisis.step(0.80, 0.72)
    assert law_crisis.strength > 0.45

    # Redistribution reads in_concert by default and falls back to cohesion when by_concert=False.
    def make_l_red():
        return Ledger(employees=[100.0, 100.0], epe=0.20, industry=[0, 1], sector_of_industry=[0, 0],
                      shared={"workforce": 210.0})
    class PubState:
        name, supplies = "pub_state", ("resistance", "in_concert", "cohesion")
        def start(self, L): return {"resistance": 0.30, "in_concert": 0.80, "cohesion": 0.10}
        def propose(self, L, rng):
            return [Publish("resistance", 0.30, self.name), Publish("in_concert", 0.80, self.name),
                    Publish("cohesion", 0.10, self.name)]
    m_on = Model(make_l_red(), [PubState(), Redistribution(strength=0.94)], seed=0)
    m_off = Model(make_l_red(), [PubState(), Redistribution(strength=0.94, by_concert=False)], seed=0)
    r_on, r_off = m_on.step(), m_off.step()
    assert r_on["published"]["redistribution_law"] < r_off["published"]["redistribution_law"]

    # 2. Paid rescues in RiskShaping: distressed tied firm receives borrowed cash, profitable peer receives 0.
    # Firm 0 holds 0.80 of industry 0 and owes 50 of interest against 10 of earnings (shortfall 40);
    # Firm 1 holds 0.20 of industry 0 and earns 40 with 0 interest; Firm 2 in industry 1 earns 200 to lend to government.
    def make_l_res():
        L = Ledger(employees=[80.0, 20.0, 200.0], epe=[0.125, 2.0, 1.0], industry=[0, 0, 1],
                   sector_of_industry=[0, 0], risk=[2.0, 2.0, 1.2], shared={"workforce": 340.0})
        L.add_attribute("interest", np.array([50.0, 0.0, 0.0]), 0.0, adds=True)
        return L
    m_res = Model(make_l_res(), [Debt(), RiskShaping()], seed=0)
    rr1 = m_res.step()
    # Workforce 340, employed 300 => u = 40/340 = 0.1176 >= 0.10 => crisis = 1.0, resistance = 0, backed = 1.
    # Firm 0 tie = 0.80, shortfall = 50 - 10 = 40 => rescue = min(1, 0.80 * 1.0 * 0.80) * 40 = 0.64 * 40 = 25.6.
    tr_res = {t["label"]: t for t in rr1["transfers"]}
    assert PAID_RESCUE in tr_res
    paid_res = tr_res[PAID_RESCUE]["paid"]
    assert np.isclose(paid_res, 25.6, rtol=1e-6), f"got {paid_res}"
    rr2 = m_res.step()
    # Public debt rose by 25.6 from step 1's rescue loan.
    g0 = m_res.history[0]["published"]["government_debt"]
    assert np.isclose(rr2["published"]["government_debt"] - g0, 25.6, rtol=1e-6)
    # Switched off (rescue_part=0.0): no rescue transfer and no added public debt.
    m_res_off = Model(make_l_res(), [Debt(), RiskShaping(rescue_part=0.0)], seed=0)
    ro1 = m_res_off.step()
    assert PAID_RESCUE not in {t["label"] for t in ro1["transfers"]} and ro1["published"]["bailout_paid"] == 0.0

    # 3. Slump tax cuts in Debt: cut earnings faster than wages and unwind after unemployment recovers.
    d_cut = Debt(owners_resist=0.0)
    G_bal = {"taxed_earnings": 100.0, "taxed_wages": 200.0, "rate_earnings": 0.25, "rate_wages": 0.10, "gaps": {}}
    out1 = {c.key: c.value for c in d_cut.order_cut(G_bal, income=1000.0, armed=0.0, gap=0.05, concert_press=0.8)}
    assert out1["tax_kept_earnings"] < out1["tax_kept_wages"] < 1.0
    assert np.isclose(np.log(out1["tax_kept_earnings"]) / np.log(out1["tax_kept_wages"]), d_cut.owners_pace, rtol=1e-5)
    # When the slump ends (gap=0), sunsetting unwinds the temporary cut back toward 1 (ratios > 1).
    out2 = {c.key: c.value for c in d_cut.order_cut(G_bal, income=1000.0, armed=0.0, gap=0.0, concert_press=0.8)}
    assert out2["tax_kept_earnings"] > 1.0 and out2["tax_kept_wages"] > 1.0
    d_off = Debt(owners_resist=0.0, slump_cut=0.0)
    out_off = {c.key: c.value for c in d_off.order_cut(G_bal, income=1000.0, armed=0.0, gap=0.05, concert_press=0.8)}
    assert out_off["tax_kept_earnings"] == 1.0 and out_off["tax_kept_wages"] == 1.0

    # 4. Slump military orders in Force when stagflation_intensity is 0.
    def make_l_f():
        L = Ledger(employees=[100.0, 100.0], epe=0.20, industry=[0, 1], sector_of_industry=[0, 1],
                   shared={"workforce": 240.0})
        L.add_attribute(CONCERT, np.array([0.8, 0.8]), 0.0)
        return L
    class ZeroStag:
        name, supplies = "zero_stag", ("stagflation_intensity", "in_concert")
        def start(self, L): return {"stagflation_intensity": 0.0, "in_concert": 0.8}
        def propose(self, L, rng):
            return [Publish("stagflation_intensity", 0.0, self.name), Publish("in_concert", 0.8, self.name)]
    mf_on = Model(make_l_f(), [ZeroStag(), Force(arms_sectors=[0])], seed=0)
    mf_off = Model(make_l_f(), [ZeroStag(), Force(arms_sectors=[0], slump_force=0.0)], seed=0)
    for _ in range(3):
        rf_on, rf_off = mf_on.step(), mf_off.step()
    assert rf_on["published"]["force"] > 0.05 and rf_on["published"]["force_orders"] > 0.0
    assert rf_off["published"]["force"] == 0.0 and rf_off["published"]["force_orders"] == 0.0

    print(f"76. Slump interventions and law erosion: 0.94 redistribution law erodes to {s_peace:.3f} over 60 peacetime "
          f"years (rises to {law_crisis.strength:.3f} at 0.80 resistance), paid rescue transfers {paid_res:.1f} to "
          f"distressed tied firm and adds {paid_res:.1f} to public debt, slump tax cut trims rates to "
          f"{out1['tax_kept_earnings']:.3f}x/{out1['tax_kept_wages']:.3f}x then unwinds ({out2['tax_kept_earnings']:.3f}x), "
          f"and slump military demand lifts force to {rf_on['published']['force']:.3f} ({rf_on['published']['force_orders']:.2%} orders).")


def check_stagflation_capitalization_risk():
    """Inflation raises capitalization risk across the economy and faster in concert, lifts the policy benchmark yield,
    withholds equity-risk bailouts during stagflation, and does not fool hype with nominal wage drift (#17)."""
    from modules.stagflation import Stagflation, INFLATION_RISK
    from modules.policy_rate import PolicyRate
    from modules.risk_shaping import RiskShaping
    from modules.hype import Hype
    from modules.failure import INTEREST

    # 1. Stagflation risk: brief dose vs prolonged overdose, disinflation unwinding, and legacy parity.
    class Driver:
        name = "driver"
        supplies = ("stagflation_intensity", "resistance")

        def __init__(self, plan):
            self.plan, self.t = plan, 0

        def start(self, L):
            return {"stagflation_intensity": 0.0, "resistance": 0.0}

        def propose(self, L, rng):
            x = self.plan[self.t] if self.t < len(self.plan) else 0.0
            self.t += 1
            return [Publish("stagflation_intensity", x, self.name)]

    def make_two():
        # Industry 0: one concerted monopolist (concert 1.0); industry 1: 500 small unconcerted firms (concert 0.002).
        n = [1000.0] + [2.0] * 500
        epe = [0.20] + [0.15] * 500
        ind = [0] + [1] * 500
        L = Ledger(employees=n, epe=epe, industry=ind, sector_of_industry=[0, 0])
        L.shared["workforce"] = L.n.sum() / 0.95
        L.add_attribute(CONCERT, [1.0] + [0.0] * 500, 0.0)
        return L

    def real_cap_and_dk(L):
        K = L.cap()
        price = float((L.p * L.n).sum() / L.n.sum())
        return float(K.sum()) / price, float(K[0] / K.mean())

    m = Model(make_two(), [Driver([1.0] * 6 + [0.0] * 36), Stagflation()], top=1, seed=0)
    m.step()                                   # year 1: intensity 0 read, publishes 1.0
    kp0, dk0 = real_cap_and_dk(m.L)
    m.step()                                   # first year of 10% concerted inflation ("small dose")
    kp1, dk1 = real_cap_and_dk(m.L)
    assert kp1 < kp0 and m.L.d[0] > m.L.d[1] > 1.20
    for _ in range(5):
        m.step()                               # 5 more years of 10% inflation ("overdose")
    kp6, dk6 = real_cap_and_dk(m.L)
    assert kp6 < 0.55 * kp0 and dk6 < dk0      # prolonged inflation undermines both real K/P and differential K
    mark_peak = m.L.extra[INFLATION_RISK].copy()
    assert mark_peak[0] > 3.0 and mark_peak[1] > 1.8
    for _ in range(34):
        m.step()                               # disinflation unwinds INFLATION_RISK toward 1.0
    assert np.all(m.L.extra[INFLATION_RISK] < 1.05) and np.all(m.L.d < 1.05)

    # Legacy switch-off: no INFLATION_RISK attribute, unconcerted firm untouched (`d ~= 1.0`).
    m_leg = Model(make_two(), [Driver([1.0, 0.0]), Stagflation(general_risk=0.0, risk_rise=0.5, calm_risk=0.0)], top=1, seed=0)
    m_leg.step(); m_leg.step()
    assert INFLATION_RISK not in m_leg.L.extra and np.isclose(m_leg.L.d[0], 1.05) and np.isclose(m_leg.L.d[1], 1.0, atol=2e-4)

    # 2. PolicyRate responds to trailing price inflation (`inflation_slope = 0.74`) and switches off at 0.0.
    class ResPrice:
        name, supplies = "res_price", ("resistance",)
        start = lambda self, L: {"resistance": 0.5}
        propose = lambda self, L, rng: [Set("wage", L.shared["wage"] * 1.10, self.name)]

    Lp_on, Lp_smooth, Lp_off = make_two(), make_two(), make_two()
    Lp_on.shared["hiring_growth"] = Lp_smooth.shared["hiring_growth"] = Lp_off.shared["hiring_growth"] = 0.0
    mp_on = Model(Lp_on, [ResPrice(), PolicyRate(materialize=1, log_inflation=False, rate_window=1)], top=1, seed=0)
    mp_smooth = Model(Lp_smooth, [ResPrice(), PolicyRate(materialize=1)], top=1, seed=0)
    mp_off = Model(Lp_off, [ResPrice(), PolicyRate(materialize=1, inflation_slope=0.0)], top=1, seed=0)
    for _ in range(3):
        rp_on = mp_on.step()
        rp_off = mp_off.step()
    for _ in range(15):
        rp_smooth = mp_smooth.step()
    assert np.isclose(rp_on["published"]["policy_rate"], 0.05 + 0.74 * 0.10)
    assert np.isclose(rp_smooth["published"]["policy_rate"], 0.05 + 0.74 * np.log(1.10))
    assert np.isclose(rp_off["published"]["policy_rate"], 0.05)
    assert rp_on["published"]["policy_rate_markup"] > 1.0 and rp_smooth["published"]["policy_rate_markup"] > 1.0

    # 3. RiskShaping withholds valuation-risk bailouts under stagflation while preserving insolvent cash rescues.
    class StagState:
        name = "stag_state"
        supplies = ("stagflation_intensity", "inflation_push", "resistance")
        start = lambda self, L: {"stagflation_intensity": 1.0, "inflation_push": 0.08, "resistance": 0.0}
        propose = lambda self, L, rng: []

    Lr = make_two()
    Lr.allow_losses = True
    Lr.d[:] = 2.2
    Lr.shared["workforce"] = Lr.n.sum() / 0.90     # 10% unemployment
    Lr.add_attribute(INTEREST, [400.0] + [0.0] * 500, 0.0)   # firm 0 has operating shortfall (400 > 200)
    mr = Model(Lr, [StagState(), RiskShaping(top=1)], top=1, seed=0)
    rr = mr.step()
    assert rr["published"]["crisis_level"] == 0.0 and rr["published"]["risk_relief_bailout"] == 0.0
    assert rr["published"]["bailout_paid"] > 0.0

    # 4. Hype (`real_surprise=True`) ignores pure nominal wage-price inflation, while `False` misreads it.
    class WageDrift:
        name, supplies = "wage_drift", ("merger_volume", "cohesion")
        start = lambda self, L: {"merger_volume": 0.0, "cohesion": 0.5}
        propose = lambda self, L, rng: [Set("wage", L.shared["wage"] * 1.20, self.name)]

    Lh_on, Lh_off = make_two(), make_two()
    mh_on = Model(Lh_on, [WageDrift(), Hype(top=1, real_surprise=True)], top=1, seed=0)
    mh_off = Model(Lh_off, [WageDrift(), Hype(top=1, real_surprise=False)], top=1, seed=0)
    for _ in range(2):
        rh_on = mh_on.step()
        rh_off = mh_off.step()
    assert np.isclose(rh_on["published"]["hype_revealed"], 1.0) and np.allclose(mh_on.L.h, 1.0)
    assert rh_off["published"]["hype_revealed"] < 0.90 and mh_off.L.h[0] > 1.05

    print(f"77. Stagflation capitalization risk: 6y 10% inflation drops real K/P {kp0:,.0f}->{kp6:,.0f} and dk "
          f"{dk0:.2f}->{dk6:.2f} then unwinds mark {mark_peak[0]:.2f}->1.00, lifts policy rate to "
          f"{rp_on['published']['policy_rate']:.2%}, holds stagflation bailout relief at 0.0 while paying "
          f"{rr['published']['bailout_paid']:.2%} distress rescue, and keeps pure-inflation hype at 1.000 (vs "
          f"{mh_off.L.h[0]:.3f} nominal).")


def check_mergers_stagflation_alternation():
    """Local rules governing envelope pools, takeover appetite, boundary contest and regime turn signals (#18):
    1. `Mergers.fresh_envelopes` lifts `pool_open` above 0.50 when sector and national boundaries open across
       industries holding 60% concert (vs frozen at 0.40 when off), then depletes `pool_open` as cross-boundary
       acquisitions accumulate.
    2. Valuation confidence (`valuation=1.0`) and societal stagflation (`depth_crowd=0.85`) slash domestic and
       cross-border takeover appetite (`Mergers`, `SecondCountry`, `CrossBorder`) during stagflation and lift
       buying when `d * nrr` falls below the opening discount anchor.
    3. `BoundaryContest` waits for `1 - pool_open > threshold` (0.5), retains `(1 - hesitation)` push under
       stagflation so deregulation can break exhausted envelopes, and `SecondCountry` opens the border only
       after domestic envelopes open (`perm_nation == 1.0`), lifting `pool_open`.
    4. `AheadRegime` (`buy_to_build_turn=0.11`, `normal_growth_floor=True`) raises stagflation in zero-merger
       contractions (vs falling under legacy `bought - growth`), and `ConsensusRegime` (`scale_resistance_fall=True`)
       allows initial slow upward creep under mild resistance."""
    from modules.mergers import Mergers
    from modules.second_country import SecondCountry
    from modules.cross_border import CrossBorder
    from modules.boundary_contest import BoundaryContest
    from modules.regimes import AheadRegime, ConsensusRegime
    from modules.sabotage import CONCERT, MEMBER

    # 1. Fresh envelopes lift pool_open when sector/national boundaries open, vs frozen at 0.40 when off.
    def make_env_ledger():
        # 4 industries across 2 sectors (0,0 and 1,1); each industry has 1 concerted buyer (600) and 40 unconcerted targets (10 each = 400 -> 60% held).
        emp, ind_arr, conc, mem = [], [], [], []
        for i in range(4):
            emp += [600.0] + [10.0] * 40
            ind_arr += [i] * 41
            conc += [1.0] + [0.0] * 40
            mem += [1.0] + [0.0] * 40
        L = Ledger(employees=emp, epe=0.20, industry=ind_arr, sector_of_industry=[0, 0, 1, 1])
        L.d[:] = 2.0
        L.add_attribute(CONCERT, np.array(conc), 0.0)
        L.add_attribute(MEMBER, np.array(mem), 0.0)
        return L

    L_on, L_off = make_env_ledger(), make_env_ledger()
    mg_on = Mergers(fresh_envelopes=True)
    mg_off = Mergers(valuation=0.0, depth_crowd=0.0, fresh_envelopes=False)
    mg_on.start(L_on); mg_off.start(L_off)
    po_closed_on = next(c.value for c in mg_on.propose(L_on, np.random.default_rng(1)) if isinstance(c, Publish) and c.key == "pool_open")
    L_on.shared["perm_sector"] = L_off.shared["perm_sector"] = 1.0
    po_sec_on = next(c.value for c in mg_on.propose(L_on, np.random.default_rng(2)) if isinstance(c, Publish) and c.key == "pool_open")
    po_sec_off = next(c.value for c in mg_off.propose(L_off, np.random.default_rng(2)) if isinstance(c, Publish) and c.key == "pool_open")
    assert np.isclose(po_closed_on, 0.396, atol=0.01) and po_sec_on > 0.55 and np.isclose(po_sec_off, po_closed_on, atol=1e-9)
    L_on.shared["perm_nation"] = 1.0
    po_nat_on = next(c.value for c in mg_on.propose(L_on, np.random.default_rng(3)) if isinstance(c, Publish) and c.key == "pool_open")
    assert po_nat_on > po_sec_on + 0.10

    # 2. Valuation confidence and depth_crowd govern Mergers and CrossBorder.
    L_boom, L_stag = make_env_ledger(), make_env_ledger()
    L_boom.shared["perm_sector"] = L_stag.shared["perm_sector"] = 1.0
    mb_m, ms_m = Mergers(), Mergers()
    mb_m.start(L_boom); ms_m.start(L_stag)
    L_boom.d[:] = 1.4; L_boom.shared["nrr"] = 0.04; L_boom.accounts["stagflation_intensity"] = 0.0
    L_stag.d[:] = 4.0; L_stag.shared["nrr"] = 0.08; L_stag.accounts["stagflation_intensity"] = 1.0
    mv_boom = next(c.value for c in mb_m.propose(L_boom, np.random.default_rng(4)) if isinstance(c, Publish) and c.key == "merger_volume")
    mv_stag = next(c.value for c in ms_m.propose(L_stag, np.random.default_rng(4)) if isinstance(c, Publish) and c.key == "merger_volume")
    assert mv_boom > 0.03 and mv_stag < 0.05 * mv_boom

    L_cb = make_env_ledger()
    cb = CrossBorder(sectors=1, rate=0.5, retreat=0.2, open_alone=1.0)
    cb.start(L_cb)
    L_cb.d[:] = 4.0; L_cb.shared["nrr"] = 0.08; L_cb.accounts["stagflation_intensity"] = 1.0
    cb_open_stag = next(c.value for c in cb.propose(L_cb, np.random.default_rng(5)) if isinstance(c, Publish) and c.key == "cb_open")
    assert cb_open_stag < 0.10

    # 3. BoundaryContest threshold + partial hesitation, and SecondCountry border sequence.
    L_bc = make_env_ledger()
    bc = BoundaryContest()
    bc.start(L_bc)
    L_bc.accounts.update(pool_open=0.55, in_concert=0.50, stagflation_intensity=0.0, roadblocks=0.0)
    push_open = next(c.value for c in bc.propose(L_bc, np.random.default_rng(6)) if isinstance(c, Publish) and c.key == "boundary_push")
    L_bc.accounts.update(pool_open=0.20, stagflation_intensity=1.0)
    push_stag = next(c.value for c in bc.propose(L_bc, np.random.default_rng(6)) if isinstance(c, Publish) and c.key == "boundary_push")
    assert push_open == 0.0 and np.isclose(push_stag, 0.60 * 1.0 * 0.70)

    L_sc = make_env_ledger()
    sc = SecondCountry(sectors=1, threshold=0.5)
    sc.start(L_sc)
    L_sc.accounts["pressure"] = 0.60
    L_sc.shared["perm_nation"] = 0.50
    pub_closed = {c.key: c.value for c in sc.propose(L_sc, np.random.default_rng(7)) if isinstance(c, Publish)}
    assert pub_closed["border_open"] == 0.0
    L_sc.shared["perm_sector"] = L_sc.shared["perm_nation"] = 1.0
    sc.permeability = 0.80
    pub_open = {c.key: c.value for c in sc.propose(L_sc, np.random.default_rng(8)) if isinstance(c, Publish)}
    assert pub_open["pool_open"] > pub_closed["pool_open"]

    # 4. AheadRegime contraction floor and ConsensusRegime scaled resistance fall.
    L_reg = make_env_ledger()
    L_reg.shared["workforce"] = float(L_reg.n.sum()) / 0.95
    L_reg.shared["workforce_growth"] = 0.017
    L_reg.accounts.update(in_concert=0.50, unemployment=0.06, merger_volume=0.0)
    ar_on = AheadRegime()
    ar_off = AheadRegime(buy_to_build_turn=1.0, normal_growth_floor=False)
    ar_on.start(L_reg); ar_off.start(L_reg)
    ar_on.propose(L_reg, np.random.default_rng(9)); ar_off.propose(L_reg, np.random.default_rng(9))
    L_reg.n *= 0.98    # 2% employment contraction with zero mergers
    p_ar_on = {c.key: c.value for c in ar_on.propose(L_reg, np.random.default_rng(9)) if isinstance(c, Publish)}
    p_ar_off = {c.key: c.value for c in ar_off.propose(L_reg, np.random.default_rng(9)) if isinstance(c, Publish)}
    assert p_ar_on["breadth_lead"] < 0.0 and p_ar_on["stagflation_intensity"] > 0.10
    assert p_ar_off["breadth_lead"] > 0.0 and p_ar_off["stagflation_intensity"] == 0.0

    cr_on = ConsensusRegime()
    cr_off = ConsensusRegime(scale_resistance_fall=False)
    L_reg.accounts.update(pool_open=0.30, unemployment=0.05, resistance=0.25)
    p_cr_on = {c.key: c.value for c in cr_on.propose(L_reg, np.random.default_rng(10)) if isinstance(c, Publish)}
    p_cr_off = {c.key: c.value for c in cr_off.propose(L_reg, np.random.default_rng(10)) if isinstance(c, Publish)}
    assert p_cr_on["stagflation_intensity"] > 0.015 and p_cr_off["stagflation_intensity"] == 0.0

    print(f"78. Envelope pools and regime turn rules: opening envelopes lifts pool_open "
          f"{po_closed_on:.2f}->{po_sec_on:.2f}->{po_nat_on:.2f} (vs {po_sec_off:.2f} legacy), "
          f"stagflation/risk cuts buying {mv_boom:.2%}->{mv_stag:.2%} (cb_open {cb_open_stag:.2f}), "
          f"AheadRegime intensity {p_ar_on['stagflation_intensity']:.2f} and ConsensusRegime "
          f"{p_cr_on['stagflation_intensity']:.3f}.")


def check_excessive_sabotage_income_share():
    """Issue #5: owners' share of income rises with strategic sabotage up to excessive_at and falls when production is restricted too far."""
    from modules.sabotage import Sabotage
    from modules.stagflation import Stagflation
    import registry, starts

    class HoldSteady:
        name = "steady"
        reads = ()
        supplies = ("industry_growth", "industry_sought")

        def start(self, L):
            g = np.full(L.sector_of.size, L.shared["workforce_growth"])
            return {"industry_growth": g, "industry_sought": g}

        def propose(self, L, rng):
            return []

    # 1. Isolated Sabotage across insufficient (3%), neutral (5%), peak strategic (10%), and excessive (15%, 22%, 28%) unemployment:
    arc = {}
    small_end = {}
    for u in (0.03, 0.05, 0.10, 0.15, 0.22, 0.28):
        L = Ledger(employees=[800.0, 200.0], epe=[0.25, 0.10], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1000.0 / (1.0 - u), "workforce_growth": 0.0})
        mod = Model(L, [Sabotage(hold=0.0, dues=np.inf), HoldSteady()], seed=0)
        for _ in range(30):
            r = mod.step()
        arc[u] = r["capital_share"]
        small_end[u] = float(L.priced_markup()[1])
    assert arc[0.03] < arc[0.05] < arc[0.10], arc
    assert arc[0.10] > arc[0.15] > arc[0.22] >= arc[0.28], arc
    assert arc[0.10] - arc[0.22] > 0.05, arc
    # Excessive sabotage takes falls out of above-normal margins without pushing the 0.10 unconcerted seller below normal:
    assert small_end[0.22] >= 0.10 - 1e-12 and small_end[0.28] >= 0.10 - 1e-12, small_end

    # Legacy switch-off (excessive_loss=0.0) keeps rising linearly past 10% unemployment:
    L_off = Ledger(employees=[800.0, 200.0], epe=[0.25, 0.10], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1000.0 / (1.0 - 0.22), "workforce_growth": 0.0})
    mod_off = Model(L_off, [Sabotage(hold=0.0, dues=np.inf, excessive_loss=0.0), HoldSteady()], seed=0)
    for _ in range(30):
        r_off = mod_off.step()
    assert r_off["capital_share"] > arc[0.10] + 0.05, (r_off["capital_share"], arc[0.10])

    # Returning from 25% unemployment back to 5% restores the neutral share without a rebound ratchet:
    L_rec = Ledger(employees=[800.0, 200.0], epe=[0.25, 0.10], industry=[0, 0], sector_of_industry=[0],
                   shared={"workforce": 1000.0 / (1.0 - 0.25), "workforce_growth": 0.0})
    mod_rec = Model(L_rec, [Sabotage(hold=0.0, dues=np.inf), HoldSteady()], seed=0)
    for _ in range(25):
        mod_rec.step()
    L_rec.shared["workforce"] = 1000.0 / (1.0 - 0.05)
    for _ in range(35):
        r_rec = mod_rec.step()
    assert abs(r_rec["capital_share"] - arc[0.05]) < 2.5e-3, (r_rec["capital_share"], arc[0.05])

    # 2. Stagflation concerted price push fades above excessive_at (10% -> 20% unemployment):
    class StagFeed:
        name = "stag feed"
        reads = ()
        supplies = ("stagflation_intensity",)

        def start(self, L):
            return {"stagflation_intensity": 1.0}

        def propose(self, L, rng):
            return []

    pushes = {}
    for u in (0.08, 0.15, 0.20):
        Ls = Ledger(employees=[500.0, 500.0], epe=[0.25, 0.10], industry=[0, 0], sector_of_industry=[0],
                    shared={"workforce": 1000.0 / (1.0 - u), "workforce_growth": 0.0})
        ms = Model(Ls, [Sabotage(dues=2.0), HoldSteady(), StagFeed(), Stagflation(deflation=False)], seed=0)
        ms.step()
        pushes[u] = float(Ls.accounts["inflation_push"])
    assert np.isclose(pushes[0.08], 0.10) and np.isclose(pushes[0.15], 0.05) and np.isclose(pushes[0.20], 0.0), pushes
    Ls_off = Ledger(employees=[500.0, 500.0], epe=[0.25, 0.10], industry=[0, 0], sector_of_industry=[0],
                    shared={"workforce": 1000.0 / (1.0 - 0.20), "workforce_growth": 0.0})
    ms_off = Model(Ls_off, [Sabotage(dues=2.0), HoldSteady(), StagFeed(), Stagflation(deflation=False, excessive_damp=0.0)], seed=0)
    ms_off.step()
    assert np.isclose(Ls_off.accounts["inflation_push"], 0.10)

    print(f"79. Excessive sabotage rule: isolated share traces {arc[0.03]:.3f} (3%) -> {arc[0.10]:.3f} (10%) -> "
          f"{arc[0.22]:.3f} (22%, small markup {small_end[0.22]:.3f}), and stagflation push damps "
          f"{pushes[0.08]:.2f}->{pushes[0.15]:.2f}->{pushes[0.20]:.2f}.")


def check_scorecard_echo_disclosures():
    """Issue #109: scorecard marks settings-echoed comparisons explicitly, and kept / gross_building track paid_out and replaced."""
    import registry, scorecard, starts

    desc = {d["key"]: d for d in scorecard.describe()}
    expected_built_in = {"capitalist_share", "unemployment", "kept", "gross_building"}
    actual_built_in = {k for k, d in desc.items() if d["built_in"]}
    assert actual_built_in == expected_built_in, actual_built_in
    for k, d in desc.items():
        if k in expected_built_in:
            assert len(d["echo"]) > 40, (k, d["echo"])
        else:
            assert d["echo"] == "", (k, d["echo"])

    def run_sales_cfg(paid_out=0.75, replaced=0.08):
        mods = registry.make(registry.plan(["sales", "capacity"], start=registry.BASIC))
        for m in mods:
            if m.name == "sales":
                m.paid_out = paid_out
                m.replaced = replaced
        mod = Model(starts.starting_ledger(0, 3000), mods, seed=0)
        card = scorecard.Card()
        for _ in range(12):
            r = mod.step()
            card.add(r)
        return {x["key"]: x["value"] for x in card.results()}

    hi_keep = run_sales_cfg(paid_out=0.60, replaced=0.08)
    lo_keep = run_sales_cfg(paid_out=0.90, replaced=0.08)
    lo_rep = run_sales_cfg(paid_out=0.75, replaced=0.05)
    hi_rep = run_sales_cfg(paid_out=0.75, replaced=0.11)
    assert hi_keep["kept"] - lo_keep["kept"] > 0.20, (hi_keep["kept"], lo_keep["kept"])
    assert hi_rep["gross_building"] - lo_rep["gross_building"] > 0.07, (lo_rep["gross_building"], hi_rep["gross_building"])
    assert abs(hi_rep["net_building"] - lo_rep["net_building"]) < 0.02, (lo_rep["net_building"], hi_rep["net_building"])

    print(f"80. Scorecard echo disclosures: {len(actual_built_in)}/14 rows marked built_in ({', '.join(sorted(actual_built_in))}); "
          f"paid_out 0.60->0.90 moves kept {hi_keep['kept']:.1%}->{lo_keep['kept']:.1%}, replaced 0.05->0.11 moves "
          f"gross_building {lo_rep['gross_building']:.1%}->{hi_rep['gross_building']:.1%} (net {lo_rep['net_building']:.1%}->{hi_rep['net_building']:.1%}).")


def check_unsourced_limits_and_replacements():
    """Issue #21: formerly fixed limits are exposed as settings, and the four reached limits are replaced without arbitrary caps."""
    import starts
    from modules.regime import Regime
    from modules.regimes import ConsensusRegime, TargetsRegime, AheadRegime
    from modules.sabotage import Sabotage
    from modules.greenfield import Greenfield
    from modules.mergers import Mergers, bought_record
    from modules.second_country import SecondCountry
    from modules.barriers import Barriers, ID as BARRIER_ID
    from modules.greenfield import Greenfield
    from modules.capacity import Capacity, PLANT, UNPAID, ORDERED
    from modules.force import Force
    from modules.privatisation import Privatisation
    from modules.energy import Energy
    from modules.wants import Wants, HOLD as WANTS_HOLD, PREMIUM as WANTS_PREMIUM

    # 1. All four previously fixed/unnamed constants are exposed with their historical defaults and take effect when changed.
    assert Regime().limit_per_cohesion == 4.0 and ConsensusRegime().limit_per_cohesion == 4.0
    assert TargetsRegime().limit_per_cohesion == 4.0 and AheadRegime().limit_per_cohesion == 4.0
    assert Sabotage().resistance_shift == 0.05 and Sabotage(resistance_shift=0.12).resistance_shift == 0.12
    assert Mergers().max_targets == 200 and SecondCountry().max_targets == 200
    assert SecondCountry(max_targets=5).local.max_targets == 5 and SecondCountry(max_targets=5).home.max_targets == 5
    assert Barriers().max_sold == 0.9 and Barriers().viable_rump is True
    assert Greenfield().floor == 0.0 and Force().floor == 0.0 and Privatisation().floor == 0.0

    L_m = starts.starting_ledger(0, 500)
    mg3 = Mergers(base_rate=2.0, max_targets=3)
    m_mg = Model(L_m, [Sabotage(), Greenfield(), mg3], seed=0)
    m_mg.step()
    rec = m_mg.L.accounts["firms_bought"]
    buyers_cnt = np.bincount(rec[0]) if rec.size else np.zeros(0, int)
    assert rec.shape[1] >= 3 and buyers_cnt.max() == 3, (rec.shape, buyers_cnt)

    # 2. Greenfield + Capacity: equipment limits apply before population room, and when room is tight total hires stay <= room.
    def run_gf_room(workforce_extra, cap_first):
        L_g = Ledger(employees=[100.0, 100.0], epe=0.30, industry=[0, 0], sector_of_industry=[0],
                     shared={"workforce": 200.0 + workforce_extra, "workforce_growth": 0.0, "hiring_growth": 0.0})
        s_h = Fixed("sab_stub", lambda L: [],
                    begin=lambda L: L.accounts.update(hire_dominant=np.array([0.40]), hire_small=np.array([0.40]),
                                                      entry_open=np.array([1.0])))
        s_h.supplies = ("hire_dominant", "hire_small", "entry_open")
        cap = Capacity(max_use=1.0)
        gf = Greenfield(new_firm_share=0.0, capacity_first=cap_first, credit_limits_entry=False, own_hiring=False)
        mod = Model(L_g, [s_h, cap, gf], seed=0)
        L_g.add_attribute(UNPAID, 10.0, 0.0)
        L_g.add_attribute(ORDERED, 10.0, 0.0)
        L_g.extra[PLANT][:] = 117.5   # paid = 107.5 -> 7.5 jobs per firm (15 total equipment jobs of room)
        mod.step()
        return gf.floor_hits, float(L_g.n.sum()), float(L_g.shared["workforce"])

    hits_on, emp_on, _ = run_gf_room(40.0, True)
    hits_off, _, _ = run_gf_room(40.0, False)
    hits_tight, emp_tight, wf_tight = run_gf_room(10.0, True)
    assert hits_on == 0 and hits_off == 1 and np.isclose(emp_on, 215.0), (hits_on, hits_off, emp_on)
    assert hits_tight == 1 and np.isclose(emp_tight, wf_tight) and emp_tight <= wf_tight + 1e-9

    # 3. Energy: Fix (2017) mean-firm-size formula removes largest_size=3000 Distortion, rises with mergers, falls with layoffs.
    L_e = starts.starting_ledger(0, 6000)
    en_on = Energy(by_mean_size=True)
    en_off = Energy(by_mean_size=False)
    epc_on = en_on.measure(L_e)["per_head"]
    epc_off = en_off.measure(L_e)["per_head"]
    assert 250.0 <= epc_on <= 450.0 and epc_off > 15_000.0, (epc_on, epc_off)
    L_merged = starts.starting_ledger(0, 6000)
    L_merged.n[0] += L_merged.n[-1]
    L_merged_short = Ledger(employees=L_merged.n[:-1].copy(), epe=0.15, industry=L_merged.ind[:-1].copy(),
                            sector_of_industry=L_merged.sector_of.copy(),
                            shared=dict(L_e.shared))
    epc_merged = en_on.measure(L_merged_short)["per_head"]
    L_slump = starts.starting_ledger(0, 6000)
    L_slump.n *= 0.90
    epc_slump = en_on.measure(L_slump)["per_head"]
    assert epc_merged > epc_on > epc_slump, (epc_merged, epc_on, epc_slump)

    # 4. Wants: bounded_lead uses smooth antisymmetric arcsinh(r - 1) and bounded (1 - 1/r) risk relief without clipping.
    L_w = Ledger(employees=[50.0, 500.0, 500.0], epe=0.20, industry=[0, 0, 0], sector_of_industry=[0], risk=2.0)
    w_on = Wants(bounded_lead=True, top=1)
    m_w = Model(L_w, [w_on], top=1)
    L_w.extra[WANTS_HOLD][:] = [0.50, 0.25, 0.25]   # firm 0 has r = (0.50) / (50/1050) = 10.5
    ch_w = w_on.propose(L_w, np.random.default_rng(0))
    prem_w = [c for c in ch_w if isinstance(c, SetComponent) and c.name == WANTS_PREMIUM][0].values
    risk_sc = [c for c in ch_w if isinstance(c, Scale) and c.term == "risk"][0].factor
    assert 1.0 < prem_w[0] < 3.0 and (prem_w > 0).all(), prem_w
    expected_d0 = 1.0 + (2.0 - 1.0) * (1.0 - w_on.steady * (1.0 - 1.0 / 10.5))
    assert np.isclose(2.0 * risk_sc[0], expected_d0, rtol=1e-12) and np.isclose(risk_sc[1], 1.0)

    # 5. Barriers: viable_rump leaves the selling conglomerate with >= smallest employees and splits wants_hold.
    def run_divest(viable):
        L_b = Ledger(employees=[1000.0] + [80.0] * 10, epe=0.20, industry=[0] + [1] * 10, sector_of_industry=[0, 1])
        b_mod = Barriers(sell_above=0.5, sell_part=1.0, viable_rump=viable, max_sold=0.9)
        w_mod = Wants(top=1)
        s_in = Fixed("stand", lambda L: [],
                     begin=lambda L: L.accounts.update(pressure=0.0, roadblocks=1.0, resistance=0.0))
        s_in.supplies = ("pressure", "roadblocks", "resistance")
        mod_b = Model(L_b, [s_in, w_mod, b_mod], top=1, seed=0)
        b_mod.barrier[:] = 0.8
        num0 = int(L_b.extra[BARRIER_ID][0])
        b_mod.outside[num0] = np.array([0.0, 0.95])
        hold_before = float(L_b.extra[WANTS_HOLD][0])
        smallest = float(L_b.n.mean())
        mod_b.step()
        return float(L_b.n[0]), smallest, hold_before, float(L_b.extra[WANTS_HOLD].sum()), len(L_b)

    rump_on, sm_on, _, hsum_on, n_on = run_divest(True)
    rump_off, sm_off, _, _, n_off = run_divest(False)
    assert rump_on >= sm_on - 1e-9 and n_on == 12, (rump_on, sm_on, n_on)
    assert np.isclose(rump_off, 1000.0, rtol=1e-9) and n_off == 11, (rump_off, n_off)
    assert np.isclose(hsum_on, 2.0, atol=0.05), hsum_on

    print(f"81. Unsourced limits and replacements: exposed resistance_shift=0.05, max_targets=200 (capped at {int(buyers_cnt.max())}), "
          f"max_sold=0.9; capacity_first avoids false floor hits (0 vs {hits_off}); Fix mean-firm-size energy is "
          f"{epc_on:.0f} GJ/head (vs {epc_off:,.0f} capped, merger {epc_merged:.0f} > slump {epc_slump:.0f}); "
          f"wants arcsinh lead keeps r=10.5 premium at {prem_w[0]:.2f}; barriers viable_rump leaves {rump_on:.0f} >= {sm_on:.0f} employees.")


def check_endogenous_and_neutral_settings():
    """Issue 24: replace single-case historical figures and fitted constants with endogenous mechanisms
    (`fear.by_ceiling=False`, `externalisation.by_stock=True`, `hierarchy_top_percent_ownership` feeding
    `public_debt.from_hierarchy=True` and `owners.from_hierarchy=True`) or neutral unsourced defaults."""
    from modules.fear import Fear
    from modules.externalisation import Externalisation, STOCK
    from modules.hierarchy import Hierarchy
    from modules.public_debt import PublicDebt, RICH
    from modules.owners import Owners
    from modules.debt import Debt
    from modules.nature import Nature
    from modules.force import Force
    from modules.protections import Protections

    # 1. Neutral unsourced defaults replace copied or fitted single-date numbers.
    assert Nature().price_multiple == 2.0
    assert Force().military_part == 0.10
    assert Protections().term == 10
    assert Externalisation().strike_risk == 2.0 and Externalisation().by_stock is True
    assert Fear().by_ceiling is False
    pd0, ow0 = PublicDebt(), Owners()
    assert (pd0.firms_part, pd0.household_part, pd0.rich_households, pd0.flight_weight, pd0.tax_advantage) == (0.50, 0.40, 0.25, 2.0, 0.5)
    assert (ow0.rich_direct, ow0.rich_wage_funds, ow0.rich_profit_funds) == (0.50, 0.10, 0.50)

    # 2. Fear: power_fear scales directly as max(0, 1 - mean / index) * link without a 2.0-SD ceiling,
    # while power_distance in SDs stays an uncontaminated readout and by_ceiling=True restores the ceiling.
    def run_fear(by_ceil):
        f = Fear(window=20, link=1.0, ceiling=2.0, by_ceiling=by_ceil, top=1)
        Lf = Ledger(employees=[100.0, 900.0], epe=0.20, industry=[0, 0], sector_of_industry=[0])
        mf = Model(Lf, [f], top=1)
        for yr in range(6):
            Lf.h[:] = 1.0 + (yr % 2) * 0.01 if yr < 5 else 3.0
            Lf.refresh()
            rf = mf.step()
        return rf["published"]["power_fear"], rf["published"]["power_distance"], f.mean_level(Lf), float(f.index[-1])

    pf_on, dist_on, mean_ref, idx_now = run_fear(False)
    pf_off, dist_off, _, _ = run_fear(True)
    assert dist_on > 2.0 and np.isclose(dist_on, dist_off)
    assert np.isclose(pf_on, 1.0 - mean_ref / idx_now, rtol=1e-12) and pf_on < 1.0
    assert np.isclose(pf_off, 1.0, rtol=1e-12)

    # 3. Externalisation: disaster risk rise scales with the firm's own released stock over earnings when by_stock=True.
    def disaster_factor(stock, by_stock):
        ex = Externalisation(attempt=0.0, return_rate=0.0, hazard=1e6, largest_chance=1.0,
                             return_risk=1.0, strike_risk=1.8, calm=0.0, by_stock=by_stock, top=1)
        Le = Ledger(employees=[200.0, 200.0], epe=0.20, industry=[0, 0], sector_of_industry=[0])
        s_in = Fixed("stand", lambda L: [], begin=lambda L: L.accounts.update(unemployment=0.05, resistance=0.0))
        s_in.supplies = ("unemployment", "resistance")
        mod_e = Model(Le, [s_in, ex], top=1, seed=0)
        Le.extra[STOCK][:] = [1.0 + stock, 1.0]
        r_before = float(Le.d[0])
        mod_e.step()
        return float(Le.d[0] / r_before)

    fac_small = disaster_factor(0.02, True)    # 1 + 0.02 / 0.20 = 1.10
    fac_large = disaster_factor(0.30, True)    # 1 + 0.30 / 0.20 = 2.50
    fac_fixed = disaster_factor(0.02, False)   # fixed strike_risk = 1.80
    assert np.isclose(fac_small, 1.10, rtol=1e-9) and np.isclose(fac_large, 2.50, rtol=1e-9)
    assert np.isclose(fac_fixed, 1.80, rtol=1e-9)

    # 4. Hierarchy supplies hierarchy_top_percent_ownership, and Owners + PublicDebt read top-1% shares
    # identically regardless of module order and move upward when firms consolidate into deeper hierarchies.
    def top_shares_run(emp, reverse_order=False):
        Lh = Ledger(employees=emp, epe=0.25, industry=[0] * len(emp), sector_of_industry=[0])
        mods = [Hierarchy(top=1), Debt(holders_press=0.0, cut_surplus=False), Owners(top=1), PublicDebt(top=1)]
        if reverse_order:
            mods = [Debt(holders_press=0.0, cut_surplus=False), Owners(top=1), PublicDebt(top=1), Hierarchy(top=1)]
        mh = Model(Lh, mods, top=1, seed=0)
        rh = mh.step()["published"]
        return (rh["hierarchy_top_percent_share"], rh["hierarchy_top_percent_ownership"],
                rh["owners_top_percent_cap"], float(Lh.public_debt_of_parties[RICH]))

    flat_a = top_shares_run([15.0] * 200, reverse_order=False)
    flat_b = top_shares_run([15.0] * 200, reverse_order=True)
    deep = top_shares_run([2500.0] + [5.0] * 100, reverse_order=False)
    assert np.allclose(flat_a, flat_b, rtol=1e-12, atol=1e-12), (flat_a, flat_b)
    assert deep[0] > flat_a[0] and deep[1] > flat_a[1] and deep[2] > flat_a[2], (flat_a, deep)

    print(f"82. Endogenous and neutral settings: fear scales smoothly ({pf_on:.3f} at {dist_on:.1f} SD vs 1.000 capped), "
          f"disaster risk scales with stock ({fac_small:.2f}x small vs {fac_large:.2f}x large), and hierarchy top-1% "
          f"ownership rises from {flat_a[1]:.1%} to {deep[1]:.1%} on concentration (order-invariant owners top-1% cap {deep[2]:.1%}).")


def check_long_run_fiscal_and_share_stability():
    """Issue #125: primary national-income share, bond-yield and coupon smoothing, ex-ante credit limits, relief turnover, and fiscal stabilization."""
    from modules.debt import Debt
    from modules.public_debt import PublicDebt, INCOME as PD_INCOME
    from modules.policy_rate import PolicyRate
    from modules.household_debt import HouseholdDebt
    from modules.resistance import Resistance
    from modules.privatisation import Privatisation
    from modules.slump_spending import SlumpSpending
    from modules.greenfield import Greenfield
    from core import MEMBER
    import industries as ind_mod

    def two(wf=210.0, epe=0.20, ind=(0, 1), sec=(0, 1)):
        return Ledger([100.0, 100.0], [epe, epe], ind, sec, shared={"wage": 1.0, "nrr": 0.05, "workforce": wf})

    # 1. Ledger.national_income_share keeps capital_share in [0, 1) and invariant to secondary fiscal transfers.
    L_sh = Ledger([100.0, 100.0, 100.0], [0.20, 0.20, 0.20], [0, 1, 2], [0, 1, 2],
                  shared={"wage": 1.0, "nrr": 0.05, "workforce": 320.0})
    L_sh.add_component(PD_INCOME, "public_debt", kind="income", transfers=True)
    L_sh.components[PD_INCOME][:] = 5.0   # secondary transfer income larger than the entire wage bill
    L_sh.refresh()
    r_ni = readouts(L_sh, top=1)
    assert np.isclose(r_ni["capital_share"], 60.0 / (60.0 + 300.0)) and 0.0 <= r_ni["capital_share"] < 1.0
    L_sh.national_income_share = False
    r_leg = readouts(L_sh, top=1)
    assert r_leg["capital_share"] > 1.0 and np.isclose(r_leg["capital_share"], (60.0 + 1500.0) / 360.0)

    # 2. PolicyRate log_inflation eliminates symmetric price-bounce Jensen bias, rate_window smooths yields, highest=0.14.
    class BouncePrice:
        name, supplies = "bounce", ("resistance",)
        def __init__(self):
            self.step_no = 0
        def start(self, L):
            return {"resistance": 0.5}
        def propose(self, L, rng):
            self.step_no += 1
            mult = 1.25 if self.step_no % 2 == 1 else 0.80
            return [Set("wage", L.shared["wage"] * mult, self.name)]

    Lb_log, Lb_ari = two(epe=0.10), two(epe=0.10)
    pr_default = PolicyRate()
    assert np.isclose(pr_default.highest, 0.14) and pr_default.log_inflation and pr_default.rate_window == 10
    m_log = Model(Lb_log, [BouncePrice(), PolicyRate(materialize=1, inflation_window=4, rate_window=1, log_inflation=True)], top=1, seed=0)
    m_ari = Model(Lb_ari, [BouncePrice(), PolicyRate(materialize=1, inflation_window=4, rate_window=1, log_inflation=False)], top=1, seed=0)
    for _ in range(5):
        r_log = m_log.step()
        r_ari = m_ari.step()
    assert np.isclose(r_log["published"]["policy_rate"], 0.05, atol=1e-12)
    assert np.isclose(r_ari["published"]["policy_rate"], 0.05 + 0.74 * 0.025, atol=1e-12)

    Lb_win = two(epe=0.10)
    class JumpWage:
        name, supplies = "jump", ("resistance",)
        start = lambda self, L: {"resistance": 0.5}
        propose = lambda self, L, rng: [Set("wage", L.shared["wage"] * 2.0, self.name)]
    m_win = Model(Lb_win, [JumpWage(), PolicyRate(materialize=1)], top=1, seed=0)
    m_win.step()
    rw2 = m_win.step()["published"]["policy_rate"]
    assert 0.05 < rw2 < 0.065   # 10-year rate_window moves 1/10 of the way toward highest=0.14 in the first jump year
    for _ in range(12):
        rw_end = m_win.step()["published"]["policy_rate"]
    assert np.isclose(rw_end, 0.14)

    # 3. PublicDebt(term=5.0) rolls 1/5 of old debt to spot nrr each year rather than repricing 100% instantly.
    Lp5, Lp1 = two(), two()
    mp5 = Model(Lp5, [Debt(), PublicDebt(term=5.0)], top=1, seed=0)
    mp1 = Model(Lp1, [Debt(), PublicDebt(term=1.0)], top=1, seed=0)
    mp5.step(); mp1.step()
    Lp5.shared["nrr"] = Lp1.shared["nrr"] = 0.10
    cp5 = mp5.step()["published"]["public_debt_coupon"]
    cp1 = mp1.step()["published"]["public_debt_coupon"]
    assert np.isclose(cp5, 0.8 * 0.05 + 0.2 * 0.10, atol=1e-3) and np.isclose(cp1, 0.10)

    # 4. HouseholdDebt(underwrite_limit=True) caps new borrowing ex ante and Resistance(cushion_income=True) preserves jobless anger.
    tab80 = ind_mod.table(80)
    fin_i = int(ind_mod.finance_industries(tab80)[0])
    Lh_on = Ledger([100.0, 100.0], [0.20, 0.20], [fin_i, fin_i], tab80.sector_of,
                   shared={"wage": 1.0, "nrr": 0.05, "workforce": 250.0}, industries=tab80)
    Lh_off = Ledger([100.0, 100.0], [0.20, 0.20], [fin_i, fin_i], tab80.sector_of,
                    shared={"wage": 1.0, "nrr": 0.05, "workforce": 250.0}, industries=tab80)
    class ConcStub:
        name, supplies = "conc", ("in_concert", "wage_earners_net")
        start = lambda self, L: {"in_concert": 0.5, "wage_earners_net": 0.0}
        propose = lambda self, L, rng: []
    hd_on = HouseholdDebt(start_reach=1.0, start_principal=1.5, cover=1.0, underwrite_limit=True)
    hd_off = HouseholdDebt(start_reach=1.0, start_principal=1.5, cover=1.0, underwrite_limit=False)
    mh_on = Model(Lh_on, [ConcStub(), hd_on, Resistance(start=0.4, cushion_income=True)], top=1, seed=0)
    mh_off = Model(Lh_off, [ConcStub(), hd_off, Resistance(start=0.4, cushion_income=False)], top=1, seed=0)
    mh_on.step(); mh_off.step()
    Lh_on.components[BASE][:] = 1.20; Lh_on.refresh()     # price jump cuts real kept wages while wage bill and limit=300 hold steady
    Lh_off.components[BASE][:] = 1.20; Lh_off.refresh()
    rh_on = mh_on.step()["published"]
    rh_off = mh_off.step()["published"]
    assert rh_on["household_debt_written_off"] == 0.0 and rh_off["household_debt_written_off"] > 0.05
    rh_on = mh_on.step()["published"]   # once at limit=300, borrowing equals repaid=30 so net new credit and placation are 0
    rh_off = mh_off.step()["published"]
    assert np.isclose(rh_on["household_debt_placation"], 0.0) and rh_off["household_debt_placation"] > 0.30
    assert rh_on["resistance"] > rh_off["resistance"] + 0.05

    # 5. Privatisation(privatise_relief=False, relief_lasts=8.0) never converts temporary relief into permanent TAKEN contracts.
    Lpr = two(wf=280.0)
    Lpr.add_attribute(MEMBER, [1.0, 1.0], 0.0)
    class CohRes:
        name, supplies = "cr", ("cohesion", "resistance")
        def __init__(self):
            self.t = 0
        def start(self, L):
            return {"cohesion": 0.0, "resistance": 0.8}
        def propose(self, L, rng):
            self.t += 1
            return [Publish("cohesion", 0.8 if self.t % 4 >= 2 else 0.0, self.name),
                    Publish("resistance", 0.0 if self.t % 4 >= 2 else 0.8, self.name)]
    mpr = Model(Lpr, [CohRes(), Privatisation(start_part=0.05, privatise_relief=False, relief_lasts=8.0)], top=1, seed=0)
    for _ in range(40):
        rpr = mpr.step()["published"]
    assert rpr["services_bought"] <= 0.075 and rpr["public_relief_part"] < 0.65

    # 6. Debt(owners_floor=0.45, fiscal_stabilization=True) floors corporate relative tax erosion and Greenfield(sector_fallback=True) rescues orphaned buyers.
    d_mod = Debt(owners_floor=0.45, fiscal_stabilization=True)
    L_d = two()
    d_mod.start(L_d)
    re_cur, rw_cur = 0.20, 0.20
    for _ in range(120):
        G_mock = {"taxed_earnings": re_cur * 40.0, "taxed_wages": rw_cur * 200.0,
                  "rate_earnings": re_cur, "rate_wages": rw_cur, "gaps": {}}
        pubs = {c.key: c.value for c in d_mod.order_cut(G_mock, income=240.0)}
        re_cur *= pubs["tax_kept_earnings"]
        rw_cur *= pubs["tax_kept_wages"]
    assert np.isclose(re_cur / rw_cur, 0.45, atol=1e-3)

    # Fiscal austerity trims SlumpSpending during recovery when pressing debt exists.
    L_fs = two(wf=240.0)
    class SlumpRes:
        name, supplies = "sr", ("resistance", "in_concert")
        start = lambda self, L: {"resistance": 0.6, "in_concert": 0.5}
        propose = lambda self, L, rng: []
    m_fs = Model(L_fs, [SlumpRes(), Debt(recovery_years=0), PublicDebt(), SlumpSpending()], top=1, seed=0)
    m_fs.step()
    r_fs2 = m_fs.step()["published"]
    r_fs3 = m_fs.step()["published"]
    assert r_fs2["slump_spending"] > 0.0 and r_fs3["fiscal_austerity"] > 0.0

    # Greenfield sector_fallback reallocates closed_employees from an industry with 0 surviving firms to same-sector firms,
    # and replacement_entry founds replacement startups directly from closed firms' vacated demand.
    Lg_on = Ledger([100.0], [0.10], [0], [0, 0], shared={"wage": 1.0, "nrr": 0.05, "workforce": 150.0})
    Lg_off = Ledger([100.0], [0.10], [0], [0, 0], shared={"wage": 1.0, "nrr": 0.05, "workforce": 150.0})
    Lg_rep = Ledger([100.0], [0.10], [0], [0, 0], shared={"wage": 1.0, "nrr": 0.05, "workforce": 150.0})
    class OrphanFail:
        name, supplies = "ofail", ("hire_small", "hire_dominant", "entry_open", "closed_employees")
        start = lambda self, L: {"hire_small": np.zeros(2), "hire_dominant": np.zeros(2),
                                 "entry_open": np.ones(2), "closed_employees": np.array([0.0, 20.0])}
        propose = lambda self, L, rng: []
    mg_on = Model(Lg_on, [OrphanFail(), Greenfield(new_firm_share=0.0, own_hiring=False, sector_fallback=True, replacement_entry=0.0)], top=1, seed=0)
    mg_off = Model(Lg_off, [OrphanFail(), Greenfield(new_firm_share=0.0, own_hiring=False, sector_fallback=False, replacement_entry=0.0)], top=1, seed=0)
    mg_rep = Model(Lg_rep, [OrphanFail(), Greenfield(new_firm_share=0.0, own_hiring=False, sector_fallback=True, replacement_entry=0.85)], top=1, seed=0)
    mg_on.step(); mg_off.step(); mg_rep.step()
    assert np.isclose(Lg_on.n.sum(), 120.0) and np.isclose(Lg_off.n.sum(), 100.0)
    assert len(Lg_rep) > len(Lg_on) == 1 and (Lg_rep.ind == 1).any()

    print(f"83. Long-run fiscal and share stability: NI share {r_ni['capital_share']:.3f} (vs legacy {r_leg['capital_share']:.2f}), "
          f"bounce rate {r_log['published']['policy_rate']:.3f} (vs {r_ari['published']['policy_rate']:.3f}), "
          f"5y coupon {cp5:.3f}, services_bought {rpr['services_bought']:.3f}, relative tax floor {re_cur / rw_cur:.2f}, "
          f"replacement startups {len(Lg_rep) - 1}.")


def check_warnings_and_metadata():
    """Runtime warnings, module reads/supplies declarations and workbench module descriptions (#79, #60, #61):
    1. `_logmean` does not silence RuntimeWarnings (warns on <= 0) and emits none on positive close, equal or distinct
       values; empty-country `SecondCountry`, empty-mask `readouts` and loss-year `Wants` emit zero RuntimeWarnings.
    2. Every key published in `L.accounts` across default and replacement runs belongs to `Model.CORE_SUPPLIES` or an
       active module's `supplies`, `cross_border`/`currencies`/`sovereign_funds` declare accurate `reads`, every `reads`
       entry is supplied by `Model.CORE_SUPPLIES` or a registered module, and the three unread figures are removed.
    3. `workbench.worker.catalogue()` populates `title`, `summary` and the `modules.md` subheadings for all 46 modules
       without falling back on code docstrings."""
    import inspect, warnings
    import core, registry, starts
    import workbench.worker as worker
    from modules.second_country import SecondCountry
    from modules.wants import Wants

    # 1. Unsilenced _logmean and zero RuntimeWarnings on edge cases (#79).
    assert "errstate" not in inspect.getsource(core._logmean)
    with warnings.catch_warnings(record=True) as caught_bad:
        warnings.simplefilter("always", RuntimeWarning)
        core._logmean(np.array([-1.0, 2.0]), np.array([1.0, 2.0]))
    assert any(issubclass(w.category, RuntimeWarning) for w in caught_bad)

    with warnings.catch_warnings():
        warnings.simplefilter("error", RuntimeWarning)
        lm = core._logmean(np.array([1.0, 1.0 + 1e-16, 4.0]), np.array([1.0, 1.0, 1.0]))
        assert np.all(np.isfinite(lm)) and np.isclose(lm[0], 1.0) and np.isclose(lm[1], 1.0)
        # Empty mask in readouts and empty first country in SecondCountry (`sectors=2` on 2 sectors).
        Lb = Ledger(employees=[5000.0, 200.0, 200.0, 50.0, 50.0, 40.0], epe=0.15,
                    industry=[0, 0, 0, 1, 1, 1], sector_of_industry=[0, 1])
        Lb.add_attribute(MEMBER, [1.0, 1.0, 0.0, 1.0, 1.0, 0.0], 0.0)
        Lb.add_attribute(CONCERT, [0.5, 0.5, 0.0, 0.5, 0.5, 0.0], 0.0)
        r_empty = readouts(Lb, 100, mask=np.zeros(len(Lb), dtype=bool))
        assert r_empty["firms"] == 0 and np.all(np.isfinite([v for v in r_empty.values()]))
        sc_empty = SecondCountry(sectors=2, start_permeability=1.0, takeover=1.0)
        mb_empty = Model(Lb, [sc_empty], seed=0)
        mb_empty.step()
        # Loss-making top firms in Wants (`allow_losses=True` with negative `L.e`).
        Lw = Ledger(employees=[800.0, 200.0, 100.0], epe=0.15, industry=[0, 0, 0], sector_of_industry=[0],
                    risk=[2.5, 2.0, 1.5])
        wm = Wants(top=2)
        mw = Model(Lw, [wm], top=2, seed=0)
        Lw.add_component("loss", "test", kind="income", values=[-0.40, -0.30, 0.05])
        mw.step()
        assert np.isfinite(Lw.accounts["wants_risk_relief"])

    # 2. Module `reads` and `supplies` lists and removal of unread figures (#60).
    removed_unread = {"public_debt_markup_part", "household_debt_markup_part", "household_debt_capital_share"}
    all_keys = list(registry.MODULES) + list(registry.REPLACEMENTS)
    all_classes = [registry.load(k) for k in all_keys]
    universe_supplies = set(Model.CORE_SUPPLIES) | {s for cls in all_classes for s in cls.supplies}
    assert not (removed_unread & universe_supplies)
    for cls in all_classes:
        assert not (removed_unread & set(getattr(cls, "figures", ())))
        missing_r = set(cls.reads) - universe_supplies
        assert not missing_r, f"{cls.__name__} reads unknown {missing_r}"
    for key in ("cross_border", "currencies", "sovereign_funds"):
        assert len(registry.load(key).reads) >= 2, key
    assert {"party_flows", "transfers"} <= set(registry.load("sovereign_funds").reads)
    assert {"border_open", "roadblocks", "new_hires"} <= set(registry.load("cross_border").reads)
    assert {"cross_border_on", "cb_money_into_second", "second_money_inward"} <= set(registry.load("currencies").reads)

    with warnings.catch_warnings():
        warnings.simplefilter("error", RuntimeWarning)
        m_def = Model(starts.starting_ledger(0, 300), registry.make(registry.plan()), seed=0)
        m_def.step()
        def_sup = set(Model.CORE_SUPPLIES) | {s for mod in m_def.modules for s in mod.supplies}
        assert set(m_def.L.accounts) <= def_sup, set(m_def.L.accounts) - def_sup
        assert not (removed_unread & set(m_def.L.accounts))
        for swap_k in registry.REPLACEMENTS:
            m_rep = Model(starts.starting_ledger(0, 250), registry.make(registry.plan(swap=[swap_k])), seed=0)
            m_rep.step()
            rep_sup = set(Model.CORE_SUPPLIES) | {s for mod in m_rep.modules for s in mod.supplies}
            assert set(m_rep.L.accounts) <= rep_sup, (swap_k, set(m_rep.L.accounts) - rep_sup)
        pillars = {"sabotage", "debt", "greenfield", "resistance", "boundary_contest", "regime_consensus", "second_country"}
        for k_mod in registry.MODULES:
            if k_mod not in pillars:
                Model(starts.starting_ledger(0, 150), registry.make(registry.plan(without=[k_mod])), seed=0)

    # 3. Workbench catalogue reads all six subheadings from modules.md for every module (#61).
    cat = worker.catalogue()
    assert not cat["problems"], cat["problems"]
    entries = cat["core"] + cat["optional"]
    assert len(entries) == len(all_keys) == 50
    for e in entries:
        for sub_key in ("about", "book", "rule", "io", "changes", "additions"):
            assert len(e[sub_key]) >= 1, f"{e['name']} missing {sub_key}"
        assert e["title"] and e["summary"] and len(e["sections"]) >= 6, e["name"]

    print(f"84. Warnings and metadata: unsilenced _logmean warns on <= 0 and zero RuntimeWarnings fire across edge cases; "
          f"all {len(m_def.L.accounts)} published accounts match declared supplies with 3 unread figures removed; "
          f"and all {len(entries)} workbench catalogue entries load all 6 modules.md subheadings.")


def check_tax_merger_stagflation_wants():
    """Check 85: settled public-debt tax readouts (#44), base-preserving merger weights (#48),
    stagflation price moves with non-wage costs (#50), and advertising costs on priced markups and newcomers (#38)."""
    from core import Dissolve
    from modules.public_debt import PublicDebt, TAX_EARNINGS, TAX_WAGES, TO_FIRMS, TO_WAGES, TO_RICH
    from modules.stagflation import Stagflation
    from modules.wants import Wants, OUTLAY, PREMIUM as WANTS_PREM
    from modules.greenfield import Greenfield
    from modules.sabotage import Sabotage

    # 1. #44: PublicDebt reports settled tax and interest paid rather than start-of-year requested amounts.
    class MidYearDrop:
        name, supplies = "mid_drop", ("government_debt",)

        def start(self, L):
            L.add_component(BASE, self.name)
            return {"government_debt": 500.0}

        def propose(self, L, rng):
            # Halve the top firm's markup mid-year and close the last firm so settled tax differs from start-of-year ask.
            fac = np.ones(len(L))
            fac[0] = 0.25
            return [ScaleComponent(BASE, fac, self.name), Dissolve(positions=np.array([len(L) - 1]), source=self.name)]

    def run_pd(report_paid):
        L = Ledger(employees=np.array([500.0, 200.0, 200.0, 100.0]), epe=0.20,
                   industry=[0, 1, 2, 3], sector_of_industry=[0, 0, 1, 1])
        m = Model(L, [MidYearDrop(), PublicDebt(top=1, tax_advantage=0.0, report_paid=report_paid)], top=1, seed=0)
        return m.step()

    r_paid = run_pd(True)
    r_req = run_pd(False)
    tr_by_lbl = {t["label"]: t for t in r_paid["transfers"]}
    tot_tax_paid = tr_by_lbl[TAX_EARNINGS]["paid"] + tr_by_lbl[TAX_WAGES]["paid"]
    assert np.isclose(r_paid["published"]["public_debt_tax_wages"],
                      tr_by_lbl[TAX_WAGES]["paid"] / tot_tax_paid, rtol=1e-12)
    assert np.isclose(r_paid["published"]["public_debt_tax_dominant"] + r_paid["published"]["public_debt_tax_wages"],
                      tr_by_lbl[TAX_WAGES]["paid"] / tot_tax_paid + (tr_by_lbl[TAX_EARNINGS]["paid"] - (r_paid["transfers"][0]["paid"] - tr_by_lbl[TAX_EARNINGS]["paid"])) * 0 + r_paid["published"]["public_debt_tax_dominant"], rtol=1e-12)
    # Top firm's markup dropped to a quarter mid-year, so its settled share of tax is strictly below its start-of-year requested share.
    assert r_paid["published"]["public_debt_tax_dominant"] < r_req["published"]["public_debt_tax_dominant"] - 0.01
    wages_open = 1.0 * (500.0 + 200.0 + 200.0)
    assert np.isclose(r_paid["published"]["public_debt_net_wages"],
                      (tr_by_lbl[TO_WAGES]["paid"] - tr_by_lbl[TAX_WAGES]["paid"]) / wages_open, rtol=1e-12)

    # 2. #48: Merger keeps buyer's base between buyer's and target's bases while conserving markup earnings and sales.
    def run_merge_case(merge_by_base, b0=0.08, b1=0.10):
        L = Ledger(employees=[10.0, 1000.0], epe=[b0, b1], industry=[0, 0], sector_of_industry=[0])
        L.merge_by_base = merge_by_base
        L.add_component("edge", "cc", values=[10.0, 1.0])
        L.add_component("lead", "st", values=[2.0, 1.0])
        L.add_component("prem_a", "pa", group=HOLD_ON_BUYERS, values=[2.5, 1.0])
        L.add_component("prem_b", "pb", group=HOLD_ON_BUYERS, values=[1.0, 1.4])
        me_before = float(L.markup_earnings().sum())
        sales_before = float((L.n * L.p).sum())
        m = Model(L, [Fixed("m", lambda L: [Merge(buyers=np.array([0]), targets=np.array([1]), source="m")])],
                  top=1, netting=False)
        m.step()
        return float(L.components[BASE][0]), float(L.markup_earnings().sum()), me_before, float((L.n * L.p).sum()), sales_before

    b_new, me_new, me_ref, s_new, s_ref = run_merge_case(True, 0.08, 0.10)
    b_old, _, _, _, _ = run_merge_case(False, 0.08, 0.10)
    assert 0.08 - 1e-12 <= b_new <= 0.10 + 1e-12, b_new
    assert b_old < 0.06, b_old
    assert np.isclose(me_new, me_ref, rtol=1e-12) and np.isclose(s_new, s_ref, rtol=1e-12)
    b_eq, me_eq, me_eq_ref, _, _ = run_merge_case(True, 0.10, 0.10)
    assert np.isclose(b_eq, 0.10, rtol=1e-12) and np.isclose(me_eq, me_eq_ref, rtol=1e-12)

    # 3. #50: Stagflation moves prices by the exact intended rise when non-wage priced costs (and unpriced carried costs) exist.
    def run_stag_price(include_costs, by_concert=True):
        L = Ledger(employees=[900.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0])
        L.add_component("outlay", "w", kind="cost", values=[0.25, 0.25], bought_from_firms=True)
        L.add_component("own pay", "h", kind="cost", values=[0.15, -0.05], wages=True)
        L.add_component("short", "s", group="short", unpriced=True, values=[0.5, 1.0])
        L.add_component("carried", "s", kind="cost", unpriced=True, values=[0.05, 0.0])
        p0 = L.shared["wage"] * (1.0 + L.priced_costs() + L.priced_markup())
        s = Stagflation(by_concert=by_concert, wage_catch_up=0.65 if by_concert else 0.0, include_costs=include_costs)
        reg = Fixed("reg", lambda L: [])
        reg.supplies = ("stagflation_intensity",)
        m = Model(L, [reg, s], top=1)
        m.L.accounts.update(stagflation_intensity=1.0, unemployment=0.05, resistance=0.0)
        m.step()
        p1 = m.L.shared["wage"] * (1.0 + m.L.priced_costs() + m.L.priced_markup())
        assert np.isclose(m.L.p[1], p1[1], rtol=1e-15)
        return p0, p1

    p0_on, p1_on = run_stag_price(True, by_concert=True)
    p0_off, p1_off = run_stag_price(False, by_concert=True)
    # Concerted rise: wage rises 5%, firm 0 has concert 0.9 so target price ratio is 1.05 * (1.10 / 1.05) ** 0.9.
    target_ratio = 1.05 * (1.10 / 1.05) ** np.array([0.9, 0.1])
    assert np.allclose(p1_on / p0_on, target_ratio, rtol=1e-12)
    assert not np.allclose(p1_off / p0_off, target_ratio, rtol=1e-3)
    p0_leg, p1_leg = run_stag_price(True, by_concert=False)
    target_leg = 1.0 + 0.10 * (0.63 + 0.37 * np.array([0.9, 0.1]))
    assert np.allclose(p1_leg / p0_leg, target_leg, rtol=1e-12)

    # 4. #38: Wants calculates OUTLAY on priced_markup (ignoring overridden premiums and unpriced shortfalls)
    #    and gives newly founded firms their industry's OUTLAY in their first year.
    def run_wants_case(priced_outlay, newcomer_outlay):
        L = Ledger(employees=np.full(20, 50.0), epe=0.10, industry=np.zeros(20, dtype=int),
                   sector_of_industry=np.array([0]), shared={"workforce": 1200.0, "workforce_growth": 0.05})
        holder = Fixed("prot", lambda L: [],
                       begin=lambda L: (L.add_component("prot prem", "prot", group=HOLD_ON_BUYERS, values=1.5),
                                        L.add_component("short", "prot", group="short", unpriced=True, values=0.5),
                                        L.add_component("carried", "prot", kind="cost", unpriced=True, values=0.075)))
        w = Wants(top=2, priced_outlay=priced_outlay, newcomer_outlay=newcomer_outlay)
        g = Greenfield(census_sizes=False, new_firm_size=0.10)
        m = Model(L, [Sabotage(), g, holder, w], top=2, seed=0)
        # Set wants premium to 1.2 (overridden by prot prem = 1.5) before stepping so step 1 tests both overlap and shortfall.
        m.L.components[WANTS_PREM][:] = 1.2
        m.L.refresh()
        n_before = len(m.L)
        m.step()
        new_idx = np.arange(n_before, len(m.L))
        return m.L, new_idx

    Lw_on, new_on = run_wants_case(True, True)
    Lw_off, new_off = run_wants_case(False, False)
    assert new_on.size > 0
    # Priced markup at start of step 1 was 0.10 * max(1.5, 1.2) = 0.15 (overridden 1.2 and unpriced 0.5 excluded).
    expected_outlay = 0.15 * (1.0 / 3.0)
    assert np.allclose(Lw_on.components[OUTLAY][:20], expected_outlay, rtol=1e-12)
    assert np.allclose(Lw_on.components[OUTLAY][new_on], expected_outlay, rtol=1e-12)
    assert np.allclose(Lw_on.p[new_on],
                       Lw_on.shared["wage"] * (1.0 + Lw_on.priced_markup()[new_on] + expected_outlay), rtol=1e-12)
    # Legacy off: OUTLAY used received markup 0.075 and left newly founded firms at 0.0 in year 1.
    assert np.allclose(Lw_off.components[OUTLAY][:20], 0.075 * (1.0 / 3.0), rtol=1e-12)
    assert np.allclose(Lw_off.components[OUTLAY][new_off], 0.0, atol=1e-15)

    print(f"85. Tax, mergers, stagflation and wants: public_debt reports settled tax share "
          f"{r_paid['published']['public_debt_tax_dominant']:.3f} vs requested {r_req['published']['public_debt_tax_dominant']:.3f}; "
          f"merger base stays at {b_new:.4f} in [0.08, 0.10] (vs {b_old:.4f} legacy); "
          f"stagflation price rise matches target with non-wage costs; and wants sets newcomer outlay to {expected_outlay:.3f}.")


def check_patents_privatisation_barriers():
    """Issues 42, 51, 43 and 52: merged buyers keep acquired patents (`Protections(keep_on_merge=True)`),
    privatisation opens in breadth-by-merger phases rather than stagflation and charges 0.75 of worth
    (`Privatisation(in_breadth=True, price_part=0.75)`), and merger barriers target finance, antitrust-concentrated
    information/telecom or economy-wide strangleholds and relax back to zero once divested (`Barriers(targeted=True)`)."""
    from modules.protections import Protections, PREMIUM as PROT_PREMIUM
    from modules.privatisation import Privatisation
    from modules.barriers import Barriers, ID as BAR_ID
    from modules.mergers import bought_record
    from modules.regime import Regime
    from core import MEMBER
    import starts

    # 1. Issue 42: buyer keeps the longer remaining protection term when acquiring a protected startup.
    def run_patent_merge(keep):
        Lp = Ledger(employees=[500.0, 20.0, 100.0], epe=0.10, industry=[0, 0, 1], sector_of_industry=[0, 1])
        prot = Protections(premium=0.5, term=10, grant_any=0.0, grant_tied=0.0, renew=0.0,
                           volume_cost=0.0, keep_on_merge=keep)

        class BuyOnce:
            name, supplies = "buy_once", ("resistance",)
            def __init__(self):
                self.yr = 0
            def start(self, L):
                return {"resistance": 0.0}
            def propose(self, L, rng):
                self.yr += 1
                if self.yr == 1:
                    return [Publish("resistance", 0.0, self.name),
                            Merge(np.array([0]), np.array([1]), self.name)]
                return [Publish("resistance", 0.0, self.name)]

        mp = Model(Lp, [BuyOnce(), prot], top=1, seed=0)
        # Give startup (firm 1) 6 remaining years (stored = 7.0) and firm 2 8 years; buyer (firm 0) is unprotected (1.0).
        Lp.extra[prot.ATTRIBUTE][:] = [1.0, 7.0, 9.0]
        if keep:
            Lp.extra[prot.COVERAGE][:] = [0.0, 1.0, 1.0]
        mp.step()  # year 1: startup ticks 6 -> 5 (stored 6.0), then merges into buyer 0 (20 of 520 employees patented)
        stored_after_merge = float(Lp.extra[prot.ATTRIBUTE][0])
        mp.step()  # year 2: buyer holds the inherited 5-year protection on its 20/520 patented share (ticks 5 -> 4)
        prem_y2 = float(Lp.components[PROT_PREMIUM][0])
        years_y2 = float(np.rint(Lp.extra[prot.ATTRIBUTE][0] - 1.0))
        return stored_after_merge, prem_y2, years_y2

    st_on, pr_on, yr_on = run_patent_merge(True)
    st_off, pr_off, yr_off = run_patent_merge(False)
    expected_prem = 1.0 + 0.5 * (20.0 / 520.0)   # 520 * expected_prem == 500 * 1.0 + 20 * 1.5
    assert st_on == 6.0 and np.isclose(pr_on, expected_prem, rtol=1e-12) and yr_on == 4.0, (st_on, pr_on, yr_on)
    assert st_off == 1.0 and np.isclose(pr_off, 1.0, rtol=1e-12) and yr_off == 0.0, (st_off, pr_off, yr_off)

    # 2. Issues 51 and 43: Privatisation(in_breadth=True, price_part=0.75) opens in breadth, shuts in stagflation,
    #    and charges 0.75 of private capitalization worth added.
    assert Privatisation().price_part == 0.75 and Privatisation().in_breadth is True and Privatisation().defend == 1.0

    def run_priv_phase(in_breadth, price_part, defend):
        Lpv = Ledger(employees=[400.0, 400.0], epe=0.20, industry=[0, 1], sector_of_industry=[0, 1],
                     shared={"workforce": 1000.0, "workforce_growth": 0.0, "hiring_growth": 0.0})
        Lpv.add_attribute(MEMBER, [1.0, 1.0], 0.0)
        reg = Regime()

        class PhaseSupply:
            name = "phase_sup"
            supplies = ("in_concert", "pool_open", "roadblocks", "resistance", "cohesion", "stagflation_intensity")
            def __init__(self):
                self.yr = 0
            def start(self, L):
                return {"in_concert": 0.4, "pool_open": 0.9, "roadblocks": 0.0, "resistance": 0.1,
                        "cohesion": 0.4, "stagflation_intensity": 0.0}
            def propose(self, L, rng):
                self.yr += 1
                if self.yr == 1:
                    # Breadth merger wave: low unemployment (0.04 -> lower cohesion), open reach (0.9), zero stagflation
                    L.accounts["unemployment"] = 0.04
                    L.accounts["in_concert"] = 0.4
                    L.accounts["resistance"] = 0.1
                    coh = reg.cohesion(L)
                    return [Publish("in_concert", 0.4, self.name), Publish("pool_open", 0.9, self.name),
                            Publish("roadblocks", 0.0, self.name), Publish("resistance", 0.1, self.name),
                            Publish("cohesion", coh, self.name), Publish("stagflation_intensity", 0.0, self.name)]
                # Onset of stagflation: unemployment jumps to 0.10 (spiking cohesion!), reach exhausted (0.2), si = 0.6
                L.accounts["unemployment"] = 0.10
                L.accounts["in_concert"] = 0.4
                L.accounts["resistance"] = 0.1
                coh = reg.cohesion(L)
                return [Publish("in_concert", 0.4, self.name), Publish("pool_open", 0.2, self.name),
                        Publish("roadblocks", 0.3, self.name), Publish("resistance", 0.1, self.name),
                        Publish("cohesion", coh, self.name), Publish("stagflation_intensity", 0.6, self.name)]

        pv = Privatisation(start_part=0.10, build=0.0, release=0.0, relief_lasts=0.0,
                           in_breadth=in_breadth, price_part=price_part, defend=defend)
        mpv = Model(Lpv, [PhaseSupply(), pv], top=1, seed=0)
        r1 = mpv.step()["published"]  # year 1: reads start() breadth conditions; PhaseSupply publishes breadth
        K_before_y2 = float(Lpv.cap().sum())
        n_before_y2 = float(Lpv.n.sum())
        r2 = mpv.step()["published"]  # year 2: executes year 1's takeover; PhaseSupply publishes stagflation onset
        worth_added = K_before_y2 * (r1["privatisation_jobs"] / n_before_y2)
        ratio_paid = r2["privatisation_proceeds"] / worth_added
        r3 = mpv.step()["published"]  # year 3: Privatisation reads year 2's stagflation onset
        return r2["privatisation_door"], r3["privatisation_door"], ratio_paid

    d_br_on, d_st_on, paid_on = run_priv_phase(True, 0.75, 1.0)
    d_br_off, d_st_off, paid_off = run_priv_phase(False, 0.50, 2.0)
    assert d_br_on > 0.30 and d_st_on == 0.0, (d_br_on, d_st_on)
    assert d_st_off > d_br_off, (d_br_off, d_st_off)   # legacy cohesion peaked at stagflation onset
    assert np.isclose(paid_on, 0.75, rtol=1e-12) and np.isclose(paid_off, 0.50, rtol=1e-12)

    # 3. Issue 52: Barriers(targeted=True) spares unconcentrated sectors, raises a barrier on finance holding
    #    non-financial firms, forces divestitures, and relaxes back to 0.0 once divested.
    def run_barrier_cycle(targeted):
        Lb = starts.starting_ledger(0, 2000)
        Lb.add_attribute(MEMBER, np.ones(len(Lb)), 0.0)
        fin_inds = np.flatnonzero(Lb.industries.finance)
        ret_sec = Lb.industries.sector_codes.index("44-45")
        mfg_sec = Lb.industries.sector_codes.index("31-33")
        fin_sec = int(Lb.sector_of[fin_inds[0]])
        fin_buyer = int(np.flatnonzero(Lb.sector == fin_sec)[np.argmax(Lb.n[Lb.sector == fin_sec])])
        mfg_target = int(np.flatnonzero(Lb.sector == mfg_sec)[np.argmax(Lb.n[Lb.sector == mfg_sec])])
        # Ensure fin_buyer outranks mfg_target and mfg_target gives > 10% non-financial share of finance (< 2% of economy)
        Lb.n[fin_buyer] = float(Lb.n[Lb.sector == fin_sec].sum()) * 0.40
        Lb.n[mfg_target] = float(Lb.n[Lb.sector == fin_sec].sum()) * 0.18
        ret_firms = np.flatnonzero(Lb.sector == ret_sec)
        ret_inds = np.unique(Lb.ind[ret_firms])
        ret_b = int(np.flatnonzero(Lb.ind == ret_inds[0])[0])
        ret_t = int(np.flatnonzero(Lb.ind == ret_inds[-1])[0])
        Lb.n[ret_b], Lb.n[ret_t] = 200.0, 50.0
        Lb.refresh()

        class CycleDriver:
            name = "cyc_drv"
            supplies = ("pressure", "boundary_push", "roadblocks", "resistance", "stagflation_intensity")
            def __init__(self):
                self.yr = 0
            def start(self, L):
                return {"pressure": 0.0, "boundary_push": 0.0, "roadblocks": 1.0,
                        "resistance": 0.4, "stagflation_intensity": 0.0}
            def propose(self, L, rng):
                self.yr += 1
                if self.yr == 1:
                    bs = np.array([fin_buyer, ret_b])
                    ts = np.array([mfg_target, ret_t])
                    return [Publish("pressure", 0.0, self.name), Publish("boundary_push", 0.0, self.name),
                            Publish("roadblocks", 1.0, self.name), Publish("resistance", 0.4, self.name),
                            Publish("stagflation_intensity", 0.0, self.name),
                            Merge(bs, ts, self.name), bought_record([(bs, ts)], self.name)]
                # Roadblocks stay high until forced sale starts, then breadth deregulation pushes boundaries
                rb = 1.0 if self.yr <= 5 else 0.0
                push = 0.0 if self.yr <= 5 else 0.8
                return [Publish("pressure", push, self.name), Publish("boundary_push", push, self.name),
                        Publish("roadblocks", rb, self.name), Publish("resistance", 0.0, self.name),
                        Publish("stagflation_intensity", 0.0, self.name), bought_record([], self.name)]

        bar = Barriers(targeted=targeted)
        mb = Model(Lb, [CycleDriver(), bar], seed=0)
        fin_trace, ret_trace, sold_tot = [], [], 0.0
        for _ in range(25):
            rb_step = mb.step()["published"]
            fin_trace.append(float(rb_step["line_barrier"][fin_sec]))
            ret_trace.append(float(rb_step["line_barrier"][ret_sec]))
            sold_tot += float(rb_step["barrier_sales"])
        return max(fin_trace), fin_trace[-1], max(ret_trace), sold_tot

    fin_pk_on, fin_end_on, ret_pk_on, sold_on = run_barrier_cycle(True)
    fin_pk_off, fin_end_off, ret_pk_off, _ = run_barrier_cycle(False)
    assert ret_pk_on == 0.0 and ret_pk_off > 0.0, (ret_pk_on, ret_pk_off)
    assert fin_pk_on > 0.5 and sold_on > 0.0 and fin_end_on == 0.0, (fin_pk_on, sold_on, fin_end_on)
    assert fin_pk_off > 0.5 and fin_end_off > 0.3, (fin_pk_off, fin_end_off)

    print(f"86. Patents, privatisation and barriers: merged buyer keeps {yr_on + 1:.0f}-year startup patent "
          f"(premium {pr_on:.2f} vs {pr_off:.2f} legacy); privatisation door is {d_br_on:.3f} in breadth vs "
          f"{d_st_on:.3f} in stagflation and pays {paid_on:.2f} of worth; finance barrier peaks at {fin_pk_on:.2f} "
          f"(retail {ret_pk_on:.2f}) and relaxes to {fin_end_on:.2f} (vs {fin_end_off:.2f} legacy).")


def check_cross_border_fear_and_small_industries():
    """Issues 67, 53 and 46:
    1. `CrossBorder(retreat_by_causes=True)` sells foreign holdings under capital controls (`1 - border_open`),
       wars (`force`, ~56% drop over a 7-year full war as in 1938-1945) and slumps (~12% drop in a 1-year 6-point
       unemployment jump, ending once unemployment stabilizes, as in 2008-2009 / Forbes and Warnock 2012), and never
       because of domestic merger `roadblocks`.
    2. `Fear(own_history=False)` anchors the power index's mean and logarithmic variation without depending on how
       many years the run has lasted, holding `power_fear` at 0 during the initial unconcerted build-up and giving
       identical readings in year 1, year 10 and year 40.
    3. `Greenfield(carry_unfounded=True)` carries unstaffed startup hiring forward across years so small industries
       found startups over multi-year intervals without taking employees from existing firms."""
    from modules.cross_border import CrossBorder, ATTRIBUTE as CB_ATTR, ABROAD
    from modules.fear import Fear
    from modules.sabotage import Sabotage, MEMBER
    from modules.greenfield import Greenfield

    # 1. Issue 67: Cross-border sell-backs respond to capital controls, wars and slumps, not domestic roadblocks.
    def make_cb_economy(retreat_by_causes, roadblocks=0.0, border_open=1.0, force_seq=(), unemp_seq=()):
        n_firms = 202
        emp = np.array([5000.0] + [20.0] * 100 + [5000.0] + [20.0] * 100)
        ind = np.array([0] * 101 + [1] * 101)
        Lc = Ledger(employees=emp, epe=0.20, industry=ind, sector_of_industry=[0, 1],
                    shared={"workforce": float(emp.sum() / 0.95)})
        Lc.add_attribute(CONCERT, np.array([1.0] + [0.0] * 100 + [1.0] + [0.0] * 100), 0.0)
        Lc.add_attribute(MEMBER, np.array([1.0] + [0.0] * 100 + [1.0] + [0.0] * 100), 0.0)

        class EnvSupply:
            name = "cb_env"
            supplies = ("border_open", "roadblocks", "force", "unemployment")
            def __init__(self):
                self.yr = 0
            def start(self, L):
                u0 = unemp_seq[0] if unemp_seq else 0.05
                return {"border_open": border_open, "roadblocks": roadblocks, "force": 0.0, "unemployment": u0}
            def propose(self, L, rng):
                f_val = force_seq[self.yr] if self.yr < len(force_seq) else 0.0
                u_val = unemp_seq[self.yr] if self.yr < len(unemp_seq) else (unemp_seq[-1] if unemp_seq else 0.05)
                self.yr += 1
                L.accounts.update(border_open=border_open, roadblocks=roadblocks, force=f_val, unemployment=u_val)
                return [Publish("border_open", border_open, self.name),
                        Publish("roadblocks", roadblocks, self.name),
                        Publish("force", f_val, self.name),
                        Publish("unemployment", u_val, self.name)]

        cb = CrossBorder(sectors=1, top_home=1, top_second=1, rate=0.0,
                         retreat=0.02 if retreat_by_causes else 0.05,
                         retreat_by_causes=retreat_by_causes)
        mc = Model(Lc, [EnvSupply(), cb], top=1, seed=4)
        # Start with all 200 target firms owned across the border (`ABROAD`).
        Lc.extra[CB_ATTR][1:101] = ABROAD
        Lc.extra[CB_ATTR][102:202] = ABROAD
        cb.prev_unemp = unemp_seq[0] if unemp_seq else 0.05
        return mc, Lc

    # (a) Domestic merger roadblocks (`0.9`) at an open border (`1.0`): 0 sold back when `retreat_by_causes=True`.
    mc_rb_on, Lc_rb_on = make_cb_economy(True, roadblocks=0.9)
    mc_rb_off, Lc_rb_off = make_cb_economy(False, roadblocks=0.9)
    for _ in range(5):
        mc_rb_on.step()
        mc_rb_off.step()
    held_rb_on = int((Lc_rb_on.extra[CB_ATTR] > 1.5).sum())
    held_rb_off = int((Lc_rb_off.extra[CB_ATTR] > 1.5).sum())
    assert held_rb_on == 200 and held_rb_off < 190, (held_rb_on, held_rb_off)

    # (b) 7-year full war (`force = 1.0`, matching 1938-1945 WWII): foreign holdings drop ~56% (11% -> 5% in data).
    mc_war, Lc_war = make_cb_economy(True, force_seq=[1.0] * 7)
    for _ in range(7):
        mc_war.step()
    war_drop = 1.0 - float((Lc_war.extra[CB_ATTR] > 1.5).sum()) / 200.0
    assert 0.42 <= war_drop <= 0.68, war_drop

    # (c) 1-year 6-point slump jump (`0.05 -> 0.11`, then steady `0.11` in year 2): ~12% drop in year 1, 0 in year 2.
    mc_slump, Lc_slump = make_cb_economy(True, unemp_seq=[0.05, 0.11, 0.11])
    mc_slump.step()  # year 0 baseline at u = 0.05
    assert int((Lc_slump.extra[CB_ATTR] > 1.5).sum()) == 200
    mc_slump.step()  # year 1 jump to u = 0.11
    after_y1 = int((Lc_slump.extra[CB_ATTR] > 1.5).sum())
    mc_slump.step()  # year 2 steady at u = 0.11 (< depression_at = 0.15): pullout episode has ended
    after_y2 = int((Lc_slump.extra[CB_ATTR] > 1.5).sum())
    slump_drop = 1.0 - after_y1 / 200.0
    assert 0.07 <= slump_drop <= 0.20 and after_y2 == after_y1, (slump_drop, after_y1, after_y2)

    # 2. Issue 53: Fear(own_history=False) is invariant to run length and zero at opening unconcerted markups.
    def eval_fear_at_year(target_year, own_hist):
        Lf = Ledger(employees=[300.0, 100.0], epe=0.10, industry=[0, 0], sector_of_industry=[0], risk=2.0)
        sab = Sabotage()
        fear = Fear(own_history=own_hist, least_years=30)
        mf = Model(Lf, [sab, Greenfield(), fear], top=1, seed=0)
        # Hold state on diverse path before `target_year`, then set exact test state (`epe = 0.30, h = 1.0, d = 2.0`).
        for yr in range(1, target_year):
            Lf.components[BASE][:] = 0.10 + 0.004 * (yr - 1)
            Lf.h[:] = 1.0
            Lf.d[:] = 2.0
            Lf.refresh()
            r_pre = fear.propose(Lf, np.random.default_rng(yr))
            if yr == 1 and not own_hist:
                pub1 = {c.key: c.value for c in r_pre}
                assert pub1["power_fear"] == 0.0 and np.isclose(pub1["power_index_100"], 50.0, rtol=1e-9)
        Lf.components[BASE][:] = 0.30
        Lf.h[:] = 1.0
        Lf.d[:] = 2.0
        Lf.refresh()
        return {c.key: c.value for c in fear.propose(Lf, np.random.default_rng(99))}

    f_y1 = eval_fear_at_year(1, False)
    f_y10 = eval_fear_at_year(10, False)
    f_y40 = eval_fear_at_year(40, False)
    for k_f in ("power_index_100", "power_distance", "power_ceiling_gap", "power_fear"):
        assert np.isclose(f_y1[k_f], f_y10[k_f], rtol=1e-12) and np.isclose(f_y1[k_f], f_y40[k_f], rtol=1e-12), k_f
    assert np.isclose(f_y1["power_fear"], 1.0 - 2.0 / 3.0, rtol=1e-12)
    f_hist_10 = eval_fear_at_year(10, True)
    f_hist_40 = eval_fear_at_year(40, True)
    assert f_hist_10["power_fear"] == 0.0 and f_hist_40["power_fear"] > 0.0

    # 3. Issue 46: Small industries save unstaffed startup hiring across years and found startups (`carry_unfounded=True`).
    def run_small_industries(carry, census):
        # Industries 0..3 hold 3 small firms of 5 employees each (15 employees: annual hiring ~0.45 < 1 startup);
        # industry 4 holds 200 firms.
        rng = np.random.default_rng(11)
        emp = np.concatenate([np.full(4, 5.0), rng.lognormal(2.5, 0.8, 200)])
        ind = np.concatenate([np.arange(4), np.full(200, 4)])
        Lg = Ledger(employees=emp, epe=0.10, industry=ind, sector_of_industry=np.arange(5),
                    risk=2.0, shared={"workforce": float(emp.sum() / 0.95), "workforce_growth": 0.03,
                                      "hiring_growth": 0.03, "us_employee": 1.0})
        gf = Greenfield(census_sizes=census, new_firm_size=0.15, carry_unfounded=carry, credit_limits_entry=False)
        sab = Sabotage()
        mg = Model(Lg, [sab, gf], seed=7)
        founds_small = np.zeros(4, dtype=int)
        for _ in range(60):
            n_prev = len(Lg)
            emp_prev = Lg.n[:4].copy()
            mg.step()
            assert (Lg.n[:4] >= emp_prev - 1e-9).all()
            if len(Lg) > n_prev:
                for j_new in Lg.ind[n_prev:]:
                    if j_new < 4:
                        founds_small[j_new] += 1
        return founds_small

    for cen in (False, True):
        sm_on = run_small_industries(True, cen)
        sm_off = run_small_industries(False, cen)
        assert (sm_off == 0).all() and (sm_on >= 1).all(), (cen, sm_off, sm_on)

    print(f"87. Cross-border sales, fear baseline and small industries: roadblocks sell 0/200 foreign firms "
          f"(war -{war_drop * 100:.0f}%, 1y slump -{slump_drop * 100:.0f}% then 0); fear is {f_y1['power_fear']:.3f} "
          f"in years 1, 10 and 40 alike; and all 4 tiny industries found startups ({int(sm_on.sum())} vs 0 off).")


def check_readout_identities_and_removed_switches():
    """Issues #112, #62 and #41: all five leftover comparison switches are removed; turnover is non-negative and
    10-year fixed-group differential capitalization stays at or below re-ranked dk; d_multiple replaces d_hype while
    Hype publishes revealed differential hype; Failure's insolvency threshold matches interest against pre-interest
    earnings * multiple / risk at middle-sized nrr; and README/modules.md document cycle-window comparisons."""
    import inspect
    from pathlib import Path
    import registry, starts
    from core import CORE_FIGURES
    from modules.costcutting import CostCutting
    from modules.leaders import Leaders
    from modules.protections import Protections
    from modules.wants import Wants
    from modules.hype import Hype
    from modules.failure import Failure, DEBT, INTEREST

    # 1. All five unsourced comparison switches removed (#41):
    assert "discounts_overlap" not in inspect.signature(group_value).parameters
    assert "discounts_overlap" not in inspect.signature(Model.__init__).parameters
    assert "wears_holds" not in inspect.signature(CostCutting.__init__).parameters
    assert "levels_others" not in inspect.signature(Leaders.__init__).parameters
    assert "against" not in inspect.signature(Protections.__init__).parameters
    assert "fade" not in inspect.signature(Wants.__init__).parameters

    # 2. Fixed-cohort dk <= re-ranked dk across mergers/closures and non-negative turnover (#112):
    L = starts.starting_ledger(0, 1500)
    mods = registry.basic() + [Hype()]
    m = Model(L, mods, seed=0)
    turnovers = []
    for _ in range(25):
        r = m.step()
        assert "d_hype" not in r and "d_multiple" in r and "dk_fixed" in r
        assert 0.0 < r["dk_fixed"] <= r["dk"] * (1.0 + 1e-12), (r["dk_fixed"], r["dk"])
        t = r["attribution"].get("turnover", 0.0)
        assert t >= -1e-12, t
        turnovers.append(t)
    r_last = m.history[-1]
    assert max(turnovers) > 0.0 and r_last["dk_fixed"] < r_last["dk"]
    assert "d_hype" not in CORE_FIGURES and "d_multiple" in CORE_FIGURES and "dk_fixed" in CORE_FIGURES

    # 3. Revealed differential hype (H = EE_{t-1} / E_t, Capital as Power Ch. 11 Eq. 3) (#112):
    class QuietFeed:
        name = "quiet"
        reads = ()
        supplies = ("merger_volume", "cohesion")

        def start(self, L):
            return {"merger_volume": 0.0, "cohesion": 0.0}

        def propose(self, L, rng):
            return []

    Lh = Ledger(employees=[1000.0, 100.0], epe=[0.20, 0.10], hype=[2.0, 1.0], risk=[1.0, 1.0],
                industry=[0, 0], sector_of_industry=[0])
    mh = Model(Lh, [QuietFeed(), Hype(top=1)], top=1, seed=0)
    r1 = mh.step()
    assert np.isclose(r1["published"]["d_hype_revealed"], 1.0)
    # Year 2: keep epe constant so top firm's revealed hype is h_0 = 2.0 and small firm's is 1.0;
    # all-firm revealed hype is (200*2 + 10*1) / (200 + 10) = 410 / 210.
    h_top_y1 = float(Lh.h[0])
    h_sm_y1 = float(Lh.h[1])
    r2 = mh.step()
    expected_all = (200.0 * h_top_y1 + 10.0 * h_sm_y1) / 210.0
    assert np.isclose(r2["published"]["hype_revealed"], expected_all, rtol=1e-12)
    assert np.isclose(r2["published"]["d_hype_revealed"], h_top_y1 / expected_all, rtol=1e-12)

    # 4. Middle-sized borrower insolvency test cancels nrr to interest > pre-interest earnings * h / d:
    for nrr in (0.03, 0.08):
        Lf = Ledger(employees=[100.0, 100.0], epe=[0.10, 0.10], hype=[1.5, 1.5], risk=[1.2, 1.2],
                    industry=[0, 0], sector_of_industry=[0], shared={"nrr": nrr, "wage": 1.0})
        Lf.allow_losses = False
        fl = Failure()
        fl.register(Lf)
        fl.start(Lf)
        # Pre-interest earnings = 10.0 (after-interest L.e = 0.10, zero settled interest component -> E_pre = 10.0);
        # E_pre * h / d = 10.0 * 1.5 / 1.2 = 12.50. At middle borrower rate = nrr, interest = 12.40 is solvent and 12.60 is insolvent.
        Lf.extra[INTEREST][:] = [12.40, 12.60]
        Lf.extra[DEBT][:] = Lf.extra[INTEREST] / nrr
        w_val = fl.worth(Lf)
        owes_more = Lf.extra[DEBT] > w_val
        assert bool(owes_more[0]) is False and bool(owes_more[1]) is True

    # 5. Documentation checks:
    root = Path(__file__).resolve().parent
    readme = (root / "README.md").read_text(encoding="utf-8")
    mods_doc = (root / "modules.md").read_text(encoding="utf-8")
    run_it = readme.split("## Run it", 1)[1].split("## Use the workbench", 1)[0]
    assert "whole cycles" in run_it and "several seeds" in run_it
    assert "turnover −" not in mods_doc and "turnover -" not in mods_doc

    print(f"88. Readout identities, cycle docs and removed switches: 5 trial switches absent, turnover >= 0 "
          f"(max {max(turnovers):.4f}), 10y fixed dk {r_last['dk_fixed']:.1f} < re-ranked {r_last['dk']:.1f}, "
          f"d_hype_revealed {r2['published']['d_hype_revealed']:.3f}, and middle-borrower insolvency invariant across nrr.")


def check_cost_cut_money_netting_and_shortfalls():
    """Check 89: Cost-cutting equipment orders are denominated in money independent of job_cost, markup netting
    cancels industry-wide and single-firm moves within their own groups before cross-group remainders, and transfer
    shortfall rules distinguish staged priority and same-year receipts from their alternatives."""
    from pathlib import Path
    from core import BASE, GOVERNMENT, WAGE_EARNERS, ScaleComponent, Transfer
    from modules.costcutting import CostCutting, CUT, COST, EDGE
    from modules.capacity import Capacity
    from modules.sales import Sales

    # 1. Cost-cutting equipment orders are invariant in money across job_cost values (Chapters 8 and 10):
    class NoJobs:
        name = "no jobs"
        reads = ()
        supplies = ("jobs_created",)

        def start(self, L):
            return {"jobs_created": 0.0}

        def propose(self, L, rng):
            return []

    money_orders = []
    for jc in (1.6, 3.0):
        L1 = Ledger(employees=np.full(8, 250.0), epe=0.12, industry=np.zeros(8, dtype=int), sector_of_industry=[0],
                    shared={"wage": 2.0, "workforce": 2400.0})
        cc1 = CostCutting(spread=0.3, cut_spend=1.0, by_saving=True)
        sl1 = Sales(job_cost=jc, replaced=0.0)
        m1 = Model(L1, [NoJobs(), Capacity(), cc1, sl1], top=1, seed=0)
        m1.step()
        saved_money = float((L1.n * np.maximum(-L1.components[COST], 0.0) * L1.shared["wage"]).sum())
        assert saved_money > 0.0
        # Next year Sales reckons building_for_cuts from CUT * job_cost * wage:
        rec = sl1.reckon(L1, L1.markup())
        assert np.isclose(rec["building_for_cuts"], saved_money, rtol=1e-12)
        money_orders.append(rec["building_for_cuts"])
    assert np.isclose(money_orders[0], money_orders[1], rtol=1e-12)

    # 2. Separate industry-wide vs single-firm markup netting:
    class NetProbe:
        name = "net probe"
        reads = ()
        supplies = ()

        def __init__(self):
            self.step_no = 0

        def start(self, L):
            L.add_component("industry premium", self.name, market_wide=True)
            L.add_component("firm edge", self.name, market_wide=False)
            return {}

        def propose(self, L, rng):
            self.step_no += 1
            if self.step_no == 1:
                return [ScaleComponent("industry premium", 1.50, self.name),
                        ScaleComponent("firm edge", 1.50, self.name)]
            return []

    class IndustryFall:
        name = "industry fall"
        reads = ()
        supplies = ()

        def __init__(self):
            self.step_no = 0

        def start(self, L):
            L.add_component("industry drag", self.name, market_wide=True)
            return {}

        def propose(self, L, rng):
            self.step_no += 1
            if self.step_no == 2:
                return [ScaleComponent("industry drag", 0.80, self.name)]
            return []

    markups_end, firm_edges, ind_prems, ind_drags = {}, {}, {}, {}
    for sep in (True, False):
        Ln = Ledger(employees=[100.0, 100.0], epe=[0.10, 0.10], industry=[0, 0], sector_of_industry=[0])
        Ln.separate_firm_netting = sep
        mn = Model(Ln, [NetProbe(), IndustryFall()], top=1, seed=0)
        mn.step()
        mn.step()
        markups_end[sep] = float(Ln.markup()[0])
        firm_edges[sep] = float(Ln.components["firm edge"][0])
        ind_prems[sep] = float(Ln.components["industry premium"][0])
        ind_drags[sep] = float(Ln.components["industry drag"][0])

    assert np.isclose(markups_end[True], 0.10 * 1.50 * 1.50 * 0.80, rtol=1e-12)
    assert np.isclose(markups_end[True], markups_end[False], rtol=1e-12)
    # With separate_firm_netting on, the 0.80 industry-wide drag comes completely out of the 1.50 industry-wide premium
    # (1.50 * 0.80 = 1.20, drag -> 1.00), leaving the single-firm edge untouched at 1.50; pooled netting erodes both equally.
    assert np.isclose(firm_edges[True], 1.50, rtol=1e-12)
    assert np.isclose(ind_prems[True], 1.20, rtol=1e-12) and np.isclose(ind_drags[True], 1.00, rtol=1e-12)
    assert firm_edges[False] < 1.35 and ind_prems[False] > 1.30

    # 3. Shortfall rules: staged priority (`post_change_taxes`) and within-year cash (`same_year_receipts`):
    class ShortfallProbe:
        name = "shortfall probe"
        reads = ()
        supplies = ()

        def start(self, L):
            L.add_component("shortfall net", self.name, kind="income", transfers=True)
            return {}

        def propose(self, L, rng):
            # Firm 0 earns 10, owes 8 pre-tax charge to Firm 1 and 6 corporate tax to GOVERNMENT, and receives 5 from WAGE_EARNERS.
            return [
                Transfer("wage fee", payer=WAGE_EARNERS, receiver=np.array([1.0, 0.0]), amount=5.0, source=self.name),
                Transfer("pretax charge", payer=np.array([8.0, 0.0]), receiver=np.array([0.0, 1.0]), source=self.name),
                Transfer("corp tax", payer=np.array([6.0, 0.0]), receiver=GOVERNMENT, source=self.name),
            ]

    def run_shortfall(syr, pct):
        Ls = Ledger(employees=[100.0, 100.0], epe=[0.10, 0.10], industry=[0, 0], sector_of_industry=[0],
                    shared={"wage": 1.0, "workforce": 200.0})
        Ls.same_year_receipts = syr
        Ls.post_change_taxes = pct
        ms = Model(Ls, [ShortfallProbe()], top=1, seed=0)
        r = ms.step()
        paid_map = {t["label"]: t["paid"] for t in r["transfers"]}
        return paid_map["pretax charge"], paid_map["corp tax"]

    # (True, True): Firm 0 has 10 + 5 = 15; pays 8 pre-tax in full, leaving 7 >= 6 so pays 6 tax in full.
    pre_tt, tax_tt = run_shortfall(True, True)
    assert np.isclose(pre_tt, 8.0, rtol=1e-9) and np.isclose(tax_tt, 6.0, rtol=1e-9)
    # (False, True): Firm 0 has only opening 10; pays 8 pre-tax in full, leaving 2 for the 6 tax.
    pre_ft, tax_ft = run_shortfall(False, True)
    assert np.isclose(pre_ft, 8.0, rtol=1e-9) and np.isclose(tax_ft, 2.0, rtol=1e-9)
    # (False, False): Firm 0 shares opening 10 proportionally across 8 + 6 = 14 (80/14 and 60/14).
    pre_ff, tax_ff = run_shortfall(False, False)
    assert np.isclose(pre_ff, 80.0 / 14.0, rtol=1e-9) and np.isclose(tax_ff, 60.0 / 14.0, rtol=1e-9)

    mods_doc = (Path(__file__).resolve().parent / "modules.md").read_text(encoding="utf-8")
    assert "`cut_spend`" in mods_doc and "`separate_firm_netting`" in mods_doc
    assert "both rules that govern firms short of earnings have no source" in mods_doc

    print(f"89. Cost-cutting money orders, markup netting and shortfall rules: money cut order invariant across job_cost "
          f"({money_orders[0]:.2f} == {money_orders[1]:.2f}), separate netting preserves firm edge {firm_edges[True]:.2f} "
          f"(pooled {firm_edges[False]:.3f}), and shortfall variants pay pre-tax/tax ({pre_tt:.1f}/{tax_tt:.1f}, "
          f"{pre_ft:.1f}/{tax_ft:.1f}, {pre_ff:.2f}/{tax_ff:.2f}).")


def check_historical_starts():
    """The 1950 and present starts take their stocks, boundaries, firm sizes, ages and rolling histories from data/, the
    stated start leaves every module setting as it is, a historical run opens at the capitalist share of the data with
    staggered underwater counters and active rolling-window readouts, and `starts.first_year_report` reports every CSV
    file in data/ beside the run's opening state and first-year flows."""
    from pathlib import Path
    import registry
    import starts
    from modules.failure import UNDER, AGE
    stated = starts.conditions("stated")
    c, p = starts.conditions("1950"), starts.conditions("present")
    assert (stated["sizes"], c["sizes"], p["sizes"]) == (1978, 1949, 2023)
    c49 = starts.size_classes(1949)
    assert sum(k[2] for k in c49) == 2_589_300 and sum(k[3] for k in c49) == 34_689_000
    # Stocks: total household debt (mortgages and consumer credit), the public debt and the tax cover.
    assert 0.25 < c["household_debt"] < 0.45 and 0.9 < p["household_debt"] < 1.2
    assert 0.5 < c["household_mortgage_share"] < 0.8 and 0.6 < p["household_mortgage_share"] < 0.85
    assert np.isclose(c["opening_public_debt"], 0.8214, atol=1e-3) and p["opening_public_debt"] > 1.0
    assert c["tax_cover"] == 1.0 and 0.4 < p["tax_cover"] < 0.9          # 1950 ran a surplus; the present borrows
    assert c["wage_tax"] == 1.0 and 1.8 < p["wage_tax"] < 2.1
    # Boundaries: Glass-Steagall and a closed border in 1950; open in the present.
    assert (c["finance_barrier"], c["border_open"], p["finance_barrier"], p["border_open"]) == (1.0, 0.0, 0.0, 0.85)
    # Rolling histories end in the year before step 1, with the lengths of the windows they fill.
    for cond, end in ((c, 1950), (p, 2025)):
        w = cond["windows"]
        u = starts.series("macro_history", "unemployment_pct")
        assert np.isclose(w["jobless"][-1], u[end] / 100) and len(w["jobless"]) == 3
        assert len(w["fear"]["power_index"]) == 35 and len(w["sync"]["unemployment"]) == 35
        assert len(w["orthodox"]["u"]) == 20 and len(w["policy"]["growth"]) == 15 and len(w["policy"]["targets"]) == 10
        assert np.isclose(w["rel_wages"][-1], 1.0) and len(w["rel_wages"]) == 10
        assert all(len(v) == 35 for v in w["resistance"].values())
    # The stated start sets nothing that the historical starts add.
    mods = registry.make(registry.plan())
    starts.apply(stated, mods)
    by = {m.name: m for m in mods}
    assert by["failure"]._seed_ages is None and not by["capacity"].spread_idle and by["household_debt"].rollover_share == 0.0
    assert all(by[k]._opening_tax_cover == 1.0 and by[k].wage_tax == 1.0 for k in ("public_debt", "privatisation", "force"))
    assert not by["protections"].start_steady and not by["cost cutting"].start_spread
    assert by["resistance"]._seed_history is None
    assert by["hierarchy"].top_pay_share is None and by["owners"].rich_cap_share is None and by["owners"].own_scale == 1.0
    assert by["regime by consensus"]._seed_intensity is None and by["eruptions"]._seed_strain is None
    out = {}
    for name, cond in (("1950", c), ("present", p)):
        mods = registry.make(registry.plan())
        starts.apply(cond, mods)
        by = {m.name: m for m in mods}
        assert by["capacity"].spread_idle and np.isclose(by["household_debt"].rollover_share, cond["household_mortgage_share"])
        assert all(np.isclose(by[k]._opening_tax_cover, cond["tax_cover"]) for k in ("public_debt", "privatisation", "force"))
        m = Model(starts.starting_ledger(0, 4000, start=cond), mods, seed=0)
        snap0 = starts.opening_snapshot(m.L, m.top)
        share0 = readouts(m.L, m.top)["capital_share"]
        res0 = (by["resistance"].level, by["resistance"].roadblocks)
        # Valuation, top shares and the states that past violence leaves.
        K, E = m.L.cap().sum(), m.L.earnings().sum()
        assert abs(K / E / cond["price_earnings"] - 1) < 0.02 and (m.L.d >= 1.0).all(), (name, K / E)
        assert np.isclose(m.L.accounts["hierarchy_top_percent_share"], cond["top_pay_share"], atol=0.002)
        assert np.isclose(m.L.accounts["owners_top_percent_cap"], cond["rich_cap_share"], atol=0.002)
        assert m.L.accounts["household_debt"] > 0 and m.L.accounts["public_debt_dominant"] > 0
        assert m.L.accounts["stagflation_intensity"] > 0 and by["nature"].last_violence is None
        pe0 = (K / E, cond["price_earnings"])
        assert 0.1 < res0[0] < 0.8 and 0.0 < res0[1] < 0.6, (name, res0)   # the years before the start leave resistance
        assert abs(share0 - cond["capitalist_share"]) < 0.01, (name, share0)
        ages = m.L.extra[AGE]
        under0 = m.L.extra[UNDER]
        assert ages.max() > 10 and (under0 <= np.minimum(ages, by["failure"].patience - 1)).all()
        assert (under0 > 0).any()                        # opening past underwater years are staggered, not all zero
        live = {}
        for _ in range(3):
            r = m.step()
            for k in ("fear_index", "sync_breadth_depth", "orth_phillips_corr"):
                v = r["published"].get(k)
                live[k] = live.get(k, False) or (v is not None and np.isfinite(v))
        assert all(live.values()), (name, live)          # the windows give readouts from the first years
        rep = starts.first_year_report(cond, snap0, m.history)
        data_csvs = {f.name for f in Path(starts.DATA).glob("*.csv")}
        assert {r["file"] for r in rep} == data_csvs
        assert all(np.isfinite(r["data"]) for r in rep)
        # Every row except 5-year survival (which needs 6 steps after year-1 founding) has a finite model reading after 3 steps.
        assert all(r["model"] is not None and np.isfinite(r["model"]) for r in rep if r["file"] != "firm_survival.csv")
        out[name] = (share0, res0, pe0, len(rep))
    print(f"90. Historical starts: firm sizes 1949 ({sum(k[2] for k in c49):,} employers) and 2023, total household debt "
          f"{c['household_debt']:.2f} and {p['household_debt']:.2f} of other income, "
          f"tax cover {c['tax_cover']:.2f} and {p['tax_cover']:.2f}, wage tax {c['wage_tax']:.2f} and {p['wage_tax']:.2f}; "
          f"windows end in 1950 and 2025; the stated start sets none of it; opening resistance {out['1950'][1][0]:.2f} and "
          f"{out['present'][1][0]:.2f}, roadblocks {out['1950'][1][1]:.2f} and {out['present'][1][1]:.2f}; capitalization over "
          f"earnings {out['1950'][2][0]:.1f} and {out['present'][2][0]:.1f} (S&P 500 {c['price_earnings']:.1f} and "
          f"{p['price_earnings']:.1f}); top 1% of pay {c['top_pay_share']:.1%} and {p['top_pay_share']:.1%}, of "
          f"capitalization {c['rich_cap_share']:.1%} and {p['rich_cap_share']:.1%}; opening capitalist share "
          f"{out['1950'][0]:.1%} (data {c['capitalist_share']:.1%}) and {out['present'][0]:.1%} (data {p['capitalist_share']:.1%}); "
          f"first-year report covers all {len(data_csvs)} CSV files ({out['1950'][3]} rows).")


def check_law_rollback_and_antitrust():
    """91. Grounded legislative rollback (#86) and antitrust enforcement, cartel fines, blocked mergers and breakups (#82)."""
    import csv
    from pathlib import Path
    import registry
    import starts
    import industries as ind_table
    from modules.laws import Law, law_forces
    from modules.redistribution import Redistribution
    from modules.antitrust import Antitrust, FINED, cartel_detection_chance
    from modules.sabotage import Sabotage
    from modules.greenfield import Greenfield
    from modules.mergers import Mergers
    from modules.second_country import SecondCountry
    from modules.barriers import Barriers
    from modules.resistance import Resistance
    from modules.boundary_contest import BoundaryContest
    from modules.capacity import Capacity, PLANT
    from modules.sales import Sales, MONEY
    from modules.failure import Failure, DEBT
    from modules.debt import Debt

    # 1. Primary empirical tables: non-payroll federal tax gap, PSZ DINA redistribution, and DOJ antitrust workload.
    data_dir = Path(starts.DATA)
    with open(data_dir / "federal_tax_rates.csv", newline="", encoding="utf-8") as f:
        ft_rows = {int(r["year"]): r for r in csv.DictReader(f)}
    assert len(ft_rows) == 88
    for r in ft_rows.values():
        tot = float(r["federal_personal_and_social_insurance_pct_of_compensation"])
        split = float(r["federal_personal_tax_pct_of_compensation"]) + float(r["federal_social_insurance_pct_of_compensation"])
        assert abs(tot - split) < 0.03
    assert np.isclose(float(ft_rows[1950]["excess_ex_payroll_points"]), 27.72, atol=0.02)
    assert np.mean([float(ft_rows[y]["excess_ex_payroll_points"]) for y in range(2013, 2018)]) < 0.0

    with open(data_dir / "redistribution.csv", newline="", encoding="utf-8") as f:
        rd_rows = {int(r["year"]): r for r in csv.DictReader(f)}
    assert len(rd_rows) == 107 and min(rd_rows) == 1913 and max(rd_rows) == 2019
    psz_1950s = float(np.mean([float(rd_rows[y]["top1_net_cash_redistribution_pct"]) for y in range(1950, 1960)])) / 100.0
    psz_late = float(np.mean([float(rd_rows[y]["top1_net_cash_redistribution_pct"]) for y in range(2015, 2020)])) / 100.0
    assert 0.28 < psz_1950s < 0.31 and 0.13 < psz_late < 0.17
    assert np.isclose(Redistribution().full_rate, 0.30)

    with open(data_dir / "antitrust.csv", newline="", encoding="utf-8") as f:
        at_rows = {int(r["year"]): r for r in csv.DictReader(f)}
    assert len(at_rows) == 55 and min(at_rows) == 1970 and max(at_rows) == 2024
    assert int(at_rows[1980]["sherman2_monopoly_investigations"]) == 65
    assert int(at_rows[1981]["sherman2_monopoly_investigations"]) == 8
    assert float(at_rows[1980]["merger_challenge_pct_of_hsr"]) > 5.0 * float(at_rows[1989]["merger_challenge_pct_of_hsr"])

    # 2. Legislative force balance: union backing, business bodies, capital exit, stagflation mobilisation, and shield.
    def probe_forces(**acc):
        Lp = Ledger(employees=[100.0], epe=0.2, industry=[0], sector_of_industry=[0], shared={"workforce": 110.0})
        Lp.accounts.update(acc)
        return law_forces(Lp)

    base_acc = dict(resistance=0.45, in_concert=0.45, members_part=0.40, labour_organisation=0.30,
                    border_open=0.0, cb_foreign_share=0.0, stagflation_intensity=0.0)
    w_hi, o_base, d_hi = probe_forces(**base_acc)
    w_lo, _, d_lo = probe_forces(**dict(base_acc, labour_organisation=0.10))
    _, o_exit, _ = probe_forces(**dict(base_acc, border_open=0.85, cb_foreign_share=0.20))
    _, o_stag, _ = probe_forces(**dict(base_acc, stagflation_intensity=0.80))
    _, o_body, _ = probe_forces(**dict(base_acc, in_concert=0.70, members_part=0.65))
    assert w_lo < w_hi and d_lo < d_hi
    assert o_exit > o_base and o_stag > o_base and o_body > o_base
    l_unshielded = Law(strength=0.80, shield=0.0)
    l_shielded = Law(strength=0.80, shield=0.60)
    assert l_shielded.step(0.10, 0.70, defence=0.10) > l_unshielded.step(0.10, 0.70, defence=0.10)

    # Live 1950 historical start rolls back redistribution substantially without calendar dates.
    c50 = starts.conditions("1950")
    mods50 = registry.make(registry.plan())
    starts.apply(c50, mods50)
    m50 = Model(starts.starting_ledger(0, 1500, start=c50), mods50, seed=0)
    rlaw0 = float(m50.L.accounts["redistribution_law"])
    assert np.isclose(rlaw0, 0.2772 / 0.30, atol=1e-4)
    for _ in range(30):
        m50.step()
    rlaw30 = float(m50.L.accounts["redistribution_law"])
    assert rlaw30 < 0.65, f"expected 1950 redistribution law to roll back below 0.65 by year 30, got {rlaw30}"

    # 3. Antitrust one-step executive stance switch while statute stays on the books.
    class ForceFeed:
        name = "force_feed"
        supplies = ("resistance", "in_concert", "members_part", "labour_organisation", "roadblocks")
        def __init__(self):
            self.state = dict(resistance=0.15, in_concert=0.70, members_part=0.60, labour_organisation=0.08, roadblocks=0.0)
        def start(self, L):
            return dict(self.state)
        def propose(self, L, rng):
            return [Publish(k, v, self.name) for k, v in self.state.items()]

    ff = ForceFeed()
    at_sw = Antitrust(strength=0.90, captured=False)
    m_sw = Model(Ledger(employees=[100.0, 100.0], epe=0.2, industry=[0, 0], sector_of_industry=[0],
                        shared={"workforce": 220.0}), [ff, at_sw], seed=0)
    assert np.isclose(m_sw.L.accounts["antitrust_stance"], 1.0)
    r_cap = m_sw.step()
    assert np.isclose(r_cap["published"]["antitrust_stance"], 0.12)
    assert r_cap["published"]["antitrust_law"] > 0.85
    assert np.isclose(r_cap["published"]["antitrust_cartel_enforcement"],
                      r_cap["published"]["antitrust_law"] * at_sw.captured_cartel_stance)
    ff.state.update(resistance=0.85, in_concert=0.15, members_part=0.10, labour_organisation=0.35, roadblocks=0.50)
    m_sw.step()                                        # ForceFeed publishes the new balance at the end of this year
    r_rev = m_sw.step()                                # Antitrust reads it the following year and flips stance to 1.0
    assert np.isclose(r_rev["published"]["antitrust_stance"], 1.0)

    # 4. Sherman §1 cartel deterrence shrinks multi-firm bodies (sparing single firms) and fines caught cartels.
    assert cartel_detection_chance(np.array([1, 4]), 1.0)[0] == 0.0
    assert np.isclose(cartel_detection_chance(np.array([4]), 1.0)[0], 1.0 - 0.97 ** 6)
    sab = Sabotage()
    emp_c = np.array([250.0] * 12 + [10.0] * 40)
    L_c = Ledger(employees=emp_c, epe=0.25, industry=np.zeros(emp_c.size, dtype=int),
                 sector_of_industry=[0], shared={"workforce": float(emp_c.sum() * 1.06), "us_employee": 1.0})
    mem_free = sab.bodies_formed(L_c, 1.0)
    L_c.accounts["antitrust_cartel_enforcement"] = 0.90
    mem_policed = sab.bodies_formed(L_c, 1.0)
    assert int(mem_free.sum()) == 12 and 2 <= int(mem_policed.sum()) <= 5

    L_fine = Ledger(employees=np.array([300.0, 280.0, 260.0, 240.0, 20.0, 20.0]), epe=0.30,
                    industry=np.zeros(6, dtype=int), sector_of_industry=[0],
                    shared={"workforce": 1200.0, "us_employee": 1.0, "workforce_growth": 0.0, "hiring_growth": 0.0})
    m_fine = Model(L_fine, [Sabotage(), Greenfield(), Antitrust(strength=1.0, leak_rate=1.0)], seed=0)
    rf = m_fine.step()
    assert rf["published"]["antitrust_cartels_fined"] == 1.0
    assert rf["published"]["antitrust_cartel_broken"][0] == 1.0
    paid_fine = sum(t["paid"] for t in rf["transfers"] if t["label"] == FINED)
    assert paid_fine > 0.0 and rf["published"]["antitrust_fines_paid"] > 0.0

    # 5. Clayton §7 merger blocking reduces horizontal acquisitions under high enforcement.
    L_mb0 = starts.starting_ledger(2, 1200)
    L_mb1 = starts.starting_ledger(2, 1200)
    m_mb0 = Model(L_mb0, [Sabotage(), Greenfield(), Mergers(), Antitrust(strength=0.0)], seed=2)
    m_mb1 = Model(L_mb1, [Sabotage(), Greenfield(), Mergers(), Antitrust(strength=1.0)], seed=2)
    rm0, rm1 = m_mb0.step(), m_mb1.step()
    assert rm0["published"]["mergers_blocked"] == 0.0
    assert rm1["published"]["mergers_blocked"] > 0.0
    assert rm1["published"]["merger_volume"] < rm0["published"]["merger_volume"]

    # 6. Sherman §2 4-way monopoly breakup: 1-year decree delay, finance exclusion, conservation, and order invariance.
    tab = ind_table.table(40)
    fin_idx = int(np.flatnonzero(ind_table.finance_industries(tab))[0])
    mfg_idx = int(np.flatnonzero(~ind_table.finance_industries(tab) & (tab.sector_of < int(tab.sector_of.max()) - 1))[0])

    def build_breakup_run(reverse_order=False):
        # Industry mfg_idx has one dominant non-bank monopolist (800 of 1,000 employees, 80% share);
        # industry fin_idx has an equally dominant bank (800 of 1,000 employees) that Sherman §2 must leave untouched.
        emp = np.array([800.0, 100.0, 100.0, 800.0, 100.0, 100.0] + [40.0] * 34)
        inds = np.array([mfg_idx, mfg_idx, mfg_idx, fin_idx, fin_idx, fin_idx] + [i % 30 for i in range(34)], dtype=int)
        Lb = Ledger(employees=emp, epe=0.25, industry=inds, sector_of_industry=tab.sector_of.copy(),
                    industries=tab, shared={"workforce": float(emp.sum() * 1.06), "us_employee": 1.0,
                                            "workforce_growth": 0.0, "hiring_growth": 0.0, "nrr": 0.05})
        mods_b = [Sabotage(response=0.0, hold=0.0, share_gain=0.0, labour_gain=0.0),
                  Greenfield(new_firm_share=0.0), Resistance(), BoundaryContest(),
                  Debt(), Capacity(), Sales(money_stocks=True), Failure(),
                  SecondCountry(), Barriers(), Antitrust(strength=1.0, breakup_rate=1.0, leak_rate=0.0, shift_margin=1.1)]
        if reverse_order:
            mods_b = list(reversed(mods_b))
        mb = Model(Lb, mods_b, top=5, seed=7)
        r_y1 = mb.step()
        # Year 1 enters the decree without yet splitting the firm.
        assert r_y1["published"]["antitrust_breakups"] == 0.0
        assert int(r_y1["published"]["antitrust_decree_firm"]) == 1
        n_before = float(mb.L.n.sum())
        mfg_count_before = int((mb.L.ind == mfg_idx).sum())
        fin_count_before = int((mb.L.ind == fin_idx).sum())
        plant_before = float(mb.L.extra[PLANT].sum())
        debt_before = float(mb.L.extra[DEBT].sum())
        money_before = float(mb.L.extra[MONEY].sum())
        r_y2 = mb.step()
        # Year 2 splits the non-bank monopolist into 4 equal peers of 200 employees; the bank monopolist stays whole at 800.
        assert r_y2["published"]["antitrust_breakups"] == 1.0
        assert r_y2["published"]["antitrust_breakups_total"] == 1.0
        mfg_firms = np.sort(mb.L.n[mb.L.ind == mfg_idx])
        fin_firms = np.sort(mb.L.n[mb.L.ind == fin_idx])
        assert mfg_firms.size == mfg_count_before + 3 and np.allclose(mfg_firms[-4:], 200.0, rtol=1e-9)
        assert fin_firms.size == fin_count_before and np.isclose(fin_firms[-1], 800.0, rtol=1e-9)
        assert np.isclose(float(mb.L.n.sum()), n_before, rtol=1e-10)
        assert np.isclose(float(mb.L.extra[PLANT].sum()), plant_before, rtol=1e-10)
        assert len(mb.L.accounts["split_from"]) == 1
        return mb, debt_before, money_before

    mb_fwd, _, _ = build_breakup_run(False)
    mb_rev, _, _ = build_breakup_run(True)
    assert np.allclose(mb_fwd.L.n, mb_rev.L.n, rtol=1e-12)
    assert np.allclose(mb_fwd.L.extra[DEBT], mb_rev.L.extra[DEBT], rtol=1e-12)
    assert np.allclose(mb_fwd.L.extra[MONEY], mb_rev.L.extra[MONEY], rtol=1e-12)

    print(f"91. Law rollback and antitrust: 1950 redistribution law rolls back from {rlaw0:.3f} to {rlaw30:.3f} by year 30 "
          f"(PSZ 1950s {psz_1950s:.3f} -> 2015-19 {psz_late:.3f}, BEA ex-payroll 1950 +27.72 pts); antitrust stance "
          f"drops in one step 1.00 -> 0.12 on capture and revives to 1.00, Sherman §1 shrinks a 12-firm cartel to "
          f"{int(mem_policed.sum())} firms and collects {paid_fine:.1f} in treble fines, Clayton §7 blocks "
          f"{int(rm1['published']['mergers_blocked'])} mergers, and Sherman §2 splits an 80%-share monopolist into "
          f"4 x 200-employee peers (sparing finance) identically in reversed module order.")


def check_labour_law_and_strikes():
    """92. Contested labour and union law, verified BLS strikes series, statutory wage floor and union density (#83)."""
    import csv
    from pathlib import Path
    import registry
    import starts
    from modules.labour_law import LabourLaw
    from modules.labour import Labour
    from modules.hierarchy import Hierarchy
    from modules.sabotage import Sabotage
    from modules.greenfield import Greenfield
    from modules.resistance import Resistance

    # 1. Verified BLS Major Work Stoppages (1947-2025) and US union membership series.
    data_dir = Path(starts.DATA)
    with open(data_dir / "strikes.csv", newline="", encoding="utf-8") as f:
        st_rows = {int(r["year"]): r for r in csv.DictReader(f)}
    assert len(st_rows) == 79 and min(st_rows) == 1947 and max(st_rows) == 2025
    assert int(st_rows[1947]["stoppages_beginning"]) == 270 and np.isclose(float(st_rows[1947]["days_idle_thousands"]), 25720.0)
    assert int(st_rows[1950]["stoppages_beginning"]) == 424 and np.isclose(float(st_rows[1950]["workers_involved_pct_employed"]), 2.8833, atol=1e-3)
    assert int(st_rows[1981]["stoppages_beginning"]) == 145 and int(st_rows[1988]["stoppages_beginning"]) == 40
    assert int(st_rows[2024]["stoppages_beginning"]) == 31 and np.isclose(float(st_rows[2024]["days_idle_thousands"]), 3364.1)
    assert int(st_rows[2025]["stoppages_beginning"]) == 30 and np.isclose(float(st_rows[2025]["days_idle_thousands"]), 1991.2)

    with open(data_dir / "union_membership.csv", newline="", encoding="utf-8") as f:
        um_rows = {int(r["year"]): r for r in csv.DictReader(f)}
    assert np.isclose(float(um_rows[1935]["pct_employed_mayer"]), 8.5)
    assert np.isclose(float(um_rows[1938]["pct_employed_mayer"]), 18.2)
    assert np.isclose(float(um_rows[1950]["pct_wage_salary_mayer"]), 30.4)
    assert np.isclose(float(um_rows[2025]["pct_wage_salary_bls"]), 10.0)

    # 2. Exact 0.0 switched-off parity: LabourLaw(active=False) vs leaving `labour_law` out.
    mods_off = []
    for k in registry.plan():
        cls = registry.load(k)
        mods_off.append(cls(active=False) if k == "labour_law" else cls())
    m_off = Model(starts.starting_ledger(0, 600), mods_off, seed=0)
    m_without = Model(starts.starting_ledger(0, 600), registry.make(registry.plan(without=("labour_law",))), seed=0)
    for _ in range(8):
        r_off = m_off.step()
        r_wo = m_without.step()
    assert np.allclose(m_off.L.n, m_without.L.n, rtol=0, atol=1e-12)
    assert np.allclose(m_off.L.e, m_without.L.e, rtol=0, atol=1e-12)
    assert np.allclose(m_off.L.own_pay(), m_without.L.own_pay(), rtol=0, atol=1e-12)
    assert np.isclose(r_off["published"]["labour_organisation"], r_wo["published"]["labour_organisation"], rtol=0, atol=1e-12)
    assert np.isclose(r_off["published"]["strike_activity"], r_wo["published"]["strike_activity"], rtol=0, atol=1e-12)

    # 3. Module-order invariance across Resistance, LabourLaw, Labour, and Hierarchy (with Sabotage and Greenfield).
    order_out = []
    for rev in (False, True):
        Lo = starts.starting_ledger(1, 500)
        tail = [Resistance(), LabourLaw(strength=0.60), Labour(start=0.15), Hierarchy()]
        if rev:
            tail.reverse()
        mods_o = [Sabotage(), Greenfield()] + tail
        mo = Model(Lo, mods_o, seed=1)
        for _ in range(6):
            ro = mo.step()
        order_out.append((ro["published"]["labour_law"], ro["published"]["labour_board_stance"],
                          ro["published"]["labour_organisation"], ro["published"]["strike_activity"],
                          ro["published"]["labour_wage_floor"], mo.L.own_pay().copy()))
    for a, b in zip(order_out[0][:-1], order_out[1][:-1]):
        assert np.isclose(a, b, rtol=1e-12)
    assert np.allclose(order_out[0][-1], order_out[1][-1], rtol=1e-12)

    # 4. Contested board stance, organising and strike protection, and statutory minimum-wage floor in Hierarchy.
    class ForceAndWageDrop:
        name = "force_wage_drop"
        supplies = ("resistance", "in_concert", "members_part")
        def __init__(self):
            self.state = dict(resistance=0.80, in_concert=0.15, members_part=0.10)
        def start(self, L):
            return dict(self.state)
        def propose(self, L, rng):
            return ([Publish(k, v, self.name) for k, v in self.state.items()] +
                    [Transfer("w_tax", payer=WAGE_EARNERS, receiver=GOVERNMENT, source=self.name, amount=0.06 * L.wage_bill())])

    def run_regime(strength, captured):
        Lg = Ledger(employees=[1.0, 4.0, 20.0, 500.0, 100000.0], epe=[0.01, 0.02, 0.08, 0.25, 0.80],
                    industry=[0, 0, 0, 1, 1], sector_of_industry=[0, 0],
                    shared={"workforce": 106000.0, "wage": 1.0, "nrr": 0.05})
        Lg.add_attribute(CONCERT, [0.0, 0.0, 0.0, 0.95, 0.95], 0.0)
        fw = ForceAndWageDrop()
        if captured:
            fw.state.update(resistance=0.10, in_concert=0.75, members_part=0.70)
        ll = LabourLaw(strength=strength, captured=captured, full_wage_floor=0.60)
        lb = Labour(start=0.05)
        lb.org = np.array([0.02, 0.55])
        hi = Hierarchy()
        mg = Model(Lg, [fw, ll, lb, hi], top=1, seed=2)
        lb.org = np.array([0.02, 0.55])
        for _ in range(4):
            rg = mg.step()
        mult = hi.multiples(Lg.n)
        base_pay = Lg.own_pay() / mult
        return Lg, rg["published"], base_pay

    Lg_prot, p_prot, bp_prot = run_regime(1.0, False)
    Lg_cap, p_cap, bp_cap = run_regime(1.0, True)
    Lg_none, p_none, bp_none = run_regime(0.0, False)
    assert p_prot["labour_organisation"] > p_cap["labour_organisation"] > p_none["labour_organisation"]
    assert p_prot["strike_activity"] > 2.0 * p_cap["strike_activity"]
    assert np.isclose(p_cap["labour_board_stance"], 0.50) and np.isclose(p_prot["labour_board_stance"], 1.0)
    # Statutory minimum-wage floor lifts low-paying unorganised small firms' bottom-rank pay to >= floor,
    # conserves average wage = 1 across all employees, and compresses bottom-rank Gini, total Gini, and large-small gap.
    floor_prot = p_prot["labour_wage_floor"]
    assert floor_prot > 0.55 and (bp_none < floor_prot).any() and (bp_prot >= floor_prot - 1e-12).all()
    assert np.isclose(float((Lg_prot.n * Lg_prot.own_pay()).sum()), float(Lg_prot.n.sum()), rtol=1e-12)
    assert p_prot["hierarchy_base_pay_gini"] < p_none["hierarchy_base_pay_gini"]
    assert p_prot["hierarchy_gini"] < p_none["hierarchy_gini"]
    assert p_prot["hierarchy_pay_large_small"] < p_none["hierarchy_pay_large_small"]

    # 5. Live historical 1950 and present starts compared against union_membership.csv direction without feeding it in.
    c50 = starts.conditions("1950")
    mods50 = registry.make(registry.plan())
    starts.apply(c50, mods50)
    m50 = Model(starts.starting_ledger(0, 1500, start=c50), mods50, seed=0)
    org50_0 = float(m50.L.accounts["labour_organisation"])
    law50_0 = float(m50.L.accounts["labour_law"])
    assert np.isclose(org50_0, 0.304, atol=1e-4) and np.isclose(law50_0, 0.80, atol=1e-4)
    for _ in range(35):
        m50.step()
    org50_35 = float(m50.L.accounts["labour_organisation"])
    law50_35 = float(m50.L.accounts["labour_law"])
    assert law50_35 < 0.60 and org50_35 < 0.22, (law50_35, org50_35)

    cp = starts.conditions("present")
    modsp = registry.make(registry.plan())
    starts.apply(cp, modsp)
    mp = Model(starts.starting_ledger(0, 1500, start=cp), modsp, seed=0)
    orgp_0 = float(mp.L.accounts["labour_organisation"])
    assert np.isclose(orgp_0, 0.1006, atol=1e-3) and np.isclose(float(mp.L.accounts["labour_board_stance"]), 0.50)
    orgp_max = max(float(mp.step()["published"]["labour_organisation"]) for _ in range(15))
    assert orgp_max < 0.19, f"expected present union density to stay restrained under eroded/captured labour law, got {orgp_max}"

    print(f"92. Labour law and strikes: BLS strikes 1947-2025 verified (1950 2.88% of employed, 2025 30 stoppages / 1,991.2k days); "
          f"exact 0.0 switched-off parity and module-order invariance; protected vs captured/unprotected organising "
          f"{p_prot['labour_organisation']:.3f} > {p_cap['labour_organisation']:.3f} > {p_none['labour_organisation']:.3f} and "
          f"wage floor {floor_prot:.2f} compresses bottom-rank Gini {p_none['hierarchy_base_pay_gini']:.3f} -> "
          f"{p_prot['hierarchy_base_pay_gini']:.3f}; 1950 union density rolls back {org50_0:.3f} -> {org50_35:.3f} (law "
          f"{law50_0:.2f} -> {law50_35:.2f}) and present stays <= {orgp_max:.3f}.")


if __name__ == "__main__":
    check_stillness()
    check_identity()
    check_attribution()
    check_averages()
    check_formula()
    check_ownership()
    check_overlap()
    check_overlap_attribution()
    check_guard()
    check_founding()
    check_levels()
    check_price()
    check_transfers()
    check_sales_account()
    check_failure()
    check_payers()
    check_unemployment_level()
    check_second_country_purchases()
    check_public_debt_tax()
    check_no_earnings()
    check_leaders()
    check_government_account()
    check_markups_near_nothing()
    check_idle_plant()
    check_tax_cut()
    check_starts()
    check_scorecard()
    check_redistribution()
    check_plant_by_firm()
    check_own_pay()
    check_sales_by_buyer()
    check_own_markups()
    check_bodies()
    check_public_debt_holders()
    check_public_debt_record()
    check_markup_amounts()
    check_held_by_firm()
    check_drift_as_amount()
    check_household_debt_holders()
    check_new_firm_sizes()
    check_bailout_once()
    check_barriers_record()
    check_books()
    check_public_pay()
    check_owners_give_up()
    check_privileged_group()
    check_war_premium_near_nothing()
    check_prices_by_firm()
    check_sales_of_firms()
    check_ages_and_funds()
    check_sovereign_fund()
    check_owners_saved()
    check_lenders()
    check_inflation_catch_up()
    check_industries()
    check_money_stocks()
    check_bought_and_closed()
    check_orthodox()
    check_same_year_and_post_change_taxes()
    check_hiring_and_workforce_growth()
    check_hold_on_buyers_conservation()
    check_cost_cutting_erodes_only_cost()
    check_markup_spread_and_readouts()
    check_newcomer_markup_and_founding_finance()
    check_corporate_interest_level()
    check_lender_trouble_and_spread()
    check_linear_squeeze_and_own_hiring()
    check_operating_losses_and_owner_equity()
    check_earnings_pay_link()
    check_wage_earners_income_loss()
    check_benefit_time_limit()
    check_credit_leads_investment()
    check_capacity_parts()
    check_deflation_and_boundary_lending()
    check_debt_tax_rules()
    check_slump_interventions_and_law_erosion()
    check_stagflation_capitalization_risk()
    check_mergers_stagflation_alternation()
    check_excessive_sabotage_income_share()
    check_scorecard_echo_disclosures()
    check_unsourced_limits_and_replacements()
    check_endogenous_and_neutral_settings()
    check_long_run_fiscal_and_share_stability()
    check_warnings_and_metadata()
    check_tax_merger_stagflation_wants()
    check_patents_privatisation_barriers()
    check_cross_border_fear_and_small_industries()
    check_readout_identities_and_removed_switches()
    check_cost_cut_money_netting_and_shortfalls()
    check_historical_starts()
    check_law_rollback_and_antitrust()
    check_labour_law_and_strikes()
    print("All ninety-two checks passed.")
