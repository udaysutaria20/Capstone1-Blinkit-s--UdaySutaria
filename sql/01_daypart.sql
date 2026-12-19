-- Question: What is SLA compliance across different dayparts?

WITH order_data AS (
    SELECT
        CAST(STRFTIME('%H', order_ts) AS INTEGER) AS order_hour,
        delivery_minutes
    FROM orders_clean
    WHERE status = 'delivered'
),

day_parts AS (
    SELECT
        CASE
            WHEN order_hour BETWEEN 7 AND 10 THEN 'Morning'
            WHEN order_hour BETWEEN 11 AND 14 THEN 'Midday'
            WHEN order_hour BETWEEN 15 AND 18 THEN 'Afternoon'
            WHEN order_hour BETWEEN 19 AND 21 THEN 'Evening'
            WHEN order_hour BETWEEN 22 AND 23 THEN 'Night'
        END AS day_part,
        delivery_minutes
    FROM order_data
)

SELECT
    day_part,
    COUNT(*) AS total_orders,
    SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders,
    ROUND(
        100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS compliance_pct
FROM day_parts
GROUP BY day_part
ORDER BY
    CASE day_part
        WHEN 'Morning' THEN 1
        WHEN 'Midday' THEN 2
        WHEN 'Afternoon' THEN 3
        WHEN 'Evening' THEN 4
        WHEN 'Night' THEN 5
    END;
