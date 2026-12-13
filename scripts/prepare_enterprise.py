"""Prepare World Bank Enterprise Survey extracts for Nigeria and peer countries.

Inputs (either/both):
  data/raw/enterprise_nigeria.csv
  data/raw/enterprise_africa_comparison.csv

Outputs:
  data/processed/enterprise_nigeria_clean.csv
  data/processed/enterprise_africa_comparison_clean.csv

Keep survey years visible; do not compare countries as if measured in the same year.
"""

from __future__ import annotations

import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, require_columns, save_csv, summarize_missing


REQUIRED = ["country", "survey_year"]
NUMERIC_COLS = [
    "survey_year",
    "firms_experiencing_outages_pct",
    "outages_per_month",
    "avg_outage_duration_hours",
    "firms_owning_generator_pct",
    "electricity_from_generator_pct",
    "sales_lost_due_to_outages_pct",
]


def clean(df: pd.DataFrame, name: str) -> pd.DataFrame:
    require_columns(df, REQUIRED, name)
    out = df.copy()
    out["country"] = out["country"].astype(str).str.strip()
    out = coerce_numeric(out, NUMERIC_COLS)
    if "source" not in out.columns:
        out["source"] = "World Bank Enterprise Surveys"
    out = out.dropna(subset=["country", "survey_year"])
    out["survey_year"] = out["survey_year"].astype(int)

    # Sanity checks
    pct_cols = [
        "firms_experiencing_outages_pct",
        "firms_owning_generator_pct",
        "electricity_from_generator_pct",
        "sales_lost_due_to_outages_pct",
    ]
    for col in pct_cols:
        if col in out.columns:
            bad = out[(out[col] < 0) | (out[col] > 100)]
            if not bad.empty:
                print(f"[warn] {name}: {col} has {len(bad)} values outside 0-100")
    for col in ["outages_per_month", "avg_outage_duration_hours"]:
        if col in out.columns:
            bad = out[out[col] < 0]
            if not bad.empty:
                print(f"[warn] {name}: {col} has {len(bad)} negative values")

    summarize_missing(out, name)
    return out.sort_values(["country", "survey_year"]).reset_index(drop=True)


def main() -> int:
    config.ensure_dirs()

    nigeria = read_csv_if_exists(config.DATA_RAW / "enterprise_nigeria.csv")
    if nigeria is not None:
        save_csv(clean(nigeria, "enterprise_nigeria.csv"), config.ENTERPRISE_NIGERIA_CLEAN)

    africa = read_csv_if_exists(config.DATA_RAW / "enterprise_africa_comparison.csv")
    if africa is not None:
        africa_clean = clean(africa, "enterprise_africa_comparison.csv")
        # Keep only the configured comparison set when present, but don't drop others silently.
        in_scope = africa_clean["country"].isin(config.COMPARISON_COUNTRIES)
        extra = africa_clean.loc[~in_scope, "country"].unique().tolist()
        if extra:
            print(f"[info] Countries outside configured comparison set kept: {extra}")
        missing = [c for c in config.COMPARISON_COUNTRIES if c not in set(africa_clean["country"])]
        if missing:
            print(f"[warn] Comparison countries missing from extract: {missing}")
        save_csv(africa_clean, config.ENTERPRISE_AFRICA_CLEAN)

    if nigeria is None and africa is None:
        print("No Enterprise Survey extracts found. See data/raw/README.md.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
