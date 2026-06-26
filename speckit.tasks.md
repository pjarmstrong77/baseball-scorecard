# Task Checklist: Baseball Scorecard (v1.0)

## 📦 Phase 1: Environment Setup
- [ ] Initialize Python virtual environment using `uv venv`
- [ ] Create `requirements.txt` containing `fastapi`, `uvicorn[standard]`, and `requests`
- [ ] Install dependencies into the virtual environment

## 📡 Phase 2: MLB Lineup Client
- [x] Create a `services/` directory and a `mlb_api.py` file
- [x] Write the Python function to fetch today's live MLB games
- [x] Write the parsing function to extract active 9-player starting lineups for both teams
- [x] Test the API connection via terminal script

## ⚙️ Phase 3: Scorecard State Engine
- [x] Design the default JSON state generator for an empty 9-inning game grid
- [x] Implement backend logic to load fetched MLB lineups into the game state
- [x] Build basic `GET` and `POST` API routes in FastAPI to serve and update the scorecard state

## 🎨 Phase 4: Desktop Classic Frontend Layout
- [ ] Create `templates/index.html` with a widescreen HTML `<table>` layout resembling a paper scorebook
- [ ] Style the grid with clean CSS (`static/style.css`) for desktop viewing
- [ ] Render the fetched MLB player names dynamically down the left column rows

## ⚡ Phase 5: Interactive Logging & R-H-E Calculations
- [ ] Write vanilla JavaScript to capture cell clicks and launch a localized outcome dropdown
- [ ] Wire up `fetch()` requests to send play outcomes (e.g., Single, Strikeout) back to FastAPI
- [ ] Add backend logic to dynamically compute and return updating Runs, Hits, and Errors (R-H-E)