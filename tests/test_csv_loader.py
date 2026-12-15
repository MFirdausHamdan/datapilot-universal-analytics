
from pathlib import Path

import pandas as pd
import pytest

from datapilot.ingestion.csv_loader import load_csv

DATA_FILE = Path("data/sample_retail.csv")


def test_load_csv_returns_dataframe():
    dataframe = load_csv(DATA_FILE)

    assert isinstance(dataframe, pd.DataFrame)


def test_load_csv_has_correct_dimensions():
    dataframe = load_csv(DATA_FILE)

    assert dataframe.shape == (8, 5)


def test_load_csv_has_expected_columns():
    dataframe = load_csv(DATA_FILE)

    assert list(dataframe.columns) == [
        "Product",
        "Category",
        "Store",
        "Price",
        "Quantity",
    ]


def test_load_csv_preserves_product_data():
    dataframe = load_csv(DATA_FILE)

    assert dataframe.iloc[0]["Product"] == "Rice"
    assert dataframe.iloc[0]["Price"] == 32.50


def test_load_csv_rejects_empty_file(tmp_path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="empty"):
        load_csv(empty_file)
