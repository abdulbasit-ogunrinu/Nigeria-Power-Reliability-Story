"""Generate project figures from processed summary tables.

The script only plots when the required inputs exist.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

import config
from utils import read_csv_if_exists


sns.set_theme(style="whitegrid", context="talk")


def savefig(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"[figure] {path}")


def nredss_state_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Keep only the nine surveyed states (exclude labelled aggregate rows)."""
    if "in_nredss_9_states" in df.columns:
        return df[df["in_nredss_9_states"].fillna(False).astype(bool)].copy()
    return df[~df["state"].astype(str).str.startswith("Nigeria")].copy()


def nredss_aggregate_rows(df: pd.DataFrame) -> pd.DataFrame:
    return df[df["state"].astype(str).str.startswith("Nigeria")].copy()


def plot_nredss_state_indicators(df: pd.DataFrame) -> None:
    data = nredss_state_rows(df)
    if "area" in data.columns:
        data = data[data["area"] == "all"]
    if data.empty or "state" not in data.columns:
        return

    specs = [
        (
            "grid_connection_pct",
            "Grid connection rate by state (NREDSS 2024)",
            "Households connected to the national grid (%)",
            "nredss_grid_connection_by_state.png",
            "#457b9d",
        ),
        (
            "supply_within_30_days_pct",
            "Grid supply incidence among connected households (NREDSS 2024)",
            "Connected households with any supply in the last 30 days (%)",
            "nredss_supply_incidence_by_state.png",
            "#2a9d8f",
        ),
        (
            "prepaid_billing_pct",
            "Prepaid metering by state (NREDSS 2024)",
            "Households on prepaid billing (%)",
            "nredss_prepaid_billing_by_state.png",
            "#8d99ae",
        ),
        (
            "solar_access_pct",
            "Solar access by state (NREDSS 2024)",
            "Households with solar access (%)",
            "nredss_solar_access_by_state.png",
            "#e9c46a",
        ),
        (
            "generator_fuel_purchased_pct",
            "Generator-fuel purchases by state (NREDSS 2024)",
            "Households that purchased diesel/petrol in the last 30 days (%)",
            "nredss_generator_fuel_purchased_by_state.png",
            "#e76f51",
        ),
    ]
    for col, title, xlabel, filename, color in specs:
        if col not in data.columns or not data[col].notna().any():
            continue
        plot = data.dropna(subset=[col]).sort_values(col, ascending=True)
        plt.figure(figsize=(10, 6))
        sns.barplot(data=plot, x=col, y="state", color=color)
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel("")
        plt.xlim(0, 100)
        savefig(config.OUTPUTS_FIGURES / filename)


def plot_nredss_supply_hours(df: pd.DataFrame) -> None:
    data = nredss_state_rows(df)
    if "area" in data.columns:
        data = data[data["area"] == "all"]
    hours_col = "avg_hours_supply_per_day" if "avg_hours_supply_per_day" in data.columns else "avg_daily_supply_hours"
    if hours_col not in data.columns or not data[hours_col].notna().any():
        return
    plot = data.dropna(subset=[hours_col]).sort_values(hours_col, ascending=True)
    plt.figure(figsize=(10, 6))
    sns.barplot(data=plot, x=hours_col, y="state", color="#2a9d8f")
    plt.title("Average daily electricity supply hours (NREDSS states)")
    plt.xlabel("Hours per day")
    plt.ylabel("")
    plt.xlim(0, 24)
    savefig(config.OUTPUTS_FIGURES / "nredss_supply_hours_by_state.png")


