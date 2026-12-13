"""Project configuration: paths, constants, and comparison settings."""

from pathlib import Path

# Paths
ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
OUTPUTS_FIGURES = ROOT / "outputs" / "figures"
REPORTS = ROOT / "reports"

# Analysis constants
COMPARISON_COUNTRIES = [
    "Nigeria",
    "Ghana",
    "Kenya",
    "South Africa",
    "Senegal",
    "Uganda",
    "Tanzania",
]

NREDSS_STATES = [
    "Akwa Ibom",
    "Bauchi",
    "Ekiti",
    "Oyo",
    "Enugu",
    "Kwara",
    "Plateau",
    "Kano",
    "Sokoto",
]

# NREDSS survey period for inflation notes (report values in NGN; adjust if comparing across years)
NREDSS_REFERENCE_YEAR = 2024

# Standard output files
NREDSS_CLEAN = DATA_PROCESSED / "nredss_state_summary_clean.csv"
GHS_CLEAN = DATA_PROCESSED / "ghs_household_clean.csv"
GHS_SUMMARY = DATA_PROCESSED / "ghs_electricity_summary_clean.csv"
ENTERPRISE_NIGERIA_CLEAN = DATA_PROCESSED / "enterprise_nigeria_clean.csv"
ENTERPRISE_AFRICA_CLEAN = DATA_PROCESSED / "enterprise_africa_comparison_clean.csv"
AFRICA_ACCESS_CLEAN = DATA_PROCESSED / "africa_access_clean.csv"
NERC_CLEAN = DATA_PROCESSED / "nerc_generation_clean.csv"
NERC_WIDE = DATA_PROCESSED / "nerc_generation_wide.csv"
MINIGRIDS_CLEAN = DATA_PROCESSED / "mini_grids_clean.csv"
MINIGRIDS_STATE = DATA_PROCESSED / "minigrids_state_summary.csv"
RELIABILITY_SUMMARY = DATA_PROCESSED / "reliability_summary.csv"
COST_SUMMARY = DATA_PROCESSED / "cost_burden_summary.csv"
AFRICA_BENCHMARK = DATA_PROCESSED / "africa_benchmark_summary.csv"


def ensure_dirs() -> None:
    for path in [DATA_RAW, DATA_PROCESSED, OUTPUTS_FIGURES, REPORTS]:
        path.mkdir(parents=True, exist_ok=True)
