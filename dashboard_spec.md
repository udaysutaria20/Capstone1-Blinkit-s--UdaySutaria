# Part C - Tableau Dashboard Specification

## C1 - Five Dashboard Worksheets

### Worksheet 1 - Overall SLA KPI
- Question: Is overall delivery SLA meeting the 90% target?
- Chart: KPI big-number card.
- Columns shelf: None.
- Rows shelf: None.
- Marks: Text showing 84.26%, red because below target.
- Filters: City.
- Values: 19,772 delivered orders; 16,659 on-time orders; 84.26% compliance; 90% target.

### Worksheet 2 - Weekly SLA Compliance
- Question: How is SLA compliance changing each week?
- Chart: Line chart.
- Columns shelf: Project week.
- Rows shelf: Compliance percentage.
- Marks: Line with circle markers.
- Filters: City.
- Values: Week 1 86.51%; Week 2 85.52%; Week 3 83.73%; Week 4 81.26%.

### Worksheet 3 - Day-Part SLA Compliance
- Question: Which time of day has the weakest SLA?
- Chart: Vertical bar chart.
- Columns shelf: Day-part.
- Rows shelf: Compliance percentage.
- Marks: Bars coloured by compliance.
- Filters: City.
- Values: Morning 92.19%; Midday 92.62%; Afternoon 92.83%; Evening 70.26%; Night 92.89%.

### Worksheet 4 - Cluster SLA Compliance
- Question: Which dark-store clusters have the weakest SLA?
- Chart: Horizontal bar chart.
- Columns shelf: Compliance percentage.
- Rows shelf: Cluster.
- Marks: Green at or above 90%; red below 90%.
- Filters: City and Top-N parameter.
- Values:
  - Bengaluru Whitefield: 74.46%
  - Bengaluru Koramangala: 88.31%
  - Bengaluru Indiranagar: 88.50%
  - Bengaluru HSR Layout: 88.53%
  - Mumbai Lower Parel: 83.43%
  - Mumbai Andheri West: 83.62%
  - Mumbai Powai: 83.66%
  - Mumbai Bandra: 83.72%

### Worksheet 5 - Category SLA Compliance
- Question: Which product categories have the weakest SLA?
- Chart: Horizontal bar chart.
- Columns shelf: Compliance percentage.
- Rows shelf: Category.
- Marks: Bars coloured by compliance.
- Filters: City.
- Values:
  - Fruits & Vegetables: 80.07%
  - Ice Cream & Frozen: 83.07%
  - Personal Care & Household: 84.82%
  - Grocery & Staples: 85.56%
  - Dairy & Bakery: 85.95%
  - Snacks & Beverages: 86.06%

## C2 - Dashboard Interactivity

### City Filter
- Values: Mumbai and Bengaluru.
- Apply to all five worksheets.
- Default: All.

### Top-N Parameter
- Name: Top N Clusters.
- Data type: Integer.
- Current value: 5.
- Minimum: 3.
- Maximum: 8.
- Step size: 1.
- Display the top N clusters by excess late orders.
- Sort excess late orders in descending order.

### Three Dashboard Annotations

1. Mark annotation: "Overall SLA is 84.26%, below the 90% target." Refer to the overall KPI.
2. Point annotation: "Week 4 has the lowest weekly compliance at 81.26%." Refer to the Week 4 point.
3. Area annotation: "Evening is the major time-of-day bottleneck, with 70.26% compliance." Refer to the Evening bar.

## C3 - Dashboard Layout and Refresh

### Dashboard Canvas
- Canvas size: 1200 x 768 pixels.
- Reporting period: Calendar weeks 44–47.

### Placement Order
1. Header: Dashboard title, reporting period and 90% target.
2. First row: Overall SLA KPI card and City filter.
3. Second row: Weekly SLA trend and Day-Part compliance chart.
4. Third row: Cluster compliance chart and Category compliance chart.
5. Footer: Data period, last refresh date and KPI definition.

### Reason for Layout
The KPI and target appear first to give regional heads an immediate performance summary. Weekly trends and segmentation charts follow to help identify where operational attention is needed.

### Refresh Frequency
Recommended refresh: Daily.

Daily refresh provides sufficiently recent information for operations managers to review performance and plan corrective actions. Real-time refresh is not recommended because it requires additional infrastructure and processing cost, while daily reporting is sufficient for this four-week operational review.
