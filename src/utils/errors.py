class AuditorError(Exception):
    """Base exception for the application."""
    pass

class InputProcessingError(AuditorError):
    """Raised when processing input files fails."""
    pass

class LLMGenerationError(AuditorError):
    """Raised when LLM fails to generate valid output."""
    pass

class SchemaValidationError(AuditorError):
    """Raised when JSON does not match the Pydantic schema."""
    pass

