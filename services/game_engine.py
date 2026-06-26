def create_default_roster(team_name):
    """
    Generates a fallback 9-player placeholder roster if live MLB lineups
    aren't published yet for a scheduled game.
    """
    fallback_roster = []
    # Standard baseball positions to assign as defaults
    default_positions = ["SS", "2B", "LF", "CF", "RF", "3B", "1B", "C", "DH"]
    
    for order in range(1, 10):
        fallback_roster.append({
            "batting_order": order,
            "name": f"{team_name} Batter {order}",
            "position": default_positions[order - 1]
        })
    return fallback_roster

def initialize_scorecard_state(game_pk, away_team, home_team, live_lineups):
    """
    Creates a clean, structured JSON-style scorecard template for a 9-inning game.
    Integrates live MLB lineups or deploys placeholder rosters if empty.
    """
    # Verify away lineup; deploy fallback if empty
    away_lineup = live_lineups.get("away", [])
    if not away_lineup:
        away_lineup = create_default_roster(away_team)
        
    # Verify home lineup; deploy fallback if empty
    home_lineup = live_lineups.get("home", [])
    if not home_lineup:
        home_lineup = create_default_roster(home_team)

    # Construct the empty 9-inning scoring grid data matrices
    # Traditional paper scorecards track play data per batter per inning
    scorecard_grid = {}
    for team_key in ["away", "home"]:
        scorecard_grid[team_key] = {}
        for inning in range(1, 10):
            scorecard_grid[team_key][str(inning)] = {}
            for batting_order in range(1, 10):
                # Every individual square cell on our desktop grid starts empty
                scorecard_grid[team_key][str(inning)][str(batting_order)] = {
                    "outcome": "",  # e.g., '1B', 'K', 'BB'
                    "count": ""     # Optional metadata tracking
                }

    # Assemble the master structural game state
    return {
        "game_id": str(game_pk),
        "teams": {
            "away": away_team,
            "home": home_team
        },
        "totals": {
            "away": {"R": 0, "H": 0, "E": 0},
            "home": {"R": 0, "H": 0, "E": 0}
        },
        "lineups": {
            "away": away_lineup,
            "home": home_lineup
        },
        "grid": scorecard_grid
    }