"""Tests for DataPilot data quality assessment."""

import pandas as pd

from datapilot.quality.quality_checker import assess_data_quality


def test_returns_dictionary():
    dataframe = pd.DataFrame({"Name": ["Ali", "Abu"]})

    result = assess_data_quality(dataframe)

    assert isinstance(result, dict)


def test_counts_total_rows_and_columns():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu"],
            "Age": [25, 30],
        }
    )

    result = assess_data_quality(dataframe)

    assert result["total_rows"] == 2
    assert result["total_columns"] == 2


def test_detects_missing_values():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None],
            "Age": [25, 30],
        }
    )

    result = assess_data_quality(dataframe)

    assert result["missing_values"] == 1
    assert result["missing_percentage"] == 25.0


def test_detects_duplicate_rows():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu", "Ali"],
            "Age": [25, 30, 25],
        }
    )

    result = assess_data_quality(dataframe)

    assert result["duplicate_rows"] == 1


def test_returns_column_quality_details():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu", None],
        }
    )

    result = assess_data_quality(dataframe)

    assert result["columns"][0]["column"] == "Name"
    assert result["columns"][0]["missing_count"] == 1
    assert result["columns"][0]["missing_percentage"] == 33.33