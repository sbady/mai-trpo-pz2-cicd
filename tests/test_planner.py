import unittest

import planner

from planner import total_minutes


class TotalMinutesTests(unittest.TestCase):
    def test_adds_work_blocks(self):
        self.assertEqual(total_minutes([25, 10, 15]), 50)

    def test_empty_plan(self):
        self.assertEqual(total_minutes([]), 0)

    def test_rejects_negative_duration(self):
        with self.assertRaises(ValueError):
            total_minutes([25, -1])


class SplitMinutesTests(unittest.TestCase):
    def test_splits_hours_and_minutes(self):
        self.assertEqual(planner.split_minutes(95), (1, 35))

    def test_rejects_negative_duration(self):
        with self.assertRaises(ValueError):
            planner.split_minutes(-1)


class FormatMinutesTests(unittest.TestCase):
    def test_formats_duration(self):
        self.assertEqual(planner.format_minutes(95), "1:35")

    def test_zero_pads_remaining_minutes(self):
        self.assertEqual(planner.format_minutes(5), "0:05")


if __name__ == "__main__":
    unittest.main()
