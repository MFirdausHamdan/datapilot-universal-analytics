
"""Data standardisation utilities for DataPilot."""

import pandas as pd


def standardise_text(
    dataframe: pd.DataFrame,
    columns: list[str],
    case: str = "title",
    strip_whitespace: bool = True,
) -> tuple[pd.DataFrame, dict]:
    """Standardise text values in selected DataFrame columns."""

    cleaned_dataframe = dataframe.copy()

    if not columns:
        raise ValueError("At least one column must be selected.")

    invalid_columns = [
        column
        for column in columns
        if column not in cleaned_dataframe.columns
    ]

    if invalid_columns:
        raise ValueError(
            f"Unknown columns: {invalid_columns}"
        )

    supported_cases = {"lower", "upper", "title"}

    if case not in supported_cases:
        raise ValueError(
            "Unsupported case. Use 'lower', 'upper', or 'title'."
        )

    for column in columns:
        if not pd.api.types.is_string_dtype(
            cleaned_dataframe[column].dtype
        ):
            raise ValueError(
                f"Column '{column}' must contain string data."
            )

        values = cleaned_dataframe[column]

        if strip_whitespace:
            values = values.str.strip()

        if case == "lower":
            values = values.str.lower()
        elif case == "upper":
            values = values.str.upper()
        elif case == "title":
            values = values.str.title()

        cleaned_dataframe[column] = values

    summary = {
        "selected_columns": columns,
        "case": case,
        "strip_whitespace": strip_whitespace,
        "rows_processed": len(cleaned_dataframe),
    }

    return cleaned_dataframe, summary
