import unittest
from jobs.railway_radar import score

class TestRailwayRadarScore(unittest.TestCase):
    def test_score_recent_low_competition(self):
        # Item with 3 hours and 0 replies should be considered hot and low competition
        item = {"t": "3h 0 repl"}
        s, notes = score(item)
        self.assertGreaterEqual(s, 3)
        self.assertIn("数小时内", notes)
        self.assertIn("竞争低", notes)

    def test_score_old_high_competition(self):
        # Item with 5 days and 10 replies should be penalized
        item = {"t": "5d 10 repl"}
        s, notes = score(item)
        self.assertLess(s, 0)
        self.assertIn("陈旧", notes)
        self.assertIn("已10回复", notes)

if __name__ == "__main__":
    unittest.main()