"""Main module demonstrating Claude Code project structure."""

import logging
from typing import Optional

logger = logging.getLogger(__name__)


def process_data(input_data: str, max_length: int = 100) -> Optional[str]:
    """Process input data and return cleaned result.

    Args:
        input_data: Raw string input to process.
        max_length: Maximum allowed output length. Defaults to 100.

    Returns:
        Processed string, or None if input is empty.

    Raises:
        ValueError: If max_length is negative.
    """
    if max_length < 0:
        raise ValueError(f"max_length must be non-negative, got {max_length}")

    if not input_data or not input_data.strip():
        logger.warning("Empty or whitespace-only input received")
        return None

    result = input_data.strip()[:max_length]
    logger.debug("Processed %d chars → %d chars", len(input_data), len(result))
    return result


def greet(name: str) -> str:
    """Return a greeting message.

    Args:
        name: Name of the person to greet.

    Returns:
        Formatted greeting string.
    """
    if not name:
        raise ValueError("Name cannot be empty")
    return f"Hello, {name}!"
