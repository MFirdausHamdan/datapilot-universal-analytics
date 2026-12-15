
"""Track and summarise data-cleaning operations."""

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass
class CleaningRecord:
    """Store details about one data-cleaning operation."""

    operation: str
    columns: list[str]
    rows_affected: int
    timestamp: str


class CleaningHistory:
    """Maintain a history of data-cleaning operations."""

    def __init__(self) -> None:
        """Initialise an empty cleaning history."""
        self._records: list[CleaningRecord] = []

    def add_record(
        self,
        operation: str,
        columns: list[str],
        rows_affected: int,
    ) -> CleaningRecord:
        """Add a cleaning operation to the history."""

        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("Operation name cannot be empty.")

        if not isinstance(columns, list):
            raise ValueError("Columns must be provided as a list.")

        if not all(isinstance(column, str) and column.strip() for column in columns):
            raise ValueError("Column names must be non-empty strings.")

        if isinstance(rows_affected, bool) or not isinstance(rows_affected, int):
            raise ValueError("Rows affected must be an integer.")

        if rows_affected < 0:
            raise ValueError("Rows affected cannot be negative.")

        record = CleaningRecord(
            operation=operation.strip(),
            columns=columns.copy(),
            rows_affected=rows_affected,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

        self._records.append(record)

        return record

    def get_history(self) -> list[dict[str, Any]]:
        """Return all cleaning records."""
        return [asdict(record) for record in self._records]

    def get_summary(self) -> dict[str, Any]:
        """Return a summary of cleaning activities."""

        total_operations = len(self._records)

        total_rows_affected = sum(
            record.rows_affected for record in self._records
        )

        operation_counts: dict[str, int] = {}

        for record in self._records:
            operation_counts[record.operation] = (
                operation_counts.get(record.operation, 0) + 1
            )

        return {
            "total_operations": total_operations,
            "total_rows_affected": total_rows_affected,
            "operation_counts": operation_counts,
        }

    def clear_history(self) -> None:
        """Remove all cleaning records."""
        self._records.clear()

    def __len__(self) -> int:
        """Return the number of recorded operations."""
        return len(self._records)
