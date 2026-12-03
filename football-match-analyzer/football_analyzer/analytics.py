"""Pure analytics functions for football match records."""
from typing import Dict, Iterable, List

Match = Dict[str, object]


def match_outcome(match: Match) -> str:
    scored = int(match["goals_scored"])
    conceded = int(match["goals_conceded"])
    if scored > conceded:
        return "Win"
    if scored == conceded:
        return "Draw"
    return "Loss"


def performance_verdict(matches: List[Match]) -> str:
    """Return a short, rule-based assessment of the available records."""
    if not matches:
        return "Not enough data yet. Add matches to receive a performance assessment."

    total = len(matches)
    wins = sum(match_outcome(match) == "Win" for match in matches)
    losses = sum(match_outcome(match) == "Loss" for match in matches)
    avg_possession = sum(float(m["possession_percentage"]) for m in matches) / total
    goals_for = sum(int(m["goals_scored"]) for m in matches)
    goals_against = sum(int(m["goals_conceded"]) for m in matches)

    if avg_possession > 55 and losses > 0 and goals_for < goals_against:
        return "Tactical dominance without offensive efficiency: possession has not translated into results."
    if wins / total >= 0.70 and goals_for > goals_against:
        return "Excellent form: strong results and a positive attacking contribution."
    if losses / total >= 0.60:
        return "Difficult period: focus on defensive organization and chance creation."
    if avg_possession >= 55 and goals_for > goals_against:
        return "Positive control: possession is being supported by effective scoring."
    if goals_against > goals_for:
        return "Defensive improvement needed: more goals are being conceded than scored."
    if wins == 0 and losses == 0:
        return "Unbeaten but not converting draws into wins: improve finishing in close matches."
    return "Mixed performance: review match-by-match trends to identify improvements."


def calculate_analytics(matches: List[Match]) -> dict:
    """Calculate summary statistics from a list of match dictionaries."""
    total = len(matches)
    if total == 0:
        return {
            "total_matches": 0, "wins": 0, "draws": 0, "losses": 0,
            "win_rate": 0.0, "average_goals_scored": 0.0,
            "average_goals_conceded": 0.0, "goal_difference": 0,
            "average_possession": 0.0, "average_shots_on_target": 0.0,
            "verdict": performance_verdict(matches),
        }

    wins = draws = losses = goals_for = goals_against = shots = 0
    possession_total = 0.0

    for match in matches:
        outcome = match_outcome(match)
        if outcome == "Win":
            wins += 1
        elif outcome == "Draw":
            draws += 1
        else:
            losses += 1

        goals_for += int(match["goals_scored"])
        goals_against += int(match["goals_conceded"])
        possession_total += float(match["possession_percentage"])
        shots += int(match["shots_on_target"])

    return {
        "total_matches": total,
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "win_rate": wins / total * 100,
        "average_goals_scored": goals_for / total,
        "average_goals_conceded": goals_against / total,
        "goal_difference": goals_for - goals_against,
        "average_possession": possession_total / total,
        "average_shots_on_target": shots / total,
        "verdict": performance_verdict(matches),
    }
