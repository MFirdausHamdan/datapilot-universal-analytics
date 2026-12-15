
"""Duplicate record handling utilities for DataPilot."""

import pandas as pd


def handle_duplicates(
    dataframe: pd.DataFrame,
    keep: str = "first",
    subset: list[str] | None = None,
) -> tuple[pd.DataFrame, dict]:
    """Remove duplicate records without modifying the original DataFrame."""

    cleaned_dataframe = dataframe.copy()

    if subset is not None:
        invalid_columns = [
            column
            for column in subset
            if column not in cleaned_dataframe.columns
        ]

        if invalid_columns:
            raise ValueError(
                f"Unknown columns: {invalid_columns}"
            )

    if keep not in {"first", "last", False}:
        raise ValueError(
            "Invalid keep strategy. Use 'first', 'last', or False."
        )

    duplicate_count = int(
        cleaned_dataframe.duplicated(
            subset=subset,
            keep=False,
        ).sum()
    )

    cleaned_dataframe = cleaned_dataframe.drop_duplicates(
        subset=subset,
        keep=keep,
    )

    remaining_duplicates = int(
        cleaned_dataframe.duplicated(
            subset=subset,
            keep=False,
        ).sum()
    )

    summary = {
        "rows_before": len(dataframe),
        "rows_after": len(cleaned_dataframe),
        "duplicate_rows_before": duplicate_count,
        "duplicate_rows_after": remaining_duplicates,
        "rows_removed": len(dataframe) - len(cleaned_dataframe),
        "keep_strategy": keep,
        "selected_columns": subset,
    }

    return cleaned_dataframe, summary
