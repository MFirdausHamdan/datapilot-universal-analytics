
"""Tests for DataPilot data transformation utilities."""

import pandas as pd
import pytest

from datapilot.cleaning.transformations import create_calculated_column


def test_create_calculated_column_addition():
    dataframe = pd.DataFrame(
        {
            "Price": [10.0, 20.0],
            "Quantity": [5, 3],
        }
    )

    transformed, summary = create_calculated_column(
        dataframe,
        new_column="Total",
        source_columns=["Price", "Quantity"],
        operation="add",
    )

    assert transformed["Total"].tolist() == [15.0, 23.0]
    assert summary["operation"] == "add"


def test_create_calculated_column_subtraction():
    dataframe = pd.DataFrame(
        {
            "Revenue": [100, 200],
            "Cost": [40, 80],
        }
    )

    transformed, _summary = create_calculated_column(
        dataframe,
        new_column="Profit",
        source_columns=["Revenue", "Cost"],
        operation="subtract",
    )

    assert transformed["Profit"].tolist() == [60, 120]


def test_create_calculated_column_multiplication():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    transformed, _summary = create_calculated_column(
        dataframe,
        new_column="Total",
        source_columns=["Price", "Quantity"],
        operation="multiply",
    )

    assert transformed["Total"].tolist() == [50, 60]


def test_create_calculated_column_division():
    dataframe = pd.DataFrame(
        {
            "Total": [100, 200],
            "Quantity": [5, 4],
        }
    )

    transformed, _summary = create_calculated_column(
        dataframe,
        new_column="UnitPrice",
        source_columns=["Total", "Quantity"],
        operation="divide",
    )

    assert transformed["UnitPrice"].tolist() == [20.0, 50.0]


def test_original_dataframe_is_preserved():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    create_calculated_column(
        dataframe,
        "Total",
        ["Price", "Quantity"],
        "multiply",
    )

    assert "Total" not in dataframe.columns


def test_existing_column_name_raises_error():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "Price",
            ["Price", "Quantity"],
            "multiply",
        )


def test_invalid_source_column_raises_error():
    dataframe = pd.DataFrame(
        {"Price": [10, 20]}
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "Total",
            ["Price", "Unknown"],
            "multiply",
        )


def test_invalid_operation_raises_error():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "Total",
            ["Price", "Quantity"],
            "power",
        )


def test_division_by_zero_raises_error():
    dataframe = pd.DataFrame(
        {
            "Total": [100, 200],
            "Quantity": [5, 0],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "UnitPrice",
            ["Total", "Quantity"],
            "divide",
        )


def test_non_numeric_column_raises_error():
    dataframe = pd.DataFrame(
        {
            "Price": ["10", "20"],
            "Quantity": [5, 3],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "Total",
            ["Price", "Quantity"],
            "multiply",
        )


def test_invalid_number_of_source_columns_raises_error():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            "Total",
            ["Price"],
            "multiply",
        )


def test_empty_new_column_name_raises_error():
    dataframe = pd.DataFrame(
        {
            "Price": [10, 20],
            "Quantity": [5, 3],
        }
    )

    with pytest.raises(ValueError):
        create_calculated_column(
            dataframe,
            " ",
            ["Price", "Quantity"],
            "multiply",
        )
