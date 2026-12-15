
"""Export pandas DataFrames to supported file formats."""

from pathlib import Path

import pandas as pd


SUPPORTED_FORMATS = {"csv", "xlsx"}


def export_dataframe(
    dataframe: pd.DataFrame,
    file_path: str | Path,
    file_format: str | None = None,
) -> Path:
    """Export a DataFrame to CSV or Excel."""

    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not isinstance(file_path, (str, Path)) or not str(file_path).strip():
        raise ValueError("File path cannot be empty.")

    destination = Path(file_path)

    # Validate destination before checking file format.
    if destination.is_dir():
        raise IsADirectoryError(
            f"Destination is a directory: {destination}"
        )

    if not destination.parent.exists():
        raise FileNotFoundError(
            f"Destination directory does not exist: {destination.parent}"
        )

    selected_format = (
        file_format.lower().strip()
        if isinstance(file_format, str)
        else destination.suffix.lower().lstrip(".")
    )

    if selected_format not in SUPPORTED_FORMATS:
        raise ValueError(
            f"Unsupported export format: {selected_format}. "
            "Supported formats are CSV and XLSX."
        )

    if destination.suffix.lower() != f".{selected_format}":
        raise ValueError(
            "File extension must match the selected export format."
        )

    if selected_format == "csv":
        dataframe.to_csv(destination, index=False)

    elif selected_format == "xlsx":
        dataframe.to_excel(
            destination,
            index=False,
            engine="openpyxl",
        )

    return destination
