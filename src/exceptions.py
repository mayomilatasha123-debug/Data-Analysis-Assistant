class ProjectError(Exception):
    """Base class for all project errors."""


class DataSourceError(ProjectError):
    """Raised when a data file cannot be found or read."""


class DataValidationError(ProjectError):
    """Raised when a table fails a quality check."""
