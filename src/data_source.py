import logging
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd

from src.config import Settings
from src.exceptions import DataSourceError

logger = logging.getLogger(__name__)


class DataSource(ABC):
    """Base class for anything that can load a table."""

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(path={str(self.path)!r})"

    @abstractmethod
    def load(self) -> pd.DataFrame:
        """Return the data as a DataFrame."""


class CSVSource(DataSource):
    """Reads a CSV file."""

    def load(self) -> pd.DataFrame:
        """Load the CSV file, or raise DataSourceError."""
        if not self.path.exists():
            logger.error("file not found path=%s", self.path)
            raise DataSourceError(f"File not found: {self.path}")
        try:
            df = pd.read_csv(self.path)
        except (pd.errors.ParserError, pd.errors.EmptyDataError) as e:
            raise DataSourceError(f"Could not read {self.path}") from e
        logger.info("loaded path=%s rows=%d cols=%d", self.path, len(df), df.shape[1])
        return df

    @classmethod
    def from_settings(cls, settings: Settings, table: str) -> "CSVSource":
        """Create a source for a named table from the settings."""
        return cls(settings.table_path(table))