def plot_nredss_costs(df: pd.DataFrame) -> None:
    data = nredss_state_rows(df)
    if "area" in data.columns:
        data = data[data["area"] == "all"]
    if data.empty:
        return

    specs = [
        (
            "monthly_generator_fuel_expenditure_ngn",
            "Average monthly generator-fuel expenditure (NREDSS 2024)",
            "NGN per month (fuel only)",
            "nredss_generator_fuel_cost_by_state.png",
            "#e76f51",
        ),
        (
            "monthly_grid_expenditure_ngn",
            "Average monthly grid electricity expenditure (NREDSS 2024)",
            "NGN per month",
            "nredss_grid_spend_by_state.png",
            "#264653",
        ),
        (
            "fuel_price_per_litre_ngn",
            "Reported diesel/petrol price per litre (NREDSS 2024)",
            "NGN per litre",
            "nredss_fuel_price_by_state.png",
            "#f4a261",
        ),
    ]
    for col, title, xlabel, filename, color in specs:
        if col not in data.columns or not data[col].notna().any():
            continue
        plot = data.dropna(subset=[col]).sort_values(col, ascending=True)
        plt.figure(figsize=(10, 6))
        sns.barplot(data=plot, x=col, y="state", color=color)
        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel("")
        savefig(config.OUTPUTS_FIGURES / filename)


def plot_nredss_urban_rural(df: pd.DataFrame) -> None:
    agg = nredss_aggregate_rows(df)
    if agg.empty or "area" not in agg.columns:
        return
    agg = agg[agg["area"].isin(["all", "urban", "rural"])].copy()
    if agg.empty:
        return
    order = {"all": "Nine-state average", "urban": "Urban", "rural": "Rural"}
    agg["area_label"] = agg["area"].map(order)
    agg = agg.sort_values("area", key=lambda s: s.map({"all": 0, "urban": 1, "rural": 2}))

    service_metrics = [
        ("grid_connection_pct", "Grid connection"),
        ("supply_within_30_days_pct", "Supply in last 30 days"),
        ("prepaid_billing_pct", "Prepaid billing"),
        ("solar_access_pct", "Solar access"),
        ("generator_fuel_purchased_pct", "Bought generator fuel"),
    ]
    available = [(c, label) for c, label in service_metrics if c in agg.columns and agg[c].notna().any()]
    if available:
        plot = agg.melt(
            id_vars="area_label",
            value_vars=[c for c, _ in available],
            var_name="metric",
            value_name="value",
        )
        labels = {c: label for c, label in available}
        plot["metric"] = plot["metric"].map(labels)
        plt.figure(figsize=(11, 6))
        sns.barplot(data=plot, x="metric", y="value", hue="area_label", palette=["#6c757d", "#264653", "#e9c46a"])
        plt.title("NREDSS 2024 nine-state averages: urban vs rural")
        plt.xlabel("")
        plt.ylabel("Share of households (%)")
        plt.ylim(0, 100)
        plt.xticks(rotation=20, ha="right")
        plt.legend(title="", loc="upper right")
        savefig(config.OUTPUTS_FIGURES / "nredss_urban_rural_service.png")

    spend_metrics = [
        ("monthly_grid_expenditure_ngn", "Grid electricity"),
        ("monthly_generator_fuel_expenditure_ngn", "Generator fuel"),
    ]
    available = [(c, label) for c, label in spend_metrics if c in agg.columns and agg[c].notna().any()]
    if available:
        plot = agg.melt(
            id_vars="area_label",
            value_vars=[c for c, _ in available],
            var_name="metric",
            value_name="value",
        )
        labels = {c: label for c, label in available}
        plot["metric"] = plot["metric"].map(labels)
        plt.figure(figsize=(9, 6))
        sns.barplot(data=plot, x="area_label", y="value", hue="metric", palette=["#264653", "#e76f51"])
        plt.title("Average monthly electricity spending, NREDSS 2024")
        plt.xlabel("")
        plt.ylabel("NGN per month (nominal)")
        plt.legend(title="", loc="upper left")
        savefig(config.OUTPUTS_FIGURES / "nredss_urban_rural_spend.png")


