import unittest
from unittest.mock import patch

from football_analyzer.match_input import prompt_int, prompt_non_empty, prompt_percentage


class ValidationTests(unittest.TestCase):
    @patch("builtins.print")
    def test_integer_retries_invalid_and_negative_values(self, _):
        answers = iter(["abc", "-2", "4"])
        result = prompt_int("Number: ", input_fn=lambda _: next(answers))
        self.assertEqual(result, 4)

    @patch("builtins.print")
    def test_percentage_range(self, _):
        answers = iter(["101", "not-a-number", "62.5"])
        result = prompt_percentage("Possession: ", input_fn=lambda _: next(answers))
        self.assertEqual(result, 62.5)

    @patch("builtins.print")
    def test_non_empty_text(self, _):
        answers = iter(["  ", "Arsenal"])
        result = prompt_non_empty("Opponent: ", input_fn=lambda _: next(answers))
        self.assertEqual(result, "Arsenal")


if __name__ == "__main__":
    unittest.main()
