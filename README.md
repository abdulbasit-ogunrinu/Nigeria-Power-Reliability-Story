# Nigeria's Power Reliability Story

**Themes:** Energy Analytics · Public Policy Research · Cost-of-Living & Business Analytics

> **Status:** Research analysis complete — data acquisition, reproducible pipeline, full report and a single-page KPI dashboard ([live dashboard](https://abdulbasit-ogunrinu.github.io/Nigeria-Power-Reliability-Story/) · [source](dashboard/dashboard.html)). Every chart and number below is generated from real public data or published report tables; provenance is documented in [`data/raw/manifest.csv`](data/raw/manifest.csv).

## Project at a glance

- **Question:** how reliable is electricity in Nigeria, what does unreliable supply cost households and businesses, and how does the country compare with African peers?
- **Core finding:** Nigeria has a **connection problem and a reliability problem at the same time** — and the two do not move together. A grid connection is not the same as dependable service.
- **Coverage:** national and zonal household estimates (GHS-Panel Wave 5), nine-state household detail (NREDSS 2024), system-level power-sector metrics (NERC), firm surveys (World Bank Enterprise Surveys), and mini-grid infrastructure (REA Electrification Atlas).
- **Reproducibility:** one command (`python scripts/run_all.py`) regenerates every table, chart, the findings snapshot and the dashboard.
- **Dashboard:** a self-contained single-page KPI view at [`dashboard/dashboard.html`](dashboard/dashboard.html) — opens directly in a browser, with no server or internet connection needed.
- **Data ethics:** GHS-Panel Wave 5 microdata are login-gated and were **not** used; published appendix tables are used instead. No restricted microdata are stored in this repository.

**Contents:** [Problem](#problem-statement) · [Research questions](#research-questions) · [Headline findings](#headline-findings) · [Access](#1-access-and-grid-connection) · [Reliability](#2-reliability-outages-and-system-performance) · [Household costs](#3-household-spending-on-grid-electricity-and-generator-fuel) · [State profiles](#4-state-profiles-nine-different-failure-modes) · [Business](#5-business-impacts) · [Mini-grids](#6-mini-grid-infrastructure) · [African peers](#7-nigeria-compared-with-african-peers) · [Limits](#what-the-data-cannot-say) · [Policy](#policy-implications) · [Dashboard](#single-page-dashboard) · [Data sources](#data-sources-and-provenance) · [Reproducing](#reproducing-the-analysis)

## Problem statement

Unreliable electricity affects households and businesses through frequent outages, lost working hours, higher operating costs, and dependence on petrol/diesel generators, solar systems and batteries. The burden is not uniform: reliability and the cost of self-generation vary by location, income, business size and access to alternatives.

This project measures three distinct concepts that are often conflated:

| Concept | What it means | How it is measured here |
|---|---|---|
| **Access / connection** | Whether a household or firm is linked to an electricity source | WDI access, GHS access, NREDSS grid connection |
| **Reliability** | Whether supply is available when needed | GHS blackout frequency/duration, NREDSS supply incidence and hours, NERC system events |
| **Coping cost** | What households and firms pay to substitute for unreliable supply | NREDSS generator-fuel spending, Enterprise Survey outage losses |

## Research questions

1. How frequently do households and businesses experience electricity outages?
2. How many hours of electricity supply are lost across different states?
3. Which states experience the greatest electricity reliability challenges?
4. How much do households spend on petrol, diesel, generators and other alternative power sources?
5. What proportion of household or business energy expenditure goes towards self-generation?
6. How do reliability and backup-generation costs vary between urban and rural areas?
7. How does unreliable electricity affect business operations and productivity?
8. How does Nigeria compare with selected African countries?

The data do not answer every question equally well: state-level supply hours and a combined total household energy-expenditure measure are not published, so questions 2 and 5 are answered partially and with explicit caveats.

## Headline findings

- **Access remains low and sharply divided by location.** World Bank WDI puts national access at **62.5%** in 2024 — **85.5% urban vs 23.5% rural**. Nigeria trails Ghana (91.9%), South Africa (90.2%), Senegal (82.9%) and Kenya (77.0%), and is only modestly ahead of Uganda (55.3%) and Tanzania (52.4%).
- **Connected households still lose a large share of the week.** GHS-Panel Wave 5 (2023/24) records **6.7 blackouts in the previous 7 days**, a typical blackout of **12.0 hours**, and **67.2 blackout hours per week** — about **40% of the week**. Generator ownership is **18.1%** nationally (**29.2% urban, 13.1% rural**).
- **NREDSS 2024 shows the same split in its nine surveyed states.** Only **58.2%** of households are connected to the national grid (**87.3% urban, 34.3% rural**). Among connected households, **86.6%** had some supply in the last 30 days, but those with supply averaged only **6.61 hours per day**.
- **Reliability and coping costs vary widely by state.** Grid connection ranges from **23.1% (Sokoto)** to **79.7% (Ekiti)**. Supply incidence among connected households ranges from **66.6% (Ekiti)** to **95.7% (Plateau)**. Monthly generator-fuel spending among fuel purchasers ranges from **₦13,281 (Bauchi)** to **₦71,572 (Sokoto)**.
- **Fuel-dependent households carry a large private cost.** In the nine-state sample, fuel purchasers spent **₦44,752/month** on **61.2 litres** at a reported **₦763/litre** — fuel only, excluding generator purchase, maintenance and depreciation.
- **The system-level picture is mixed.** NERC reports generation rising only **1.0%** between 2023 and 2024 (36,710 → 37,094 GWh) while available capacity rose **6.8%**. Reported grid collapses rose from **3 to 9**. DisCo billing efficiency improved from **79.2% to 82.1%** and collection efficiency from **73.6% to 75.6%**.
- **Mini-grids remain small relative to the gap.** The REA Atlas contains **66 projects** across **27 states** (53 built, 13 under development), totalling about **3,016 kW**.
- **Businesses remain exposed.** The latest comparable World Bank Enterprise Survey indicator for Nigeria (**2014**) shows **77.6% of firms experiencing outages**, an average outage duration of **9.35 hours**, and **3.0% of sales lost** to outages. The vintage is old, so this is a historical benchmark, not a current estimate.

**Bottom line:** the policy problem is two-dimensional. Extending connections remains essential in low-access states and rural areas, but it is not sufficient — connected households still lose a large share of the week, and backup fuel is expensive. A credible strategy needs **connection targets and reliability targets, differentiated by state and settlement type**.

---

## 1. Access and grid connection

**World Bank WDI (2024).** National access is **62.5%**, with a **62-percentage-point urban–rural gap** (85.5% vs 23.5%).

**GHS-Panel Wave 5 (2023/24, published tables).** Electricity access is **53.6%** nationally: **82.2% urban** and **40.4% rural**. Access is highest in the South East (74.6%), South West (71.7%) and South South (65.7%), and lowest in the North East (29.5%), North West (32.1%) and North Central (46.8%).

![Household electricity access by geopolitical zone, GHS-Panel Wave 5 (2023/24)](outputs/figures/ghs_access_by_zone.png)

*Source: GHS-Panel Wave 5 Survey Report, Appendix Table 3.9. Report-defined access, national/zonal estimates.*

**NREDSS 2024 (nine states).** Grid connection is **58.2%** overall: **87.3% urban** and **34.3% rural**. This is **connection to the national grid**, not access to any electricity source, so it is not directly comparable with WDI or GHS access rates.

![Grid connection rate by state, NREDSS 2024](outputs/figures/nredss_grid_connection_by_state.png)

*Source: NBS NREDSS 2024, electricity tables. Nine surveyed states only.*

| NREDSS nine-state group | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % |
|---|---:|---:|---:|---:|---:|
| All households | 58.2 | 86.6 | 14.8 | 4.8 | 4.8 |
| Urban | 87.3 | 90.0 | 17.4 | 7.5 | 8.0 |
| Rural | 34.3 | 77.2 | 6.5 | 2.6 | 2.1 |

*Source: NBS NREDSS 2024, electricity tables. Grid connection is a share of all households; supply incidence and prepaid billing are calculated among connected households; solar access and fuel purchase are shares of all households.* Supply incidence is not a share of all households, so it can be high even where connection is low.

### The urban–rural divide

![NREDSS 2024 nine-state averages: urban vs rural](outputs/figures/nredss_urban_rural_service.png)

*Source: NBS NREDSS 2024. Urban households are far more likely to be connected, but the reliability gap among connected households is smaller than the connection gap.*

The access gap is large in every source: **53.0 percentage points** in NREDSS (87.3% vs 34.3%), **41.8 points** in GHS (82.2% vs 40.4%), and **62.0 points** in WDI (85.5% vs 23.5%). Among households that are connected, however, rural supply incidence is only **12.8 points** lower than urban (77.2% vs 90.0%), and rural blackout frequency and duration are similar or slightly worse. The dominant rural disadvantage is therefore **lack of connection**, with an additional reliability penalty for those who are connected.

---

## 2. Reliability: outages and system performance

### Household experience (GHS-Panel Wave 5, 2023/24)

Households with electricity report an average of **6.7 blackouts in the past seven days**, a typical blackout duration of **12.0 hours**, and **67.2 total blackout hours per week** — roughly **40% of the week** without supply. The count, typical duration and total are separately reported survey averages, so count × duration does not exactly equal the total.

![Household outage experience by zone, GHS-Panel Wave 5 (2023/24)](outputs/figures/ghs_blackouts_by_zone.png)

*Source: GHS-Panel Wave 5 Survey Report, Appendix Table 3.10. Averages among households reporting electricity.*

| GHS group | Blackouts in last 7 days | Typical outage hours | Total blackout hours/week |
|---|---:|---:|---:|
| Nigeria | 6.7 | 12.0 | 67.2 |
| Urban | 6.4 | 12.0 | 64.0 |
| Rural | 6.9 | 12.1 | 70.4 |
| North West | 9.1 | 8.7 | 61.9 |
| North Central | 7.1 | 10.5 | 69.6 |
| South West | 6.9 | 12.7 | 68.0 |
| North East | 6.7 | 7.9 | 50.4 |
| South East | 6.1 | 14.5 | 73.0 |
| South South | 4.7 | 14.6 | 69.5 |

### Supply incidence in the nine NREDSS states

Among connected households, **86.6%** had some grid supply in the last 30 days, averaging **6.61 hours per day** among those with supply. Supply incidence is highest in **Plateau (95.7%)** and **Sokoto (95.1%)**, and lowest in **Ekiti (66.6%)** and **Kano (75.9%)**. Because the denominator is connected households, a high value can coexist with low connection — Sokoto has the lowest connection rate but the second-highest supply incidence.

![Supply incidence among connected households, NREDSS 2024](outputs/figures/nredss_supply_incidence_by_state.png)

*Source: NBS NREDSS 2024. Denominator is connected households, not all households.*

### System-level performance (NERC, 2023–2024)

Average hourly generation was broadly flat, rising from **4,190.68 to 4,222.87 MWh/h** (+0.8%), while total generation rose **1.0%** to **37,093.70 GWh**. Available generation capacity rose **6.8%** to **4,853.69 MW**. Reported grid-collapse events rose from **3 in 2023 to 9 in 2024**, including **5 partial and 4 total** collapses. Collapses were concentrated in **Q4 2024 (5 events)**.

![Grid generation by period, NERC](outputs/figures/nerc_generation_by_period.png)

![Grid collapse events by period, NERC](outputs/figures/nerc_grid_collapses_by_period.png)

*Source: NERC Annual Reports 2023 and 2024, and Quarterly Reports 2024 Q1–Q4. System-level metrics, not household outage counts.*

| Period | Available capacity MW | Average hourly generation MWh/h | Total generation GWh | Grid collapses | Billing efficiency % | Collection efficiency % |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 4,544.1 | 4,190.7 | 36,710.4 | 3 | 79.2 | 73.6 |
| 2024 | 4,853.7 | 4,222.9 | 37,093.7 | 9 | 82.1 | 75.6 |
| 2024-Q1 | 4,249.1 | 4,069.6 | 8,887.9 | 2 | — | — |
| 2024-Q2 | 4,395.8 | 4,018.6 | 8,776.6 | 1 | — | — |
| 2024-Q3 | 5,100.9 | 4,280.2 | 9,450.8 | 1 | — | — |
| 2024-Q4 | 5,296.9 | 4,207.4 | 9,290.0 | 5 | — | — |

DisCo commercial efficiency improved even as physical stability worsened:

![DisCo billing and collection efficiency, NERC annual](outputs/figures/nerc_efficiency_annual.png)

*Source: NERC Annual Reports 2023 and 2024. Annual efficiency indicators; quarterly reports do not repeat the same annual series.*

The NREDSS and GHS measures point in the same direction: **connection does not guarantee dependable supply**. The NERC data add a system-level caution: generation barely moved while reported collapse events tripled, and commercial efficiency improved as physical stability worsened. These are different dimensions of performance and should not be collapsed into a single "reliability" score.

---

## 3. Household spending on grid electricity and generator fuel

NREDSS reports spending separately for grid electricity and generator fuel. The denominators differ: grid spending is the average amount recharged/paid in the last 30 days among connected households that paid, while fuel spending is the average among the **4.8%** of households that purchased diesel/petrol in the last 30 days.

![Average monthly electricity spending, NREDSS 2024](outputs/figures/nredss_urban_rural_spend.png)

*Source: NBS NREDSS 2024. Grid and generator-fuel spending have different denominators; the comparison is indicative, not a like-for-like total.*

| NREDSS nine-state group | Grid spend ₦/month | Generator fuel spend ₦/month | Fuel litres/month | Fuel ₦/litre |
|---|---:|---:|---:|---:|
| All households | 4,156 | 44,752 | 61.2 | 763 |
| Urban | 4,582 | 45,683 | 62.9 | 757 |
| Rural | 2,918 | 41,858 | 55.7 | 785 |

*Source: NBS NREDSS 2024, electricity and captive-generator tables. Fuel spending excludes generator purchase, maintenance and depreciation. All values are nominal 2024 NGN. Litres, price and spending are separately reported averages, so litres × price does not reproduce spending exactly.*

Fuel spending among purchasers is an **order of magnitude larger** than average grid spending, but the comparison is **indicative only** because the groups differ. It nonetheless shows how heavily fuel-dependent households are exposed to price and supply shocks.

![Average monthly generator-fuel expenditure by state, NREDSS 2024](outputs/figures/nredss_generator_fuel_cost_by_state.png)

![Average monthly grid electricity expenditure by state, NREDSS 2024](outputs/figures/nredss_grid_spend_by_state.png)

![Reported diesel/petrol price per litre, NREDSS 2024](outputs/figures/nredss_fuel_price_by_state.png)

*Source: NBS NREDSS 2024. Fuel spending is among households that purchased fuel; grid spending is among connected households that paid.*

Key cost patterns:

- **No single "worst" state.** Sokoto combines very low connection (23.1%) with very high fuel spending among the few households that buy fuel (₦71,572) and high fuel volumes (96.3 litres/month). Ekiti has high connection (79.7%) but the lowest supply incidence (66.6%) and high solar access (18.0%). Plateau has high supply incidence (95.7%) and the highest prepaid share (30.9%) but very low solar access (1.2%).
- **Fuel prices are high and spatially variable.** Reported prices range from **₦677/litre in Oyo** to **₦824/litre in Enugu**. Fuel volumes among purchasers range from **17.3 litres/month in Bauchi** to **96.3 litres/month in Sokoto**.
- **Urban and rural fuel spending is surprisingly close.** Among fuel purchasers, urban households spend **₦45,683/month** and rural households **₦41,858/month**. Given lower rural incomes (not measured here), the relative burden is likely higher in rural areas.
- **Solar is a minor but uneven alternative.** National solar access is **4.8%**, but reaches **18.0% in Ekiti** and **11.6% in Oyo**, while Bauchi reports **0.0%**.

---

## 4. State profiles: nine different failure modes

The nine NREDSS states do not share a single problem. The full state table:

| State | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % | Generator fuel ₦/month | Grid spend ₦/month | Fuel ₦/litre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ekiti | 79.7 | 66.6 | 4.3 | 18.0 | 4.7 | 50,952 | 3,104 | 740 |
| Oyo | 77.3 | 94.5 | 27.6 | 11.6 | 5.3 | 55,932 | 3,284 | 677 |
| Enugu | 72.2 | 85.8 | 14.0 | 1.8 | 8.1 | 44,364 | 7,319 | 824 |
| Akwa Ibom | 69.4 | 90.0 | 4.9 | 2.4 | 16.1 | 36,014 | 4,489 | 812 |
| Kwara | 65.7 | 90.0 | 17.7 | 4.6 | 6.5 | 44,745 | 3,655 | 692 |
| Kano | 58.9 | 75.9 | 6.3 | 3.8 | 1.6 | 61,364 | 3,039 | 694 |
| Plateau | 35.4 | 95.7 | 30.9 | 1.2 | 1.4 | 48,422 | 6,154 | 801 |
| Bauchi | 31.6 | 92.8 | 2.1 | 0.0 | 0.7 | 13,281 | 2,648 | 738 |
| Sokoto | 23.1 | 95.1 | 2.7 | 0.5 | 0.4 | 71,572 | 4,725 | 744 |

*Source: NBS NREDSS 2024, pp. 52–60. State-level average supply hours and generator ownership are not reported and are not imputed.*

Interpretation by state:

- **Low connection, high fuel dependence — Sokoto:** 23.1% connected; ₦71,572/month fuel spending among purchasers; 96.3 litres/month.
- **High connection, weak supply incidence — Ekiti:** 79.7% connected; 66.6% supply incidence; 18.0% solar access.
- **High supply incidence, high prepaid, low solar — Plateau:** 95.7% supply incidence; 30.9% prepaid; 1.2% solar.
- **High grid spending and high fuel prices — Enugu:** ₦7,319/month grid spending; ₦824/litre.
- **Highest fuel-purchase incidence — Akwa Ibom:** 16.1% of households bought generator fuel.

A uniform national policy would miss these differences. Connection subsidies matter most in **Sokoto, Bauchi and Plateau**; reliability and metering interventions matter in **Ekiti and Kano**; affordability and clean-alternative support matter where fuel spending is high.

### Supporting state charts

![Households on prepaid billing by state, NREDSS 2024](outputs/figures/nredss_prepaid_billing_by_state.png)

![Households with solar access by state, NREDSS 2024](outputs/figures/nredss_solar_access_by_state.png)

![Households that purchased generator fuel by state, NREDSS 2024](outputs/figures/nredss_generator_fuel_purchased_by_state.png)

*Source: NBS NREDSS 2024. Prepaid billing is among connected households; solar access and fuel purchase are shares of all households.*

---

## 5. Business impacts

The latest comparable World Bank Enterprise Survey indicators for Nigeria are from **2014**:

- **77.6%** of firms experienced electrical outages.
- The average duration of a typical outage was **9.35 hours**.
- Firms reported losing **3.0% of annual sales** to electrical outages.

![Firms experiencing electrical outages, selected African countries](outputs/figures/africa_firms_experiencing_outages.png)

*Source: World Bank Enterprise Surveys API extract. Survey years differ by country — see the benchmark table in §7.*

These are historical benchmark values, not a current estimate. Outage exposure is high across most peers, but survey years differ substantially (Nigeria 2014; Ghana 2023; Senegal 2024), so the comparison is directional rather than a same-year ranking.

---

## 6. Mini-grid infrastructure

The REA Nigeria Electrification Atlas contains **66 mini-grid projects** across **27 states**:

- **53** built/operational and **13** under development.
- **3,016 kW** total reported installed capacity (about 3.0 MW).
- **19,472** reported connections across the **35** projects that report a connection count; the remaining projects do not report connections.
- The largest state capacity totals are **Plateau (459 kW)**, **Niger (283 kW)** and **Ogun (200 kW)**.

![REA mini-grid projects (size = capacity)](outputs/figures/mini_grids_map.png)

![Mini-grid capacity by state, REA Atlas](outputs/figures/minigrids_capacity_by_state.png)

*Source: REA Nigeria Electrification Atlas, GeoServer layer `se4allWS:minigrids`. State assigned by point-in-polygon against the atlas state boundaries.*

Mini-grids are concentrated in specific communities and are small relative to the national access and reliability gap. Some connection counts are implausible relative to installed capacity (for example, several thousand reported connections on a 20 kW system), so the records should be treated as **project metadata**, not verified service statistics.

---

## 7. Nigeria compared with African peers

| Country | Access % (2024) | Urban % | Rural % | Firms w/ outages % (survey year) | Avg outage duration hrs | Sales lost % |
|---|---:|---:|---:|---:|---:|---:|
| Nigeria | 62.5 | 85.5 | 23.5 | 77.6 (2014) | 9.35 | 3.0 |
| Ghana | 91.9 | 98.6 | 82.6 | 73.8 (2023) | 28.32 | 0.0 |
| Kenya | 77.0 | 98.1 | 67.1 | 82.8 (2018) | 78.88 | 1.0 |
| South Africa | 90.2 | 92.4 | 86.3 | 92.0 (2020) | 11.90 | 0.0 |
| Senegal | 82.9 | 95.7 | 67.1 | 55.0 (2024) | 10.59 | 0.0 |
| Uganda | 55.3 | 78.3 | 44.8 | 81.5 (2013) | 18.10 | 1.0 |
| Tanzania | 52.4 | 85.2 | 33.7 | 34.1 (2023) | 20.25 | 0.0 |

*Source: World Bank WDI and Enterprise Surveys API extracts. Access is the latest available year (2024); Enterprise Survey years differ by country.*

![Electricity access, Nigeria vs selected African countries](outputs/figures/africa_electricity_access.png)

![Electricity access trend, 2000–2024](outputs/figures/africa_access_trend_2000_2024.png)

*Source: World Bank WDI. Access is the latest available year per country; the trend uses annual WDI values.*

Nigeria's access rate is below most peers and its rural access rate (23.5%) is the lowest in the group. Business outage incidence is high but not exceptional; the more striking contrast is the combination of **low access and high household outage burden**.

---

## What the data cannot say

- **State-level supply hours for all nine NREDSS states** are not published; only the nine-state aggregate (6.61 hours/day) is available. State hours are left blank, not imputed.
- **A combined total household energy-expenditure measure** and a **self-generation expenditure share** are not computed: NREDSS grid and generator-fuel spending have different denominators.
- **Income-related affordability or incidence** cannot be quantified — no income or consumption data are used.
- **Causal effects** of outages on welfare or productivity are not identified; the analysis is descriptive.
- **NREDSS results cannot be generalised** to all 36 states and the FCT.
- **REA project records are not verified service statistics.**
- **GHS access (53.6%, 2023/24) and WDI access (62.5%, 2024) use different definitions** and are reported side by side, never averaged.
- **NERC metrics are system-level** and do not measure household hours of supply.

## Policy implications

1. **Measure reliability, not just connections.** Publish state- and feeder-level supply hours, outage frequency and outage duration alongside connection rates. A connection target without a reliability target will overstate progress.
2. **Differentiate by state.** Prioritise connection expansion in low-access states (Sokoto, Bauchi, Plateau) and rural areas, while treating weak supply incidence and metering in high-connection states (Ekiti, Kano) as a separate reliability agenda.
3. **Address the private cost of backup power.** Fuel spending is large and volatile. Support cleaner and cheaper alternatives (solar, mini-grids, storage) where grid reliability is weak, with affordability safeguards and transparent targeting.
4. **Stabilise the grid.** The rise in reported collapse events between 2023 and 2024 deserves attention alongside commercial performance. Maintenance, grid discipline and investment in system stability should be tracked as reliability indicators.
5. **Protect business continuity.** Feeder prioritisation, faster fault response and maintenance for commercial clusters can reduce outage-related sales losses, especially for firms without backup capacity.
6. **Improve data practice.** Align survey reference periods, publish machine-readable state tables, update Enterprise Survey evidence for Nigeria, and verify mini-grid connection counts.

---

## Single-page dashboard

**Live:** <https://abdulbasit-ogunrinu.github.io/Nigeria-Power-Reliability-Story/>

[`dashboard/dashboard.html`](dashboard/dashboard.html) is a self-contained KPI snapshot for quick reading. It has **24 headline KPIs** in six groups — access and connection, reliability, household cost, power system, mini-grid infrastructure and business exposure — plus an urban–rural access comparison and a nine-state snapshot table.

- **No setup:** open the file directly in any browser. There is no server, build step, CDN or internet dependency, so it also prints cleanly to a single page/PDF. The Montserrat typeface is embedded, and a local fallback stack is used if it cannot load.
- **Reproducible:** it is generated by `scripts/build_dashboard.py` from the cleaned CSVs, so it cannot drift from the analysis.
- **Scoped to essentials:** each card carries its own source line and reference period, and the page ends with the key caveats (NREDSS nine-state coverage, differing access definitions, NERC system-level metrics, 2014 Enterprise Survey vintage).

Regenerate it with the rest of the pipeline:

```bash
python scripts/run_all.py
```

---

## Data sources and provenance

| Source | Unit / geography | Reference year | What it measures here | Status |
|---|---|---|---|---|
| **World Bank WDI** | Population / country | 2024 (latest) | Electricity access, urban/rural split, Africa comparison | Real public API data |
| **World Bank Enterprise Surveys** | Firm / country | Latest available per country (Nigeria 2014) | Outage incidence, typical duration, sales lost | Real public API data; survey years differ |
| **NBS NREDSS 2024** | Household / 9 states | 2024 | Grid connection, supply incidence, supply hours, billing, solar, generator-fuel purchase and spending | Real public report; nine states only |
| **NBS GHS-Panel Wave 5** | Household / national, zones, urban–rural | 2023/24 | Electricity access, blackouts, outage duration, generator ownership | Published report tables; microdata login-gated |
| **NERC annual and quarterly reports** | Power system / national | 2023, 2024, 2024 Q1–Q4 | Available capacity, generation, grid collapses, billing/collection efficiency | Real public reports; system-level |
| **REA Nigeria Electrification Atlas** | Project / 27 states | Atlas snapshot | Mini-grid location, capacity, connections, status | Real public GeoServer/WFS data; infrastructure records |

- **Manifest (per-file URLs, dates, status):** [`data/raw/manifest.csv`](data/raw/manifest.csv)
- **Provenance and data-status note:** [`data/raw/DATA_PROVENANCE.md`](data/raw/DATA_PROVENANCE.md)
- **Expected raw-file schemas:** [`data/raw/README.md`](data/raw/README.md)
- **Definitions and limitations:** [`reports/methodology_notes.md`](reports/methodology_notes.md)

Primary links:

- GHS-Panel Wave 5: <https://microdata.nigerianstat.gov.ng/index.php/catalog/82> (microdata login-gated; survey report PDFs public)
- NREDSS 2024: <https://nigerianstat.gov.ng/elibrary/read/1241577>
- NERC reports: <https://nerc.gov.ng/>
- Enterprise Surveys: <https://www.enterprisesurveys.org/>
- REA Electrification Atlas: <https://nigeriase4all.gov.ng/> (GeoServer layer `se4allWS:minigrids`)

**GHS microdata note:** the household microdata are login-gated at the World Bank/NBS microdata catalog. No account or credentials were available for this project, so the analysis uses the **published appendix tables** in the Wave 5 survey report. The pipeline still supports a household extract (`data/raw/ghs_household_extract.csv`) if access is granted later.

---

## Repository structure

```
.
├── data/
│   ├── raw/                  # Source PDFs, API extracts and derived raw tables (not committed)
│   │   ├── nerc/             # NERC annual/quarterly report PDFs
│   │   └── proxy/            # Archived, superseded placeholders (not read by pipeline)
│   └── processed/            # Cleaned, analysis-ready datasets
├── dashboard/
│   ├── dashboard.html        # Self-contained single-page KPI dashboard (generated)
│   └── fonts/                # Embedded Montserrat subsets (SIL Open Font License)
├── notebooks/                # Exploratory analysis notebooks (placeholder)
├── scripts/                  # Reproducible pipeline scripts
│   ├── config.py             # Paths, constants, comparison countries
│   ├── prepare_nredss.py     # Clean/reshape NREDSS extracts
│   ├── prepare_ghs.py        # Clean GHS summary tables (optional household extract)
│   ├── prepare_enterprise.py # Clean Enterprise Survey extracts
│   ├── prepare_nerc.py       # Clean NERC system metrics (tidy + wide)
│   ├── prepare_minigrids.py  # Clean REA mini-grid projects and state summary
│   ├── analyze_reliability.py
│   ├── analyze_costs.py
│   ├── compare_africa.py
│   ├── make_figures.py
│   ├── build_report_snapshot.py
│   ├── build_dashboard.py    # Build dashboard/dashboard.html from processed CSVs
│   └── run_all.py            # Run the full pipeline in order
├── outputs/
│   └── figures/              # Exported charts and maps
├── reports/
│   ├── research_report.md    # Full research report
│   ├── findings_snapshot.md  # Auto-generated findings summary
│   └── methodology_notes.md  # Assumptions, definitions, limitations
├── requirements.txt
├── LICENSE                   # MIT licence for code
├── LICENSE-CONTENT.md        # CC BY 4.0 licence for text, charts and reports
└── README.md
```

## Reproducing the analysis

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Raw inputs are **not committed** (see the data note below). Download the source files listed in [`data/raw/README.md`](data/raw/README.md) and [`data/raw/manifest.csv`](data/raw/manifest.csv) into `data/raw/` before running the pipeline. The scripts validate each input's schema and stop with a clear message if a file is missing.

Run the full pipeline from the project root:

```bash
python scripts/run_all.py
```

Steps run in order:

```text
prepare_nredss.py → prepare_ghs.py → prepare_enterprise.py → prepare_nerc.py
→ prepare_minigrids.py → analyze_reliability.py → analyze_costs.py
→ compare_africa.py → make_figures.py → build_report_snapshot.py
→ build_dashboard.py
```

Key processed outputs:

- `data/processed/nredss_state_summary_clean.csv`
- `data/processed/ghs_electricity_summary_clean.csv`
- `data/processed/reliability_summary.csv`
- `data/processed/cost_burden_summary.csv`
- `data/processed/nerc_generation_wide.csv`
- `data/processed/mini_grids_clean.csv`
- `data/processed/minigrids_state_summary.csv`
- `data/processed/africa_benchmark_summary.csv`

Generated reporting outputs:

- `outputs/figures/` — all charts and the mini-grid map
- `reports/findings_snapshot.md` — automatically generated findings summary
- `reports/research_report.md` — full report with discussion and recommendations
- `dashboard/dashboard.html` — self-contained single-page KPI dashboard (open directly in a browser)

## License and data note

**Code** is released under the [MIT License](LICENSE). **Written analysis, charts and reports** are released under [CC BY 4.0](LICENSE-CONTENT.md). Source datasets remain subject to their original publishers' terms (World Bank, NBS, NERC, REA). **Do not commit restricted microdata to version control.** Raw data are excluded because source terms may restrict redistribution. GHS-Panel Wave 5 microdata were not used; only published report tables are included. The bundled Montserrat font is distributed under the SIL Open Font License; see `dashboard/fonts/OFL.txt`.
