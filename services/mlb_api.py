import requests
from datetime import datetime

def get_live_mlb_games():
    """
    Fetches today's live MLB games and returns a simplified list 
    mapping game IDs to team matchups.
    """
    today = datetime.today().strftime('%Y-%m-%d')
    url = f"https://statsapi.mlb.com/api/v1/schedule/games/?sportId=1&date={today}"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        games = []
        dates = data.get("dates", [])
        if not dates:
            return []
            
        for game in dates[0].get("games", []):
            games.append({
                "game_pk": game.get("gamePk"),
                "away_team": game.get("teams", {}).get("away", {}).get("team", {}).get("name"),
                "home_team": game.get("teams", {}).get("home", {}).get("team", {}).get("name"),
                "status": game.get("status", {}).get("abstractGameState")
            })
        return games
    except Exception as e:
        print(f"Error fetching MLB games schedule: {e}")
        return []

def get_starting_lineups(game_pk):
    """
    Fetches the active 9-player starting lineups for both home and away teams 
    using the MLB game center live data endpoint.
    """
    url = f"https://statsapi.mlb.com/api/v1.1/game/{game_pk}/feed/live"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        boxscore = data.get("liveData", {}).get("boxscore", {})
        teams = ["away", "home"]
        lineups = {"away": [], "home": []}
        
        for team in teams:
            team_box = boxscore.get("teams", {}).get(team, {})
            batting_order_ids = team_box.get("battingOrder", [])
            players_dict = team_box.get("players", {})
            
            order_position = 1
            for player_id in batting_order_ids:
                player_key = f"ID{player_id}"
                player_data = players_dict.get(player_key, {})
                
                name = player_data.get("person", {}).get("fullName", f"Player {order_position}")
                pos_abbreviation = player_data.get("position", {}).get("abbreviation", "DH")
                
                lineups[team].append({
                    "batting_order": order_position,
                    "name": name,
                    "position": pos_abbreviation
                })
                order_position += 1
                
                if order_position > 9:
                    break
                    
        return lineups
    except Exception as e:
        print(f"Error fetching starting lineups for game {game_pk}: {e}")
        return {"away": [], "home": []}