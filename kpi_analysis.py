"""
Delivery KPI Dashboard
----------------------
Builds OTIF, average delivery time, and delay-rate-by-region KPIs from the
DataCo Smart Supply Chain dataset.

This file is a GUIDED SCAFFOLD, not a finished script — sections marked
# TODO are for you to fill in. The formula/logic you need is in the comment
above each one. Run it section by section (or paste into a notebook) so you
can see each KPI take shape.
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/DataCoSupplyChainDataset.csv", encoding="latin-1")

print("Shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())

columns_needed = [
    "Days for shipping (real)",
    "Days for shipment (scheduled)",
    "Late_delivery_risk",
    "Delivery Status",
    "Order Region",
    "Market",
    "Shipping Mode",
    "Category Name",
    "Order Item Quantity",
    "Sales"
]

df_clean = df[columns_needed]
df_clean = df_clean.dropna()

print("\nCleaned shape:", df_clean.shape)
print(df_clean.head())

otif_by_region = df_clean.groupby("Order Region")["Late_delivery_risk"].apply(
    lambda x: (1 - x).mean() * 100
).sort_values()

print("\nOTIF % by Region (worst first):")
print(otif_by_region)

avg_time_by_mode = df_clean.groupby("Shipping Mode")["Days for shipping (real)"].mean().sort_values(ascending=False)

print("\nAverage Delivery Time (days) by Shipping Mode (slowest first):")
print(avg_time_by_mode)

df_clean["is_delayed"] = df_clean["Days for shipping (real)"] > df_clean["Days for shipment (scheduled)"]

delay_rate_by_category = df_clean.groupby("Category Name")["is_delayed"].mean().sort_values(ascending=False) * 100

print("\nDelay Rate % by Category (worst first, top 10):")
print(delay_rate_by_category.head(10))

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

otif_by_region.plot(kind="barh", ax=axes[0], color="#5B92B0")
axes[0].set_title("OTIF % by Region")
axes[0].set_xlabel("OTIF %")

avg_time_by_mode.plot(kind="bar", ax=axes[1], color="#E07B39")
axes[1].set_title("Avg Delivery Days by Shipping Mode")
axes[1].set_ylabel("Days")

delay_rate_by_category.head(10).plot(kind="barh", ax=axes[2], color="#C0504D")
axes[2].set_title("Top 10 Categories by Delay Rate %")
axes[2].set_xlabel("Delay Rate %")

plt.tight_layout()
plt.savefig("kpi_charts.png", dpi=150)
print("\nSaved kpi_charts.png")

with pd.ExcelWriter("dashboard_data.xlsx", engine="openpyxl") as writer:
    otif_by_region.to_frame("OTIF %").to_excel(writer, sheet_name="OTIF_by_Region")
    avg_time_by_mode.to_frame("Avg Days").to_excel(writer, sheet_name="AvgTime_by_ShipMode")
    delay_rate_by_category.to_frame("Delay Rate %").to_excel(writer, sheet_name="DelayRate_by_Category")

print("\nSaved dashboard_data.xlsx")