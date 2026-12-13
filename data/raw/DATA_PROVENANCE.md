# Data provenance and source status

The final analysis uses **real public data and published report tables**. No illustrative proxy values feed the results.

## Real inputs used in analysis

| Input | Source | Coverage / year | Status |
|---|---|---|---|
| `africa_access_indicators.csv`, `africa_access_timeseries.csv`, `africa_indicators_long.csv` | World Bank WDI API | Nigeria + 6 peers; latest access 2024, trend 2000–2024 | Real public data |
| `enterprise_nigeria.csv`, `enterprise_africa_comparison.csv` | World Bank Enterprise Surveys / WDI API | Latest available survey year per country (Nigeria 2014) | Real public data; survey years differ |
| `Nigeria-2014-ES-profile.pdf` | World Bank Enterprise Surveys | Nigeria 2014 | Real public document |
| `NREDSS_2024.pdf` | NBS, `download/1241577` | NREDSS 2024, 9 states | Real public report |
| `nredss_state_summary.csv` | Derived from NREDSS 2024 electricity tables (pp. 52–60) | 9 states + labelled 9-state aggregate | Derived extract |
| `GHS5_Survey_Report.pdf`, `GHS5_Summary_of_Key_Findings.pdf` | NBS via World Bank microdata catalog 82 | GHS-Panel Wave 5, 2023/24 | Real public report |
| `ghs_electricity_summary.csv` | Derived from GHS-Panel Wave 5 Appendix Tables 3.9, 3.10, 3.15 | National, 6 zones, urban/rural | Derived extract |
| `nerc/*.pdf` | NERC annual reports 2023–2024 and quarterly reports 2024 Q1–Q4 | System-level | Real public reports |
| `nerc_generation_summary.csv` | Derived from the NERC reports above | 2023, 2024, 2024 Q1–Q4 | Derived extract |
| `rea_minigrids_geoserver.csv`, `mini_grids.csv` | REA Nigeria Electrification Atlas GeoServer/WFS | 66 mini-grid projects, 27 states | Real public data; derived state assignment |

## GHS-Panel Wave 5 microdata

The household microdata are **login-gated** at the World Bank microdata catalog (`catalog/6410`, NBS catalog `82`). No account/credentials were available, so the analysis uses the **published appendix tables** in the Wave 5 survey report. Those tables provide national, geopolitical-zone and urban/rural estimates for electricity access, blackouts and generator ownership. They do not provide state-level or household-level distributions.

The pipeline supports a household extract (`ghs_household_extract.csv`) if access is granted later. When that file is absent, `prepare_ghs.py` processes only the published summary tables and removes any stale processed household extract.

## Archived placeholders (not used)

The earlier prototype used clearly labelled illustrative values. They were moved to `proxy/` for audit and are **not read by the pipeline**:

- `proxy/ghs_household_extract_PROXY.csv` — former GHS-shaped sample.
- `proxy/NREDSS_2024_WRONG_CostOfHealthyDiet.pdf` — an NBS link that returned the wrong report; replaced by the correct NREDSS 2024 PDF.

## Remaining limitations to state in any publication

- **NREDSS is not nationally representative.** It covers Akwa Ibom, Bauchi, Ekiti, Enugu, Kano, Kwara, Oyo, Plateau and Sokoto only. Do not extrapolate to all 36 states and the FCT.
- **NREDSS does not report state-level supply hours**, generator ownership, or total household energy expenditure. Those fields are deliberately blank rather than imputed.
- **Generator-fuel spending is not full self-generation cost.** It excludes generator purchase, depreciation, maintenance, oil and repairs.
- **NERC metrics are system-level**, not household outage experience.
- **GHS access (53.6%, 2023/24) and WDI access (62.5%, 2024) use different definitions.** Report each with its source; do not average them.
- **Cross-country Enterprise Survey years differ.** Use the comparison as directional, not a same-year ranking.

See `manifest.csv` for per-file source URLs, download dates and status.
