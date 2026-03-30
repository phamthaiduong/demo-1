---
name: python-patterns
description: Python coding patterns cho project này. Dùng khi viết functions, classes, error handling, hoặc logging.
allowed-tools: Read, Grep, Glob
---

# Python Patterns

## Function template
```python
import logging
from typing import Optional

logger = logging.getLogger(__name__)

def process_data(input_data: str, max_length: int = 100) -> Optional[str]:
    """Process input data and return result.

    Args:
        input_data: Raw string input to process.
        max_length: Maximum allowed length. Defaults to 100.

    Returns:
        Processed string, or None if input is invalid.

    Raises:
        ValueError: If max_length is negative.
    """
    if max_length < 0:
        raise ValueError(f"max_length must be non-negative, got {max_length}")

    if not input_data:
        logger.warning("Empty input received")
        return None

    result = input_data.strip()[:max_length]
    logger.debug("Processed %d chars → %d chars", len(input_data), len(result))
    return result
```

## Test template
```python
import pytest
from src.main import process_data

class TestProcessData:
    def test_should_return_none_when_input_empty(self):
        # Arrange
        input_data = ""

        # Act
        result = process_data(input_data)

        # Assert
        assert result is None

    def test_should_truncate_when_exceeds_max_length(self):
        result = process_data("hello world", max_length=5)
        assert result == "hello"

    def test_should_raise_when_max_length_negative(self):
        with pytest.raises(ValueError, match="non-negative"):
            process_data("test", max_length=-1)
```

## Error handling pattern
```python
# Đúng
try:
    result = risky_operation()
except SpecificError as e:
    logger.error("Operation failed: %s", e)
    raise RuntimeError(f"Could not complete operation: {e}") from e

# Sai — không bắt bare Exception
try:
    result = risky_operation()
except Exception:
    pass
```