def plot_ghs_summary(df: pd.DataFrame) -> None:
    if "geography_level" not in df.columns:
        return
    focus = df[df["geography_level"].isin(["national", "zone", "urban_rural"])].copy()
    if focus.empty:
        return

    if "access_pct" in focus.columns and focus["access_pct"].notna().any():
        plot = focus.dropna(subset=["access_pct"]).sort_values("access_pct")
        colors = ["#adb5bd" if g in ("Urban", "Rural") else "#457b9d" for g in plot["geography"]]
        colors = ["#e63946" if g == "Nigeria" else c for g, c in zip(plot["geography"], colors)]
        plt.figure(figsize=(10, 6))
        plt.barh(plot["geography"], plot["access_pct"], color=colors)
        plt.title("Households with electricity access (GHS-Panel Wave 5, 2023/24)")
        plt.xlabel("Access (%)")
        plt.ylabel("")
        plt.xlim(0, 100)
        savefig(config.OUTPUTS_FIGURES / "ghs_access_by_zone.png")

    if {"blackouts_per_week", "typical_outage_hours"}.issubset(focus.columns):
        plot = focus.dropna(subset=["blackouts_per_week", "typical_outage_hours"])
        if not plot.empty:
            fig, axes = plt.subplots(1, 2, figsize=(15, 6))
            sns.barplot(data=plot, x="blackouts_per_week", y="geography", ax=axes[0], color="#6d597a")
            axes[0].set_title("Blackouts in the past 7 days")
            axes[0].set_xlabel("Average number of blackouts")
            axes[0].set_ylabel("")
            sns.barplot(data=plot, x="typical_outage_hours", y="geography", ax=axes[1], color="#b56576")
            axes[1].set_title("Duration of a typical blackout")
            axes[1].set_xlabel("Hours")
            axes[1].set_ylabel("")
            fig.suptitle("GHS-Panel Wave 5 (2023/24): household outage experience", y=1.02)
            savefig(config.OUTPUTS_FIGURES / "ghs_blackouts_by_zone.png")


def plot_nerc(wide: pd.DataFrame) -> None:
    if "period" not in wide.columns:
        return
    wide = wide.copy()

    if "total_generation_gwh" in wide.columns and wide["total_generation_gwh"].notna().any():
        plot = wide.dropna(subset=["total_generation_gwh"])
        plt.figure(figsize=(11, 6))
        sns.barplot(data=plot, x="period", y="total_generation_gwh", color="#2a9d8f")
        plt.title("Grid generation by period (NERC)")
        plt.xlabel("")
        plt.ylabel("GWh")
        plt.xticks(rotation=35, ha="right")
        savefig(config.OUTPUTS_FIGURES / "nerc_generation_by_period.png")

    if "grid_collapses_total" in wide.columns and wide["grid_collapses_total"].notna().any():
        plot = wide.dropna(subset=["grid_collapses_total"])
        plt.figure(figsize=(11, 6))
        sns.barplot(data=plot, x="period", y="grid_collapses_total", color="#e63946")
        plt.title("Grid collapse events by period (NERC)")
        plt.xlabel("")
        plt.ylabel("Collapse events (partial + total)")
        plt.xticks(rotation=35, ha="right")
        savefig(config.OUTPUTS_FIGURES / "nerc_grid_collapses_by_period.png")

    annual = wide[wide["quarter"].isna() | (wide["quarter"].astype(str).str.strip() == "")] if "quarter" in wide.columns else wide
    needed = {"billing_efficiency_pct", "collection_efficiency_pct"}
    if needed.issubset(annual.columns) and annual[list(needed)].notna().any().any():
        plot = annual.dropna(subset=list(needed))
        if not plot.empty:
            plt.figure(figsize=(9, 6))
            plt.plot(plot["period"], plot["billing_efficiency_pct"], marker="o", linewidth=2.5, label="Billing efficiency")
            plt.plot(plot["period"], plot["collection_efficiency_pct"], marker="o", linewidth=2.5, label="Collection efficiency")
            plt.title("DisCo billing and collection efficiency (NERC annual)")
            plt.xlabel("")
            plt.ylabel("%")
            plt.ylim(0, 100)
            plt.legend()
            savefig(config.OUTPUTS_FIGURES / "nerc_efficiency_annual.png")


