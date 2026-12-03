"""Input helpers and validation for match records."""
from typing import Callable, Optional


def prompt_non_empty(prompt: str, input_fn: Callable[[str], str] = input) -> str:
    while True:
        value = input_fn(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def prompt_int(
    prompt: str,
    minimum: int = 0,
    input_fn: Callable[[str], str] = input,
) -> int:
    while True:
        raw = input_fn(prompt).strip()
        try:
            value = int(raw)
            if value < minimum:
                print(f"Please enter a whole number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number (for example: 3).")


def prompt_percentage(
    prompt: str,
    minimum: float = 0.0,
    maximum: float = 100.0,
    input_fn: Callable[[str], str] = input,
) -> float:
    while True:
        raw = input_fn(prompt).strip()
        try:
            value = float(raw)
            if not minimum <= value <= maximum:
                print(f"Please enter a number between {minimum:g} and {maximum:g}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number (for example: 54.5).")


def collect_match(input_fn: Callable[[str], str] = input) -> dict:
    """Collect and validate one match record."""
    print("\n--- Add Match Data ---")
    opponent = prompt_non_empty("Opponent team name: ", input_fn)
    scored = prompt_int("Goals scored: ", 0, input_fn)
    conceded = prompt_int("Goals conceded: ", 0, input_fn)
    possession = prompt_percentage("Possession percentage (0-100): ", 0, 100, input_fn)
    shots = prompt_int("Shots on target: ", 0, input_fn)

    return {
        "opponent_name": opponent,
        "goals_scored": scored,
        "goals_conceded": conceded,
        "possession_percentage": possession,
        "shots_on_target": shots,
    }
