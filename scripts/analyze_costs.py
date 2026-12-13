"""Analyze self-generation cost burden from NREDSS/GHS processed data.

Outputs:
  data/processed/cost_burden_summary.csv
"""

from __future__ import annotations

import pandas as pd

import config
from utils import read_csv_if_exists, save_csv


def nredss_costs(df: pd.DataFrame) -> pd.DataFrame:
    cols = [
        "state",
        "area",
        "monthly_generator_fuel_expenditure_ngn",
        "monthly_grid_expenditure_ngn",
        "monthly_total_energy_expenditure_ngn",
        "self_generation_expenditure_share_pct",
        "fuel_litres_per_month",
        "fuel_price_per_litre_ngn",
        "implied_fuel_cost_per_litre_ngn",
        "survey_year",
    ]
    present = [c for c in cols if c in df.columns]
    out = df[present].copy()
    out.insert(0, "source", "NREDSS")

    # Cost per litre sanity check when both reported and implied exist
    if {"fuel_price_per_litre_ngn", "implied_fuel_cost_per_litre_ngn"}.issubset(out.columns):
        out["fuel_price_gap_ngn"] = out["implied_fuel_cost_per_litre_ngn"] - out["fuel_price_per_litre_ngn"]

    # Rank states by burden (all-areas rows only; exclude the labelled aggregate row)
    rank_base = out[out.get("area", "all") == "all"].copy() if "area" in out.columns else out.copy()
    rank_base = rank_base[~rank_base["state"].astype(str).str.startswith("Nigeria")]
    if "monthly_generator_fuel_expenditure_ngn" in rank_base.columns:
        rank_base["generator_fuel_cost_rank"] = rank_base["monthly_generator_fuel_expenditure_ngn"].rank(
            ascending=False, method="min"
        )
        out = out.merge(
            rank_base[["state", "generator_fuel_cost_rank"]],
            on="state",
            how="left",
        )
    return out


def ghs_costs(df: pd.DataFrame) -> pd.DataFrame:
    # Aggregate household-level generator fuel expenditure
    value_col = "generator_fuel_expenditure_last_month_ngn"
    if value_col not in df.columns:
        return pd.DataFrame()

    work = df.copy()
    work = work[work[value_col].notna()]
    if work.empty:
        return pd.DataFrame()

    group_cols = [c for c in ["state", "urban_rural"] if c in work.columns]
    if not group_cols:
        group_cols = ["_national"]
        work["_national"] = "Nigeria"

    grouped = (
        work.groupby(group_cols, dropna=False)
        .agg(
            households_reporting_fuel_cost=(value_col, "size"),
            mean_monthly_generator_fuel_ngn=(value_col, "mean"),
            median_monthly_generator_fuel_ngn=(value_col, "median"),
            p75_monthly_generator_fuel_ngn=(value_col, lambda s: s.quantile(0.75)),
        )
        .reset_index()
    )
    if "_national" in grouped.columns:
        grouped = grouped.rename(columns={"_national": "state"})
        grouped["area"] = "all"
    elif "urban_rural" in grouped.columns:
        grouped = grouped.rename(columns={"urban_rural": "area"})

    if "owns_generator" in work.columns and group_cols:
        owner = (
            work.groupby(group_cols, dropna=False)["owns_generator"]
            .mean()
            .mul(100)
            .reset_index(name="generator_ownership_pct")
        )
        if "_national" in owner.columns:
            owner = owner.rename(columns={"_national": "state"})
        elif "urban_rural" in owner.columns:
            owner = owner.rename(columns={"urban_rural": "area"})
        merge_cols = [c for c in ["state", "area"] if c in grouped.columns and c in owner.columns]
        if merge_cols:
            grouped = grouped.merge(owner, on=merge_cols, how="left")

    grouped.insert(0, "source", "GHS")
    return grouped


def main() -> int:
    config.ensure_dirs()
    nredss = read_csv_if_exists(config.NREDSS_CLEAN)
    ghs = read_csv_if_exists(config.GHS_CLEAN)

    frames = []
    if nredss is not None:
        frames.append(nredss_costs(nredss))
    if ghs is not None:
        ghs_out = ghs_costs(ghs)
        if not ghs_out.empty:
            frames.append(ghs_out)

    if not frames:
        print("No processed inputs found for cost analysis. Run prepare_nredss.py / prepare_ghs.py first.")
        return 0

    out = pd.concat(frames, ignore_index=True, sort=False)
    # Label: fuel expenditure is not full self-generation cost
    out["cost_measure_note"] = (
        "Generator fuel expenditure only (excludes purchase/depreciation, maintenance, repairs unless separately added)."
    )
    save_csv(out, config.COST_SUMMARY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
