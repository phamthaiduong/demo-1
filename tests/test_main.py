"""Tests for src/main.py"""

import pytest
from src.main import greet, process_data


class TestProcessData:
    def test_should_return_none_when_input_empty(self) -> None:
        assert process_data("") is None

    def test_should_return_none_when_whitespace_only(self) -> None:
        assert process_data("   ") is None

    def test_should_strip_whitespace(self) -> None:
        result = process_data("  hello  ")
        assert result == "hello"

    def test_should_truncate_when_exceeds_max_length(self) -> None:
        result = process_data("hello world", max_length=5)
        assert result == "hello"

    def test_should_raise_when_max_length_negative(self) -> None:
        with pytest.raises(ValueError, match="non-negative"):
            process_data("test", max_length=-1)


class TestGreet:
    def test_should_return_greeting(self) -> None:
        assert greet("Duong") == "Hello, Duong!"

    def test_should_raise_when_name_empty(self) -> None:
        with pytest.raises(ValueError, match="empty"):
            greet("")
