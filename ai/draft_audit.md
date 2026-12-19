
# D2 - Audit of the Supplied AI First-Read Draft

The supplied draft contains eight errors. Each claim is checked against
the cleaned dataset and verified analysis.

## Error 1 - Raw records reported as orders

**Quoted claim:** "The file holds 20,702 orders from 2 to 29 November 2026."

**Correct statement:** The raw file contains 20,702 records, including
240 exact duplicate records and 30 test records. After cleaning,
20,432 records remain.

**Proof:**
- `len(raw)` = 20,702
- `len(clean)` = 20,432
- 240 duplicates and 30 test records removed.

**Error type:** Data-quality and record-count error.

## Error 2 - Incorrect Mumbai delivered count

**Quoted claim:** "Mumbai delivered 3,380 orders."

**Correct statement:** Mumbai delivered 9,947 orders.
Bengaluru delivered 9,825 orders.

**Proof:**
```python
delivered.groupby("city").size()
```

**Error type:** Incorrect numerical claim.

## Error 3 - Invented customer satisfaction

**Quoted claim:** "Average customer satisfaction is 4.2 out of 5 across all clusters."

**Correct statement:** Customer satisfaction cannot be calculated because
the dataset has no customer satisfaction column.

**Proof:**
```python
"customer_satisfaction" in df.columns
```
Result: `False`.

**Error type:** Fabricated metric / unsupported claim.

## Error 4 - Incorrect interpretation of average delivery time

**Quoted claim:** "The average delivery takes 7.7 minutes, so the 10-minute
promise is met for almost every order."

**Correct statement:** Average delivery time is 7.68 minutes, but only
16,659 of 19,772 delivered orders meet the 10-minute promise.
SLA compliance is 84.26%; 15.74% are late.

**Proof:**
```python
delivered["delivery_minutes"].mean()
(delivered["delivery_minutes"] <= 10).mean() * 100
```

**Error type:** Misinterpretation of an average and incorrect business conclusion.

## Error 5 - Incorrect fastest delivery

**Quoted claim:** "The fastest delivery took 1.0 minute, a new record."

**Correct statement:** The minimum recorded delivery time is 2.6 minutes.

**Proof:**
```python
delivered["delivery_minutes"].min()
```

**Error type:** Incorrect numerical claim.

## Error 6 - Incorrect weekly compliance drop

**Quoted claim:** "Compliance fell from 86.5% in week 1 to 81.3% in week 4,
a 12-point drop."

**Correct statement:** Compliance fell from 86.51% to 81.26%.
The actual decline is 5.25 percentage points.

**Proof:**
```python
86.51 - 81.26
```
Result: `5.25`.

**Error type:** Calculation error.

## Error 7 - Unsupported cause of late deliveries

**Quoted claim:** "Late deliveries are caused by a shortage of riders."

**Correct statement:** The cause is unknown. The dataset contains no
rider availability, staffing or weather information. Rider shortage
cannot be established from the available data.

**Proof:**
```python
df.columns.tolist()
```
The available columns do not include rider availability or staffing.

**Error type:** Unsupported causal inference.

## Error 8 - Unsupported recommendation to close a cluster

**Quoted claim:** "Delays are skyrocketing everywhere, so the worst cluster
should be closed."

**Correct statement:** Bengaluru Whitefield has the lowest cluster
compliance at 74.46%, while other clusters have different compliance
levels. The data does not establish that delays are skyrocketing
everywhere or that closing Whitefield is the correct action.
Further operational investigation is required.

**Proof:**
```python
cluster_result.sort_values("compliance_pct")
```
Whitefield compliance: `74.46%`.

**Error type:** Overgeneralisation and unsupported business recommendation.

## Overall Audit Conclusion

The supplied draft contains incorrect counts, an invented customer
satisfaction metric, a misleading interpretation of average delivery
time, incorrect calculations and unsupported causal and operational
recommendations.

The verified analysis identifies Evening, Bengaluru Whitefield and
Mumbai Fruits & Vegetables as the three largest bottleneck patterns
by excess late orders. The reasons behind these patterns remain
hypotheses because the dataset does not contain operational cause data.
