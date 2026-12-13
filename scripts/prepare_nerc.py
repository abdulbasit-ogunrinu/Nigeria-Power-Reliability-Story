"""Prepare NERC power-sector metrics for analysis.

Input:  data/raw/nerc_generation_summary.csv   (manual extract from NERC reports)
Outputs:
  data/processed/nerc_generation_clean.csv     (tidy long format)
  data/processed/nerc_generation_wide.csv      (one row per period)

NERC metrics are system-level indicators. They are not household outage
measurements and should not be interpreted as lived reliability.
"""

from __future__ import annotations

import re

import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, require_columns, save_csv

METRIC_LABELS = {
    "available_generation_capacity_mw": "Available generation capacity",
    "average_hourly_generation_mwh": "Average hourly generation",
    "total_generation_gwh": "Total generation",
    "grid_collapses_total": "Grid collapses",
    "partial_collapses": "Partial grid collapses",
    "total_collapses": "Total grid collapses",
    "billing_efficiency_pct": "Billing efficiency",
    "collection_efficiency_pct": "Collection efficiency",
    "energy_received_by_discos_gwh": "Energy received by DisCos",
    "energy_billed_gwh": "Energy billed",
}


def prepare() -> pd.DataFrame | None:
    df = read_csv_if_exists(config.DATA_RAW / "nerc_generation_summary.csv")
    if df is None:
        print("Create data/raw/nerc_generation_summary.csv from NERC reports and rerun.")
        return None

    require_columns(df, ["period", "metric", "value"], "nerc_generation_summary.csv")
    out = df.copy()
    out["period"] = out["period"].astype(str).str.strip()
    out["metric"] = out["metric"].astype(str).str.strip()
    out = coerce_numeric(out, ["value"])

    def parse_period(period: str) -> tuple[int, str, float]:
        m = re.match(r"^(\d{4})(?:-?Q([1-4]))?$", period, re.IGNORECASE)
        if not m:
            return (0, "", 0.0)
        year = int(m.group(1))
        quarter = f"Q{m.group(2)}" if m.group(2) else ""
        sort_key = year + (int(m.group(2)) / 10 if m.group(2) else 0.0)
        return (year, quarter, sort_key)

    parsed = out["period"].map(parse_period)
    out["year"] = parsed.map(lambda x: x[0])
    out["quarter"] = parsed.map(lambda x: x[1])
    out["period_sort"] = parsed.map(lambda x: x[2])
    out["metric_label"] = out["metric"].map(METRIC_LABELS).fillna(out["metric"])
    out = out.sort_values(["period_sort", "metric"]).reset_index(drop=True)

    missing = out["value"].isna().sum()
    if missing:
        print(f"[warn] {missing} NERC rows have non-numeric values")

    save_csv(out, config.NERC_CLEAN)

    # Wide table for quick annual/quarterly comparison.
    wide = out.pivot_table(index=["period", "year", "quarter", "period_sort"], columns="metric", values="value", aggfunc="first")
    wide = wide.reset_index().sort_values("period_sort").drop(columns="period_sort")
    save_csv(wide, config.NERC_WIDE)
    return out


def main() -> int:
    config.ensure_dirs()
    prepare()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
