"""Custom exceptions for the todo application."""

class ValidationError(Exception):
    """Raised when validation fails."""
    pass


class FileNotAccessibleError(Exception):
    """Raised when the task file is not accessible."""
    pass


class CorruptedDataError(Exception):
    """Raised when the task file contains corrupted data."""
    pass


class FileWriteError(Exception):
    """Raised when writing to the task file fails."""
    pass