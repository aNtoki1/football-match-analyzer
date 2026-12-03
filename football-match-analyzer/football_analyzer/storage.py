"""CSV persistence for match records."""
import csv
from pathlib import Path
from typing import Dict, List

FIELDNAMES = [
    "opponent_name",
    "goals_scored",
    "goals_conceded",
    "possession_percentage",
    "shots_on_target",
]


def save_matches(matches: List[dict], file_path="matches_data.csv") -> None:
    """Write all records to CSV, replacing the previous snapshot."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for match in matches:
            writer.writerow({key: match[key] for key in FIELDNAMES})


def load_matches(file_path="matches_data.csv") -> List[dict]:
    """Load valid records from CSV. Missing files produce an empty list."""
    path = Path(file_path)
    if not path.exists():
        return []

    loaded = []
    with path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        if not reader.fieldnames or not set(FIELDNAMES).issubset(reader.fieldnames):
            raise ValueError(
                "CSV file has an invalid header. Expected: " + ", ".join(FIELDNAMES)
            )

        for line_number, row in enumerate(reader, start=2):
            try:
                opponent = (row["opponent_name"] or "").strip()
                scored = int(row["goals_scored"])
                conceded = int(row["goals_conceded"])
                possession = float(row["possession_percentage"])
                shots = int(row["shots_on_target"])

                if not opponent or scored < 0 or conceded < 0 or shots < 0:
                    raise ValueError("empty opponent or negative integer")
                if not 0 <= possession <= 100:
                    raise ValueError("possession outside 0-100")

                loaded.append({
                    "opponent_name": opponent,
                    "goals_scored": scored,
                    "goals_conceded": conceded,
                    "possession_percentage": possession,
                    "shots_on_target": shots,
                })
            except (TypeError, ValueError, KeyError) as error:
                raise ValueError(
                    f"Invalid match data on CSV line {line_number}: {error}"
                ) from error
    return loaded
