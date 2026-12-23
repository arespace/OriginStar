"""Tests for the greeting module."""

import unittest

from greeting import greet


class TestGreet(unittest.TestCase):
    def test_english_name(self):
        self.assertEqual(greet("Alice"), "Hello, Alice!")

    def test_chinese_name(self):
        self.assertEqual(greet("小明"), "Hello, 小明!")

    def test_empty_name(self):
        self.assertEqual(greet(""), "Hello, !")


if __name__ == "__main__":
    unittest.main()
