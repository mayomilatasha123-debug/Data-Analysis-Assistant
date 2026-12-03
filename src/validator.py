import logging

import pandas as pd

from src.exceptions import DataValidationError

logger = logging.getLogger(__name__)


class Validator:
    """Runs quality checks on one table."""

    def __init__(self, df: pd.DataFrame, name: str) -> None:
        self._df = df
        self.name = name

    @property
    def row_count(self) -> int:
        """Number of rows in the table."""
        return len(self._df)

    def check_not_empty(self) -> None:
        """Raise if the table has no rows."""
        if self._df.empty:
            raise DataValidationError(f"{self.name} has no rows")
        logger.info("check passed check=not_empty table=%s rows=%d", self.name, self.row_count)

    def check_required_columns(self, columns: list[str]) -> None:
        """Raise if any required column is missing."""
        missing = [c for c in columns if c not in self._df.columns]
        if missing:
            raise DataValidationError(f"{self.name} is missing columns: {missing}")
        logger.info("check passed check=required_columns table=%s", self.name)

    def check_no_duplicates(self, column: str) -> None:
        """Raise if a column has repeated values."""
        dupes = int(self._df[column].duplicated().sum())
        if dupes:
            raise DataValidationError(f"{self.name} has {dupes} duplicate values in {column}")
        logger.info("check passed check=no_duplicates table=%s column=%s", self.name, column)

    def count_missing(self) -> pd.Series:
        """Return the number of missing values for each column that has any."""
        counts = self._df.isna().sum()
        return counts[counts > 0]
