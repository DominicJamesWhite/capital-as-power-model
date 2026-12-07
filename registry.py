"""Every module of the model, and the modules that can take the place of one of them.

The model is all of its modules running together. Each module has its own file so that a better
version can replace it. Modules are not meant to be left out.

Each entry maps a short name to the file and the class that hold the module:

    MODULES["sales"] = ("modules.sales", "Sales")

MODULES lists every module that runs by default, in the order in which they run.

REPLACEMENTS lists modules that can run in place of one of them. A module names the modules whose
place it can take in its `replaces`, by the names the modules give themselves.

BASIC is a set of 10 modules that can run by itself. The tests in checks.py use it. It has no
government, does not limit sales to what buyers spend and has no household debt. Its results are
not the model's results.

From the command line:

    python full.py 30000 60                       every module
    python full.py 30000 60 0 --with envelope     module 9 in place of module 14 (both open the
                                                  boundaries around sectors and countries)
    python full.py 30000 60 0 --without failure   every module but one, for a test
    python full.py 30000 60 0 --basic             the basic set
"""
import importlib

MODULES = {}
MODULES["sabotage"] = ("modules.sabotage", "Sabotage")
MODULES["debt"] = ("modules.debt", "Debt")
MODULES["greenfield"] = ("modules.greenfield", "Greenfield")
MODULES["cost_cutting"] = ("modules.costcutting", "CostCutting")
MODULES["stagflation"] = ("modules.stagflation", "Stagflation")
MODULES["resistance"] = ("modules.resistance", "Resistance")
MODULES["failure"] = ("modules.failure", "Failure")
MODULES["sales"] = ("modules.sales", "Sales")
MODULES["leaders"] = ("modules.leaders", "Leaders")
MODULES["boundary_contest"] = ("modules.boundary_contest", "BoundaryContest")
MODULES["regime_consensus"] = ("modules.regimes", "ConsensusRegime")
MODULES["coalitions"] = ("modules.coalitions", "Coalitions")
MODULES["force"] = ("modules.force", "Force")
MODULES["owners"] = ("modules.owners", "Owners")
MODULES["hype"] = ("modules.hype", "Hype")
MODULES["risk_shaping"] = ("modules.risk_shaping", "RiskShaping")
MODULES["public_debt"] = ("modules.public_debt", "PublicDebt")
MODULES["policy_rate"] = ("modules.policy_rate", "PolicyRate")
MODULES["protections"] = ("modules.protections", "Protections")
MODULES["privatisation"] = ("modules.privatisation", "Privatisation")
MODULES["slump_spending"] = ("modules.slump_spending", "SlumpSpending")   # counter-cyclical government spending during downturns
MODULES["redistribution"] = ("modules.redistribution", "Redistribution")
MODULES["antitrust"] = ("modules.antitrust", "Antitrust")
MODULES["labour_law"] = ("modules.labour_law", "LabourLaw")
MODULES["barriers"] = ("modules.barriers", "Barriers")
MODULES["ages"] = ("modules.ages", "Ages")   # age structure, retirement at 65 and pay-as-you-go Social Security
MODULES["proletarianization"] = ("modules.proletarianization", "Proletarianization")
MODULES["labour"] = ("modules.labour", "Labour")
MODULES["household_debt"] = ("modules.household_debt", "HouseholdDebt")
MODULES["hierarchy"] = ("modules.hierarchy", "Hierarchy")
MODULES["wants"] = ("modules.wants", "Wants")
MODULES["eruptions"] = ("modules.eruptions", "Eruptions")
MODULES["energy"] = ("modules.energy", "Energy")
MODULES["externalisation"] = ("modules.externalisation", "Externalisation")
MODULES["nature"] = ("modules.nature", "Nature")
MODULES["second_country"] = ("modules.second_country", "SecondCountry")   # applies the merger rule to each country
MODULES["cross_border"] = ("modules.cross_border", "CrossBorder")
MODULES["currencies"] = ("modules.currencies", "Currencies")   # acts once owners cross the border
MODULES["sovereign_funds"] = ("modules.sovereign_funds", "SovereignFunds")
MODULES["synchronisation"] = ("modules.synchronisation", "Synchronisation")   # a readout; it changes no term of any firm
MODULES["fear"] = ("modules.fear", "Fear")   # a readout; it also weakens upward pushes on hype
MODULES["plant"] = ("modules.plant", "Plant")   # a readout of capitalization against equipment; it changes nothing and no module reads it
MODULES["concentration_measures"] = ("modules.concentration_measures", "ConcentrationMeasures")   # a readout
MODULES["orthodox"] = ("modules.orthodox", "Orthodox")   # a readout of orthodox macroeconomic measures; it changes nothing and no module reads it
MODULES["capacity"] = ("modules.capacity", "Capacity")   # productive capacity, equipment orders and idle equipment

