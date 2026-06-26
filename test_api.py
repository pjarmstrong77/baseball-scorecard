from services.mlb_api import get_live_mlb_games, get_starting_lineups
from services.game_engine import initialize_scorecard_state

print("📡 Fetching today's games schedule...")
games = get_live_mlb_games()

if not games:
    print("No MLB games scheduled for today.")
else:
    # Select the first game found on the slate
    target_game = games[0]
    game_id = target_game["game_pk"]
    away = target_game["away_team"]
    home = target_game["home_team"]
    
    print(f"\n🎮 Selected Game: {away} @ {home} (ID: {game_id})")
    print("📡 Pulling live lineup stream from MLB...")
    raw_lineups = get_starting_lineups(game_id)
    
    print("⚙️ Initializing Master Scorecard Engine...")
    master_state = initialize_scorecard_state(game_id, away, home, raw_lineups)
    
    print("\n✅ Scorecard State Matrix Generated Successfully!")
    print(f"Game Identity Lock: {master_state['game_id']}")
    print(f"Away Matchup: {master_state['teams']['away']} -> Initialized Batters: {len(master_state['lineups']['away'])}")
    print(f"Home Matchup: {master_state['teams']['home']} -> Initialized Batters: {len(master_state['lineups']['home'])}")
    
    # Peek inside Inning 1 for Batting Order Spot #1 to ensure grid array mapped safely
    sample_cell = master_state["grid"]["away"]["1"]["1"]
    print(f"Sample Grid Square Status (Away Inning 1, Batter 1): {sample_cell}")