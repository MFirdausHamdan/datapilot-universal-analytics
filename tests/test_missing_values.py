
"""Tests for DataPilot missing value handling."""

import pandas as pd
import pytest

from datapilot.cleaning.missing_values import handle_missing_values


def test_drop_rows_with_missing_values():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None, "Abu"],
            "Age": [25, 30, 35],
        }
    )

    cleaned, summary = handle_missing_values(dataframe)

    assert len(cleaned) == 2
    assert summary["missing_handled"] == 1
    assert summary["rows_after"] == 2


def test_fill_missing_values():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None, "Abu"],
            "Age": [25, 30, 35],
        }
    )

    cleaned, summary = handle_missing_values(
        dataframe,
        strategy="fill_value",
        fill_value="Unknown",
        columns=["Name"],
    )

    assert cleaned["Name"].iloc[1] == "Unknown"
    assert summary["missing_after"] == 0


def test_original_dataframe_is_preserved():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None],
        }
    )

    handle_missing_values(dataframe)

    assert pd.isna(dataframe["Name"].iloc[1])


def test_clean_selected_columns_only():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu", None],
            "Age": [25, None, 35],
        }
    )

    cleaned, summary = handle_missing_values(
        dataframe,
        columns=["Name"],
    )

    assert len(cleaned) == 2
    assert cleaned["Age"].isna().sum() == 1
    assert summary["missing_handled"] == 1


def test_fill_value_requires_a_value():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None],
        }
    )

    with pytest.raises(ValueError):
        handle_missing_values(
            dataframe,
            strategy="fill_value",
        )


def test_invalid_strategy_raises_error():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None],
        }
    )

    with pytest.raises(ValueError):
        handle_missing_values(
            dataframe,
            strategy="invalid",
        )


def test_invalid_column_raises_error():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", None],
        }
    )

    with pytest.raises(ValueError):
        handle_missing_values(
            dataframe,
            columns=["Unknown"],
        )
