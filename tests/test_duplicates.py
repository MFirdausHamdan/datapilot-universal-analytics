
"""Tests for DataPilot duplicate record handling."""

import pandas as pd
import pytest

from datapilot.cleaning.duplicates import handle_duplicates


def test_removes_duplicate_rows():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu", "Ali"],
            "Age": [25, 30, 25],
        }
    )

    cleaned, summary = handle_duplicates(dataframe)

    assert len(cleaned) == 2
    assert summary["rows_removed"] == 1


def test_keeps_first_occurrence():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali"],
            "Age": [25, 30],
        }
    )

    cleaned, _summary = handle_duplicates(
        dataframe,
        keep="first",
        subset=["Name"],
    )

    assert len(cleaned) == 1
    assert cleaned.iloc[0]["Age"] == 25


def test_keeps_last_occurrence():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali"],
            "Age": [25, 30],
        }
    )

    cleaned, _summary = handle_duplicates(
        dataframe,
        keep="last",
        subset=["Name"],
    )

    assert len(cleaned) == 1
    assert cleaned.iloc[0]["Age"] == 30


def test_removes_all_duplicate_occurrences():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali", "Abu"],
            "Age": [25, 25, 30],
        }
    )

    cleaned, _summary = handle_duplicates(
        dataframe,
        keep=False,
    )

    assert len(cleaned) == 1
    assert cleaned.iloc[0]["Name"] == "Abu"


def test_detects_duplicates_using_selected_columns():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali", "Abu"],
            "Age": [25, 30, 35],
        }
    )

    cleaned, summary = handle_duplicates(
        dataframe,
        subset=["Name"],
    )

    assert len(cleaned) == 2
    assert summary["rows_removed"] == 1


def test_original_dataframe_is_preserved():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali"],
        }
    )

    handle_duplicates(dataframe)

    assert len(dataframe) == 2


def test_invalid_keep_strategy_raises_error():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Ali"],
        }
    )

    with pytest.raises(ValueError):
        handle_duplicates(
            dataframe,
            keep="invalid",
        )


def test_invalid_subset_column_raises_error():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu"],
        }
    )

    with pytest.raises(ValueError):
        handle_duplicates(
            dataframe,
            subset=["Unknown"],
        )


def test_no_duplicates_returns_unchanged_rows():
    dataframe = pd.DataFrame(
        {
            "Name": ["Ali", "Abu"],
            "Age": [25, 30],
        }
    )

    cleaned, summary = handle_duplicates(dataframe)

    assert len(cleaned) == 2
    assert summary["rows_removed"] == 0
    assert summary["duplicate_rows_before"] == 0
