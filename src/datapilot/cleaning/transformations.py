
"""Data transformation utilities for DataPilot."""

import pandas as pd


def create_calculated_column(
    dataframe: pd.DataFrame,
    new_column: str,
    source_columns: list[str],
    operation: str,
) -> tuple[pd.DataFrame, dict]:
    """Create a calculated column using existing numeric columns."""

    if not new_column.strip():
        raise ValueError("New column name cannot be empty.")

    if new_column in dataframe.columns:
        raise ValueError(
            f"Column '{new_column}' already exists."
        )

    if len(source_columns) != 2:
        raise ValueError(
            "Exactly two source columns are required."
        )

    invalid_columns = [
        column
        for column in source_columns
        if column not in dataframe.columns
    ]

    if invalid_columns:
        raise ValueError(
            f"Unknown columns: {invalid_columns}"
        )

    supported_operations = {
        "add",
        "subtract",
        "multiply",
        "divide",
    }

    if operation not in supported_operations:
        raise ValueError(
            "Unsupported operation. Use add, subtract, "
            "multiply, or divide."
        )

    first_column, second_column = source_columns

    for column in source_columns:
        if not pd.api.types.is_numeric_dtype(dataframe[column]):
            raise ValueError(
                f"Column '{column}' must contain numeric data."
            )

    cleaned_dataframe = dataframe.copy()

    if operation == "add":
        cleaned_dataframe[new_column] = (
            cleaned_dataframe[first_column]
            + cleaned_dataframe[second_column]
        )

    elif operation == "subtract":
        cleaned_dataframe[new_column] = (
            cleaned_dataframe[first_column]
            - cleaned_dataframe[second_column]
        )

    elif operation == "multiply":
        cleaned_dataframe[new_column] = (
            cleaned_dataframe[first_column]
            * cleaned_dataframe[second_column]
        )

    elif operation == "divide":
        if (cleaned_dataframe[second_column] == 0).any():
            raise ValueError(
                "Division by zero is not allowed."
            )

        cleaned_dataframe[new_column] = (
            cleaned_dataframe[first_column]
            / cleaned_dataframe[second_column]
        )

    summary = {
        "new_column": new_column,
        "source_columns": source_columns,
        "operation": operation,
        "rows_processed": len(cleaned_dataframe),
    }

    return cleaned_dataframe, summary
