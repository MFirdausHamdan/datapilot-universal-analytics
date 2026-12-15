
"""Tests for DataPilot cleaning history."""

from datetime import datetime

import pytest

from datapilot.history.cleaning_history import CleaningHistory


def test_initial_history_is_empty():
    history = CleaningHistory()

    assert history.get_history() == []
    assert len(history) == 0


def test_add_cleaning_record():
    history = CleaningHistory()

    record = history.add_record(
        operation="remove_duplicates",
        columns=["Name", "Age"],
        rows_affected=5,
    )

    assert record.operation == "remove_duplicates"
    assert record.columns == ["Name", "Age"]
    assert record.rows_affected == 5
    assert len(history) == 1


def test_record_has_valid_timestamp():
    history = CleaningHistory()

    record = history.add_record(
        operation="standardisation",
        columns=["Name"],
        rows_affected=3,
    )

    timestamp = datetime.fromisoformat(record.timestamp)

    assert timestamp.tzinfo is not None


def test_get_history_returns_all_records():
    history = CleaningHistory()

    history.add_record("remove_duplicates", ["Name"], 5)
    history.add_record("fill_missing_values", ["Age"], 3)

    records = history.get_history()

    assert len(records) == 2
    assert records[0]["operation"] == "remove_duplicates"
    assert records[1]["operation"] == "fill_missing_values"


def test_get_summary():
    history = CleaningHistory()

    history.add_record("remove_duplicates", ["Name"], 5)
    history.add_record("remove_duplicates", ["Email"], 3)
    history.add_record("standardisation", ["City"], 2)

    summary = history.get_summary()

    assert summary["total_operations"] == 3
    assert summary["total_rows_affected"] == 10
    assert summary["operation_counts"] == {
        "remove_duplicates": 2,
        "standardisation": 1,
    }


def test_empty_history_summary():
    history = CleaningHistory()

    summary = history.get_summary()

    assert summary["total_operations"] == 0
    assert summary["total_rows_affected"] == 0
    assert summary["operation_counts"] == {}


def test_clear_history():
    history = CleaningHistory()

    history.add_record("remove_duplicates", ["Name"], 5)
    history.clear_history()

    assert history.get_history() == []
    assert len(history) == 0


def test_invalid_empty_operation_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("", ["Name"], 5)


def test_invalid_columns_type_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("standardisation", "Name", 5)


def test_empty_column_name_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("standardisation", [""], 5)


def test_negative_rows_affected_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("remove_duplicates", ["Name"], -1)


def test_non_integer_rows_affected_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("remove_duplicates", ["Name"], 2.5)


def test_boolean_rows_affected_raises_error():
    history = CleaningHistory()

    with pytest.raises(ValueError):
        history.add_record("remove_duplicates", ["Name"], True)


def test_original_columns_list_is_preserved():
    history = CleaningHistory()
    columns = ["Name", "Age"]

    history.add_record("standardisation", columns, 3)
    columns.append("Email")

    records = history.get_history()

    assert records[0]["columns"] == ["Name", "Age"]


def test_returned_history_does_not_modify_internal_records():
    history = CleaningHistory()

    history.add_record("standardisation", ["Name"], 3)

    records = history.get_history()
    records.clear()

    assert len(history) == 1
