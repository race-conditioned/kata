# py: write parameterized tests with pytest for a simple multiply function

import pytest


def multiply(a: int, b: int) -> int:
    """Return the product of two integers."""
    return a * b


@pytest.mark.parametrize(
    "a,b,expected",
    [
        (2, 3, 6),
        (-1, 5, -5),
        (0, 10, 0),
        (7, -2, -14),
    ],
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected

