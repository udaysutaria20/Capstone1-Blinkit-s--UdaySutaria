Blinkit
# 🛵 Blinkit - Quick-Commerce Delivery SLA Diagnostic

Project Overview
## 📌 Project Overview

This project analyses delivery performance using a synthetic quick-commerce dataset. It identifies delivery SLA bottlenecks across cities, clusters, dayparts and product categories.

**Important:** This is an academic project using synthetic data. It does not represent actual Blinkit operational performance.

Business Objective
## 🎯 Business Objective

Measure the percentage of delivered orders completed within 10 minutes and identify areas requiring operational investigation.

Target SLA: 90%.

PART A
# 🧹 PART A - DATA PREPARATION AND KPI DEFINITION

A1
## 🧹 A1 - Data Cleaning and Reconciliation

Data cleaning was performed using Python and Pandas.

| Metric | Count |
|---|---:|
| Raw rows | 20,702 |
| Exact duplicates removed | 240 |
| Test records removed | 30 |
| Clean rows | 20,432 |
| Cancelled orders | 660 |
| Delivered orders | 19,772 |

Cleaning steps:
1. Removed exact duplicate records. Without this, order counts and performance metrics could be overstated.
2. Removed test records. Without this, test activity could distort operational results.
3. Merged dark-store information using store_id to obtain the correct city and cluster. Without this, city and cluster comparisons could be incorrect.

The cleaned file is `orders_clean.csv`.

A2
## 🎯 A2 - SLA Compliance KPI Card

| Field | Definition |
|---|---|
| KPI Name | 10-Minute SLA Compliance |
| Business Definition | Percentage of delivered orders completed within 10 minutes |
| Question Answered | What percentage of delivered orders meet the promise? |
| Formula | On-time delivered orders / Total delivered orders × 100 |
| Counted On | Delivered orders only |
| Cut By | City, week, cluster and category |
| Target | 90% |
| Starting Point | 84.26% |
| Owner | Regional Operations Director |
| Source | orders_clean.csv |

Verified values:
- Delivered orders: 19,772
- On-time orders: 16,659
- Compliance: 84.26%
- Exactly 10-minute deliveries: 173
- Strict less-than-10 compliance: 83.38%

The published rule is delivery_minutes <= 10 because an order completed in exactly 10 minutes meets a 10-minute promise.

The gap from target is 5.74 percentage points.

A3
## 🗄️ A3 - SQL and Pandas Validation

SQL analysis was performed using SQLite.

Queries are available in the `sql/` directory:
- `01_overall_compliance.sql`
- `02_city_compliance.sql`
- `03_week_compliance.sql`

Overall compliance:

| Delivered Orders | On-Time Orders | Compliance |
|---:|---:|---:|
| 19,772 | 16,659 | 84.26% |

City compliance:

| City | Delivered Orders | On-Time Orders | Compliance |
|---|---:|---:|---:|
| Bengaluru | 9,825 | 8,343 | 84.92% |
| Mumbai | 9,947 | 8,316 | 83.60% |

Weekly compliance:

| Project Week | Calendar Week | Delivered Orders | On-Time Orders | Compliance |
|---|---:|---:|---:|---:|
| 1 | 44 | 4,936 | 4,270 | 86.51% |
| 2 | 45 | 4,960 | 4,242 | 85.52% |
| 3 | 46 | 4,935 | 4,132 | 83.73% |
| 4 | 47 | 4,941 | 4,015 | 81.26% |

SQL and Pandas were used to reproduce the overall and city-level results. Both methods agree.

A4
## 👥 A4 - Stakeholder Analysis

| Stakeholder | Interest | Influence | Action |
|---|---|---|---|
| Regional Operations Director | High | High | Manage closely |
| City Operations Heads | High | High | Manage closely |
| Dark-Store Managers | High | Medium | Keep informed |
| Finance Team | Medium | High | Keep satisfied |
| Data Team | High | Medium | Keep informed |

**Ask:** Why is delivery SLA below the 90% target?

**Need:** Identify cities, clusters, time periods and categories with the highest late-delivery rates.

**Build:** An interactive SLA dashboard with city, cluster, time and category analysis.

