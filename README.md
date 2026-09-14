# Project 1 — Delivery KPI Dashboard

Analyzes a 180,000+ row e-commerce logistics dataset to build the three KPIs a
Supply Chain Assistant Manager would report on daily: **OTIF (On-Time-In-Full)**,
**average delivery time**, and **delay rate by category** — then exports the
results into a pivot-ready Excel dashboard.

## Key Finding

Delivery performance issues are **network-wide, not regional**:

- OTIF ranges only from **43.7% (South Asia)** to **51.2% (Canada)** across all
  22 regions — a narrow 7.5-point spread, meaning even the best-performing
  region is barely above half.
- Delay rate exceeds **59% in every single product category**, not just a weak
  handful.

This pattern points to a systemic scheduling or fulfillment issue rather than
one broken region or product line — the kind of insight a KPI dashboard should
surface before anyone starts investigating root causes.

## What's in this repo

| File | Description |
|---|---|
| `kpi_analysis.py` | Python script: loads, cleans, and analyzes the dataset; computes all 3 KPIs |
| `kpi_charts.png` | Bar chart visualization of all 3 KPIs side by side |
| `dashboard.xlsx` | Final Excel dashboard with PivotTables, charts, and conditional formatting |
| `dashboard_data.xlsx` | Raw KPI output (3 sheets) exported directly from the Python script |
| `requirements.txt` | Python libraries needed to run the script |

## Dataset

[DataCo Smart Supply Chain Dataset](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
(Kaggle) — ~180,000 order records with shipping mode, scheduled vs. actual
delivery days, region, category, and delivery status. Not included in this
repo (see `.gitignore`) — download it separately from the link above to
re-run the analysis.

## How the KPIs are calculated

- **OTIF %** — `1 - Late_delivery_risk`, averaged by region
- **Avg delivery time** — `Days for shipping (real)`, averaged by shipping mode
- **Delay rate %** — flags an order delayed when `Days for shipping (real) > Days for shipment (scheduled)`, averaged by category

## Tech stack

Python, pandas, Matplotlib, Excel (PivotTables, conditional formatting)

## How to run

```bash
pip install -r requirements.txt
python kpi_analysis.py
```

This regenerates `kpi_charts.png` and `dashboard_data.xlsx` from the raw dataset.
