# Nigeria's Power Reliability Story — Research Report

> **Status:** Final analysis for steps 1–4 (data acquisition, pipeline, findings, discussion). Dashboard and repository packaging are deferred. All quantitative inputs below are real public data or published report tables; see `data/raw/DATA_PROVENANCE.md` and `data/raw/manifest.csv` for provenance.

## Executive summary

Nigeria's electricity problem is not only a connection problem. It is a connection problem **and** a reliability problem, and the two do not move together.

- **Access remains low and sharply divided by location.** World Bank WDI puts national access at **62.5%** in 2024: **85.5% urban** versus **23.5% rural**. Nigeria trails Ghana (91.9%), South Africa (90.2%), Senegal (82.9%) and Kenya (77.0%), and is only modestly ahead of Uganda (55.3%) and Tanzania (52.4%).
- **Connected households still face frequent, long outages.** The GHS-Panel Wave 5 report (2023/24) records an average of **6.7 blackouts in the previous seven days**, a typical blackout of **12.0 hours**, and **67.2 blackout hours per week** — equivalent to about **40% of the week**. Generator ownership is **18.1%** nationally (**29.2% urban**, **13.1% rural**).
- **NREDSS 2024 shows the same access–reliability split in its nine surveyed states.** Only **58.2%** of households are connected to the national grid (**87.3% urban**, **34.3% rural**). Among connected households, **86.6%** had some supply in the last 30 days, but connected households with supply averaged only **6.61 hours per day**.
- **Reliability and coping costs vary widely across the nine NREDSS states.** Grid connection ranges from **23.1% (Sokoto)** to **79.7% (Ekiti)**. Supply incidence among connected households ranges from **66.6% (Ekiti)** to **95.7% (Plateau)**. Reported monthly generator-fuel spending among fuel purchasers ranges from **₦13,281 (Bauchi)** to **₦71,572 (Sokoto)**.
- **Households that buy generator fuel carry a large private cost.** Nationally in the nine-state sample, fuel purchasers spent an average of **₦44,752 per month** on **61.2 litres** at a reported **₦763 per litre**. This is fuel only; it excludes generator purchase, maintenance and depreciation.
- **The system-level picture is mixed.** NERC reports generation rising only about **1.0%** between 2023 and 2024 (36,710 to 37,094 GWh) while available capacity rose **6.8%**. Reported grid-collapse events rose from **3 to 9**. DisCo billing efficiency improved from **79.2% to 82.1%** and collection efficiency from **73.6% to 75.6%**.
- **Mini-grids remain small relative to the gap.** The REA Atlas contains **66 projects** across **27 states** (53 built, 13 under development), totalling about **3,016 kW**. They are a targeted complement for unserved and weak-grid communities, not a system-wide substitute for grid reliability.
- **Businesses remain exposed.** The latest comparable World Bank Enterprise Survey indicator for Nigeria (2014) shows **77.6% of firms experiencing outages**, an average outage duration of **9.35 hours**, and **3.0% of sales lost** to outages. The vintage is old, so this is a historical benchmark, not a current estimate.

**Bottom line:** the policy problem is two-dimensional. Extending connections remains essential in low-access states and rural areas, but it is not sufficient: connected households still lose a large share of the week, and the private cost of backup fuel is substantial. A credible strategy needs connection targets **and** reliability targets, differentiated by state and settlement type.

## 1. Problem and context

Unreliable electricity imposes direct and indirect costs on Nigerian households and businesses. Outages disrupt daily life, production and service delivery, while self-generation shifts energy costs onto private budgets. A household can be "connected" and still receive only a few hours of supply per day; a business can own a generator and still lose sales when fuel is expensive or unavailable.

This report separates three concepts that are often conflated:

- **Access/connection:** whether a household or business is linked to an electricity source.
- **Reliability:** whether supply is available when needed — frequency, duration and predictability of outages.
- **Coping cost:** what households and businesses pay to substitute for unreliable grid supply.

