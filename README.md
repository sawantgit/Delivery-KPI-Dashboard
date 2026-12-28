# Project 1 — Delivery KPI Dashboard

Analyzes a 180,000+ row e-commerce logistics dataset to build the three KPIs a
Supply Chain Assistant Manager would report on daily: **OTIF (On-Time-In-Full)**,
**average delivery time**, and **delay rate by category** — then exports the
results to an Excel workbook.

## Key Finding

Delivery performance issues are **network-wide, not regional**:

- OTIF ranges only from **42.0% (Central Africa)** to **51.2% (Canada)** across all
  23 regions, a 9.2-point spread. Even the best region is barely above half.
- Delay rate ranges from **49.8% to 68.9%** across 50 product categories, and 13 of
  them are above 59%.

This pattern points to a systemic scheduling or fulfillment issue rather than
one broken region or product line — the kind of insight a KPI dashboard should
surface before anyone starts investigating root causes.

## What's in this repo

| File | Description |
|---|---|
| `kpi_analysis.py` | Python script: loads, cleans, and analyzes the dataset; computes all 3 KPIs |
| `kpi_charts.png` | Bar chart visualization of all 3 KPIs side by side |
| `dashboard.xlsx` | Saved KPI results, one sheet per KPI (3 sheets) |
| `requirements.txt` | Python libraries needed to run the script |
| `tests/` | Checks the KPIs on six made-up order lines |

## Dataset

[DataCo Smart Supply Chain Dataset](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)
(Kaggle) — ~180,000 order lines with shipping mode, scheduled vs. actual
delivery days, region, category, and delivery status. Not included in this
repo (see `.gitignore`) — download it separately from the link above to
re-run the analysis.

## How the KPIs are calculated

- **OTIF %** — `1 - Late_delivery_risk`, averaged by region. This checks lateness only (not "in full"), and canceled orders count as on time
- **Avg delivery time** — `Days for shipping (real)`, averaged by shipping mode
- **Delay rate %** — flags an order delayed when `Days for shipping (real) > Days for shipment (scheduled)`, averaged by category

## Tech stack

Python, pandas, Matplotlib, openpyxl (Excel export)

## How to run

```bash
pip install -r requirements.txt
python kpi_analysis.py
python -m pytest
```

This regenerates `kpi_charts.png` and `dashboard_data.xlsx` from the raw dataset.
The tests use their own small data, so they run without the download.
