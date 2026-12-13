# Methodology notes

## Purpose
This note documents the measurement choices, assumptions, and limitations for the *Nigeria's Power Reliability Story* analysis. It should be read alongside the figures and report.

## Core principle
Electricity **access**, **connection**, and **reliability** are different concepts:
- **Access/connection**: whether a household/business is linked to an electricity source.
- **Reliability**: whether electricity is available when needed (frequency, duration, predictability of outages).
- **Coping cost**: what households/businesses pay to substitute for unreliable grid supply.

The analysis should not treat access as proof of reliable service.

## Data sources and what they measure

| Source | Unit of analysis | Geography | Strength | Key limitation |
|---|---|---|---|---|
| GHS-Panel Wave 5 (2023/2024) | Household / published tables | National, zones, urban/rural | Published outage, access and generator tables; can support weighting if microdata are obtained | Microdata are login-gated, so this analysis uses report-level tables only; no state estimates |
| NREDSS 2024 (NBS) | Household | 9 states | Direct energy expenditure and generator-fuel detail | **Not nationally representative**; cannot be extrapolated to all 36 states + FCT |
| NERC reports | Power system | National/system | Generation/DisCo operational performance | System-level metrics do not measure household hours of supply |
| World Bank Enterprise Surveys | Firm | Country/city samples (survey-dependent) | Comparable business outage indicators across countries | Survey years differ by country; reference period is “typical month” |
| REA Electrification Atlas | Infrastructure/project | Project locations | Mini-grid locations/capacity/connections | Coverage of built/planned projects is not the same as household reliability |

## Indicator definitions

### Household reliability
- **Electricity access rate (%)** = households with electricity access / total households × 100.
- **Outage frequency** = number of outages in the reported reference period (GHS: previous 7 days). Do **not** rescale to monthly without stating the assumption.
- **Supply hours/day** = average hours of electricity available per day among connected households (where measured).
- **Outage duration (hours)** = total outage hours / number of outages (only when both are measured consistently).

### Self-generation costs
- **Monthly generator fuel expenditure (NGN)** = self-reported fuel spending for generator use (fuel only).
- **Total household energy expenditure (NGN)** = grid electricity expenditure + alternative electricity expenditure (per source definition). The NREDSS tables used here report grid and generator-fuel spending separately and with different denominators, so a combined total and a self-generation share are **not** computed.
- **Self-generation expenditure share (%)** = alternative electricity expenditure / total electricity expenditure × 100. Not estimated in this analysis because the denominators differ.
- **Fuel cost per litre (NGN)** = total fuel expenditure / litres purchased.

### Business reliability
- **Outage incidence (%)** = firms experiencing electrical outages / total surveyed firms × 100.
- **Outage frequency** = number of outages in a typical month.
- **Outage duration** = average duration of a typical outage (hours).
- **Generator dependence (%)** = firms owning or sharing a generator.
- **Sales lost (%)** = self-reported annual sales lost due to electrical outages (where available).

### NREDSS 2024 definitions
- **Grid connection (%)** = households connected to the national grid / all households × 100.
- **Supply incidence (%)** = connected households with any grid supply in the last 30 days / connected households × 100. This denominator is **connected households**, not all households, so it can be high where connection is low.
- **Fuel purchase (%)** = households that purchased diesel/petrol in the last 30 days / all households × 100.
- **Generator fuel spending** = average monthly spend among households that purchased fuel; excludes generator purchase, maintenance and depreciation.
- **Supply hours** = reported only for the nine-state aggregate (6.61 hours/day among connected households with supply). State-level hours are not reported and are left blank rather than imputed.

### GHS-Panel Wave 5 published tables
- **Access (%)** = 100 − share of households without access to electricity, using the report's electricity-source definition.
- **Blackouts in the last 7 days** = average count among households reporting electricity.
- **Typical outage duration** = average hours of a typical blackout.
- **Total blackout hours/week** = reported total, not necessarily count × typical duration (rounding differs).
- GHS access (53.6%, 2023/24) is **not interchangeable** with WDI access (62.5%, 2024). Definitions and reference periods differ.

### NERC system metrics
- **Available generation capacity (MW)** = average daily capacity available from grid-connected plants.
- **Average hourly generation (MWh/h)** = total generation divided by hours in the period.
- **Grid collapses** = total collapse events; annual reports split partial and total collapses. Quarterly reports may report only the combined count.
- These indicators describe the power system, not household outage frequency or hours of supply.

### REA mini-grid records
- Project records include location, capacity (kW), reported connections and status (built/under development).
- Reported connections are incomplete and occasionally implausible relative to capacity; they are not verified service counts.

## Comparability rules
1. **Do not mix recall periods silently.** GHS (7 days), Enterprise Surveys (typical month), and NREDSS monthly expenditure are different measurements.
2. **Report survey years.** Cross-country Enterprise Survey comparisons must show each country's survey year.
3. **Use weights for GHS population estimates.** Unweighted means can be reported as sample descriptives but should be labelled.
4. **Separate urban and rural estimates.** Reliability and coping costs can move in opposite directions by settlement type.
5. **NREDSS is 9 states only.** The covered states are Akwa Ibom, Bauchi, Ekiti, Oyo, Enugu, Kwara, Plateau, Kano, Sokoto.
6. **Inflation adjustment.** Before comparing NGN expenditures across different years, deflate to a common base year (state CPI/base year used). If not adjusted, label values as nominal.
7. **Fuel != total backup cost.** Generator capex, depreciation, maintenance, oil, repairs, and inverter/battery replacement are excluded unless explicitly added.

## Interpretation cautions
- **Selection bias:** households/firms that own generators may be wealthier, more exposed to outages, or more dependent on electricity.
- **Urban bias:** urban areas may have higher grid access but also higher outage sensitivity and generator ownership.
- **Survivorship/reporting bias:** self-reported outage counts and expenditures are subject to recall error.
- **System vs. lived experience:** improved generation or DisCo billing metrics do not automatically imply improved household supply hours.
- **Causal claims:** correlations between outages and generator spending are descriptive unless a credible identification strategy is used.

## Recommended reporting format
For every chart/table, include:
- Source name
- Survey/report year
- Geography covered
- Unit (household/firm/system)
- Reference period (7 days / typical month / monthly spend / annual)
- Whether estimates are weighted
- Whether NGN values are nominal or inflation-adjusted

## Reproducibility checklist
- Record download date and URL for each raw file.
- Keep raw files unchanged in `data/raw/`; write cleaned outputs to `data/processed/`.
- Store manual PDF/table extracts as CSV with a `notes`/`source_page` column where possible.
- Run scripts in the order documented in `README.md`.
- Commit code and documentation; do not commit restricted microdata.