The analysis combines household surveys (NREDSS 2024 and GHS-Panel Wave 5), power-sector reports (NERC), business surveys (World Bank Enterprise Surveys), and infrastructure records (REA Electrification Atlas).

## 2. Research questions

1. How frequently do households and businesses experience electricity outages?
2. How many hours of electricity supply are lost across different states?
3. Which states experience the greatest electricity reliability challenges?
4. How much do households spend on petrol, diesel, generators and other alternative power sources?
5. What proportion of household or business energy expenditure goes towards self-generation?
6. How do reliability and backup-generation costs vary between urban and rural areas?
7. How does unreliable electricity affect business operations and productivity?
8. How does Nigeria compare with selected African countries?

The data do not answer every question equally well. In particular, **state-level supply hours are not published** by NREDSS, and a **combined total household electricity-plus-fuel expenditure measure is not available in the tables used here**, so questions 2 and 5 can only be answered partially and with explicit caveats.

## 3. Data and methods

### 3.1 Data sources

| Source | Unit / geography | Reference year | What it measures in this report | Status |
|---|---|---|---|---|
| World Bank WDI | Population / country | 2024 (latest) | Electricity access, urban/rural split, Africa comparison | Real public API data |
| World Bank Enterprise Surveys | Firm / country | Latest available per country (Nigeria 2014) | Outage incidence, typical duration, sales lost | Real public API data; survey years differ |
| NBS NREDSS 2024 | Household / 9 states | 2024 | Grid connection, supply incidence, supply hours, billing, solar, generator-fuel purchase and spending | Real public report; 9 states only |
| NBS GHS-Panel Wave 5 | Household / national, zones, urban-rural | 2023/24 | Electricity access, blackouts, outage duration, generator ownership | Published report tables; microdata login-gated |
| NERC annual and quarterly reports | Power system / national | 2023, 2024, 2024 Q1–Q4 | Available capacity, generation, grid collapses, billing/collection efficiency | Real public reports; system-level |
| REA Nigeria Electrification Atlas | Project / 27 states | Atlas snapshot | Mini-grid location, capacity, connections, status | Real public GeoServer/WFS data; infrastructure records |

### 3.2 Methods

- Descriptive statistics and state/urban-rural comparisons.
- Separate reporting of **connection**, **supply incidence** and **supply hours** rather than treating them as one access measure.
- Cost analysis restricted to **reported generator-fuel spending** among households that purchased fuel. Fuel is not the full cost of self-generation.
- Cross-country benchmarking with each country's latest available indicator year displayed; no same-year ranking is implied.
- No weighting or imputation for NREDSS or the GHS published tables. State-level NREDSS estimates are treated as survey estimates for the nine covered states, not national estimates.

### 3.3 Key limitations

- **NREDSS covers nine states only** (Akwa Ibom, Bauchi, Ekiti, Enugu, Kano, Kwara, Oyo, Plateau, Sokoto). It cannot be extrapolated to all 36 states and the FCT.
- **NREDSS does not report state-level supply hours**, generator ownership, or a combined total household energy-expenditure measure. Separate annual expenditure tables exist in the report but are not used here; those fields are left blank rather than imputed.
- **GHS-Panel Wave 5 microdata are login-gated.** This analysis uses the report's national, zonal and urban/rural appendix tables, so no state-level GHS estimates are produced.
- **GHS access (53.6%) and WDI access (62.5%) use different definitions and reference periods.** They are reported side by side, not averaged or substituted.
- **NERC metrics are system-level.** Generation and collapse counts do not measure household hours of supply.
- **Enterprise Survey data for Nigeria are from 2014** and peer survey years differ.
- **REA records describe infrastructure**, not verified service or household reliability; connection counts are incomplete.
- **All NGN values are nominal 2024 values.** No income or consumption data are available here, so affordability cannot be assessed directly.
- The analysis is descriptive. It does not identify causal effects of outages on household welfare or firm productivity.

