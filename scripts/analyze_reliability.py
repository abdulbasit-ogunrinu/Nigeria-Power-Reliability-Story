"""Analyze electricity reliability from available processed datasets.

Outputs:
  data/processed/reliability_summary.csv
  data/processed/reliability_state_summary.csv (when state-level inputs exist)
"""

from __future__ import annotations

import pandas as pd

import config
from utils import read_csv_if_exists, save_csv, weighted_mean


def summarize_ghs(ghs: pd.DataFrame) -> list[dict]:
    rows: list[dict] = []
    # National (unweighted and weighted where weights exist)
    def add(scope: str, df: pd.DataFrame, state: str = "ALL", area: str = "all") -> None:
        n = len(df)
        if n == 0:
            return
        row = {"source": "GHS", "scope": scope, "state": state, "area": area, "n_households": n}
        if "has_electricity" in df.columns:
            if "weight" in df.columns and df["weight"].notna().any():
                row["electricity_access_pct"] = weighted_mean(df.dropna(subset=["has_electricity"]), "has_electricity", "weight") * 100
            else:
                row["electricity_access_pct"] = df["has_electricity"].dropna().mean() * 100
        for col, out_name in [
            ("outages_last_7_days", "avg_outages_last_7_days"),
            ("hours_supply_per_day", "avg_hours_supply_per_day"),
            ("owns_generator", "generator_ownership_pct"),
        ]:
            if col in df.columns:
                series = df[col].dropna()
                if series.empty:
                    continue
                val = series.mean()
                if col == "owns_generator":
                    val = val * 100
                row[out_name] = val
        rows.append(row)

    add("national", ghs)
    if "urban_rural" in ghs.columns:
        for area, part in ghs.groupby("urban_rural", dropna=False):
            add("urban_rural", part, area=str(area))
    if "state" in ghs.columns:
        for state, part in ghs.groupby("state", dropna=False):
            add("state", part, state=str(state), area="all")
        # Optional state x urban/rural breakdown when both are present
        if "urban_rural" in ghs.columns:
            for (state, area), part in ghs.groupby(["state", "urban_rural"], dropna=False):
                add("state_urban_rural", part, state=str(state), area=str(area))
    return rows


def summarize_ghs_summary(df: pd.DataFrame) -> list[dict]:
    """Summarize the published GHS-Panel Wave 5 electricity tables.

    These are report-level national/zone/urban-rural estimates, not household
    microdata (the Wave 5 microdata are login-gated).
    """
    rows: list[dict] = []
    mapping = {
        "access_pct": "electricity_access_pct",
        "blackouts_per_week": "avg_outages_last_7_days",
        "typical_outage_hours": "avg_outage_duration_hours",
        "total_blackout_hours_week": "total_blackout_hours_week",
        "generator_ownership_pct": "generator_ownership_pct",
        "grid_main_source_share_pct": "grid_main_source_share_pct",
        "minigrid_main_source_share_pct": "minigrid_main_source_share_pct",
        "generator_main_source_share_pct": "generator_main_source_share_pct",
        "solar_main_source_share_pct": "solar_main_source_share_pct",
    }
    for _, r in df.iterrows():
        level = str(r.get("geography_level", "national"))
        geography = r.get("geography")
        area = str(geography).lower() if level == "urban_rural" else "all"
        row = {
            "source": "GHS-Panel Wave 5 (published tables)",
            "scope": level,
            "state": geography,
            "area": area,
            "survey_year": r.get("survey_year"),
            "n_households": pd.NA,
        }
        for src, dst in mapping.items():
            if src in df.columns:
                row[dst] = r.get(src)
        rows.append(row)
    return rows


