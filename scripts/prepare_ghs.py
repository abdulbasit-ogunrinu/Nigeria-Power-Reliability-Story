"""Prepare GHS-Panel Wave 5 inputs for analysis.

Inputs (both optional):
  data/raw/ghs_electricity_summary.csv   published national/zone/urban-rural tables
  data/raw/ghs_household_extract.csv     household-level extract (login-gated microdata)

Outputs:
  data/processed/ghs_electricity_summary_clean.csv
  data/processed/ghs_household_clean.csv

The household-level extract is optional because the GHS-Panel Wave 5 microdata are
login-gated. When it is absent, the published summary tables are still processed.
This script is intentionally defensive: GHS variable names differ across waves/exports.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, require_columns, save_csv, standardize_area, summarize_missing


NUMERIC_COLS = [
    "outages_last_7_days",
    "hours_supply_per_day",
    "generator_fuel_expenditure_last_month_ngn",
    "weight",
]


def normalize_binary(series: pd.Series) -> pd.Series:
    if series.dtype == bool:
        return series.astype("Int64")
    mapped = (
        series.astype(str)
        .str.strip()
        .str.lower()
        .map({"1": 1, "0": 0, "yes": 1, "no": 0, "y": 1, "n": 0, "true": 1, "false": 0})
    )
    return mapped.astype("Int64")


def prepare_summary() -> None:
    """Clean the published GHS-Panel Wave 5 electricity summary tables."""
    df = read_csv_if_exists(config.DATA_RAW / "ghs_electricity_summary.csv")
    if df is None:
        return
    require_columns(df, ["geography", "survey_year"], "ghs_electricity_summary.csv")
    out = df.copy()
    out["geography"] = out["geography"].astype(str).str.strip()
    numeric_cols = [
        "access_pct",
        "households_without_access_pct",
        "grid_main_source_share_pct",
        "minigrid_main_source_share_pct",
        "generator_main_source_share_pct",
        "solar_main_source_share_pct",
        "blackouts_per_week",
        "typical_outage_hours",
        "total_blackout_hours_week",
        "generator_ownership_pct",
    ]
    out = coerce_numeric(out, numeric_cols)
    for col in ["access_pct", "households_without_access_pct", "generator_ownership_pct"]:
        if col in out.columns:
            bad = out[(out[col] < 0) | (out[col] > 100)]
            if not bad.empty:
                print(f"[warn] {col} outside 0-100 in {len(bad)} GHS summary rows")
    summarize_missing(out, "GHS electricity summary")
    save_csv(out, config.GHS_SUMMARY)


def main() -> int:
    config.ensure_dirs()
    prepare_summary()

    df = read_csv_if_exists(config.DATA_RAW / "ghs_household_extract.csv")
    if df is None:
        print("No household-level GHS extract found (microdata are login-gated). Skipping household analysis.")
        # Remove a stale processed household extract so it is not reused later.
        if config.GHS_CLEAN.exists():
            config.GHS_CLEAN.unlink()
            print(f"[clean] Removed stale {config.GHS_CLEAN.name}")
        return 0

    out = df.copy()
    for col in ["state", "zone", "urban_rural", "main_electricity_source"]:
        if col in out.columns:
            out[col] = out[col].astype(str).str.strip()
    if "urban_rural" in out.columns:
        out["urban_rural"] = out["urban_rural"].map(standardize_area)

    for col in ["has_electricity", "owns_generator"]:
        if col in out.columns:
            out[col] = normalize_binary(out[col])

    out = coerce_numeric(out, NUMERIC_COLS)

    # Derived flags
    if "outages_last_7_days" in out.columns:
        out["reported_any_outage_7d"] = (out["outages_last_7_days"] > 0).astype("Int64")
        # Do NOT convert 7-day outages to monthly counts without an explicit assumption.
        out["outages_per_30d_linear_estimate"] = out["outages_last_7_days"] * (30 / 7)

    if "hours_supply_per_day" in out.columns:
        out["hours_without_supply_per_day"] = (24 - out["hours_supply_per_day"]).clip(lower=0, upper=24)

    # Simple quality checks
    if "hours_supply_per_day" in out.columns:
        bad = out[(out["hours_supply_per_day"] < 0) | (out["hours_supply_per_day"] > 24)]
        if not bad.empty:
            print(f"[warn] hours_supply_per_day outside 0-24: {len(bad)} rows")
    if "outages_last_7_days" in out.columns:
        bad = out[out["outages_last_7_days"] < 0]
        if not bad.empty:
            print(f"[warn] negative outages_last_7_days: {len(bad)} rows")

    summarize_missing(out, "GHS household extract")
    save_csv(out, config.GHS_CLEAN)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
