-- Daily KPI rollup
SELECT date_key,
  AVG(delay_min) AS avg_delay,
  AVG(otd_pct) AS avg_otd,
  SUM(orders_processed) AS orders
FROM dispatch_kpis
GROUP BY 1
ORDER BY 1;