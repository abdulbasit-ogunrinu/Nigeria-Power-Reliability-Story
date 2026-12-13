# Findings Snapshot

Generated: 2026-12-13 17:04:51

> Provenance: inputs are public downloads or published report tables (World Bank WDI/Enterprise Surveys, NBS NREDSS 2024, NBS GHS-Panel Wave 5 report, NERC reports, REA Electrification Atlas). GHS-Panel Wave 5 household microdata are login-gated and were not used; published appendix tables are used instead. See `data/raw/manifest.csv` for per-file provenance.

## Real benchmark: electricity access & business outages (World Bank WDI/Enterprise Surveys API)

| Country | Access % (year) | Urban % | Rural % | Firms w/ outages % (survey year) | Avg outage duration (hrs) | Sales lost % |
|---|---:|---:|---:|---:|---:|---:|
| Nigeria | 62.5% (2024) | 85.5% | 23.5% | 77.6% (2014) | 9.3 | 3.0% |
| Ghana | 91.9% (2024) | 98.6% | 82.6% | 73.8% (2023) | 28.3 | 0.0% |
| South Africa | 90.2% (2024) | 92.4% | 86.3% | 92.0% (2020) | 11.9 | 0.0% |
| Senegal | 82.9% (2024) | 95.7% | 67.1% | 55.0% (2024) | 10.6 | 0.0% |
| Kenya | 77.0% (2024) | 98.1% | 67.1% | 82.8% (2018) | 78.9 | 1.0% |
| Uganda | 55.3% (2024) | 78.3% | 44.8% | 81.5% (2013) | 18.1 | 1.0% |
| Tanzania | 52.4% (2024) | 85.2% | 33.7% | 34.1% (2023) | 20.2 | 0.0% |

- Nigeria access (2024): **62.5%** (urban 85.5%, rural 23.5%).
- Nigeria firms experiencing outages (latest ES indicator in extract: 2014): **77.6%**; avg duration **9.3 hrs**; sales lost **3.0%**.
- Cross-country caution: survey years differ; use as directional benchmark, not same-year ranking.

## Real benchmark: Nigeria business reliability detail

- Source: World Bank Enterprise Surveys (WDI API indicators; Nigeria 2014 profile as context)
- Survey year: 2014
- Firms experiencing outages: 77.6%
- Average outage duration: 9.3 hours
- Sales lost due to outages: 3.0%

## Real: NREDSS 2024 household electricity service and costs (nine states only)

| NREDSS 9-state group | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % | Grid spend NGN/month | Generator fuel NGN/month |
|---|---:|---:|---:|---:|---:|---:|---:|
| All households | 58.2% | 86.6% | 14.8% | 4.8% | 4.8% | 4,156 | 44,752 |
| Rural | 34.3% | 77.2% | 6.5% | 2.6% | 2.1% | 2,918 | 41,858 |
| Urban | 87.3% | 90.0% | 17.4% | 7.5% | 8.0% | 4,582 | 45,683 |

- Connected households with grid supply averaged **6.61 hours/day** in the nine-state sample; state-level supply hours are not reported.
- Fuel users bought **61.2 litres/month** at a reported **NGN 763/litre** on average.

| State | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % | Generator fuel NGN/month | Fuel NGN/litre |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ekiti | 79.7% | 66.6% | 4.3% | 18.0% | 4.7% | 50,952 | 740 |
| Oyo | 77.3% | 94.5% | 27.6% | 11.6% | 5.3% | 55,932 | 677 |
| Enugu | 72.2% | 85.8% | 14.0% | 1.8% | 8.1% | 44,364 | 824 |
| Akwa Ibom | 69.4% | 90.0% | 4.9% | 2.4% | 16.1% | 36,014 | 812 |
| Kwara | 65.7% | 90.0% | 17.7% | 4.6% | 6.5% | 44,745 | 692 |
| Kano | 58.9% | 75.9% | 6.3% | 3.8% | 1.6% | 61,364 | 694 |
| Plateau | 35.4% | 95.7% | 30.9% | 1.2% | 1.4% | 48,422 | 801 |
| Bauchi | 31.6% | 92.8% | 2.1% | 0.0% | 0.7% | 13,281 | 738 |
| Sokoto | 23.1% | 95.1% | 2.7% | 0.5% | 0.4% | 71,572 | 744 |

**Reading the table:** connection and supply incidence are different measures. A high supply-incidence value can coexist with low connection, because it is calculated only among connected households. Generator-fuel spending refers only to households that purchased diesel/petrol in the previous 30 days and excludes generator purchase, maintenance and depreciation.

**Coverage caution:** NREDSS covers Akwa Ibom, Bauchi, Ekiti, Enugu, Kano, Kwara, Oyo, Plateau and Sokoto only. These results are not a nationally representative estimate for all 36 states and the FCT.

## Real: GHS-Panel Wave 5 (2023/24) published household tables

| Group | Electricity access % | Blackouts in last 7 days | Typical outage hours | Total blackout hours/week | Generator ownership % |
|---|---:|---:|---:|---:|---:|
| Nigeria | 53.6% | 6.7 | 12.0 | 67.2 | 18.1% |
| Urban | 82.2% | 6.4 | 12.0 | 64.0 | 29.2% |
| Rural | 40.4% | 6.9 | 12.1 | 70.4 | 13.1% |

**Most blackouts/week by zone:** North West (9.1), North Central (7.1), South West (6.9)

**Fewest blackouts/week by zone:** South South (4.7), South East (6.1), North East (6.7)

GHS access here (53.6%) uses the Wave 5 report's electricity-source definition and differs from the WDI 62.5% (2024) indicator. Do not average or substitute the two; report each with its source and definition.

## Real: NERC system-level performance (2023-2024)

| Period | Available capacity MW | Average hourly generation MWh/h | Total generation GWh | Grid collapses | Billing efficiency % | Collection efficiency % |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 4,544.1 | 4,190.7 | 36,710.4 | 3 | 79.2% | 73.6% |
| 2024 | 4,853.7 | 4,222.9 | 37,093.7 | 9 | 82.1% | 75.6% |

2024 quarterly grid collapses (partial + total): 2024-Q1: 2, 2024-Q2: 1, 2024-Q3: 1, 2024-Q4: 5

NERC metrics are system-level: generation, collapse events and DisCo commercial efficiency. They are not household outage counts or hours of supply.

## Real: REA mini-grid infrastructure

- **66 projects** across **27 states**: 53 built/operational and 13 under development.
- Total reported installed capacity: **3,016 kW**.
- Reported connections: **19,472** across 35 projects reporting a connection count (remaining projects do not report connections).
- Largest state capacity totals: Plateau (459 kW), Niger (283 kW), Ogun (200 kW)

Mini-grid project records describe infrastructure location, capacity and status. They do not measure household reliability or connections actually served.

## Generated outputs

- Tables: `data/processed/africa_benchmark_summary.csv`, `reliability_summary.csv`, `cost_burden_summary.csv`, `ghs_electricity_summary_clean.csv`, `nerc_generation_clean.csv`, `nerc_generation_wide.csv`, `mini_grids_clean.csv`, `minigrids_state_summary.csv`
- Figures: see `outputs/figures/` (Africa trends/benchmarks, NREDSS state/urban-rural charts, GHS outage charts, NERC generation/collapse/efficiency charts, REA mini-grid map/state capacity)
- Method/limits: `reports/methodology_notes.md`
