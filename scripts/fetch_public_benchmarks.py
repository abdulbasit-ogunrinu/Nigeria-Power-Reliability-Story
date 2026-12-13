"""Fetch public benchmark indicators from the World Bank API.

This pulls:
- Electricity access (EG.ELC.ACCS.ZS / UR / RU)
- Enterprise Survey outage indicators (IC.ELC.OUTG.ZS, IC.ELC.DURS, IC.FRM.OUTG.ZS)

Outputs (raw):
  data/raw/africa_access_indicators.csv
  data/raw/africa_indicators_long.csv
  data/raw/enterprise_africa_comparison.csv
  data/raw/enterprise_nigeria.csv

These are public indicators (not restricted microdata). Survey years differ by country.
"""

from __future__ import annotations

import json
import urllib.request

import pandas as pd

import config
from utils import save_csv


ACCESS_CODES = {
    "electricity_access_pct": "EG.ELC.ACCS.ZS",
    "urban_access_pct": "EG.ELC.ACCS.UR.ZS",
    "rural_access_pct": "EG.ELC.ACCS.RU.ZS",
}
ENTERPRISE_CODES = {
    "firms_experiencing_outages_pct": "IC.ELC.OUTG.ZS",
    "avg_outage_duration_hours": "IC.ELC.DURS",
    "sales_lost_due_to_outages_pct": "IC.FRM.OUTG.ZS",
}
COUNTRIES = "NGA;GHA;KEN;ZAF;SEN;UGA;TZA"


def fetch_indicator(code: str, start: int = 2007, end: int = 2024) -> list[dict]:
    url = (
        f"https://api.worldbank.org/v2/country/{COUNTRIES}/indicator/{code}"
        f"?format=json&per_page=500&date={start}:{end}"
    )
    with urllib.request.urlopen(url, timeout=30) as r:
        data = json.loads(r.read())
    return data[1]


def main() -> int:
    config.ensure_dirs()
    rows: list[dict] = []
    for name, code in {**ACCESS_CODES, **ENTERPRISE_CODES}.items():
        for x in fetch_indicator(code):
            if x.get("value") is None:
                continue
            rows.append(
                {
                    "country": x["country"]["value"],
                    "countryiso3": x["countryiso3code"],
                    "year": int(x["date"]),
                    "indicator": name,
                    "value": float(x["value"]),
                    "source_code": code,
                    "source": "World Bank WDI/Enterprise Surveys API",
                }
            )
    long_df = pd.DataFrame(rows).sort_values(["country", "indicator", "year"])
    save_csv(long_df, config.DATA_RAW / "africa_indicators_long.csv")

    # Access (latest year per country)
    access = long_df[long_df["indicator"].isin(ACCESS_CODES)].copy()
    access_p = access.pivot(index=["country", "year"], columns="indicator", values="value").reset_index()
    access_p = access_p.sort_values(["country", "year"]).groupby("country", as_index=False).tail(1)
    access_p["source"] = "World Bank WDI (EG.ELC.ACCS.*), accessed via API"
    save_csv(access_p, config.DATA_RAW / "africa_access_indicators.csv")

    # Enterprise (latest year per country, keep survey year explicit)
    ent = long_df[long_df["indicator"].isin(ENTERPRISE_CODES)].copy()
    rows_by_country: dict[tuple[str, int], dict] = {}
    for _, x in ent.iterrows():
        key = (x["country"], int(x["year"]))
        rows_by_country.setdefault(
            key,
            {
                "country": x["country"],
                "survey_year": int(x["year"]),
                "source": "World Bank Enterprise Surveys (WDI API indicators)",
            },
        )
        rows_by_country[key][x["indicator"]] = round(float(x["value"]), 2)
    ent_df = pd.DataFrame(rows_by_country.values())
    ent_df = ent_df.sort_values(["country", "survey_year"]).groupby("country", as_index=False).tail(1)
    ent_df["notes"] = (
        "Survey years differ; compare as latest available Enterprise Survey indicator per country, not same-year measurement."
    )
    save_csv(ent_df, config.DATA_RAW / "enterprise_africa_comparison.csv")
    nigeria = ent_df[ent_df["country"] == "Nigeria"].copy()
    save_csv(nigeria, config.DATA_RAW / "enterprise_nigeria.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