## 4. Findings

### 4.1 Access and grid connection

**World Bank WDI (2024).** National access is **62.5%**, with a **62-percentage-point urban-rural gap** (85.5% versus 23.5%). The comparison with peers is shown in section 4.6.

**GHS-Panel Wave 5 (2023/24, published tables).** The report-defined electricity access rate is **53.6%** nationally: **82.2% urban** and **40.4% rural**. Access is highest in the South East (74.6%), South West (71.7%) and South South (65.7%), and lowest in the North East (29.5%), North West (32.1%) and North Central (46.8%).

**NREDSS 2024 (nine states).** Grid connection is **58.2%** overall: **87.3% urban** and **34.3% rural**. This is connection to the national grid, not access to any electricity source, so it is not directly comparable with WDI or GHS access rates. State connection rates range from **23.1% in Sokoto** to **79.7% in Ekiti** — a 3.5-fold difference.

![Grid connection by state, NREDSS 2024](../outputs/figures/nredss_grid_connection_by_state.png)

| NREDSS 9-state group | Grid connection % | Supply in last 30 days % | Prepaid billing % | Solar access % | Bought generator fuel % |
|---|---:|---:|---:|---:|---:|
| All households | 58.2 | 86.6 | 14.8 | 4.8 | 4.8 |
| Urban | 87.3 | 90.0 | 17.4 | 7.5 | 8.0 |
| Rural | 34.3 | 77.2 | 6.5 | 2.6 | 2.1 |

*Source: NBS NREDSS 2024, electricity tables (pp. 52–55, 59). Grid connection is a share of all households; supply incidence and prepaid billing are calculated among connected households; solar access and fuel purchase are shares of all households.*

### 4.2 Reliability and outage experience

**GHS-Panel Wave 5 (2023/24).** Households with electricity report an average of **6.7 blackouts in the past seven days**, a typical blackout duration of **12.0 hours**, and **67.2 total blackout hours per week**. That is roughly **40% of the week** without supply. The count, typical duration and total are separately reported survey averages, so count × duration does not exactly equal the total. Urban and rural outage experience is similar in frequency (6.4 versus 6.9 blackouts) and duration (12.0 versus 12.1 hours); rural households report slightly more total blackout hours (70.4 versus 64.0).

![GHS blackouts by zone](../outputs/figures/ghs_blackouts_by_zone.png)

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

*Source: GHS-Panel Wave 5 Survey Report, Appendix Table 3.10.*

**NREDSS 2024 (nine states).** Among connected households, **86.6%** had some grid supply in the last 30 days, averaging **6.61 hours per day** among those with supply. Supply incidence is highest in **Plateau (95.7%)** and **Sokoto (95.1%)**, and lowest in **Ekiti (66.6%)** and **Kano (75.9%)**. Because the denominator is connected households, a high value can coexist with low connection: Sokoto has the lowest connection rate but the second-highest supply incidence.

![Supply incidence among connected households](../outputs/figures/nredss_supply_incidence_by_state.png)

**NERC system-level indicators (2023–2024).** Average hourly generation was broadly flat, rising from **4,190.68 to 4,222.87 MWh/h** (+0.8%), while total generation rose **1.0%** to **37,093.70 GWh**. Available generation capacity rose **6.8%** to **4,853.69 MW**. Reported grid-collapse events rose from **3** in 2023 to **9** in 2024, including **5 partial and 4 total** collapses. Collapses were concentrated in Q4 2024 (5 events).

![NERC grid collapses by period](../outputs/figures/nerc_grid_collapses_by_period.png)

| Period | Available capacity MW | Average hourly generation MWh/h | Total generation GWh | Grid collapses | Billing efficiency % | Collection efficiency % |
|---|---:|---:|---:|---:|---:|---:|
| 2023 | 4,544.1 | 4,190.7 | 36,710.4 | 3 | 79.2 | 73.6 |
| 2024 | 4,853.7 | 4,222.9 | 37,093.7 | 9 | 82.1 | 75.6 |

