import tempfile
import unittest
from pathlib import Path

from football_analyzer.storage import load_matches, save_matches


class StorageTests(unittest.TestCase):
    def test_save_and_load_round_trip(self):
        matches = [{
            "opponent_name": "United",
            "goals_scored": 3,
            "goals_conceded": 2,
            "possession_percentage": 57.5,
            "shots_on_target": 7,
        }]
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "matches.csv"
            save_matches(matches, file_path)
            self.assertEqual(load_matches(file_path), matches)

    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(load_matches(Path(folder) / "missing.csv"), [])


if __name__ == "__main__":
    unittest.main()
