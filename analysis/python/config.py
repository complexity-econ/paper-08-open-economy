"""Shared configuration for Paper-08 analysis scripts."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# --- Paths ---
BASE_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = BASE_DIR / "simulations" / "results"
FIGURES_DIR = BASE_DIR / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# --- Matplotlib defaults ---
plt.rcParams.update({
    "figure.dpi": 200,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
})

# --- Sweep grids ---
BDP_LEVELS = list(range(0, 5001, 250))  # 21 levels: 0, 250, ..., 5000
C1_BDP = [0, 500, 1000, 2000, 3000]     # 5 levels for C1/C4
C3_BDP = [500, 2000]                      # 2 levels for C3

# --- C1 modes ---
C1_MODES = {
    "closed_pln": {"label": "Closed PLN", "env": {}},
    "oe_pln":     {"label": "Open Economy PLN", "env": {"OPEN_ECON": "true"}},
    "oe_eur":     {"label": "Open Economy EUR", "env": {"OPEN_ECON": "true"}},
}

# --- C2 variants ---
C2_VARIANTS = {
    "oe_pln": {"label": "OE PLN", "regime": "pln"},
    "oe_eur": {"label": "OE EUR", "regime": "eur"},
}

# --- C3 import profiles ---
IMPORT_PROFILES = {
    "baseline":  [0.15, 0.50, 0.20, 0.15, 0.05, 0.12],
    "low":       [0.08, 0.25, 0.10, 0.08, 0.03, 0.06],
    "high":      [0.22, 0.75, 0.30, 0.22, 0.08, 0.18],
    "mfg_heavy": [0.05, 0.70, 0.10, 0.05, 0.03, 0.05],
    "svc_heavy": [0.25, 0.20, 0.35, 0.20, 0.05, 0.05],
}

IMPORT_PROFILE_LABELS = {
    "baseline":  "Baseline (GUS/WIOD)",
    "low":       "Low (50% baseline)",
    "high":      "High (150% baseline)",
    "mfg_heavy": "Mfg-heavy",
    "svc_heavy": "Services-heavy",
}

# --- C4 factorial cells ---
FACTORIAL_CELLS = [
    "closed_noio", "closed_io050", "closed_io075",
    "oe_noio", "oe_io050", "oe_io075",
]

FACTORIAL_LABELS = {
    "closed_noio":  "Closed, no I-O",
    "closed_io050": r"Closed, I-O $\kappa=0.50$",
    "closed_io075": r"Closed, I-O $\kappa=0.75$",
    "oe_noio":      "OE, no I-O",
    "oe_io050":     r"OE, I-O $\kappa=0.50$",
    "oe_io075":     r"OE, I-O $\kappa=0.75$",
}

# --- Colors ---
MODE_COLORS = {
    "closed_pln": "#1f77b4",  # blue
    "oe_pln":     "#2ca02c",  # green
    "oe_eur":     "#d62728",  # red
}

PROFILE_COLORS = {
    "baseline":  "#1f77b4",
    "low":       "#2ca02c",
    "high":      "#d62728",
    "mfg_heavy": "#ff7f0e",
    "svc_heavy": "#9467bd",
}

FACTORIAL_COLORS = {
    "closed_noio":  "#1f77b4",
    "closed_io050": "#aec7e8",
    "closed_io075": "#6baed6",
    "oe_noio":      "#2ca02c",
    "oe_io050":     "#98df8a",
    "oe_io075":     "#74c476",
}

# --- Sector metadata ---
SECTOR_NAMES = ["BPO/SSC", "Manufacturing", "Retail/Services",
                "Healthcare", "Public", "Agriculture"]
SECTOR_SIGMAS = [50.0, 10.0, 5.0, 2.0, 1.0, 3.0]

# --- Default import content (GUS/WIOD calibration) ---
DEFAULT_IMPORT_CONTENT = [0.15, 0.50, 0.20, 0.15, 0.05, 0.12]

# --- CSV helpers ---
def read_terminal(path):
    """Read a terminal CSV (European format: semicolon sep, comma decimals)."""
    return pd.read_csv(path, sep=";", decimal=",")


def read_timeseries(path):
    """Read a timeseries CSV (European format)."""
    return pd.read_csv(path, sep=";", decimal=",")


# --- C1 loaders ---
def load_c1_validation(mode, bdp_levels=None):
    """Load C1 validation results. mode: 'closed_pln', 'oe_pln', 'oe_eur'."""
    if bdp_levels is None:
        bdp_levels = C1_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c1_{mode}_bdp{bdp}_terminal.csv"
        fpath = RESULTS_DIR / "c1_validation" / mode / fname
        if fpath.exists():
            data[bdp] = read_terminal(fpath)
    return data


def load_c1_timeseries(mode, bdp_levels=None):
    """Load C1 validation timeseries."""
    if bdp_levels is None:
        bdp_levels = C1_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c1_{mode}_bdp{bdp}_timeseries.csv"
        fpath = RESULTS_DIR / "c1_validation" / mode / fname
        if fpath.exists():
            data[bdp] = read_timeseries(fpath)
    return data


# --- C2 loaders ---
def load_c2_bdp_phase(variant):
    """Load C2 BDP phase diagram. variant: 'oe_pln' or 'oe_eur'."""
    # Filename prefix: c2_oepln / c2_oeeur (no underscore in variant)
    fname_variant = variant.replace("_", "")
    data = {}
    for bdp in BDP_LEVELS:
        fname = f"c2_{fname_variant}_bdp{bdp}_terminal.csv"
        fpath = RESULTS_DIR / "c2_bdp_phase" / variant / fname
        if fpath.exists():
            data[bdp] = read_terminal(fpath)
    return data


def load_c2_timeseries(variant):
    """Load C2 timeseries. variant: 'oe_pln' or 'oe_eur'."""
    fname_variant = variant.replace("_", "")
    data = {}
    for bdp in BDP_LEVELS:
        fname = f"c2_{fname_variant}_bdp{bdp}_timeseries.csv"
        fpath = RESULTS_DIR / "c2_bdp_phase" / variant / fname
        if fpath.exists():
            data[bdp] = read_timeseries(fpath)
    return data


# --- C3 loaders ---
def load_c3_import_content(profile, bdp_levels=None):
    """Load C3 import content results for a given profile."""
    if bdp_levels is None:
        bdp_levels = C3_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c3_{profile}_bdp{bdp}_terminal.csv"
        fpath = RESULTS_DIR / "c3_import_content" / fname
        if fpath.exists():
            data[bdp] = read_terminal(fpath)
    return data


def load_c3_timeseries(profile, bdp_levels=None):
    """Load C3 timeseries for a given profile."""
    if bdp_levels is None:
        bdp_levels = C3_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c3_{profile}_bdp{bdp}_timeseries.csv"
        fpath = RESULTS_DIR / "c3_import_content" / fname
        if fpath.exists():
            data[bdp] = read_timeseries(fpath)
    return data


# --- C4 loaders ---
def load_c4_factorial(cell, bdp_levels=None):
    """Load C4 factorial results for a given cell."""
    if bdp_levels is None:
        bdp_levels = C1_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c4_{cell}_bdp{bdp}_terminal.csv"
        fpath = RESULTS_DIR / "c4_factorial" / cell / fname
        if fpath.exists():
            data[bdp] = read_terminal(fpath)
    return data


def load_c4_timeseries(cell, bdp_levels=None):
    """Load C4 factorial timeseries for a given cell."""
    if bdp_levels is None:
        bdp_levels = C1_BDP
    data = {}
    for bdp in bdp_levels:
        fname = f"c4_{cell}_bdp{bdp}_timeseries.csv"
        fpath = RESULTS_DIR / "c4_factorial" / cell / fname
        if fpath.exists():
            data[bdp] = read_timeseries(fpath)
    return data


# --- Analysis helpers ---
def adoption_curve(sweep_data):
    """From a bdp->DataFrame sweep, compute mean and std of TotalAdoption at each BDP."""
    bdps, means, stds = [], [], []
    for bdp in sorted(sweep_data.keys()):
        df = sweep_data[bdp]
        bdps.append(bdp)
        means.append(df["TotalAdoption"].mean())
        stds.append(df["TotalAdoption"].std())
    return bdps, means, stds


def metric_curve(sweep_data, col):
    """From a bdp->DataFrame sweep, compute mean and std of any column."""
    bdps, means, stds = [], [], []
    for bdp in sorted(sweep_data.keys()):
        df = sweep_data[bdp]
        if col in df.columns:
            bdps.append(bdp)
            means.append(df[col].mean())
            stds.append(df[col].std())
    return bdps, means, stds


def find_critical_bdp(bdps, stds):
    """Find BDP_c = argmax(std(adoption)) -- variance peak proxy for critical point."""
    if not stds:
        return None
    idx = max(range(len(stds)), key=lambda i: stds[i])
    return bdps[idx]
