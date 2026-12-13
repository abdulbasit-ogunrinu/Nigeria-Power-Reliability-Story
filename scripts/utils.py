"""Shared helpers for the analysis pipeline."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def read_csv_if_exists(path: Path, **kwargs) -> pd.DataFrame | None:
    """Read a CSV if it exists; return None with a friendly message otherwise."""
    if not path.exists():
        print(f"[skip] Missing input: {path}")
        return None
    df = pd.read_csv(path, **kwargs)
    print(f"[ok] Loaded {path.name}: {len(df):,} rows, {len(df.columns)} columns")
    return df


def require_columns(df: pd.DataFrame, required: list[str], name: str) -> None:
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"{name} is missing required columns: {missing}")


def coerce_numeric(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    out = df.copy()
    for col in columns:
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")
    return out


def standardize_area(value: object) -> str | None:
    if pd.isna(value):
        return None
    v = str(value).strip().lower()
    mapping = {
        "urban": "urban",
        "rural": "rural",
        "all": "all",
        "total": "all",
        "national": "all",
        "u": "urban",
        "r": "rural",
    }
    return mapping.get(v, v)


def safe_divide(numerator: pd.Series, denominator: pd.Series) -> pd.Series:
    denom = denominator.replace({0: pd.NA})
    return numerator / denom


def weighted_mean(df: pd.DataFrame, value_col: str, weight_col: str) -> float:
    data = df[[value_col, weight_col]].dropna()
    if data.empty:
        return float("nan")
    weights = data[weight_col]
    if weights.sum() == 0:
        return float("nan")
    return float((data[value_col] * weights).sum() / weights.sum())


def save_csv(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    print(f"[write] {path} ({len(df):,} rows)")


def summarize_missing(df: pd.DataFrame, name: str) -> None:
    missing = df.isna().sum()
    missing = missing[missing > 0]
    if missing.empty:
        print(f"[quality] {name}: no missing values")
        return
    print(f"[quality] {name}: missing values")
    for col, n in missing.items():
        print(f"  - {col}: {n}")