PART B
# 📊 PART B - BOTTLENECK ANALYSIS

B1
## ⏱️ B1 - Daypart Analysis

| Daypart | Orders | Late Orders | Compliance |
|---|---:|---:|---:|
| Morning | 3,509 | 274 | 92.19% |
| Midday | 3,253 | 240 | 92.62% |
| Afternoon | 3,739 | 268 | 92.83% |
| Evening | 7,387 | 2,197 | 70.26% |
| Night | 1,884 | 134 | 92.89% |

Evening is the weakest daypart, with compliance of 70.26%, while all other dayparts are above 92%.

B2
## 🏪 B2 - Cluster Analysis

Clusters are ranked by late-delivery rate within each city, from worst to best.

| City | Cluster | Orders | Late Orders | Compliance | Rank |
|---|---|---:|---:|---:|---:|
| Bengaluru | Whitefield | 2,478 | 633 | 74.46% | 1 |
| Bengaluru | Koramangala | 2,473 | 289 | 88.31% | 2 |
| Bengaluru | Indiranagar | 2,399 | 276 | 88.50% | 3 |
| Bengaluru | HSR Layout | 2,475 | 284 | 88.53% | 4 |
| Mumbai | Lower Parel | 2,534 | 420 | 83.43% | 1 |
| Mumbai | Andheri West | 2,466 | 404 | 83.62% | 2 |
| Mumbai | Powai | 2,460 | 402 | 83.66% | 3 |
| Mumbai | Bandra | 2,487 | 405 | 83.72% | 4 |

Bengaluru Whitefield is the weakest cluster at 74.46% compliance. Rankings are within each city, so a rank of 1 in Mumbai is not directly equivalent to a rank of 1 in Bengaluru.

B3
## 📦 B3 - Category Analysis

| Category | Orders | On-Time Orders | Compliance |
|---|---:|---:|---:|
| Fruits & Vegetables | 3,874 | 3,102 | 80.07% |
| Ice Cream & Frozen | 2,387 | 1,983 | 83.07% |
| Personal Care & Household | 1,877 | 1,592 | 84.82% |
| Grocery & Staples | 5,429 | 4,645 | 85.56% |
| Dairy & Bakery | 2,912 | 2,503 | 85.95% |
| Snacks & Beverages | 3,293 | 2,834 | 86.06% |

The two weakest categories are Fruits & Vegetables and Ice Cream & Frozen.

Additional investigation:
- Fruits & Vegetables: Bengaluru 85.99%; Mumbai 74.34%.
- Ice Cream & Frozen: Bengaluru 81.89%; Mumbai 84.23%.
- Fruits & Vegetables Evening: 61.35%; other dayparts: 88.77%.
- Ice Cream & Frozen Evening: 72.34%; other dayparts: 93.67%.

The weak category pattern remains, especially for Fruits & Vegetables in Mumbai and both categories during Evening.

B4
## 🔍 B4 - Excess Late Orders

Overall late-delivery rate: 15.74%.

Excess late orders = Segment late orders - Segment orders × Overall late-delivery rate.

| Rank | Segment | Orders | Compliance | Excess Late Orders |
|---:|---|---:|---:|---:|
| 1 | Evening | 7,387 | 70.26% | 1,033.95 |
| 2 | Bengaluru Whitefield | 2,478 | 74.46% | 242.85 |
| 3 | Mumbai Fruits & Vegetables | 1,968 | 74.34% | 195.15 |

Patterns and hypotheses:

1. Evening: The largest excess late-order contribution. Hypothesis: evening demand or operational workload may be affecting preparation and dispatch.
2. Bengaluru Whitefield: Lowest cluster compliance. Hypothesis: local store operations or delivery conditions may contribute.
3. Mumbai Fruits & Vegetables: Weak category performance in Mumbai. Hypothesis: picking, packing or handling requirements may contribute.

These are hypotheses, not proven causes.

B5
## 📐 B5 - Confidence Interval Evidence

A 95% confidence interval was calculated for differences in mean delivery minutes using:

SE = sqrt(s1²/n1 + s2²/n2)