*Source: NERC Annual Reports 2023 and 2024. Collapse counts combine partial and total events. These are system-level metrics, not household outage counts.*

The NREDSS and GHS measures point in the same direction: connection does not guarantee dependable supply. The NERC data add a system-level caution: generation barely moved while reported collapse events tripled, and commercial efficiency improved even as physical stability worsened. These are different dimensions of performance and should not be collapsed into a single "reliability" score.

### 4.3 Household spending on grid electricity and generator fuel

NREDSS reports spending separately for grid electricity and generator fuel. The denominators differ: grid spending is the average amount recharged/paid in the last 30 days among connected households that paid, while fuel spending is the average among the 4.8% of households that purchased diesel/petrol in the last 30 days.

| NREDSS 9-state group | Grid spend ₦/month | Generator fuel spend ₦/month | Fuel litres/month | Fuel ₦/litre |
|---|---:|---:|---:|---:|
| All households | 4,156 | 44,752 | 61.2 | 763 |
| Urban | 4,582 | 45,683 | 62.9 | 757 |
| Rural | 2,918 | 41,858 | 55.7 | 785 |

*Source: NBS NREDSS 2024, electricity and captive-generator tables (pp. 53, 59). Fuel spending excludes generator purchase, maintenance and depreciation. Grid and fuel spending have different denominators.*

Fuel spending among purchasers is an order of magnitude larger than average grid spending, but the comparison is **indicative only** because the groups differ. It nonetheless shows how heavily fuel-dependent households are exposed to price and supply shocks.

State-level spending and fuel prices vary widely:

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

*Source: NBS NREDSS 2024, pp. 52–55, 59. All values are nominal 2024 NGN. State-level supply hours and generator ownership are not reported.*

Key patterns:

- **No single "worst" state.** Sokoto combines very low connection (23.1%) with very high fuel spending among the few households that buy fuel (₦71,572) and high fuel volumes (96.3 litres/month). Ekiti has high connection (79.7%) but the lowest supply incidence (66.6%) and high solar access (18.0%). Plateau has high supply incidence (95.7%) and the highest prepaid share (30.9%) but very low solar access (1.2%).
- **Prepaid metering is uneven.** National prepaid billing is 14.8%, but state levels range from 2.1% in Bauchi to 30.9% in Plateau. Prepaid status affects how households experience billing and cash-flow, not whether supply is reliable.
- **Fuel prices are high and spatially variable.** Reported prices range from ₦677/litre in Oyo to ₦824/litre in Enugu. Fuel volumes among purchasers range from 17.3 litres/month in Bauchi to 96.3 litres/month in Sokoto.
- **Urban and rural fuel spending is surprisingly close.** Among fuel purchasers, urban households spend ₦45,683/month and rural households ₦41,858/month. Given lower rural incomes (not measured here), the relative burden is likely higher in rural areas.
- **Solar is a minor but uneven alternative.** National solar access is 4.8%, but reaches 18.0% in Ekiti and 11.6% in Oyo, while Bauchi reports 0.0%.

![Generator fuel spending by state](../outputs/figures/nredss_generator_fuel_cost_by_state.png)

### 4.4 Business impacts

The latest comparable World Bank Enterprise Survey indicators for Nigeria are from **2014**:

- **77.6%** of firms experienced electrical outages.
- The average duration of a typical outage was **9.35 hours**.
- Firms reported losing **3.0% of annual sales** to electrical outages.

These are historical benchmark values, not a current estimate. The cross-country table in section 4.6 shows that outage exposure is high across most peers, but survey years differ substantially (Nigeria 2014; Ghana 2023; Senegal 2024).

### 4.5 Mini-grid infrastructure

The REA Nigeria Electrification Atlas contains **66 mini-grid projects** across **27 states**:

