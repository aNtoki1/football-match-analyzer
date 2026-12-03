# Football Match Statistics Analyzer

A modular, interactive Python command-line application for recording football match statistics, reviewing match history, and calculating team performance metrics.

## Features

- Add match records with validated input.
- View a formatted match history table.
- Calculate wins, draws, losses, win rate, goal averages, goal difference, average possession, and average shots on target.
- Generate a rule-based performance verdict.
- Load records automatically at startup and save them to CSV.
- Run automated unit tests using Python's built-in `unittest`.

## Requirements

- Python 3.9 or newer.
- No third-party packages are required.

## Run the application

Open a terminal in the project directory:

```bash
python main.py
```

On some Windows installations, use:

```powershell
py main.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## CSV data

Match records are stored in `matches_data.csv` in the project root. The application loads this file when it starts and saves on option 4 or when exiting.

CSV columns:

| Column | Type | Validation |
|---|---|---|
| `opponent_name` | string | Must not be empty |
| `goals_scored` | integer | 0 or greater |
| `goals_conceded` | integer | 0 or greater |
| `possession_percentage` | float | 0 to 100 inclusive |
| `shots_on_target` | integer | 0 or greater |

## Project structure

```text
football-match-analyzer/
├── main.py
├── matches_data.csv
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── football_analyzer/
│   ├── __init__.py
│   ├── menu.py
│   ├── match_input.py
│   ├── analytics.py
│   ├── storage.py
│   └── display.py
└── tests/
    ├── __init__.py
    ├── test_analytics.py
    ├── test_storage.py
    └── test_validation.py
```

## Analytics definitions

- **Win rate:** wins / total matches × 100.
- **Average goals scored:** total goals scored / total matches.
- **Average goals conceded:** total goals conceded / total matches.
- **Goal difference:** total goals scored − total goals conceded.
- **Average possession:** total possession percentage / total matches.
- **Average shots on target:** total shots on target / total matches.

When there are no match records, numeric analytics return zero and the verdict explains that more data is needed.

## Design notes

The project separates user interaction, validation, analytics, persistence, and display logic. Analytics functions are independent of the CLI, making them easier to test and reuse.

The CSV file is a simple local data store, not a multi-user database. Saving writes the current in-memory dataset as a complete snapshot.