CI = Mean difference ± 1.96 × SE

| Comparison | Mean Gap (Minutes) | 95% Confidence Interval | Includes Zero? |
|---|---:|---|---|
| Evening vs other dayparts | 2.077 | 2.001 to 2.153 | No |
| Bengaluru Whitefield vs other clusters | 1.342 | 1.233 to 1.450 | No |
| Mumbai Fruits & Vegetables vs other Mumbai categories | 1.326 | 1.201 to 1.451 | No |
| Ice Cream & Frozen vs Grocery & Staples, all hours | 0.230 | 0.098 to 0.361 | No |
| Ice Cream & Frozen vs Grocery & Staples, outside Evening | -0.110 | -0.245 to 0.024 | Yes |

The first three comparisons show differences in average delivery time under this analysis. For Ice Cream & Frozen versus Grocery & Staples, the difference exists across all hours but is not clearly distinguishable from zero outside Evening. This suggests Evening is an important part of the category comparison.

PART C
# 📈 PART C - DASHBOARD SPECIFICATION

C1
## 📊 C1 - Five Worksheets

1. Overall SLA KPI: KPI card showing 84.26% against the 90% target.
2. Weekly SLA Compliance: Line chart showing Weeks 1–4.
3. Daypart SLA Compliance: Bar chart showing Morning, Midday, Afternoon, Evening and Night.
4. Cluster SLA Compliance: Horizontal bar chart with green for at least 90% and red below 90%.
5. Category SLA Compliance: Horizontal bar chart comparing all six categories.

The detailed worksheet shelves, marks, filters and values are documented in `dashboard_spec.md`.

C2
## 🎛️ C2 - Interactivity and Annotations

- City filter: Mumbai and Bengaluru, applied to all five worksheets; default All.
- Top-N parameter: Integer, default 5, minimum 3, maximum 8, step 1.
- Cluster ranking: Sort by excess late orders in descending order.

Annotations:
1. "Overall SLA is 84.26%, below the 90% target."
2. "Week 4 has the lowest weekly compliance at 81.26%."
3. "Evening is the major time-of-day bottleneck, with 70.26% compliance."

C3
## 🖥️ C3 - Dashboard Layout

- Canvas: 1200 × 768 pixels.
- Reporting period: Calendar weeks 44–47.
- Header: Title, reporting period and 90% target.
- First row: KPI card and city filter.
- Second row: Weekly trend and daypart chart.
- Third row: Cluster and category charts.
- Footer: Data period, last refresh and KPI definition.

Recommended refresh: Daily. Daily reporting is sufficient for this four-week operational review and avoids the additional cost of real-time infrastructure.

PART D
# 🤖 PART D - AI AUDIT AND REPRODUCIBILITY

D1
## 🤖 D1 - AI First-Read Prompt

**Task:** Inspect `orders_raw.csv` before analysis. Profile the dataset, identify data-quality issues, and calculate three headline delivery metrics.

**Context:** The dataset contains order ID, customer ID, store ID, order timestamp, category, items, order value, distance, delivery minutes, and status. A delivered order is on time when `delivery_minutes <= 10`.

**Constraints:**
- Use only columns available in the dataset.
- Calculate metrics using executable Python or SQL and show the calculation.
- Do not invent missing values or assume unavailable information.
- List all assumptions and data-quality issues.
- Clearly state when a requested metric cannot be calculated.

**Format:**
1. Report row count, column count, and date range.
2. Show column names, data types, and basic data profile.
3. List data-quality issues and assumptions.
4. Report three headline numbers with calculation code.
5. List questions that should be clarified with the data owner.

D2
## 🔎 D2 - Audit of the Supplied AI Draft

Eight errors were identified and documented in `ai/draft_audit.md`:

1. Raw record count was presented as cleaned orders.
2. Mumbai delivered-order count was incorrect.
3. Customer satisfaction was invented despite no such column.
4. Average delivery time was incorrectly used to claim almost every order met SLA.
5. Fastest delivery was incorrectly reported as 1.0 minute; actual minimum is 2.6.
6. Weekly decline was incorrectly reported as 12 points; actual decline is 5.25 percentage points.
7. Rider shortage was claimed without supporting data.
8. Closing the worst cluster was recommended without evidence.

