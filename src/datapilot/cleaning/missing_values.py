
"""Missing value handling utilities for DataPilot."""

import pandas as pd


def handle_missing_values(
    dataframe: pd.DataFrame,
    strategy: str = "drop_rows",
    fill_value: object = None,
    columns: list[str] | None = None,
) -> tuple[pd.DataFrame, dict]:
    """Handle missing values without modifying the original DataFrame."""

    cleaned_dataframe = dataframe.copy()

    selected_columns = columns or list(cleaned_dataframe.columns)

    invalid_columns = [
        column
        for column in selected_columns
        if column not in cleaned_dataframe.columns
    ]

    if invalid_columns:
        raise ValueError(
            f"Unknown columns: {invalid_columns}"
        )

    missing_before = int(
        cleaned_dataframe[selected_columns].isna().sum().sum()
    )

    if strategy == "drop_rows":
        cleaned_dataframe = cleaned_dataframe.dropna(
            subset=selected_columns
        )

    elif strategy == "fill_value":
        if fill_value is None:
            raise ValueError(
                "A fill_value must be provided for this strategy."
            )

        cleaned_dataframe[selected_columns] = (
            cleaned_dataframe[selected_columns].fillna(fill_value)
        )

    else:
        raise ValueError(
            "Unsupported strategy. Use 'drop_rows' or 'fill_value'."
        )

    missing_after = int(
        cleaned_dataframe[selected_columns].isna().sum().sum()
    )

    summary = {
        "strategy": strategy,
        "rows_before": len(dataframe),
        "rows_after": len(cleaned_dataframe),
        "missing_before": missing_before,
        "missing_after": missing_after,
        "missing_handled": missing_before - missing_after,
    }

    return cleaned_dataframe, summary
