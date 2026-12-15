
"""Data type conversion utilities for DataPilot."""

import pandas as pd


def convert_column_type(
    dataframe: pd.DataFrame,
    column: str,
    target_type: str,
    date_format: str | None = None,
) -> tuple[pd.DataFrame, dict]:
    """Convert a DataFrame column to a selected data type."""

    if column not in dataframe.columns:
        raise ValueError(f"Unknown column: {column}")

    cleaned_dataframe = dataframe.copy()

    supported_types = {
        "string",
        "integer",
        "float",
        "datetime",
    }

    if target_type not in supported_types:
        raise ValueError(
            "Unsupported target type. Use 'string', 'integer', "
            "'float', or 'datetime'."
        )

    original_type = str(dataframe[column].dtype)

    if target_type == "string":
        cleaned_dataframe[column] = (
            cleaned_dataframe[column].astype("string")
        )

    elif target_type == "integer":
        cleaned_dataframe[column] = pd.to_numeric(
            cleaned_dataframe[column],
            errors="raise",
        ).astype("Int64")

    elif target_type == "float":
        cleaned_dataframe[column] = pd.to_numeric(
            cleaned_dataframe[column],
            errors="raise",
        ).astype("float64")

    elif target_type == "datetime":
        cleaned_dataframe[column] = pd.to_datetime(
            cleaned_dataframe[column],
            format=date_format,
            errors="raise",
        )

    summary = {
        "column": column,
        "original_type": original_type,
        "target_type": target_type,
        "resulting_type": str(cleaned_dataframe[column].dtype),
        "rows_converted": len(cleaned_dataframe),
    }

    return cleaned_dataframe, summary
