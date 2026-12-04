import unittest

from pagination import page_items


class PageInputsTest(unittest.TestCase):
    def test_page_numbers_start_at_one(self):
        with self.assertRaises(ValueError):
            page_items(["first"], 0, 1)

    def test_page_size_must_be_positive(self):
        with self.assertRaises(ValueError):
            page_items(["first"], 1, -1)
