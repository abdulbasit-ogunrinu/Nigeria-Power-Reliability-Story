"""Prepare REA mini-grid project data for mapping and summary.

Input:  data/raw/mini_grids.csv   (REA Nigeria Electrification Atlas GeoServer export)
Outputs:
  data/processed/mini_grids_clean.csv
  data/processed/minigrids_state_summary.csv

Mini-grid project locations describe infrastructure, not household-level
service reliability.
"""

from __future__ import annotations

import pandas as pd

import config
from utils import coerce_numeric, read_csv_if_exists, require_columns, save_csv


VALID_STATUS = {"built", "under development"}


def prepare() -> pd.DataFrame | None:
    df = read_csv_if_exists(config.DATA_RAW / "mini_grids.csv")
    if df is None:
        print("Create data/raw/mini_grids.csv from the REA Atlas export and rerun.")
        return None

    require_columns(df, ["name", "state", "latitude", "longitude"], "mini_grids.csv")
    out = df.copy()
    for col in ["name", "state", "lga", "status"]:
        if col in out.columns:
            out[col] = out[col].astype(str).str.strip().replace({"nan": ""})

    out = coerce_numeric(out, ["latitude", "longitude", "capacity_kw", "connections"])
    out["status"] = out["status"].fillna("").str.lower()
    out["status"] = out["status"].replace({"under construction": "under development"})
    unknown = sorted(set(out["status"].dropna()) - VALID_STATUS)
    if unknown:
        print(f"[warn] Unrecognized mini-grid status values: {unknown}")
    out["is_operational"] = out["status"].eq("built")

    bad_coords = out[
        out["latitude"].isna()
        | out["longitude"].isna()
        | ~out["latitude"].between(-90, 90)
        | ~out["longitude"].between(-180, 180)
    ]
    if not bad_coords.empty:
        print(f"[warn] {len(bad_coords)} mini-grid rows have invalid coordinates")

    save_csv(out, config.MINIGRIDS_CLEAN)

    summary = (
        out.groupby("state", dropna=False)
        .agg(
            projects=("name", "size"),
            built_projects=("is_operational", "sum"),
            under_development_projects=("is_operational", lambda s: int((~s).sum())),
            total_capacity_kw=("capacity_kw", "sum"),
            reported_connections=("connections", "sum"),
            projects_reporting_connections=("connections", "count"),
        )
        .reset_index()
        .sort_values(["total_capacity_kw", "projects"], ascending=False)
    )
    save_csv(summary, config.MINIGRIDS_STATE)
    return out


def main() -> int:
    config.ensure_dirs()
    prepare()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
