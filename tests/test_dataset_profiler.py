from pathlib import Path

import pandas as pd

from datapilot.ingestion.csv_loader import load_csv
from datapilot.profiling.dataset_profiler import profile_dataset

DATA_FILE = Path("data/sample_retail.csv")


def test_profile_dataset_returns_dictionary():
    dataframe = load_csv(DATA_FILE)

    profile = profile_dataset(dataframe)

    assert isinstance(profile, dict)


def test_profile_dataset_counts_rows_and_columns():
    dataframe = load_csv(DATA_FILE)

    profile = profile_dataset(dataframe)

    assert profile["total_rows"] == 8
    assert profile["total_columns"] == 5


def test_profile_dataset_calculates_memory_usage():
    dataframe = load_csv(DATA_FILE)

    profile = profile_dataset(dataframe)

    assert profile["memory_usage_bytes"] > 0


def test_profile_dataset_detects_duplicates():
    dataframe = pd.DataFrame(
        {
            "Product": ["Rice", "Rice", "Milk"],
            "Price": [32.50, 32.50, 7.50],
        }
    )

    profile = profile_dataset(dataframe)

    assert profile["duplicate_rows"] == 1


def test_profile_dataset_detects_missing_values():
    dataframe = pd.DataFrame(
        {
            "Product": ["Rice", "Milk", None],
            "Price": [32.50, None, 7.50],
        }
    )

    profile = profile_dataset(dataframe)

    assert profile["missing_values"] == 2


def test_profile_dataset_returns_column_profiles():
    dataframe = load_csv(DATA_FILE)

    profile = profile_dataset(dataframe)

    assert len(profile["columns"]) == 5
    assert profile["columns"][0]["column"] == "Product"