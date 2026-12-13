"""Build a concise findings snapshot from processed outputs.

Writes: reports/findings_snapshot.md
"""

from __future__ import annotations

from datetime import datetime

import pandas as pd

import config
from utils import read_csv_if_exists


def fmt_pct(x: object) -> str:
    try:
        return f"{float(x):.1f}%"
    except Exception:
        return "n/a"


def fmt_num(x: object, digits: int = 1) -> str:
    try:
        return f"{float(x):,.{digits}f}"
    except Exception:
        return "n/a"


def fmt_int(x: object) -> str:
    try:
        return f"{int(round(float(x))):,}"
    except Exception:
        return "n/a"


def main() -> int:
    config.ensure_dirs()
    bench = read_csv_if_exists(config.AFRICA_BENCHMARK)
    nredss = read_csv_if_exists(config.NREDSS_CLEAN)
    ghs_summary = read_csv_if_exists(config.GHS_SUMMARY)
    nerc = read_csv_if_exists(config.NERC_WIDE)
    minigrids = read_csv_if_exists(config.MINIGRIDS_CLEAN)
    minigrids_state = read_csv_if_exists(config.MINIGRIDS_STATE)
    ent_ng = read_csv_if_exists(config.ENTERPRISE_NIGERIA_CLEAN)

    lines: list[str] = []
    lines.append("# Findings Snapshot")
    lines.append("")
    lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append(
        "> Provenance: inputs are public downloads or published report tables "
        "(World Bank WDI/Enterprise Surveys, NBS NREDSS 2024, NBS GHS-Panel Wave 5 report, "
        "NERC reports, REA Electrification Atlas). GHS-Panel Wave 5 household microdata are "
        "login-gated and were not used; published appendix tables are used instead. "
        "See `data/raw/manifest.csv` for per-file provenance."
    )
    lines.append("")

    if bench is not None and not bench.empty:
        lines.append("## Real benchmark: electricity access & business outages (World Bank WDI/Enterprise Surveys API)")
        lines.append("")
        lines.append("| Country | Access % (year) | Urban % | Rural % | Firms w/ outages % (survey year) | Avg outage duration (hrs) | Sales lost % |")
        lines.append("|---|---:|---:|---:|---:|---:|---:|")
        for _, r in bench.sort_values(["is_nigeria", "electricity_access_pct"], ascending=[False, False]).iterrows():
            lines.append(
                f"| {r.get('country','')} | {fmt_pct(r.get('electricity_access_pct'))} ({int(r.get('access_year')) if pd.notna(r.get('access_year')) else 'n/a'}) | {fmt_pct(r.get('urban_access_pct'))} | {fmt_pct(r.get('rural_access_pct'))} | {fmt_pct(r.get('firms_experiencing_outages_pct'))} ({int(r.get('enterprise_survey_year')) if pd.notna(r.get('enterprise_survey_year')) else 'n/a'}) | {fmt_num(r.get('avg_outage_duration_hours'))} | {fmt_pct(r.get('sales_lost_due_to_outages_pct'))} |"
            )
        lines.append("")
        ng = bench[bench["country"] == "Nigeria"]
        if not ng.empty:
            r = ng.iloc[0]
            lines.append(f"- Nigeria access (2024): **{fmt_pct(r.get('electricity_access_pct'))}** (urban {fmt_pct(r.get('urban_access_pct'))}, rural {fmt_pct(r.get('rural_access_pct'))}).")
            lines.append(f"- Nigeria firms experiencing outages (latest ES indicator in extract: {int(r.get('enterprise_survey_year'))}): **{fmt_pct(r.get('firms_experiencing_outages_pct'))}**; avg duration **{fmt_num(r.get('avg_outage_duration_hours'))} hrs**; sales lost **{fmt_pct(r.get('sales_lost_due_to_outages_pct'))}**.")
            lines.append("- Cross-country caution: survey years differ; use as directional benchmark, not same-year ranking.")
            lines.append("")

    if ent_ng is not None and not ent_ng.empty:
        r = ent_ng.iloc[0]
        lines.append("## Real benchmark: Nigeria business reliability detail")
        lines.append("")
        lines.append(f"- Source: {r.get('source','World Bank Enterprise Surveys')}")
        lines.append(f"- Survey year: {int(r.get('survey_year')) if pd.notna(r.get('survey_year')) else 'n/a'}")
        lines.append(f"- Firms experiencing outages: {fmt_pct(r.get('firms_experiencing_outages_pct'))}")
        lines.append(f"- Average outage duration: {fmt_num(r.get('avg_outage_duration_hours'))} hours")
        lines.append(f"- Sales lost due to outages: {fmt_pct(r.get('sales_lost_due_to_outages_pct'))}")
        lines.append("")

    if nredss is not None and not nredss.empty:
        states = nredss[nredss.get("in_nredss_9_states", False).fillna(False).astype(bool)].copy()
        if "area" in states.columns:
            states = states[states["area"] == "all"]
        agg = nredss[nredss["state"].astype(str).str.startswith("Nigeria")].copy()

        lines.append("## Real: NREDSS 2024 household electricity service and costs (nine states only)")
        lines.append("")
        if not agg.empty:
            lines.append("| NREDSS 9-state group | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % | Grid spend NGN/month | Generator fuel NGN/month |")
            lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
            labels = {"all": "All households", "urban": "Urban", "rural": "Rural"}
            for _, r in agg.iterrows():
                lines.append(
                    f"| {labels.get(str(r.get('area')), str(r.get('area')))} | {fmt_pct(r.get('grid_connection_pct'))} | {fmt_pct(r.get('supply_within_30_days_pct'))} | {fmt_pct(r.get('prepaid_billing_pct'))} | {fmt_pct(r.get('solar_access_pct'))} | {fmt_pct(r.get('generator_fuel_purchased_pct'))} | {fmt_int(r.get('monthly_grid_expenditure_ngn'))} | {fmt_int(r.get('monthly_generator_fuel_expenditure_ngn'))} |"
                )
            lines.append("")
            national = agg[agg["area"].astype(str) == "all"]
            if not national.empty:
                r = national.iloc[0]
                hours = r.get("avg_daily_supply_hours")
                if pd.notna(hours):
                    lines.append(
                        f"- Connected households with grid supply averaged **{fmt_num(hours, 2)} hours/day** in the nine-state sample; state-level supply hours are not reported."
                    )
                lines.append(
                    f"- Fuel users bought **{fmt_num(r.get('fuel_litres_per_month'))} litres/month** at a reported **NGN {fmt_num(r.get('fuel_price_per_litre_ngn'), 0)}/litre** on average."
                )
                lines.append("")

        if not states.empty:
            lines.append("| State | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % | Generator fuel NGN/month | Fuel NGN/litre |")
            lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")
            for _, r in states.sort_values("grid_connection_pct", ascending=False).iterrows():
                lines.append(
                    f"| {r.get('state','')} | {fmt_pct(r.get('grid_connection_pct'))} | {fmt_pct(r.get('supply_within_30_days_pct'))} | {fmt_pct(r.get('prepaid_billing_pct'))} | {fmt_pct(r.get('solar_access_pct'))} | {fmt_pct(r.get('generator_fuel_purchased_pct'))} | {fmt_int(r.get('monthly_generator_fuel_expenditure_ngn'))} | {fmt_num(r.get('fuel_price_per_litre_ngn'), 0)} |"
                )
            lines.append("")
            lines.append(
                "**Reading the table:** connection and supply incidence are different measures. A high supply-incidence value can coexist with low connection, because it is calculated only among connected households. Generator-fuel spending refers only to households that purchased diesel/petrol in the previous 30 days and excludes generator purchase, maintenance and depreciation."
            )
            lines.append("")
            lines.append(
                "**Coverage caution:** NREDSS covers Akwa Ibom, Bauchi, Ekiti, Enugu, Kano, Kwara, Oyo, Plateau and Sokoto only. These results are not a nationally representative estimate for all 36 states and the FCT."
            )
            lines.append("")

    if ghs_summary is not None and not ghs_summary.empty:
        lines.append("## Real: GHS-Panel Wave 5 (2023/24) published household tables")
        lines.append("")
        pivot = ghs_summary.set_index("geography")
        rows = [g for g in ["Nigeria", "Urban", "Rural"] if g in pivot.index]
        if rows:
            lines.append("| Group | Electricity access % | Blackouts in last 7 days | Typical outage hours | Total blackout hours/week | Generator ownership % |")
            lines.append("|---|---:|---:|---:|---:|---:|")
            for g in rows:
                r = pivot.loc[g]
                if isinstance(r, pd.DataFrame):
                    r = r.iloc[0]
                lines.append(
                    f"| {g} | {fmt_pct(r.get('access_pct'))} | {fmt_num(r.get('blackouts_per_week'))} | {fmt_num(r.get('typical_outage_hours'))} | {fmt_num(r.get('total_blackout_hours_week'))} | {fmt_pct(r.get('generator_ownership_pct'))} |"
                )
            lines.append("")
        zones = ghs_summary[ghs_summary["geography_level"] == "zone"].copy()
        if not zones.empty:
            worst = zones.nlargest(3, "blackouts_per_week")
            best = zones.nsmallest(3, "blackouts_per_week")
            lines.append("**Most blackouts/week by zone:** " + ", ".join([f"{r.geography} ({fmt_num(r.blackouts_per_week)})" for r in worst.itertuples()]))
            lines.append("")
            lines.append("**Fewest blackouts/week by zone:** " + ", ".join([f"{r.geography} ({fmt_num(r.blackouts_per_week)})" for r in best.itertuples()]))
            lines.append("")
        lines.append(
            "GHS access here (53.6%) uses the Wave 5 report's electricity-source definition and differs from the WDI 62.5% (2024) indicator. Do not average or substitute the two; report each with its source and definition."
        )
        lines.append("")

    if nerc is not None and not nerc.empty:
        lines.append("## Real: NERC system-level performance (2023-2024)")
        lines.append("")
        annual = nerc[nerc["quarter"].isna() | (nerc["quarter"].astype(str).str.strip() == "")].copy() if "quarter" in nerc.columns else nerc.copy()
        lines.append("| Period | Available capacity MW | Average hourly generation MWh/h | Total generation GWh | Grid collapses | Billing efficiency % | Collection efficiency % |")
        lines.append("|---|---:|---:|---:|---:|---:|---:|")
        for _, r in annual.iterrows():
            lines.append(
                f"| {r.get('period','')} | {fmt_num(r.get('available_generation_capacity_mw'))} | {fmt_num(r.get('average_hourly_generation_mwh'))} | {fmt_num(r.get('total_generation_gwh'))} | {fmt_int(r.get('grid_collapses_total'))} | {fmt_pct(r.get('billing_efficiency_pct'))} | {fmt_pct(r.get('collection_efficiency_pct'))} |"
            )
        lines.append("")
        quarterly = nerc[nerc["quarter"].notna() & (nerc["quarter"].astype(str).str.strip() != "")].copy() if "quarter" in nerc.columns else pd.DataFrame()
        if not quarterly.empty:
            lines.append("2024 quarterly grid collapses (partial + total): " + ", ".join([f"{r.period}: {fmt_int(r.grid_collapses_total)}" for r in quarterly.itertuples()]))
            lines.append("")
        lines.append(
            "NERC metrics are system-level: generation, collapse events and DisCo commercial efficiency. They are not household outage counts or hours of supply."
        )
        lines.append("")

    if minigrids is not None and not minigrids.empty:
        lines.append("## Real: REA mini-grid infrastructure")
        lines.append("")
        total_capacity = minigrids["capacity_kw"].sum() if "capacity_kw" in minigrids.columns else float("nan")
        built = int(minigrids["is_operational"].sum()) if "is_operational" in minigrids.columns else None
        under = int((~minigrids["is_operational"]).sum()) if "is_operational" in minigrids.columns else None
        n_states = minigrids["state"].nunique() if "state" in minigrids.columns else None
        reported_conn = minigrids["connections"].sum() if "connections" in minigrids.columns else float("nan")
        n_conn = int(minigrids["connections"].notna().sum()) if "connections" in minigrids.columns else 0
        lines.append(
            f"- **{len(minigrids)} projects** across **{n_states} states**: {built if built is not None else 'n/a'} built/operational and {under if under is not None else 'n/a'} under development."
        )
        lines.append(f"- Total reported installed capacity: **{fmt_num(total_capacity, 0)} kW**.")
        lines.append(
            f"- Reported connections: **{fmt_int(reported_conn)}** across {n_conn} projects reporting a connection count (remaining projects do not report connections)."
        )
        if minigrids_state is not None and not minigrids_state.empty:
            top = minigrids_state.head(3)
            lines.append("- Largest state capacity totals: " + ", ".join([f"{r.state} ({fmt_num(r.total_capacity_kw, 0)} kW)" for r in top.itertuples()]))
        lines.append("")
        lines.append(
            "Mini-grid project records describe infrastructure location, capacity and status. They do not measure household reliability or connections actually served."
        )
        lines.append("")

    lines.append("## Generated outputs")
    lines.append("")
    lines.append("- Tables: `data/processed/africa_benchmark_summary.csv`, `reliability_summary.csv`, `cost_burden_summary.csv`, `ghs_electricity_summary_clean.csv`, `nerc_generation_clean.csv`, `nerc_generation_wide.csv`, `mini_grids_clean.csv`, `minigrids_state_summary.csv`")
    lines.append("- Figures: see `outputs/figures/` (Africa trends/benchmarks, NREDSS state/urban-rural charts, GHS outage charts, NERC generation/collapse/efficiency charts, REA mini-grid map/state capacity)")
    lines.append("- Method/limits: `reports/methodology_notes.md`")
    lines.append("")

    out = config.REPORTS / "findings_snapshot.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"[write] {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
