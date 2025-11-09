-- warehouse_dispatch schema (SQLite/Postgres-agnostic)
-- table: dispatch_kpis (date_key, is_mid_shift, orders_processed, delay_min, otd_pct)
CREATE TABLE IF NOT EXISTS dispatch_kpis (
  date_key DATE,
  is_mid_shift BOOLEAN,
  orders_processed INT,
  delay_min NUMERIC,
  otd_pct NUMERIC
);
