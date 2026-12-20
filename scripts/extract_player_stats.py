import vlrdevapi
import pandas as pd

# Player and match information
player_id = 4004 # zekken's player ID
player_name = 'zekken'
match_limit = 20

# Retrieve player's 20 most recent matches 
match_result = vlrdevapi.player.matches(player_id=player_id, limit=match_limit)

total_matches = len(match_result.matches)

print("Player:", player_name)
print("Player ID:", player_id)
print("Matches retrieved:", total_matches)

# Empty list for records
records = []

# Process each match
for match_number, match in enumerate(match_result.matches, start=1):

    print(f"\nProcessing match {match_number}/{total_matches}: {match.match_id}")

    # Retrieve map statistics for this match
    series_result = vlrdevapi.series.players(series_id=match.match_id)

    # Process each map
    for game in series_result.maps:

        # Identify player's team and player record
        for team in [game.team1, game.team2]:

            for player in team.players:

                if player.player_id == player_id:

                    # Identify opposing team
                    if team.team_id == game.team1.team_id:
                        opponent = game.team2.team_short
                    else:
                        opponent = game.team1.team_short

                    stats = player.stats.overall

                    # Create one record per map
                    records.append({
                        "player_id": player.player_id,
                        "player": player.name,
                        "team": team.team_short,
                        "opponent": opponent,
                        "match_id": match.match_id,
                        "date": match.date,
                        "event": match.event,
                        "stage": match.stage,
                        "game_id": game.game_id,
                        "map": game.map_name,
                        "agent": ", ".join(player.agents),
                        "rating": stats.rating,
                        "acs": stats.acs,
                        "kills": stats.kills,
                        "deaths": stats.deaths,
                        "assists": stats.assists,
                        "kd_diff": stats.kd_diff,
                        "kast": stats.kast,
                        "adr": stats.adr,
                        "hs_percent": stats.hs_percent,
                        "first_kills": stats.first_kills,
                        "first_deaths": stats.first_deaths,
                        "fk_fd_diff": stats.fk_fd_diff})

# Convert records into a pandas DataFrame
df = pd.DataFrame(records)

# Stops if no player statistics were extracted
if df.empty:
    raise ValueError(f"No statistics found for {player_name}. ", "Please check the player ID or API response.")

# Display dataset summary
print("\nExtracted Dataset:")
print(df.to_string(index=False))

print("\nDataset Summary:")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Player:", player_name)

# Export processed data to CSV
output_file = f"data/processed/{player_name}_player_stats.csv"
df.to_csv(output_file, index=False)

print(f"\nCSV exported successfully: {output_file}")