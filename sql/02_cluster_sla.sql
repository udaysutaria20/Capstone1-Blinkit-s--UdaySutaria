-- Question: Which clusters have the highest late-delivery rates?

WITH cluster_data AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS total_orders,
        SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders,
        ROUND(
            100.0 * SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END)
            / COUNT(*), 2
        ) AS late_rate,
        ROUND(
            100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
            / COUNT(*), 2
        ) AS compliance_pct
    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
),

ranked_clusters AS (
    SELECT
        city,
        cluster,
        total_orders,
        late_orders,
        late_rate,
        compliance_pct,
        DENSE_RANK() OVER (
            PARTITION BY city
            ORDER BY late_rate DESC
        ) AS worst_rank
    FROM cluster_data
)

SELECT
    city,
    cluster,
    total_orders,
    late_orders,
    late_rate,
    compliance_pct,
    worst_rank
FROM ranked_clusters
ORDER BY city, worst_rank, cluster;
