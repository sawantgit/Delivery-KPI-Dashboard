"""Runs kpi_analysis.py on six made-up order lines and checks the saved workbook."""
import runpy
from pathlib import Path

import pandas as pd
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "kpi_analysis.py"

# region, mode, category, scheduled days, actual days, late flag, status
ROWS = [
    ("North", "Standard Class", "Toys", 4, 3, 0, "Advance shipping"),
    ("North", "Second Class", "Books", 2, 4, 1, "Late delivery"),
    ("North", "Standard Class", "Toys", 4, 4, 0, "Shipping on time"),
    ("South", "First Class", "Books", 1, 2, 1, "Late delivery"),
    ("South", "Standard Class", "Toys", 4, 6, 1, "Late delivery"),
    ("South", "Second Class", "Books", 2, 2, 0, "Shipping canceled"),
]
COLUMNS = ["Order Region", "Shipping Mode", "Category Name", "Days for shipment (scheduled)",
           "Days for shipping (real)", "Late_delivery_risk", "Delivery Status"]


@pytest.fixture
def sheets(tmp_path, monkeypatch):
    df = pd.DataFrame(ROWS, columns=COLUMNS).assign(
        **{"Market": "Test", "Order Item Quantity": 1, "Sales": 10.0})
    (tmp_path / "data").mkdir()
    df.to_csv(tmp_path / "data" / "DataCoSupplyChainDataset.csv", index=False)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("MPLBACKEND", "Agg")
    runpy.run_path(str(SCRIPT))
    assert (tmp_path / "kpi_charts.png").exists()
    return pd.read_excel("dashboard_data.xlsx", sheet_name=None, index_col=0)


def test_on_time_rate_counts_canceled_as_on_time(sheets):
    rate = sheets["OTIF_by_Region"]["OTIF %"]
    assert rate["North"] == pytest.approx(200 / 3)
    assert rate["South"] == pytest.approx(100 / 3)


def test_average_days_and_delay_rate(sheets):
    assert sheets["AvgTime_by_ShipMode"]["Avg Days"]["Second Class"] == pytest.approx(3)
    delay = sheets["DelayRate_by_Category"]["Delay Rate %"]
    assert delay["Toys"] == pytest.approx(100 / 3)
    assert delay["Books"] == pytest.approx(200 / 3)
