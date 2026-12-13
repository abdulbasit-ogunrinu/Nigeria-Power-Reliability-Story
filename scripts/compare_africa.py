"""Benchmark Nigeria against selected African peers.

Inputs:
  data/processed/enterprise_africa_comparison_clean.csv
  data/processed/africa_access_clean.csv (optional)

Output:
  data/processed/africa_benchmark_summary.csv
"""

from __future__ import annotations

import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, save_csv


def load_access() -> pd.DataFrame | None:
    raw = read_csv_if_exists(config.DATA_RAW / "africa_access_indicators.csv")
    if raw is None:
        return read_csv_if_exists(config.AFRICA_ACCESS_CLEAN)
    df = coerce_numeric(raw, ["year", "electricity_access_pct", "urban_access_pct", "rural_access_pct"])
    if "source" not in df.columns:
        df["source"] = "World Bank / ESMAP"
    df = df[df["country"].isin(config.COMPARISON_COUNTRIES)].copy()
    # Keep latest year per country for a simple benchmark view
    df = df.sort_values(["country", "year"]).groupby("country", as_index=False).tail(1)
    save_csv(df, config.AFRICA_ACCESS_CLEAN)
    return df


def main() -> int:
    config.ensure_dirs()
    enterprise = read_csv_if_exists(config.ENTERPRISE_AFRICA_CLEAN)
    access = load_access()

    if enterprise is None and access is None:
        print("No Africa comparison inputs found. See data/raw/README.md.")
        return 0

    base = pd.DataFrame({"country": config.COMPARISON_COUNTRIES})

    if access is not None:
        access_cols = [c for c in ["country", "year", "electricity_access_pct", "urban_access_pct", "rural_access_pct"] if c in access.columns]
        access = access[access_cols].rename(columns={"year": "access_year"})
        base = base.merge(access, on="country", how="left")

    if enterprise is not None:
        ent_cols = [
            "country",
            "survey_year",
            "firms_experiencing_outages_pct",
            "outages_per_month",
            "avg_outage_duration_hours",
            "firms_owning_generator_pct",
            "sales_lost_due_to_outages_pct",
        ]
        ent = enterprise[[c for c in ent_cols if c in enterprise.columns]].copy()
        ent = ent.rename(columns={"survey_year": "enterprise_survey_year"})
        # Use latest enterprise survey year per country
        ent = ent.sort_values(["country", "enterprise_survey_year"]).groupby("country", as_index=False).tail(1)
        base = base.merge(ent, on="country", how="left")

    # Convenience flag for plotting
    base["is_nigeria"] = base["country"] == "Nigeria"

    # A simple outage burden index (only where components exist; descriptive, not causal)
    components = ["firms_experiencing_outages_pct", "outages_per_month", "firms_owning_generator_pct"]
    available = [c for c in components if c in base.columns]
    if available:
        # min-max normalize per available component across peers
        norm = pd.DataFrame({"country": base["country"]})
        for col in available:
            s = pd.to_numeric(base[col], errors="coerce")
            lo, hi = s.min(), s.max()
            norm[col + "_norm"] = (s - lo) / (hi - lo) if pd.notna(lo) and pd.notna(hi) and hi != lo else pd.NA
        norm_cols = [c for c in norm.columns if c.endswith("_norm")]
        base["outage_burden_index_0_1"] = norm[norm_cols].mean(axis=1, skipna=True)

    base["comparison_note"] = (
        "Compare using same indicator definitions; report each country's survey/access year. "
        "Do not treat different survey years as simultaneous measurements."
    )
    save_csv(base, config.AFRICA_BENCHMARK)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
