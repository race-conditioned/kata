# py: write a simple function and test it with unittest

import unittest


def int_min(a: int, b: int) -> int:
    """Return the smaller of two integers."""
    return a if a < b else b


class TestIntMin(unittest.TestCase):
    def test_positive_numbers(self):
        self.assertEqual(int_min(5, 10), 5)

    def test_negative_numbers(self):
        self.assertEqual(int_min(-3, -7), -7)

    def test_mixed_numbers(self):
        self.assertEqual(int_min(-1, 2), -1)

    def test_equal_numbers(self):
        self.assertEqual(int_min(3, 3), 3)


if __name__ == "__main__":
    unittest.main()

