
"""CSV ingestion utilities for DataPilot."""

from io import BytesIO

import pandas as pd

SUPPORTED_ENCODINGS = ("utf-8-sig", "utf-8", "cp1252", "latin-1")


def load_csv(file) -> pd.DataFrame:
    """Load a CSV file into a pandas DataFrame."""

    if hasattr(file, "getvalue"):
        source = BytesIO(file.getvalue())
    else:
        source = file

    for encoding in SUPPORTED_ENCODINGS:
        try:
            if hasattr(source, "seek"):
                source.seek(0)

            dataframe = pd.read_csv(source, encoding=encoding)

            if len(dataframe.columns) == 0:
                raise ValueError("The CSV file contains no columns.")

            return dataframe

        except UnicodeDecodeError:
            continue

        except pd.errors.EmptyDataError as error:
            raise ValueError("The CSV file is empty.") from error

        except pd.errors.ParserError as error:
            raise ValueError(
                "The CSV file has an invalid structure."
            ) from error

    raise ValueError("Unable to decode the CSV file.")
