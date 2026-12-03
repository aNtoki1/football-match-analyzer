import unittest

from football_analyzer.analytics import calculate_analytics, match_outcome


class AnalyticsTests(unittest.TestCase):
    def setUp(self):
        self.matches = [
            {"opponent_name": "Falcons", "goals_scored": 2, "goals_conceded": 1,
             "possession_percentage": 60, "shots_on_target": 5},
            {"opponent_name": "Wolves", "goals_scored": 1, "goals_conceded": 1,
             "possession_percentage": 50, "shots_on_target": 3},
            {"opponent_name": "Tigers", "goals_scored": 0, "goals_conceded": 2,
             "possession_percentage": 45, "shots_on_target": 1},
        ]

    def test_match_outcomes(self):
        self.assertEqual(match_outcome(self.matches[0]), "Win")
        self.assertEqual(match_outcome(self.matches[1]), "Draw")
        self.assertEqual(match_outcome(self.matches[2]), "Loss")

    def test_summary_statistics(self):
        stats = calculate_analytics(self.matches)
        self.assertEqual(stats["total_matches"], 3)
        self.assertEqual(stats["wins"], 1)
        self.assertEqual(stats["draws"], 1)
        self.assertEqual(stats["losses"], 1)
        self.assertAlmostEqual(stats["win_rate"], 100 / 3)
        self.assertAlmostEqual(stats["average_goals_scored"], 1.0)
        self.assertAlmostEqual(stats["average_goals_conceded"], 4 / 3)
        self.assertEqual(stats["goal_difference"], -1)

    def test_empty_dataset(self):
        stats = calculate_analytics([])
        self.assertEqual(stats["total_matches"], 0)
        self.assertEqual(stats["win_rate"], 0.0)


if __name__ == "__main__":
    unittest.main()
