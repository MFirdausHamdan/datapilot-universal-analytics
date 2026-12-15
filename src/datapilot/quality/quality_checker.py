"""Data quality assessment utilities for DataPilot."""

import pandas as pd


def assess_data_quality(dataframe: pd.DataFrame) -> dict:
    """Assess basic data quality indicators in a DataFrame."""

    total_rows = len(dataframe)
    total_cells = dataframe.size

    missing_by_column = dataframe.isna().sum()

    missing_percentage = (
        (missing_by_column / total_rows * 100)
        if total_rows > 0
        else missing_by_column.astype(float)
    )

    column_quality = []

    for column in dataframe.columns:
        column_quality.append(
            {
                "column": column,
                "missing_count": int(missing_by_column[column]),
                "missing_percentage": round(
                    float(missing_percentage[column]), 2
                ),
                "duplicate_values": int(
                    dataframe[column].dropna().duplicated().sum()
                ),
                "data_type": str(dataframe[column].dtype),
            }
        )

    return {
        "total_rows": total_rows,
        "total_columns": len(dataframe.columns),
        "total_cells": total_cells,
        "missing_values": int(missing_by_column.sum()),
        "missing_percentage": round(
            float(missing_by_column.sum() / total_cells * 100), 2
        )
        if total_cells > 0
        else 0.0,
        "duplicate_rows": int(dataframe.duplicated().sum()),
        "columns": column_quality,
    }