def plot_minigrids(df: pd.DataFrame, summary: pd.DataFrame | None) -> None:
    if {"longitude", "latitude"}.issubset(df.columns):
        plot = df.dropna(subset=["longitude", "latitude"]).copy()
        if not plot.empty:
            plt.figure(figsize=(10, 8))
            size = plot["capacity_kw"].fillna(10).clip(lower=5)
            sns.scatterplot(
                data=plot,
                x="longitude",
                y="latitude",
                size=size,
                sizes=(30, 400),
                hue="status",
                palette={"built": "#2a9d8f", "under development": "#e9c46a"},
                alpha=0.8,
                edgecolor="white",
                linewidth=0.5,
            )
            plt.title("REA mini-grid projects (size = capacity)")
            plt.xlabel("Longitude")
            plt.ylabel("Latitude")
            plt.legend(title="Status", loc="lower left", fontsize=9)
            savefig(config.OUTPUTS_FIGURES / "mini_grids_map.png")

    if summary is not None and "total_capacity_kw" in summary.columns:
        plot = summary.dropna(subset=["total_capacity_kw"]).nlargest(15, "total_capacity_kw").sort_values("total_capacity_kw")
        if not plot.empty:
            plt.figure(figsize=(10, 7))
            sns.barplot(data=plot, x="total_capacity_kw", y="state", color="#2a9d8f")
            plt.title("Mini-grid capacity by state (REA Atlas, top 15)")
            plt.xlabel("Installed capacity (kW)")
            plt.ylabel("")
            savefig(config.OUTPUTS_FIGURES / "minigrids_capacity_by_state.png")


def plot_africa_benchmark(df: pd.DataFrame) -> None:
    if "country" not in df.columns:
        return
    df = df.copy()

    if "firms_experiencing_outages_pct" in df.columns and df["firms_experiencing_outages_pct"].notna().any():
        plot = df.sort_values("firms_experiencing_outages_pct", ascending=True)
        colors = ["#e63946" if c == "Nigeria" else "#a8dadc" for c in plot["country"]]
        plt.figure(figsize=(10, 6))
        plt.barh(plot["country"], plot["firms_experiencing_outages_pct"], color=colors)
        plt.title("Firms experiencing electrical outages (%)")
        plt.xlabel("% of firms (latest available Enterprise Survey year per country)")
        plt.ylabel("")
        plt.xlim(0, 100)
        savefig(config.OUTPUTS_FIGURES / "africa_firms_experiencing_outages.png")

    if "electricity_access_pct" in df.columns and df["electricity_access_pct"].notna().any():
        plot = df.sort_values("electricity_access_pct", ascending=True)
        colors = ["#e63946" if c == "Nigeria" else "#457b9d" for c in plot["country"]]
        plt.figure(figsize=(10, 6))
        plt.barh(plot["country"], plot["electricity_access_pct"], color=colors)
        plt.title("Electricity access (% of population)")
        plt.xlabel("Access (%) (latest available year per country)")
        plt.ylabel("")
        plt.xlim(0, 100)
        savefig(config.OUTPUTS_FIGURES / "africa_electricity_access.png")

    if {"outages_per_month", "firms_owning_generator_pct"}.issubset(df.columns):
        plot = df.dropna(subset=["outages_per_month", "firms_owning_generator_pct"])
        if not plot.empty:
            plt.figure(figsize=(9, 6))
            sns.scatterplot(
                data=plot,
                x="outages_per_month",
                y="firms_owning_generator_pct",
                hue="is_nigeria",
                palette={True: "#e63946", False: "#457b9d"},
                s=140,
            )
            for _, r in plot.iterrows():
                plt.text(r["outages_per_month"], r["firms_owning_generator_pct"] + 0.8, str(r["country"]), fontsize=9)
            plt.title("Outage frequency vs generator ownership (firms)")
            plt.xlabel("Outages per month (typical)")
            plt.ylabel("Firms owning/sharing generator (%)")
            plt.legend(title="Nigeria", loc="best")
            savefig(config.OUTPUTS_FIGURES / "africa_outages_vs_generator_ownership.png")


