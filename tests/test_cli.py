"""Pytest tests for prompt-optimizer-cli - all offline."""

import json
import pytest

from prompt_optimizer.cli import count_tokens


class TestCountTokens:
    """Test the count_tokens function."""

    def test_empty_string(self):
        """Empty string returns 1 (minimum)."""
        assert count_tokens("") == 1

    def test_short_string(self):
        """Short string returns at least 1."""
        assert count_tokens("X") == 1

    def test_proportional_counting(self):
        """Longer string proportional counting."""
        long_text = "a " * 100  # 200 characters
        assert count_tokens(long_text) == 50  # 200 // 4 = 50

    def test_hello_world(self):
        """Hello world is 11 chars, roughly 2-3 tokens."""
        # 11 // 4 = 2, max(2, 1) = 2
        assert count_tokens("Hello world") == 2