REPLACEMENTS = {}
REPLACEMENTS["mergers"] = ("modules.mergers", "Mergers")   # one country only, in place of second_country
# Other versions of the module that chooses between buying firms and raising prices: module 7
# (regime.py) and two more from module 15 (regimes.py). The default, regime_consensus, is the third
# from module 15 and waits for a consensus among the largest firms.
REPLACEMENTS["regime"] = ("modules.regime", "Regime")   # compares recent mergers with earlier ones
REPLACEMENTS["regime_targets"] = ("modules.regimes", "TargetsRegime")   # looks at how many firms are left to buy
REPLACEMENTS["regime_ahead"] = ("modules.regimes", "AheadRegime")   # looks at the lead of the top 100
REPLACEMENTS["envelope"] = ("modules.envelope", "Envelope")   # module 9, in place of boundary_contest

# Other names that work on the command line. The "compass" names are the old names of the regime
# modules. They keep working for one version, so that saved runs still load.
ALIASES = {"regimes": "regime_consensus", "compasses": "regime_consensus", "compass_consensus": "regime_consensus", "compass": "regime",
           "compass_targets": "regime_targets", "compass_ahead": "regime_ahead"}

# Old names that modules gave themselves, and their new names. Saved runs record these names.
RENAMED = {"compass": "regime", "compass by consensus": "regime by consensus",
           "compass by targets": "regime by targets", "compass by lead": "regime by lead"}

BASIC = ("sabotage", "debt", "greenfield", "mergers", "cost_cutting", "stagflation", "regime", "resistance",
         "envelope", "failure")


def where(name):
    """The file and class of a module, by its short name."""
    name = ALIASES.get(name, name)
    if name in MODULES:
        return MODULES[name]
    if name in REPLACEMENTS:
        return REPLACEMENTS[name]
    raise KeyError(f"No module is called '{name}'. The names are in registry.py.")


def load(name):
    """The class of a module, by its short name."""
    path, cls = where(name)
    return getattr(importlib.import_module(path), cls)


def make(names):
    """Build the named modules with their default settings."""
    return [load(name)() for name in names]


def basic():
    """The basic set, built with its default settings."""
    return make(BASIC)


def plan(swap=(), without=(), start=None):
    """The short names of the modules of one run, in running order.

    It starts from every module, or from the names in `start`. Each module in `swap` goes in the place
    of the module it replaces, or at the end if it replaces none in the run. The modules in `without`
    are left out. A name in `without` may be a short name or the name the module gives itself."""
    keys = [ALIASES.get(k, k) for k in (MODULES if start is None else start)]
    without = [RENAMED.get(n, n) for n in without]
    own = {k: load(k).name for k in keys}
    swapped = set()
    for k in (ALIASES.get(s, s) for s in swap):
        if k in keys:
            raise ValueError(f"The module '{k}' is already in the run.")
        cls = load(k)
        own[k] = cls.name
        places = [i for i, x in enumerate(keys) if own[x] in getattr(cls, "replaces", ())]
        for x in (keys[i] for i in places):
            if x in swapped:
                raise ValueError(f"The modules '{x}' and '{k}' do the same job, so they cannot run together.")
        swapped.add(k)
        if places:
            keys[places[0]] = k
            keys = [x for i, x in enumerate(keys) if i not in places[1:]]
        else:
            keys.append(k)
    unknown = {n for n in without if n not in keys and n not in own.values()
               and ALIASES.get(n, n) not in keys}
    if unknown:
        raise ValueError(f"No module in the run is called {', '.join(sorted(unknown))}.")
    gone = {ALIASES.get(n, n) for n in without}
    return [k for k in keys if k not in gone and own[k] not in gone]
