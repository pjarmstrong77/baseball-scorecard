# Project Specification: Baseball Scorecard (v1.0)

## Core Functionality
The application provides a digital, interactive version of a traditional baseball scorecard grid, optimized for widescreen desktop views with real-time lineup data fetching.

## Features

### 1. Live MLB Lineup Pre-Population
* Users can select an active MLB game or choose a specific MLB team for the day.
* The system connects to a lightweight, free sports API to automatically fetch and pre-populate the active 9-player starting lineup and batting order for both the Visitor and Home teams.
* Fallback mechanism: If an API fetch fails or lineups aren't posted yet, the application provides an empty roster editor where names and positions can be typed manually.

### 2. Traditional Line Score & Game State
* Tracks a standard 9-inning game structure for Visitor vs. Home teams.
* Displays a traditional line score header showing total Runs, Hits, and Errors (R-H-E) dynamically updating as data is entered.

### 3. Interactive Scorecard Grid
* Implements a desktop-first widescreen grid layout resembling a classic paper scorebook page.
* Each player row features an individual cell for each of the 9 innings.
* Clicking into a cell opens a clean, localized modal or dropdown to log a plate appearance outcome (e.g., Single, Double, Triple, Home Run, Strikeout, Walk, Flyout, Groundout).

### 4. Zero-Database Persistence
* Game states, lineups, and current scoring data are held in memory or written to simple, local JSON flat files. No database setup is required for Version 1.0.

## User Interface & Experience Flow
1. **Setup Screen:** The user opens the app, selects a live MLB game or team, and clicks "Generate Scorecard".
2. **Scorecard View:** The desktop grid loads, fully populated with the official MLB starting lineups. 
3. **Scoring:** The user clicks on the current inning box for the active batter, selects the outcome, and the grid and team R-H-E totals update instantly.