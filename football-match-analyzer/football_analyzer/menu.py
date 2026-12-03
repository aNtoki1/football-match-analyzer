"""Main interactive menu and application workflow."""
from pathlib import Path

from .analytics import calculate_analytics
from .display import print_analytics, print_match_history
from .match_input import collect_match
from .storage import load_matches, save_matches

DATA_FILE = Path(__file__).resolve().parent.parent / "matches_data.csv"


def print_menu() -> None:
    print("\n" + "=" * 48)
    print("       FOOTBALL MATCH STATISTICS ANALYZER")
    print("=" * 48)
    print("1. Add Match Data")
    print("2. View Match History")
    print("3. Calculate & Display Analytics")
    print("4. Save Data to File")
    print("5. Exit")
    print("-" * 48)


def run() -> None:
    try:
        matches = load_matches(DATA_FILE)
    except (OSError, ValueError) as error:
        print(f"Could not load match data: {error}")
        print("Starting with an empty in-memory record list.")
        matches = []

    print(f"Loaded {len(matches)} match record(s).")

    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            match = collect_match()
            matches.append(match)
            print(f"Match against {match['opponent_name']} added successfully.")
        elif choice == "2":
            print_match_history(matches)
        elif choice == "3":
            print_analytics(calculate_analytics(matches))
        elif choice == "4":
            try:
                save_matches(matches, DATA_FILE)
                print(f"Successfully saved {len(matches)} match record(s) to {DATA_FILE}.")
            except OSError as error:
                print(f"Could not save data: {error}")
        elif choice == "5":
            try:
                save_matches(matches, DATA_FILE)
                print("Data saved. Thank you for using the analyzer. Goodbye!")
            except OSError as error:
                print(f"Warning: could not save data before exit: {error}")
            break
        else:
            print("Invalid selection. Enter a number from 1 to 5.")
