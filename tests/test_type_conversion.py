
"""Tests for DataPilot data type conversion."""

import pandas as pd
import pytest

from datapilot.cleaning.type_conversion import convert_column_type


def test_convert_text_to_string():
    dataframe = pd.DataFrame({"Code": [123, 456]})

    converted, summary = convert_column_type(
        dataframe,
        "Code",
        "string",
    )

    assert str(converted["Code"].dtype) == "string"
    assert summary["target_type"] == "string"


def test_convert_text_to_integer():
    dataframe = pd.DataFrame({"Age": ["25", "30", "35"]})

    converted, _summary = convert_column_type(
        dataframe,
        "Age",
        "integer",
    )

    assert str(converted["Age"].dtype) == "Int64"
    assert converted["Age"].tolist() == [25, 30, 35]


def test_convert_text_to_float():
    dataframe = pd.DataFrame({"Price": ["10.50", "20.75"]})

    converted, _summary = convert_column_type(
        dataframe,
        "Price",
        "float",
    )

    assert converted["Price"].tolist() == [10.50, 20.75]
    assert str(converted["Price"].dtype) == "float64"


def test_convert_text_to_datetime():
    dataframe = pd.DataFrame(
        {"Date": ["2026-01-15", "2026-02-20"]}
    )

    converted, summary = convert_column_type(
        dataframe,
        "Date",
        "datetime",
    )

    assert pd.api.types.is_datetime64_any_dtype(converted["Date"])
    assert summary["target_type"] == "datetime"


def test_convert_datetime_with_custom_format():
    dataframe = pd.DataFrame(
        {"Date": ["15/01/2026", "20/02/2026"]}
    )

    converted, _summary = convert_column_type(
        dataframe,
        "Date",
        "datetime",
        date_format="%d/%m/%Y",
    )

    assert converted["Date"].iloc[0] == pd.Timestamp("2026-01-15")


def test_original_dataframe_is_preserved():
    dataframe = pd.DataFrame({"Age": ["25", "30"]})

    convert_column_type(dataframe, "Age", "integer")

    assert dataframe["Age"].tolist() == ["25", "30"]


def test_unknown_column_raises_error():
    dataframe = pd.DataFrame({"Age": ["25", "30"]})

    with pytest.raises(ValueError):
        convert_column_type(dataframe, "Unknown", "integer")


def test_invalid_target_type_raises_error():
    dataframe = pd.DataFrame({"Age": ["25", "30"]})

    with pytest.raises(ValueError):
        convert_column_type(dataframe, "Age", "boolean")


def test_invalid_numeric_conversion_raises_error():
    dataframe = pd.DataFrame({"Age": ["25", "unknown"]})

    with pytest.raises(ValueError):
        convert_column_type(dataframe, "Age", "integer")


def test_invalid_datetime_conversion_raises_error():
    dataframe = pd.DataFrame({"Date": ["not-a-date"]})

    with pytest.raises(ValueError):
        convert_column_type(dataframe, "Date", "datetime")
