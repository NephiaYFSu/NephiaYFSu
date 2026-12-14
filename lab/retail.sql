-- SQLite. orders contains one cleaned invoice per customer with ISO date and gross.
WITH history AS (
 SELECT customer, date, gross,
        MIN(strftime('%Y-%m',date)) OVER(PARTITION BY customer) AS cohort,
        LAG(date) OVER(PARTITION BY customer ORDER BY date, invoice) AS previous
 FROM orders WHERE date < :cut
), monthly AS (
 SELECT cohort, strftime('%Y-%m',date) AS month, customer,
        COUNT(*) AS frequency, SUM(gross) AS spend,
        AVG(julianday(date)-julianday(previous)) AS gap
 FROM history GROUP BY cohort, month, customer
), segments AS (
 SELECT cohort, month, COUNT(*) AS active, SUM(frequency>=2) AS multi_order,
        AVG(spend) AS gross_per_active, AVG(gap) AS mean_customer_gap
 FROM monthly GROUP BY cohort, month
)
SELECT *, 1.0*active/FIRST_VALUE(active) OVER(PARTITION BY cohort ORDER BY month) AS retention
FROM segments ORDER BY cohort, month;
