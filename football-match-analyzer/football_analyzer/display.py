"""Formatting and display functions for the CLI."""
from .analytics import match_outcome


def print_match_history(matches: list) -> None:
    if not matches:
        print("\nNo match records found. Add a match first.")
        return

    headers = ["#", "Opponent", "GF", "GA", "Possession", "Shots OT", "Result"]
    rows = []
    for index, match in enumerate(matches, start=1):
        rows.append([
            str(index),
            str(match["opponent_name"]),
            str(match["goals_scored"]),
            str(match["goals_conceded"]),
            f'{float(match["possession_percentage"]):.1f}%',
            str(match["shots_on_target"]),
            match_outcome(match),
        ])

    widths = [max(len(headers[i]), *(len(row[i]) for row in rows)) for i in range(len(headers))]
    line = "+-" + "-+-".join("-" * width for width in widths) + "-+"

    print("\nMATCH HISTORY")
    print(line)
    print("| " + " | ".join(headers[i].ljust(widths[i]) for i in range(len(headers))) + " |")
    print(line)
    for row in rows:
        print("| " + " | ".join(row[i].ljust(widths[i]) for i in range(len(headers))) + " |")
    print(line)


def print_analytics(stats: dict) -> None:
    print("\n" + "=" * 48)
    print("             TEAM PERFORMANCE ANALYTICS")
    print("=" * 48)
    print(f"Matches played:              {stats['total_matches']}")
    print(f"Wins / Draws / Losses:       {stats['wins']} / {stats['draws']} / {stats['losses']}")
    print(f"Win rate:                    {stats['win_rate']:.1f}%")
    print(f"Average goals scored:        {stats['average_goals_scored']:.2f}")
    print(f"Average goals conceded:      {stats['average_goals_conceded']:.2f}")
    print(f"Goal difference:             {stats['goal_difference']:+d}")
    print(f"Average possession:          {stats['average_possession']:.1f}%")
    print(f"Average shots on target:     {stats['average_shots_on_target']:.2f}")
    print("-" * 48)
    print("PERFORMANCE VERDICT")
    print(stats["verdict"])
    print("=" * 48)
