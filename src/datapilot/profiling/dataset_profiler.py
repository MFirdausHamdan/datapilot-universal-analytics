"""Dataset profiling utilities for DataPilot."""

import pandas as pd


def profile_dataset(dataframe: pd.DataFrame) -> dict:
    """Generate a basic profile of a pandas DataFrame."""

    column_profiles = []

    for column in dataframe.columns:
        series = dataframe[column]

        column_profiles.append(
            {
                "column": column,
                "data_type": str(series.dtype),
                "non_null_count": int(series.count()),
                "missing_count": int(series.isna().sum()),
                "unique_count": int(series.nunique()),
            }
        )

    return {
        "total_rows": len(dataframe),
        "total_columns": len(dataframe.columns),
        "memory_usage_bytes": int(
            dataframe.memory_usage(deep=True).sum()
        ),
        "duplicate_rows": int(dataframe.duplicated().sum()),
        "missing_values": int(dataframe.isna().sum().sum()),
        "columns": column_profiles,
    }