- **53** built/operational and **13** under development.
- **3,016 kW** total reported installed capacity (about 3.0 MW).
- **19,472** reported connections across the 35 projects that report a connection count; the remaining projects do not report connections.
- The largest state capacity totals are **Plateau (459 kW)**, **Niger (283 kW)** and **Ogun (200 kW)**.

![REA mini-grid projects](../outputs/figures/mini_grids_map.png)

Mini-grids are concentrated in specific communities and are small relative to the national access and reliability gap. Some connection counts are implausible relative to installed capacity (for example, several thousand connections on a 20 kW system), so the records should be treated as project metadata rather than verified service statistics.

### 4.6 Nigeria compared with African peers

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

Nigeria's access rate is below most peers and its rural access rate (23.5%) is the lowest in the group. Business outage incidence is high but not exceptional; the more striking contrast is the combination of low access and high household outage burden. Cross-country survey years are not identical, so the business comparison is directional rather than a same-year ranking.

![Electricity access vs African peers](../outputs/figures/africa_electricity_access.png)

## 5. Discussion

### 5.1 Access is not reliability

The most important finding is conceptual as well as empirical: a connection is not a service. NREDSS reports 58.2% grid connection in its nine states, but connected households with supply average only 6.61 hours per day. GHS reports 6.7 blackouts and 67.2 blackout hours per week. A policy that counts connections without measuring supply hours will overstate progress.

### 5.2 The urban-rural gap is primarily an extension gap, with a reliability penalty on top

The access gap is large in every source: 53.0 percentage points in NREDSS (87.3% urban versus 34.3% rural), 41.8 points in GHS (82.2% versus 40.4%), and 62.0 points in WDI (85.5% versus 23.5%). Among households that are connected, however, rural supply incidence is only 12.8 points lower than urban (77.2% versus 90.0%), and rural blackout frequency and duration are similar or slightly worse. The dominant rural disadvantage is therefore **lack of connection**, with an additional reliability penalty for those who are connected.

### 5.3 State heterogeneity requires differentiated policy

The nine NREDSS states do not share a single failure mode:

- **Low connection, high fuel dependence:** Sokoto (23.1% connected; ₦71,572/month fuel spending among purchasers; 96.3 litres/month).
- **High connection, weak supply incidence:** Ekiti (79.7% connected; 66.6% supply incidence; 18.0% solar access).
- **High supply incidence but low solar and high prepaid:** Plateau (95.7% supply incidence; 30.9% prepaid; 1.2% solar).
- **High grid spending and high fuel prices:** Enugu (₦7,319/month grid spending; ₦824/litre).
- **High fuel purchase incidence:** Akwa Ibom (16.1% of households bought generator fuel).

A uniform national policy would miss these differences. Connection subsidies matter most in Sokoto, Bauchi and Plateau; reliability and metering interventions matter in Ekiti and Kano; affordability and clean-alternative support matter where fuel spending is high.

### 5.4 Coping costs are large and likely regressive

Generator fuel is a recurring private cost. Among the 4.8% of households that purchased fuel, average spending was ₦44,752/month, with 61.2 litres purchased at ₦763/litre. This excludes generator purchase, maintenance and depreciation, so total self-generation cost is higher. Because fuel purchasers are a minority, the aggregate household burden is concentrated; because rural purchasers spend nearly as much as urban purchasers, the burden is likely heavier relative to rural incomes. Income data are needed to quantify progressivity.

### 5.5 System performance and lived experience diverge

NERC's system-level data show flat generation, higher available capacity, more collapse events, and improved billing/collection efficiency. These are not contradictory: commercial efficiency can improve while physical stability worsens, and neither directly measures household hours of supply. The rise in reported collapses from 3 to 9 is a warning sign for reliability even as billing performance improves. Household surveys remain necessary to measure lived reliability.

### 5.6 Mini-grids are a complement, not a substitute

