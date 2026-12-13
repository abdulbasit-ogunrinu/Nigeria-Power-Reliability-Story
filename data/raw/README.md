# Raw data placement guide

Place downloaded source files here. Raw data is **not committed** (see `.gitignore`) because source terms may restrict redistribution.

## Expected inputs (CSV extracts)

The scripts work on CSV extracts you prepare from the original sources. This keeps the pipeline transparent when the original files are Stata/SPSS/Excel/PDF.

### 1) `nredss_state_summary.csv` (from NBS NREDSS 2024)
Nine state rows (`area = all`) plus three labelled nine-state aggregate rows (`state = "Nigeria (NREDSS 9 states)"`, `area = all/urban/rural`). Suggested columns:

| column | description |
|---|---|
| `state` | State name (Akwa Ibom, Bauchi, Ekiti, Oyo, Enugu, Kwara, Plateau, Kano, Sokoto) or the labelled nine-state aggregate |
| `area` | `urban`, `rural`, or `all` |
| `electricity_access_pct` | % households with electricity access (leave blank if the source reports connection instead) |
| `grid_connection_pct` | % households connected to the national grid |
| `supply_within_30_days_pct` | % of connected households with any grid supply in the last 30 days |
| `avg_daily_supply_hours` | Average hours/day of supply (reported for the nine-state aggregate only; blank at state level) |
| `generator_ownership_pct` | % households owning/using a generator (not reported; leave blank) |
| `generator_fuel_purchased_pct` | % households that purchased diesel/petrol in the last 30 days |
| `solar_access_pct` | % households with solar access |
| `prepaid_billing_pct` | % households on prepaid billing |
| `monthly_generator_fuel_expenditure_ngn` | Average monthly generator fuel expenditure among fuel purchasers (NGN) |
| `monthly_grid_expenditure_ngn` | Average monthly grid electricity expenditure (NGN) |
| `monthly_total_energy_expenditure_ngn` | Total household energy/electricity expenditure (not reported; leave blank) |
| `fuel_litres_per_month` | Average litres purchased per month among fuel purchasers |
| `fuel_price_per_litre_ngn` | Average fuel price per litre (NGN) |
| `survey_year` | 2024 |
| `source`, `data_quality_note` | Provenance and denominator notes |

Blank cells are intentional where NREDSS does not report a value. Do not fill them with imputed or proxy values.

### 2) `ghs_electricity_summary.csv` (from GHS-Panel Wave 5 published tables)
National, geopolitical-zone and urban/rural estimates from the Wave 5 report appendix. Columns: `geography_level` (national/zone/urban_rural), `geography`, `access_pct`, `households_without_access_pct`, main-source shares (`grid_`, `minigrid_`, `generator_`, `solar_`), `blackouts_per_week`, `typical_outage_hours`, `total_blackout_hours_week`, `generator_ownership_pct`, `survey_year`, `source`, `notes`.

### 2b) `ghs_household_extract.csv` (optional, login-gated microdata)
One row per household. Only needed if GHS-Panel Wave 5 microdata access is granted. Suggested columns (rename as needed in the script):

| column | description |
|---|---|
| `hhid` | Household ID |
| `state` | State |
| `zone` | Geopolitical zone |
| `urban_rural` | `urban` / `rural` |
| `has_electricity` | 1/0 or yes/no |
| `main_electricity_source` | grid/solar/generator/none etc. |
| `outages_last_7_days` | Number of outages in previous 7 days |
| `hours_supply_per_day` | Typical hours of supply per day (if available) |
| `owns_generator` | 1/0 |
| `generator_fuel_expenditure_last_month_ngn` | NGN |
| `weight` | Survey weight (use for population estimates) |

### 3) `enterprise_nigeria.csv` (from World Bank Enterprise Surveys)
One row per indicator/country-year (or firm-level extract aggregated). Suggested columns:

| column | description |
|---|---|
| `country` | Country name |
| `survey_year` | Survey year |
| `firms_experiencing_outages_pct` | % firms experiencing electrical outages |
| `outages_per_month` | Number of electrical outages in a typical month |
| `avg_outage_duration_hours` | Average duration of a typical outage (hours) |
| `firms_owning_generator_pct` | % firms owning/sharing a generator |
| `electricity_from_generator_pct` | % electricity from generator (if available) |
| `sales_lost_due_to_outages_pct` | % annual sales lost due to electrical outages |
| `source` | `World Bank Enterprise Surveys` |

### 4) `enterprise_africa_comparison.csv`
Same schema as `enterprise_nigeria.csv` but rows for Nigeria, Ghana, Kenya, South Africa, Senegal, Uganda, Tanzania. **Keep each country's survey year.**

### 5) `africa_access_indicators.csv` (World Bank/ESMAP, optional)
| column | description |
|---|---|
| `country` | Country |
| `year` | Indicator year |
| `electricity_access_pct` | Population with access to electricity (%) |
| `urban_access_pct` | Optional |
| `rural_access_pct` | Optional |
| `source` | e.g., World Bank WDI / ESMAP |

### 6) `nerc_generation_summary.csv` (manual extract from NERC reports)
| column | description |
|---|---|
| `period` | `2023`, `2024`, `2024-Q1` … `2024-Q4` |
| `metric` | `available_generation_capacity_mw`, `average_hourly_generation_mwh`, `total_generation_gwh`, `grid_collapses_total`, `partial_collapses`, `total_collapses`, `billing_efficiency_pct`, `collection_efficiency_pct`, `energy_received_by_discos_gwh`, `energy_billed_gwh` |
| `value` | Numeric value |
| `unit` | MW / MWh/h / GWh / count / percent |
| `notes` | Source report, table/section and definition note |

### 7) `mini_grids.csv` (from REA Electrification Atlas export)
| column | description |
|---|---|
| `name` | Mini-grid/project name |
| `state` | State |
| `lga` | LGA (if available) |
| `latitude` | Decimal degrees |
| `longitude` | Decimal degrees |
| `capacity_kw` | Installed capacity |
| `connections` | Number of connections |
| `status` | built / under development / etc. |

## Source links
- GHS-Panel Wave 5: https://microdata.nigerianstat.gov.ng/index.php/catalog/82 (microdata login-gated; report PDFs public)
- NREDSS 2024: https://nigerianstat.gov.ng/elibrary/read/1241577
- NERC: https://nerc.gov.ng/
- Enterprise Surveys: https://www.enterprisesurveys.org/
- REA Electrification Atlas: https://nigeriase4all.gov.ng/ (GeoServer layer `se4allWS:minigrids`)

## Notes
- Keep original downloaded files alongside the CSV extracts and record download dates.
- Do not treat NERC system metrics as household outage measurements.
- Report survey years for all cross-country comparisons.
