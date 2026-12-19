# A2 - SLA Compliance KPI Card

| Field | Details |
|---|---|
| KPI Name | 10-Minute SLA Compliance |
| Business Definition | Percentage of delivered orders completed within 10 minutes. |
| Question Answered | What percentage of delivered orders meet the 10-minute delivery promise? |
| Formula | (On-time delivered orders / Total delivered orders) * 100 |
| Counted On | Delivered orders only |
| Cut By | City, week, cluster and category |
| Target | 90% |
| Starting Point | 84.26% |
| Owner | Regional Operations Director |
| Source | orders_clean.csv |

## Verified KPI Calculation

- Total delivered orders: 19,772
- On-time delivered orders: 16,659
- Published compliance: 84.26%
- Exactly 10-minute deliveries: 173
- Alternative strict less-than-10 compliance: 83.38%

## Boundary Rule

The published definition uses delivery_minutes <= 10.

An order delivered in exactly 10 minutes meets the 10-minute promise. Therefore, the <= 10 rule is more appropriate than the strict < 10 rule.

## Business Interpretation

Current SLA compliance is 84.26%, which is 5.74 percentage points below the 90% target.
