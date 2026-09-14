# Project 1 — Delivery KPI Dashboard

Builds the three KPIs a supply chain Assistant Manager reports on daily — **OTIF (On-Time-In-Full)**,
**average delivery time**, and **delay rate by region** — from raw order-level data, then exports
a pivot-ready Excel dashboard.

## What you'll learn

- Cleaning a real, messy 180k-row dataset with pandas
- Turning raw columns into business KPIs
- Segmenting a metric by dimension (region, shipping mode) to find where a problem concentrates
- Exporting analysis into a stakeholder-ready Excel file

## Step 1 — Get the dataset

1. Create a free Kaggle account if you don't have one.
2. Download **DataCoSupplyChainDataset.csv** from:
   https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis
3. Place it in `data/DataCoSupplyChainDataset.csv` (this folder is gitignored — don't commit raw data).

> Note: the CSV needs `encoding='latin-1'` when you load it with pandas — it isn't UTF-8.

## Step 2 — Set up your environment

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Or skip local setup entirely and paste `kpi_analysis.py` into a Google Colab notebook —
upload the CSV there instead of using a local `data/` folder.

## Step 3 — Understand the key columns

| Column | What it means |
|---|---|
| `Days for shipping (real)` | Actual days the delivery took |
| `Days for shipment (scheduled)` | Promised/planned days |
| `Late_delivery_risk` | 1 = delivered late, 0 = on time |
| `Delivery Status` | e.g. "Late delivery", "Shipping on time", "Shipping canceled" |
| `Order Region` / `Market` | Where the order shipped to |
| `Shipping Mode` | Standard Class, First Class, Second Class, Same Day |

## Step 4 — Run the analysis

Open `kpi_analysis.py`. It's structured in labeled sections with `# TODO` markers —
fill each one in yourself; the formula or logic you need is in the comment above it.
Run it section by section (or cell by cell if you move it into a notebook) so you can
see each KPI as you build it.

```bash
python kpi_analysis.py
```

## Step 5 — Build the Excel dashboard

The script's last section exports three cleaned summary tables to `dashboard_data.xlsx`
(one sheet per KPI breakdown). Open that file in Excel and:

1. Select each sheet's data → **Insert → PivotTable**.
2. Build one pivot per KPI: OTIF % by region, average delivery days by shipping mode, delay rate by category.
3. Add a bar or line chart next to each pivot.
4. Add conditional formatting (red/green scale) on the OTIF % column to flag weak regions at a glance.
5. Save as `dashboard.xlsx` in this folder — that's your portfolio deliverable.

## Step 6 — Write up your findings

Add a short "Findings" section to the bottom of this README once you've run the analysis:
which region/shipping mode had the worst OTIF, and by how much. Two or three sentences is enough —
this is what you'll actually talk about in an interview.

## Findings

_(fill this in after you run the analysis — e.g. "Region X had an OTIF of Y%,
Z points below the network average, concentrated in Standard Class shipments.")_
