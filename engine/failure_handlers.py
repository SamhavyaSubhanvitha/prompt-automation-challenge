class CritiGuardError(Exception):
    """Base class for expected application failures."""


class InputRejectedError(CritiGuardError):
    """Raised when a user scenario fails input checks."""


class ConfigurationError(CritiGuardError):
    """Raised when required configuration is missing."""


class LLMExecutionError(CritiGuardError):
    """Raised when the model call or structured parsing fails."""