def plot_cost_distribution(ghs: pd.DataFrame) -> None:
    col = "generator_fuel_expenditure_last_month_ngn"
    if col not in ghs.columns:
        return
    data = ghs[col].dropna()
    data = data[data > 0]
    if data.empty:
        return
    plt.figure(figsize=(10, 6))
    sns.histplot(data, bins=40, kde=True, color="#6d597a")
    plt.title("Distribution of monthly generator fuel expenditure (GHS households)")
    plt.xlabel("NGN per month (self-reported, fuel only)")
    plt.ylabel("Households")
    savefig(config.OUTPUTS_FIGURES / "ghs_generator_fuel_cost_distribution.png")


def plot_access_trend(ts: pd.DataFrame) -> None:
    needed = {"country", "year", "electricity_access_pct"}
    if not needed.issubset(ts.columns):
        return
    focus = ["Nigeria", "Ghana", "Kenya", "South Africa", "Senegal", "Uganda", "Tanzania"]
    ts = ts[ts["country"].isin(focus)].copy()
    if ts.empty:
        return
    plt.figure(figsize=(10, 6))
    for c in focus:
        d = ts[ts["country"] == c].sort_values("year")
        if d.empty:
            continue
        lw = 2.8 if c == "Nigeria" else 1.5
        alpha = 1.0 if c == "Nigeria" else 0.75
        plt.plot(d["year"], d["electricity_access_pct"], label=c, linewidth=lw, alpha=alpha)
    plt.title("Electricity access trend (% of population), 2000-2024")
    plt.ylabel("Access (%)")
    plt.xlabel("Year")
    plt.ylim(0, 100)
    plt.legend(ncol=2, fontsize=9)
    savefig(config.OUTPUTS_FIGURES / "africa_access_trend_2000_2024.png")


def main() -> int:
    config.ensure_dirs()

    nredss = read_csv_if_exists(config.NREDSS_CLEAN)
    africa = read_csv_if_exists(config.AFRICA_BENCHMARK)
    ghs = read_csv_if_exists(config.GHS_CLEAN)
    ghs_summary = read_csv_if_exists(config.GHS_SUMMARY)
    nerc = read_csv_if_exists(config.NERC_WIDE)
    minigrids = read_csv_if_exists(config.MINIGRIDS_CLEAN)
    minigrids_state = read_csv_if_exists(config.MINIGRIDS_STATE)
    access_ts = read_csv_if_exists(config.DATA_RAW / "africa_access_timeseries.csv")

    if nredss is not None:
        plot_nredss_state_indicators(nredss)
        plot_nredss_supply_hours(nredss)
        plot_nredss_costs(nredss)
        plot_nredss_urban_rural(nredss)
    if africa is not None:
        plot_africa_benchmark(africa)
    if access_ts is not None:
        plot_access_trend(access_ts)
    if ghs is not None:
        plot_cost_distribution(ghs)
    if ghs_summary is not None:
        plot_ghs_summary(ghs_summary)
    if nerc is not None:
        plot_nerc(nerc)
    if minigrids is not None:
        plot_minigrids(minigrids, minigrids_state)

    if all(x is None for x in [nredss, africa, ghs, ghs_summary, nerc, minigrids, access_ts]):
        print("No processed data found. Run prepare/analyze scripts after placing raw extracts in data/raw/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