def summarize_nredss(nredss: pd.DataFrame) -> list[dict]:
    rows: list[dict] = []
    keep = [
        "state",
        "area",
        "survey_year",
        "grid_connection_pct",
        "supply_within_30_days_pct",
        "electricity_access_pct",
        "avg_daily_supply_hours",
        "generator_ownership_pct",
        "generator_fuel_purchased_pct",
        "solar_access_pct",
        "prepaid_billing_pct",
        "monthly_generator_fuel_expenditure_ngn",
        "monthly_grid_expenditure_ngn",
        "fuel_litres_per_month",
        "fuel_price_per_litre_ngn",
        "self_generation_expenditure_share_pct",
    ]
    cols = [c for c in keep if c in nredss.columns]
    for _, r in nredss[cols].iterrows():
        state = str(r.get("state", ""))
        scope = "national_9_states" if state.startswith("Nigeria") else "state"
        row = {"source": "NREDSS", "scope": scope, "n_households": pd.NA}
        row.update(r.to_dict())
        # normalize name
        if "avg_daily_supply_hours" in row:
            row["avg_hours_supply_per_day"] = row.pop("avg_daily_supply_hours")
        rows.append(row)
    return rows


def summarize_enterprise(ent: pd.DataFrame) -> list[dict]:
    rows: list[dict] = []
    for _, r in ent.iterrows():
        rows.append(
            {
                "source": "Enterprise Surveys",
                "scope": "business_country",
                "state": r.get("country"),
                "area": "all",
                "survey_year": r.get("survey_year"),
                "firms_experiencing_outages_pct": r.get("firms_experiencing_outages_pct"),
                "outages_per_month": r.get("outages_per_month"),
                "avg_outage_duration_hours": r.get("avg_outage_duration_hours"),
                "generator_ownership_pct": r.get("firms_owning_generator_pct"),
                "sales_lost_due_to_outages_pct": r.get("sales_lost_due_to_outages_pct"),
            }
        )
    return rows


def main() -> int:
    config.ensure_dirs()
    nredss = read_csv_if_exists(config.NREDSS_CLEAN)
    ghs = read_csv_if_exists(config.GHS_CLEAN)
    ghs_summary = read_csv_if_exists(config.GHS_SUMMARY)
    ent = read_csv_if_exists(config.ENTERPRISE_NIGERIA_CLEAN)

    rows: list[dict] = []
    if ghs_summary is not None:
        rows.extend(summarize_ghs_summary(ghs_summary))
    if ghs is not None:
        rows.extend(summarize_ghs(ghs))
    if nredss is not None:
        rows.extend(summarize_nredss(nredss))
    if ent is not None:
        rows.extend(summarize_enterprise(ent))

    if not rows:
        print("No processed inputs found. Run the relevant prepare_*.py scripts first.")
        return 0

    summary = pd.DataFrame(rows)
    # Order columns nicely
    preferred = [
        "source",
        "scope",
        "state",
        "area",
        "survey_year",
        "n_households",
        "electricity_access_pct",
        "grid_connection_pct",
        "supply_within_30_days_pct",
        "avg_outages_last_7_days",
        "avg_hours_supply_per_day",
        "avg_outage_duration_hours",
        "total_blackout_hours_week",
        "firms_experiencing_outages_pct",
        "outages_per_month",
        "generator_ownership_pct",
        "generator_main_source_share_pct",
        "grid_main_source_share_pct",
        "solar_main_source_share_pct",
        "minigrid_main_source_share_pct",
        "generator_fuel_purchased_pct",
        "solar_access_pct",
        "prepaid_billing_pct",
        "monthly_generator_fuel_expenditure_ngn",
        "monthly_grid_expenditure_ngn",
        "fuel_litres_per_month",
        "fuel_price_per_litre_ngn",
        "self_generation_expenditure_share_pct",
        "sales_lost_due_to_outages_pct",
    ]
    cols = [c for c in preferred if c in summary.columns] + [c for c in summary.columns if c not in preferred]
    summary = summary[cols]
    save_csv(summary, config.RELIABILITY_SUMMARY)

    # State-level view for charting
    state_view = summary[summary["scope"].isin(["state"])].copy() if "scope" in summary.columns else pd.DataFrame()
    if not state_view.empty:
        save_csv(state_view, config.DATA_PROCESSED / "reliability_state_summary.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
