"""Errors for external input and diagnostic logging."""


class InvalidInputTypeError(ValueError):
    """A parsed value has the wrong type for the input schema.

    Retain the ValueError contract used by callers to report invalid data.
    """


class RedactedError(Exception):
    """Retain only the failure type for debug logs at plug-in boundaries.

    Exception text, tracebacks and chained errors can contain credentials,
    private URLs or file contents. Never attach the original exception.
    """

    def __init__(self, error: Exception) -> None:
        super().__init__(type(error).__name__)
