
"""Tests for DataPilot data export functionality."""

import pandas as pd
import pytest

from datapilot.export.data_exporter import export_dataframe


@pytest.fixture
def sample_dataframe():
    return pd.DataFrame(
        {
            "Name": ["Ali", "Abu", "Siti"],
            "Age": [25, 30, 28],
            "Salary": [2500.50, 3200.00, 2800.75],
        }
    )


def test_export_dataframe_to_csv(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.csv"

    result = export_dataframe(sample_dataframe, file_path)

    assert result == file_path
    assert file_path.exists()

    exported = pd.read_csv(file_path)

    pd.testing.assert_frame_equal(exported, sample_dataframe)


def test_export_dataframe_to_excel(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.xlsx"

    result = export_dataframe(sample_dataframe, file_path)

    assert result == file_path
    assert file_path.exists()

    exported = pd.read_excel(file_path)

    pd.testing.assert_frame_equal(exported, sample_dataframe)


def test_export_csv_with_explicit_format(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.csv"

    result = export_dataframe(
        sample_dataframe,
        file_path,
        file_format="csv",
    )

    assert result == file_path
    assert file_path.exists()


def test_export_excel_with_explicit_format(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.xlsx"

    result = export_dataframe(
        sample_dataframe,
        file_path,
        file_format="xlsx",
    )

    assert result == file_path
    assert file_path.exists()


def test_export_format_is_case_insensitive(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.csv"

    result = export_dataframe(
        sample_dataframe,
        file_path,
        file_format="CSV",
    )

    assert result == file_path
    assert file_path.exists()


def test_unsupported_format_raises_error(tmp_path, sample_dataframe):
    file_path = tmp_path / "output.json"

    with pytest.raises(ValueError, match="Unsupported export format"):
        export_dataframe(sample_dataframe, file_path)


def test_mismatched_file_extension_raises_error(
    tmp_path,
    sample_dataframe,
):
    file_path = tmp_path / "output.csv"

    with pytest.raises(ValueError, match="File extension"):
        export_dataframe(
            sample_dataframe,
            file_path,
            file_format="xlsx",
        )


def test_missing_directory_raises_error(sample_dataframe):
    file_path = "missing_directory/output.csv"

    with pytest.raises(FileNotFoundError):
        export_dataframe(sample_dataframe, file_path)


def test_empty_file_path_raises_error(sample_dataframe):
    with pytest.raises(ValueError, match="File path"):
        export_dataframe(sample_dataframe, "")


def test_non_dataframe_input_raises_error(tmp_path):
    file_path = tmp_path / "output.csv"

    with pytest.raises(TypeError, match="pandas DataFrame"):
        export_dataframe(
            {"Name": ["Ali"]},
            file_path,
        )


def test_export_dataframe_to_directory_raises_error(
    tmp_path,
    sample_dataframe,
):
    with pytest.raises(IsADirectoryError):
        export_dataframe(sample_dataframe, tmp_path)


def test_export_empty_dataframe_to_csv(tmp_path):
    dataframe = pd.DataFrame(
        columns=["Name", "Age", "Salary"]
    )

    file_path = tmp_path / "empty.csv"

    result = export_dataframe(dataframe, file_path)

    assert result == file_path
    assert file_path.exists()

    exported = pd.read_csv(file_path)

    assert exported.empty
    assert list(exported.columns) == ["Name", "Age", "Salary"]