The REA Atlas records 66 projects and about 3 MW of capacity. That is valuable for specific unserved communities, but it is tiny relative to the national gap. Mini-grids are best understood as targeted complements where grid extension is slow or uneconomic, not as a substitute for system-level reliability. Better verification of connections and service levels would improve their evidence base.

### 5.7 Benchmarking requires definitional discipline

Nigeria's WDI access (62.5%, 2024) and GHS access (53.6%, 2023/24) are not interchangeable. NREDSS grid connection (58.2%, nine states) is a third concept. Reporting them together without labels would create false precision. The same applies to business outage comparisons: Nigeria's 2014 survey is not a current measurement and should not be ranked against 2023/24 surveys as if simultaneous.

### 5.8 What the data cannot say

This analysis cannot:

- estimate state-level supply hours for all nine NREDSS states (not published);
- estimate the self-generation share of total household energy expenditure (no combined measure is available in the tables used, and grid and fuel spending have different denominators);
- quantify income-related affordability or incidence (no income data);
- establish causal effects of outages on welfare or productivity;
- generalise NREDSS results to all 36 states and the FCT;
- treat REA project records as verified service statistics.

These gaps are substantive, not cosmetic. Closing them requires better publication of state-level reliability and expenditure data, and access to GHS microdata.

## 6. Recommendations

1. **Measure reliability, not just connections.** Publish state- and feeder-level supply hours, outage frequency and outage duration alongside connection rates. A connection target without a reliability target will overstate progress.
2. **Differentiate by state.** Prioritise connection expansion in low-access states (Sokoto, Bauchi, Plateau) and rural areas, while treating weak supply incidence and metering in high-connection states (Ekiti, Kano) as a separate reliability agenda.
3. **Address the private cost of backup power.** Fuel spending is large and volatile. Support cleaner and cheaper alternatives (solar, mini-grids, storage) where grid reliability is weak, with affordability safeguards and transparent targeting.
4. **Stabilise the grid.** The rise in reported collapse events between 2023 and 2024 deserves attention alongside commercial performance. Maintenance, grid discipline and investment in system stability should be tracked as reliability indicators.
5. **Protect business continuity.** Feeder prioritisation, faster fault response and maintenance for commercial clusters can reduce outage-related sales losses, especially for firms without backup capacity.
6. **Improve data practice.** Align survey reference periods, publish machine-readable state tables, update Enterprise Survey evidence for Nigeria, and verify mini-grid connection counts. Do not commit restricted microdata; document provenance and definitions.

## 7. Reproducibility and outputs

Run the full pipeline from the project root:

```bash
python scripts/run_all.py
```

Pipeline steps: `prepare_nredss.py` → `prepare_ghs.py` → `prepare_enterprise.py` → `prepare_nerc.py` → `prepare_minigrids.py` → `analyze_reliability.py` → `analyze_costs.py` → `compare_africa.py` → `make_figures.py` → `build_report_snapshot.py`.

Key outputs:

- Processed tables: `data/processed/nredss_state_summary_clean.csv`, `ghs_electricity_summary_clean.csv`, `reliability_summary.csv`, `cost_burden_summary.csv`, `nerc_generation_wide.csv`, `mini_grids_clean.csv`, `minigrids_state_summary.csv`, `africa_benchmark_summary.csv`.
- Figures: `outputs/figures/` (NREDSS state and urban-rural charts, GHS outage charts, NERC generation/collapse/efficiency charts, Africa benchmarks, REA mini-grid map).
- Snapshot: `reports/findings_snapshot.md`.
- Method notes and definitions: `reports/methodology_notes.md`.
- Provenance: `data/raw/manifest.csv` and `data/raw/DATA_PROVENANCE.md`.

Raw data are not committed because source terms may restrict redistribution. GHS-Panel Wave 5 microdata were not used; only published report tables are included. Source datasets remain subject to their publishers' terms (World Bank, NBS, NERC, REA).