Each error includes a corrected statement, proof and error type.

D3
## ⚙️ D3 - Reproducible Pipeline

The project pipeline is executed in this order:

1. `python make_data.py`
2. `python clean.py`
3. `python pipeline.py`

Verified pipeline output:

- Raw rows: 20,702
- Duplicates removed: 240
- Test records removed: 30
- Clean rows: 20,432
- Cancelled orders: 660
- Delivered orders: 19,772
- On-time orders: 16,659
- Overall compliance: 84.26%

City results:
- Bengaluru: 84.92%
- Mumbai: 83.60%

Worst cluster:
- Bengaluru Whitefield: 74.46%

PART E
# 🚀 PART E - BUSINESS COMMUNICATION AND VALIDATION

E1
## 💡 E1 - Decision Memo

The decision memo is provided in `docs/decision_memo.md`.

The key decision is to investigate Evening deliveries, Bengaluru Whitefield and Mumbai Fruits & Vegetables. The overall KPI is 84.26%, below the 90% target. The analysis identifies patterns, but the causes remain unknown.

E2
## 📝 E2 - Manager Explainer

The manager explanation is provided in `docs/manager_explainer.md`.

84.26% compliance means approximately 84 out of every 100 delivered orders meet the 10-minute promise. An average delivery time below 8 minutes does not show how many individual orders meet the SLA. A 95% confidence interval gives a range of plausible values for a group difference; it does not establish the cause of delays.

E3
## 📈 E3 - Weekly Trend Analysis

| Project Week | Evening Share | Evening Compliance | Other-Hours Compliance |
|---|---:|---:|---:|
| 1 | 35.09% | 75.81% | 92.29% |
| 2 | 36.01% | 72.17% | 93.04% |
| 3 | 37.75% | 69.03% | 92.64% |
| 4 | 40.60% | 64.91% | 92.44% |

From Week 1 to Week 4:
- Evening share increased by 5.51 percentage points.
- Evening compliance fell by 10.90 percentage points.
- Other-hours compliance remained broadly stable.

Both the rising Evening order share and falling Evening compliance contribute to the worsening overall weekly trend.

Supporting results: `docs/e3_weekly_analysis.md` and `outputs/e3_weekly_trend.csv`.

E4
## 🤖 E4 - AI Use Log

The AI-use log and validation note are provided in `docs/AI_LOG.md`. AI assisted with planning, coding, debugging and documentation. Calculations and findings were manually checked against project data and SQL outputs.

E5
## ✅ E5 - Final Submission Checklist

- [x] README contains task answers in A1–E5 order.
- [x] Required project files and folders are included.
- [x] make_data.py, clean.py and pipeline.py run in order.
- [x] SQL files begin with comments naming their questions.
- [x] No credentials or secrets are intentionally included.
- [x] Synthetic-data limitations are disclosed.

# PROJECT FILES

- `make_data.py`: Generates synthetic source data.
- `clean.py`: Cleans and validates raw data.
- `pipeline.py`: Reproduces reconciliation and SLA summaries.
- `analysis.py`: Performs detailed SLA analysis.
- `orders_raw.csv`: Generated raw orders.
- `orders_clean.csv`: Cleaned orders.
- `dark_stores.csv`: Store and cluster lookup.
- `sql/`: SQL analysis queries.
- `dashboard_spec.md`: Tableau dashboard specification.
- `docs/`: KPI, stakeholder, memo, manager and weekly analysis documents.
- `docs/AI_LOG.md`: AI-use log and validation note.
- `ai/`: Draft audit and audit checklist.
- `outputs/`: Analysis evidence and results.

Conclusion
## 🏁 Conclusion

Overall SLA compliance is 84.26%, below the 90% target. Evening deliveries, Bengaluru Whitefield and Mumbai Fruits & Vegetables are priority areas for investigation. Weekly results also show a rising Evening share and falling Evening compliance.

The project provides a reproducible, data-driven diagnostic. Further operational data is required to confirm the causes of late deliveries.
