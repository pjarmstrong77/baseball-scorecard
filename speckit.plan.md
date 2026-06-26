# Architectural Plan: Baseball Scorecard (v1.0)

## Technology Stack
* **Backend Framework:** FastAPI (Python 3.11+)
* **Data Fetching:** Official MLB Stats API via the Python `requests` library.
* **Storage / Persistence:** Local JSON files (`games/game_<id>.json`) tracking rosters and the full 9x9 scoring grids.
* **Frontend:** Single-page application using clean HTML5 table grids, CSS Grid/Flexbox for the classic paper layout, and vanilla JavaScript (`fetch`) to communicate cell updates.

## Data Structure Example (JSON Engine)
```json
{
  "game_id": "mlb_2026_01",
  "teams": {
    "visitor": "Boston Red Sox",
    "home": "New York Yankees"
  },
  "lineups": {
    "visitor": [{"batting_order": 1, "name": "Player A", "position": "SS"}],
    "home": [{"batting_order": 1, "name": "Player B", "position": "CF"}]
  },
  "scorecard": {
    "visitor": {
      "inning_data": {}
    },
    "home": {
      "inning_data": {}
    }
  }
}