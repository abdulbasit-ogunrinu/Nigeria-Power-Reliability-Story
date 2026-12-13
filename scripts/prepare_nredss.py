"""Prepare NREDSS state summary data for analysis.

Input:  data/raw/nredss_state_summary.csv
Output: data/processed/nredss_state_summary_clean.csv

The script expects a CSV extract based on NBS NREDSS 2024 tables.
See data/raw/README.md for the suggested schema.
"""

from __future__ import annotations

import sys

import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, require_columns, save_csv, standardize_area, summarize_missing


REQUIRED = ["state"]
NUMERIC_COLS = [
    "electricity_access_pct",
    "grid_connection_pct",
    "supply_within_30_days_pct",
    "avg_daily_supply_hours",
    "generator_ownership_pct",
    "generator_fuel_purchased_pct",
    "solar_access_pct",
    "prepaid_billing_pct",
    "monthly_generator_fuel_expenditure_ngn",
    "monthly_grid_expenditure_ngn",
    "monthly_total_energy_expenditure_ngn",
    "fuel_litres_per_month",
    "fuel_price_per_litre_ngn",
    "survey_year",
]


def main() -> int:
    config.ensure_dirs()
    df = read_csv_if_exists(config.DATA_RAW / "nredss_state_summary.csv")
    if df is None:
        print("Create a CSV extract from NREDSS 2024 tables and rerun.")
        return 0

    require_columns(df, REQUIRED, "nredss_state_summary.csv")
    df = df.copy()
    df["state"] = df["state"].astype(str).str.strip()
    if "area" in df.columns:
        df["area"] = df["area"].map(standardize_area)
    else:
        df["area"] = "all"

    df = coerce_numeric(df, NUMERIC_COLS)
    if "survey_year" not in df.columns:
        df["survey_year"] = config.NREDSS_REFERENCE_YEAR

    # Derived indicators
    if {"monthly_generator_fuel_expenditure_ngn", "monthly_total_energy_expenditure_ngn"}.issubset(df.columns):
        denom = df["monthly_total_energy_expenditure_ngn"].replace({0: pd.NA})
        df["self_generation_expenditure_share_pct"] = (
            df["monthly_generator_fuel_expenditure_ngn"] / denom * 100
        )

    if {"monthly_generator_fuel_expenditure_ngn", "fuel_litres_per_month"}.issubset(df.columns):
        denom = df["fuel_litres_per_month"].replace({0: pd.NA})
        df["implied_fuel_cost_per_litre_ngn"] = df["monthly_generator_fuel_expenditure_ngn"] / denom

    # Flag states outside the documented NREDSS coverage
    df["in_nredss_9_states"] = df["state"].isin(config.NREDSS_STATES)

    # Basic quality checks
    summarize_missing(df, "NREDSS")
    outside = df.loc[
        ~df["in_nredss_9_states"] & ~df["state"].astype(str).str.startswith("Nigeria"),
        "state",
    ].dropna().unique().tolist()
    if outside:
        print(f"[warn] States outside documented NREDSS 9-state coverage: {outside}")

    for col in [
        "electricity_access_pct",
        "grid_connection_pct",
        "supply_within_30_days_pct",
        "generator_ownership_pct",
        "generator_fuel_purchased_pct",
        "solar_access_pct",
        "prepaid_billing_pct",
        "self_generation_expenditure_share_pct",
    ]:
        if col in df.columns:
            bad = df[(df[col] < 0) | (df[col] > 100)]
            if not bad.empty:
                print(f"[warn] {col} has values outside 0-100: {len(bad)} rows")

    df = df.sort_values(["state", "area"]).reset_index(drop=True)
    save_csv(df, config.NREDSS_CLEAN)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
