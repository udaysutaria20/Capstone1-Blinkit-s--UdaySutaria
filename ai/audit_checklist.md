
# D3 - AI Analysis Audit Checklist

Use this checklist before accepting AI-generated SQL, Python analysis,
business findings or recommendations.

## 1. Data Quality
- [ ] Verify the raw row count.
- [ ] Check duplicate records.
- [ ] Identify and remove test records.
- [ ] Check missing and invalid values.
- [ ] Confirm data types and date ranges.

## 2. Metric Validation
- [ ] Confirm the KPI business definition.
- [ ] Verify numerator and denominator.
- [ ] Use delivery_minutes <= 10 for on-time orders.
- [ ] Exclude cancelled orders from SLA calculations.
- [ ] Recalculate percentages independently.
- [ ] Check rounding and percentage-point differences.

## 3. SQL and Python Validation
- [ ] Check table and column names.
- [ ] Validate joins and grouping levels.
- [ ] Compare SQL results with Pandas results.
- [ ] Check for duplicate counting.
- [ ] Test boundary conditions.

## 4. Business Interpretation
- [ ] Separate facts from assumptions.
- [ ] Do not claim causes without supporting data.
- [ ] Check whether recommendations follow from evidence.
- [ ] Avoid generalising one cluster's result to every location.
- [ ] State data limitations clearly.

## 5. Final Review
- [ ] Reproduce all important numbers.
- [ ] Save the code and output.
- [ ] Record AI assistance in AI_LOG.md.
- [ ] Review every AI-generated statement before submission.

## Project-Specific Rules
- SLA target: 90%.
- On-time definition: delivered orders with delivery_minutes <= 10.
- Cancelled orders are excluded from SLA.
- Current overall compliance: 84.26%.
- Customer satisfaction and rider availability are not available in the dataset.
