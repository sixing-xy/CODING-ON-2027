import unittest

from pagination import page_items


class PaginationEdgesTest(unittest.TestCase):
    def test_last_page_can_be_shorter(self):
        self.assertEqual(page_items(["a", "b", "c"], 2, 2), ["c"])

    def test_page_after_last_is_empty(self):
        self.assertEqual(page_items(["a", "b", "c"], 3, 2), [])
