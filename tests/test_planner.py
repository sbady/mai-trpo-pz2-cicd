import unittest

from planner import total_minutes


class TotalMinutesTests(unittest.TestCase):
    def test_adds_work_blocks(self):
        self.assertEqual(total_minutes([25, 10, 15]), 50)

    def test_empty_plan(self):
        self.assertEqual(total_minutes([]), 0)

    def test_rejects_negative_duration(self):
        with self.assertRaises(ValueError):
            total_minutes([25, -1])


if __name__ == "__main__":
    unittest.main()
