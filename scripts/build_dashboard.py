"""Build a single-page KPI dashboard.

Reads the cleaned tables in ``data/processed`` and writes ``dashboard/dashboard.html``.
The page is self-contained: Montserrat is embedded from ``dashboard/fonts`` and
there are no external requests, so it opens and prints offline.

The generated HTML is committed for GitHub Pages but marked ``linguist-generated``
in ``.gitattributes`` so it does not dominate the repository language statistics.
"""

from __future__ import annotations

import base64
import html
from datetime import date
from pathlib import Path

import pandas as pd

import config

DASHBOARD_DIR = config.ROOT / "dashboard"
DASHBOARD_FILE = DASHBOARD_DIR / "dashboard.html"
FONT_DIR = DASHBOARD_DIR / "fonts"

# Unicode ranges copied from the Google Fonts subsets so the embedded files are
# applied to the right characters (latin-ext includes the naira sign, U+20A6).
FONT_SUBSETS = [
    ("montserrat-latin.woff2", "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"),
    ("montserrat-latin-ext.woff2", "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF"),
]


def _load(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Missing processed input: {path}. Run the pipeline first.")
    return pd.read_csv(path)


def _pct(value: float | int, digits: int = 1) -> str:
    if pd.isna(value):
        return "—"
    return f"{value:.{digits}f}%"


def _num(value: float | int, digits: int = 0) -> str:
    if pd.isna(value):
        return "—"
    return f"{value:,.{digits}f}"


def _ngn(value: float | int) -> str:
    if pd.isna(value):
        return "—"
    return f"₦{value:,.0f}"


def _signed(value: float | int, suffix: str = "%") -> str:
    if pd.isna(value):
        return "—"
    return f"{value:+.1f}{suffix}"


def _font_css() -> str:
    """Inline the bundled Montserrat subsets as data URIs."""
    faces = []
    for filename, unicode_range in FONT_SUBSETS:
        path = FONT_DIR / filename
        if not path.exists():
            continue
        encoded = base64.b64encode(path.read_bytes()).decode("ascii")
        faces.append(
            "@font-face{"
            "font-family:'Montserrat';"
            "font-style:normal;"
            "font-weight:400 800;"
            "font-display:swap;"
            f"src:url(data:font/woff2;base64,{encoded}) format('woff2');"
            f"unicode-range:{unicode_range};"
            "}"
        )
    return "".join(faces)


def _stat(label: str, value: str, detail: str, source: str, alert: bool = False) -> str:
    value_class = "value alert" if alert else "value"
    return (
        '<div class="stat">'
        f'<p class="label">{html.escape(label)}</p>'
        f'<p class="{value_class}">{value}</p>'
        f'<p class="detail">{detail}</p>'
        f'<p class="source">{html.escape(source)}</p>'
        "</div>"
    )


def _section(number: str, title: str, note: str, stats: list[str], extra: str = "") -> str:
    return (
        '<section class="section">'
        '<div class="section-head">'
        f'<h2><span class="num">{number}</span>{html.escape(title)}</h2>'
        f'<p class="note">{html.escape(note)}</p>'
        "</div>"
        f'<div class="stats">{"".join(stats)}</div>'
        f"{extra}"
        "</section>"
    )


BASE_CSS = """
:root {
  --ink: #15191f;
  --muted: #5a626d;
  --faint: #8b929c;
  --line: #d8dce2;
  --line-strong: #b9c0c9;
  --accent: #0f5c53;
  --accent-soft: #e6efed;
  --alert: #8a2c1d;
  --page: #ffffff;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--page);
  color: var(--ink);
  font-family: 'Montserrat', 'Segoe UI', system-ui, -apple-system, Arial, sans-serif;
  font-size: 14px;
  line-height: 1.55;
  font-weight: 400;
  -webkit-font-smoothing: antialiased;
}
.wrap { max-width: 1160px; margin: 0 auto; padding: 48px 32px 56px; }

/* Masthead */
.kicker {
  margin: 0 0 14px;
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: .18em;
  text-transform: uppercase;
  color: var(--accent);
}
h1 {
  margin: 0;
  font-size: clamp(30px, 4.2vw, 44px);
  font-weight: 700;
  line-height: 1.08;
  letter-spacing: -.03em;
  max-width: 22ch;
}
.standfirst {
  margin: 16px 0 0;
  max-width: 74ch;
  font-size: 16px;
  line-height: 1.6;
  color: var(--muted);
}
.meta {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
  margin: 30px 0 0;
  padding-top: 14px;
  border-top: 1px solid var(--line);
}
.meta div { min-width: 0; }
.meta dt {
  margin: 0 0 3px;
  font-size: 9.5px;
  font-weight: 700;
  letter-spacing: .14em;
  text-transform: uppercase;
  color: var(--faint);
}
.meta dd {
  margin: 0;
  font-size: 12px;
  line-height: 1.45;
  color: var(--ink);
}

/* Lede */
.lede {
  margin: 34px 0 0;
  max-width: 78ch;
  padding-top: 18px;
  border-top: 1px solid var(--line-strong);
  font-size: 17px;
  line-height: 1.65;
  color: var(--ink);
}
.lede strong { font-weight: 700; }
.lede .muted { color: var(--muted); }

/* Sections */
.section { margin-top: 44px; }
.section-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 24px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--line-strong);
}
.section-head h2 {
  margin: 0;
  font-size: 19px;
  font-weight: 700;
  letter-spacing: -.01em;
  line-height: 1.25;
}
.section-head .num {
  display: inline-block;
  min-width: 30px;
  margin-right: 4px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: .08em;
  color: var(--accent);
  vertical-align: 2px;
}
.section-head .note {
  margin: 0;
  max-width: 46ch;
  font-size: 11.5px;
  line-height: 1.5;
  color: var(--muted);
  text-align: right;
}

/* Stat grid */
.stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0 28px;
}
.stat {
  padding: 16px 0 18px;
  border-bottom: 1px solid var(--line);
  min-width: 0;
}
.stat .label {
  margin: 0;
  font-size: 9.5px;
  font-weight: 700;
  letter-spacing: .13em;
  text-transform: uppercase;
  color: var(--muted);
  line-height: 1.4;
}
.stat .value {
  margin: 8px 0 4px;
  font-size: 30px;
  font-weight: 700;
  line-height: 1.05;
  letter-spacing: -.025em;
  font-variant-numeric: tabular-nums;
}
.stat .value.alert { color: var(--alert); }
.stat .detail {
  margin: 0;
  font-size: 12px;
  line-height: 1.5;
  color: var(--ink);
}
.stat .source {
  margin: 10px 0 0;
  font-size: 10px;
  line-height: 1.4;
  color: var(--faint);
}

/* Urban / rural comparison */
.split { margin-top: 22px; }
.split-title {
  margin: 0 0 4px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .02em;
}
.split-note {
  margin: 0 0 14px;
  font-size: 11.5px;
  color: var(--muted);
}
.split-row {
  display: grid;
  grid-template-columns: 132px 1fr;
  gap: 4px 22px;
  align-items: center;
  padding: 12px 0;
  border-top: 1px solid var(--line);
}
.split-row:last-child { border-bottom: 1px solid var(--line); }
.split-name {
  font-size: 12px;
  font-weight: 700;
}
.split-name span {
  display: block;
  font-size: 10px;
  font-weight: 400;
  color: var(--faint);
  letter-spacing: .02em;
}
.bars { display: grid; gap: 6px; }
.bar {
  display: grid;
  grid-template-columns: 48px 1fr 54px;
  gap: 10px;
  align-items: center;
  font-size: 11px;
}
.bar-label { color: var(--muted); }
.track {
  height: 7px;
  background: var(--accent-soft);
  overflow: hidden;
}
.fill { display: block; height: 100%; }
.fill.urban { background: var(--accent); }
.fill.rural { background: var(--line-strong); }
.bar-val {
  text-align: right;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}

/* State table */
.table-wrap { margin-top: 44px; }
.table-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 24px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--line-strong);
}
.table-head h2 {
  margin: 0;
  font-size: 19px;
  font-weight: 700;
  letter-spacing: -.01em;
}
.table-head .num {
  display: inline-block;
  min-width: 30px;
  margin-right: 4px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: .08em;
  color: var(--accent);
  vertical-align: 2px;
}
.table-head p {
  margin: 0;
  max-width: 52ch;
  font-size: 11.5px;
  color: var(--muted);
  text-align: right;
}
table {
  width: 100%;
  margin-top: 6px;
  border-collapse: collapse;
  font-size: 12.5px;
}
.table-scroll { overflow-x: auto; }
caption {
  caption-side: top;
  text-align: left;
  padding: 10px 0 2px;
  font-size: 11.5px;
  color: var(--muted);
}
thead th {
  padding: 9px 10px;
  border-bottom: 1px solid var(--line-strong);
  font-size: 9.5px;
  font-weight: 700;
  letter-spacing: .07em;
  text-transform: uppercase;
  color: var(--muted);
  text-align: right;
  white-space: nowrap;
}
thead th:first-child { text-align: left; }
tbody td {
  padding: 9px 10px;
  border-bottom: 1px solid var(--line);
  text-align: right;
  font-variant-numeric: tabular-nums;
}
tbody td:first-child { text-align: left; font-weight: 600; }
tbody tr:last-child td { border-bottom: 1px solid var(--line-strong); }
tbody tr:hover { background: #f7f8f9; }
.range {
  margin: 14px 0 0;
  max-width: 96ch;
  font-size: 11.5px;
  line-height: 1.65;
  color: var(--muted);
}
.range b { color: var(--ink); font-weight: 700; }

/* Footer */
footer {
  margin-top: 48px;
  padding-top: 16px;
  border-top: 1px solid var(--line-strong);
}
.notes {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px 40px;
}
.notes h3 {
  margin: 0 0 5px;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: .12em;
  text-transform: uppercase;
  color: var(--muted);
}
.notes p {
  margin: 0;
  font-size: 11.5px;
  line-height: 1.65;
  color: var(--muted);
}
.colophon {
  margin: 22px 0 0;
  font-size: 10.5px;
  line-height: 1.7;
  color: var(--faint);
}
.colophon code {
  font-family: 'Montserrat', system-ui, sans-serif;
  font-size: 10px;
  color: var(--muted);
}

@media (max-width: 900px) {
  .wrap { padding: 36px 24px 44px; }
  .meta { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .stats { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 24px; }
  .section-head .note, .table-head p { display: none; }
}
@media (max-width: 560px) {
  .wrap { padding: 28px 18px 36px; }
  h1 { font-size: 28px; }
  .standfirst { font-size: 15px; }
  .meta { grid-template-columns: 1fr; gap: 12px; }
  .stats { grid-template-columns: 1fr; }
  .stat .value { font-size: 27px; }
  .split-row { grid-template-columns: 1fr; }
  .notes { grid-template-columns: 1fr; }
  th, td { padding: 8px 5px; }
  thead th { font-size: 8.5px; letter-spacing: .04em; white-space: normal; }
  table { font-size: 11px; }
}
@media print {
  .wrap { max-width: none; padding: 0; }
  .section, .table-wrap { break-inside: avoid; }
  tbody tr:hover { background: transparent; }
}
"""


def main() -> None:
    wdi = _load(config.AFRICA_BENCHMARK)
    nigeria = wdi.loc[wdi["country"] == "Nigeria"].iloc[0]

    ghs = _load(config.GHS_SUMMARY)
    ghs_nat = ghs.loc[ghs["geography_level"] == "national"].iloc[0]
    ghs_urban = ghs.loc[(ghs["geography_level"] == "urban_rural") & (ghs["geography"] == "Urban")].iloc[0]
    ghs_rural = ghs.loc[(ghs["geography_level"] == "urban_rural") & (ghs["geography"] == "Rural")].iloc[0]

    nredss = _load(config.NREDSS_CLEAN)
    agg = nredss.loc[nredss["state"].astype(str).str.startswith("Nigeria")]
    nredss_all = agg.loc[agg["area"] == "all"].iloc[0]
    nredss_urban = agg.loc[agg["area"] == "urban"].iloc[0]
    nredss_rural = agg.loc[agg["area"] == "rural"].iloc[0]
    state_rows = nredss.loc[
        (~nredss["state"].astype(str).str.startswith("Nigeria")) & (nredss["area"] == "all")
    ].copy()

    nerc = _load(config.NERC_WIDE)
    nerc_2023 = nerc.loc[nerc["period"] == "2023"].iloc[0]
    nerc_2024 = nerc.loc[nerc["period"] == "2024"].iloc[0]
    generation_growth = (nerc_2024["total_generation_gwh"] / nerc_2023["total_generation_gwh"] - 1) * 100
    capacity_growth = (
        nerc_2024["available_generation_capacity_mw"] / nerc_2023["available_generation_capacity_mw"] - 1
    ) * 100
    billing_delta = nerc_2024["billing_efficiency_pct"] - nerc_2023["billing_efficiency_pct"]
    collection_delta = nerc_2024["collection_efficiency_pct"] - nerc_2023["collection_efficiency_pct"]

    minigrids = _load(config.MINIGRIDS_CLEAN)
    built = int(minigrids["is_operational"].fillna(False).astype(bool).sum())
    total_projects = len(minigrids)
    total_capacity = minigrids["capacity_kw"].sum()
    total_connections = minigrids["connections"].sum()
    states_covered = minigrids["state"].nunique()
    projects_reporting = int(minigrids["connections"].notna().sum())

    enterprise = _load(config.ENTERPRISE_NIGERIA_CLEAN).iloc[0]

    access_stats = [
        _stat(
            "National electricity access",
            _pct(nigeria["electricity_access_pct"]),
            f"Urban {_pct(nigeria['urban_access_pct'])} · Rural {_pct(nigeria['rural_access_pct'])}",
            "World Bank WDI · 2024",
        ),
        _stat(
            "Household access",
            _pct(ghs_nat["access_pct"]),
            f"Urban {_pct(ghs_urban['access_pct'])} · Rural {_pct(ghs_rural['access_pct'])}",
            "GHS-Panel Wave 5 · 2023/24",
        ),
        _stat(
            "Grid connection",
            _pct(nredss_all["grid_connection_pct"]),
            f"Urban {_pct(nredss_urban['grid_connection_pct'])} · Rural {_pct(nredss_rural['grid_connection_pct'])}",
            "NBS NREDSS · 2024 · 9 states",
        ),
    ]

    split_rows = [
        ("WDI", "2024", nigeria["urban_access_pct"], nigeria["rural_access_pct"]),
        ("GHS-Panel", "2023/24", ghs_urban["access_pct"], ghs_rural["access_pct"]),
        ("NREDSS", "2024 · 9 states", nredss_urban["grid_connection_pct"], nredss_rural["grid_connection_pct"]),
    ]
    split_html = "".join(
        '<div class="split-row">'
        f'<p class="split-name">{name}<span>{period}</span></p>'
        '<div class="bars">'
        '<div class="bar"><span class="bar-label">Urban</span>'
        f'<span class="track"><span class="fill urban" style="width:{max(0, min(100, float(urban))):.1f}%"></span></span>'
        f'<span class="bar-val">{_pct(urban)}</span></div>'
        '<div class="bar"><span class="bar-label">Rural</span>'
        f'<span class="track"><span class="fill rural" style="width:{max(0, min(100, float(rural))):.1f}%"></span></span>'
        f'<span class="bar-val">{_pct(rural)}</span></div>'
        "</div></div>"
        for name, period, urban, rural in split_rows
    )
    split_block = (
        '<div class="split">'
        '<p class="split-title">Urban and rural access, by source</p>'
        '<p class="split-note">The size of the gap is consistent, but the definitions and reference periods differ.</p>'
        f"{split_html}"
        "</div>"
    )

    reliability_stats = [
        _stat(
            "Blackouts per week",
            _num(ghs_nat["blackouts_per_week"], 1),
            "Households with electricity",
            "GHS-Panel Wave 5 · 2023/24",
        ),
        _stat(
            "Typical blackout",
            f"{_num(ghs_nat['typical_outage_hours'], 1)} h",
            "Average duration of one outage",
            "GHS-Panel Wave 5 · 2023/24",
        ),
        _stat(
            "Blackout hours per week",
            f"{_num(ghs_nat['total_blackout_hours_week'], 1)} h",
            "About 40% of the week",
            "GHS-Panel Wave 5 · 2023/24",
            alert=True,
        ),
        _stat(
            "Supply hours per day",
            f"{_num(nredss_all['avg_daily_supply_hours'], 2)} h",
            "Connected households with supply",
            "NBS NREDSS · 2024 · 9 states",
        ),
        _stat(
            "Supply in last 30 days",
            _pct(nredss_all["supply_within_30_days_pct"]),
            "Connected households with any supply",
            "NBS NREDSS · 2024 · 9 states",
        ),
        _stat(
            "Grid collapses",
            _num(nerc_2024["grid_collapses_total"]),
            f"{_num(nerc_2024['partial_collapses'])} partial · {_num(nerc_2024['total_collapses'])} total",
            f"NERC · 2024 (2023: {_num(nerc_2023['grid_collapses_total'])})",
            alert=True,
        ),
    ]

    cost_stats = [
        _stat(
            "Generator fuel spending",
            _ngn(nredss_all["monthly_generator_fuel_expenditure_ngn"]),
            "Per month, among fuel purchasers",
            "NBS NREDSS · 2024 · 9 states",
        ),
        _stat(
            "Fuel price",
            f"{_ngn(nredss_all['fuel_price_per_litre_ngn'])}/L",
            "Reported diesel/petrol price",
            "NBS NREDSS · 2024 · 9 states",
        ),
        _stat(
            "Grid electricity spending",
            _ngn(nredss_all["monthly_grid_expenditure_ngn"]),
            "Per month, among connected payers",
            "NBS NREDSS · 2024 · 9 states",
        ),
        _stat(
            "Households buying fuel",
            _pct(nredss_all["generator_fuel_purchased_pct"]),
            "Bought diesel/petrol in last 30 days",
            "NBS NREDSS · 2024 · 9 states",
        ),
    ]

    system_stats = [
        _stat(
            "Total generation",
            f"{_num(nerc_2024['total_generation_gwh'], 1)} GWh",
            f"{_signed(generation_growth)} against 2023",
            "NERC · 2024",
        ),
        _stat(
            "Available capacity",
            f"{_num(nerc_2024['available_generation_capacity_mw'], 1)} MW",
            f"{_signed(capacity_growth)} against 2023",
            "NERC · 2024",
        ),
        _stat(
            "Billing efficiency",
            _pct(nerc_2024["billing_efficiency_pct"]),
            f"{_signed(billing_delta, ' pp')} against 2023",
            "NERC · 2024",
        ),
        _stat(
            "Collection efficiency",
            _pct(nerc_2024["collection_efficiency_pct"]),
            f"{_signed(collection_delta, ' pp')} against 2023",
            "NERC · 2024",
        ),
    ]

    minigrid_stats = [
        _stat(
            "Mini-grid projects",
            _num(total_projects),
            f"{built} built · {total_projects - built} in development",
            "REA Electrification Atlas",
        ),
        _stat(
            "Installed capacity",
            f"{_num(total_capacity)} kW",
            f"About {total_capacity / 1000:.1f} MW reported",
            "REA Electrification Atlas",
        ),
        _stat(
            "Reported connections",
            _num(total_connections),
            f"Across {projects_reporting} projects reporting",
            "REA Electrification Atlas",
        ),
        _stat(
            "States covered",
            _num(states_covered),
            "Project records, not service counts",
            "REA Electrification Atlas",
        ),
    ]

    business_stats = [
        _stat(
            "Firms experiencing outages",
            _pct(enterprise["firms_experiencing_outages_pct"]),
            "Most recent comparable survey",
            "World Bank Enterprise Survey · 2014",
        ),
        _stat(
            "Typical outage duration",
            f"{_num(enterprise['avg_outage_duration_hours'], 2)} h",
            "Average duration of one outage",
            "World Bank Enterprise Survey · 2014",
        ),
        _stat(
            "Sales lost to outages",
            _pct(enterprise["sales_lost_due_to_outages_pct"]),
            "Share of annual sales",
            "World Bank Enterprise Survey · 2014",
        ),
    ]

    state_rows = state_rows.sort_values("grid_connection_pct", ascending=False)
    table_rows = []
    for _, row in state_rows.iterrows():
        table_rows.append(
            "<tr>"
            f"<td>{html.escape(str(row['state']))}</td>"
            f"<td>{row['grid_connection_pct']:.1f}</td>"
            f"<td>{row['supply_within_30_days_pct']:.1f}</td>"
            f"<td>{row['monthly_generator_fuel_expenditure_ngn']:,.0f}</td>"
            f"<td>{row['prepaid_billing_pct']:.1f}</td>"
            f"<td>{row['solar_access_pct']:.1f}</td>"
            "</tr>"
        )

    highest_connection = state_rows.iloc[0]
    lowest_connection = state_rows.iloc[-1]
    highest_fuel = state_rows.loc[state_rows["monthly_generator_fuel_expenditure_ngn"].idxmax()]
    lowest_fuel = state_rows.loc[state_rows["monthly_generator_fuel_expenditure_ngn"].idxmin()]
    highest_incidence = state_rows.loc[state_rows["supply_within_30_days_pct"].idxmax()]
    lowest_incidence = state_rows.loc[state_rows["supply_within_30_days_pct"].idxmin()]

    body = f"""
<div class="wrap">
  <header class="masthead">
    <p class="kicker">Electricity reliability · Nigeria</p>
    <h1>Nigeria's Power Reliability Story</h1>
    <p class="standfirst">Access, outage exposure, household coping costs and system performance, assembled from national household surveys, regulator reports and public infrastructure records.</p>
    <dl class="meta">
      <div><dt>Household detail</dt><dd>NREDSS 2024 · 9 states</dd></div>
      <div><dt>National survey</dt><dd>GHS-Panel Wave 5 · 2023/24</dd></div>
      <div><dt>System data</dt><dd>NERC · 2023–2024</dd></div>
      <div><dt>Benchmarks</dt><dd>World Bank WDI / Enterprise Surveys · REA Atlas</dd></div>
    </dl>
  </header>

  <p class="lede">A connection is not a service. In the nine NREDSS states, <strong>{_pct(nredss_all['grid_connection_pct'])}</strong> of households are on the grid, yet connected households with supply average <strong>{_num(nredss_all['avg_daily_supply_hours'], 2)} hours a day</strong>. GHS households report <strong>{_num(ghs_nat['total_blackout_hours_week'], 1)} blackout hours a week</strong>, roughly 40% of the week.</p>

  {_section("01", "Access and connection", "A grid connection is not the same as access to any electricity source; definitions differ by source.", access_stats, split_block)}

  {_section("02", "Reliability", "Household outage experience and system-level events measure different things.", reliability_stats)}

  {_section("03", "Household cost", "NREDSS 2024, nine states. Fuel spending is among fuel purchasers; grid spending is among connected payers.", cost_stats)}

  {_section("04", "Power system", "NERC system indicators, not household outage counts or supply hours.", system_stats)}

  {_section("05", "Mini-grid infrastructure", "REA project records; connections are reported, not verified service counts.", minigrid_stats)}

  {_section("06", "Business exposure", "The most recent comparable Nigeria survey is from 2014.", business_stats)}

  <div class="table-wrap">
    <div class="table-head">
      <h2><span class="num">07</span>Nine-state snapshot</h2>
      <p>NREDSS 2024 estimates, sorted by grid connection.</p>
    </div>
    <div class="table-scroll">
      <table>
        <caption>Grid connection, supply in the last 30 days, monthly generator-fuel spending, prepaid billing and solar access. Supply incidence is among connected households; fuel spending is among fuel purchasers.</caption>
        <thead>
          <tr><th>State</th><th>Grid (%)</th><th>Supply (%)</th><th>Fuel (₦/mo)</th><th>Prepaid (%)</th><th>Solar (%)</th></tr>
        </thead>
        <tbody>{"".join(table_rows)}</tbody>
      </table>
    </div>
    <p class="range">Connection ranges from <b>{_pct(lowest_connection['grid_connection_pct'])} in {html.escape(str(lowest_connection['state']))}</b> to <b>{_pct(highest_connection['grid_connection_pct'])} in {html.escape(str(highest_connection['state']))}</b>. Supply incidence ranges from <b>{_pct(lowest_incidence['supply_within_30_days_pct'])} in {html.escape(str(lowest_incidence['state']))}</b> to <b>{_pct(highest_incidence['supply_within_30_days_pct'])} in {html.escape(str(highest_incidence['state']))}</b>. Fuel spending ranges from <b>{_ngn(lowest_fuel['monthly_generator_fuel_expenditure_ngn'])} in {html.escape(str(lowest_fuel['state']))}</b> to <b>{_ngn(highest_fuel['monthly_generator_fuel_expenditure_ngn'])} in {html.escape(str(highest_fuel['state']))}</b>.</p>
  </div>

  <footer>
    <div class="notes">
      <div>
        <h3>Coverage and definitions</h3>
        <p>NREDSS covers nine states and is not a national estimate. GHS and WDI access use different definitions. NREDSS does not publish state-level supply hours or generator ownership, so these are not imputed. NERC metrics are system-level.</p>
      </div>
      <div>
        <h3>Data handling</h3>
        <p>GHS-Panel Wave 5 microdata are login-gated and were not used; published appendix tables are used instead. Fuel spending excludes generator purchase, maintenance and depreciation. All naira values are nominal 2024 values.</p>
      </div>
    </div>
    <p class="colophon">Sources: NBS NREDSS 2024; NBS GHS-Panel Wave 5 (2023/24) published tables; NERC Annual Reports 2023–2024 and Quarterly Reports 2024 Q1–Q4; World Bank WDI and Enterprise Surveys; REA Nigeria Electrification Atlas. Generated on {date.today().isoformat()} by <code>scripts/build_dashboard.py</code> from the cleaned files in <code>data/processed/</code>.</p>
  </footer>
</div>
"""

    DASHBOARD_DIR.mkdir(parents=True, exist_ok=True)
    DASHBOARD_FILE.write_text(
        "<!DOCTYPE html>\n"
        "<!-- Generated by scripts/build_dashboard.py. Do not edit by hand. -->\n"
        "<html lang=\"en\">\n<head>\n"
        "<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>Nigeria Power Reliability — KPI Dashboard</title>\n"
        f"<style>{_font_css()}{BASE_CSS}</style>\n"
        "</head>\n<body>"
        f"{body}"
        "</body>\n</html>\n",
        encoding="utf-8",
    )
    print(f"Wrote {DASHBOARD_FILE}")


if __name__ == "__main__":
    main()
