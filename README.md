# Warehouse Dispatch Delay — Case Study

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](COLAB_LINK_HERE)


**Goal:** Reduce mid-shift dispatch delay from ~150 min to ≤ 45 min to improve OTD and reduce backlog.

## Business Questions
1) Which hours and SKUs drive mid-shift congestion?
2) How much OTD improves if we cap dispatch delay at 45 min?
3) What SOP changes (handover ownership, rolling pick) deliver the most impact?

## Deliverables
- `01_eda.ipynb` — Exploratory analysis & segmentation (mid-shift vs non-mid, SKU mix)
- `02_kpi_tracker.ipynb` — KPI tracker & alert thresholds
- `sql/` — Schema + queries for daily KPIs
- `scripts/ingest.py` — Ingest CSV/Sheets to a clean table
- `scripts/alert_rules.py` — Simple rule-based alerts
- `dashboards/` — Power BI template placeholder (`dispatch_kpis.pbit`)
- `docs/KPI_spec.md` — KPI definitions & acceptance criteria
- `tests/test_metrics.py` — Unit tests for KPI functions

## Quick Start
```bash
python -m venv .venv && source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
python scripts/ingest.py --input data/dispatch_samples.csv --table kpis_dispatch.csv
python scripts/alert_rules.py --table kpis_dispatch.csv --target 45
```

## KPIs
- Average dispatch delay (min) — target ≤ 45
- OTD % — target ≥ 90%
- Backlog aging (orders > 2 hours)

## Assumptions
- Mid-shift = 12:00–16:00 local
- Rolling pick for high-volume SKUs reduces queueing vs batch pick


## Screenshots
*(Add dashboard or notebook output images here)*

