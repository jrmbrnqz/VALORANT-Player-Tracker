"""
Check the quality of the processed VALORANT player statistics dataset.

Validates missing values, duplicate records, column data types, and numerical statistics.
"""
import pandas as pd

# Load the exported dataset
player_name = 'zekken'
input_file = f"data/processed/{player_name}_player_stats.csv"

df = pd.read_csv(input_file, parse_dates=["date"])

# Display dataset dimensions
print("DATASET OVERVIEW:")
print("Player:", player_name)
print("Total records:", len(df))

print("Total columns:", len(df.columns)) 
# Check for missing values
print("\nMISSING VALUES PER COLUMN:")
print(df.isnull().sum())

# Check for duplicate player-map records
duplicates = df.duplicated(subset=["player_id", "match_id", "game_id"])

print("\nDUPLICATE RECORDS:")
print("Number of duplicates:", duplicates.sum())

# Check column data types
print("\nCOLUMN DATA TYPES:")
print(df.dtypes)

# Check numeric statistics and ranges
performance_columns = ["rating", "acs", "kills", "deaths", "assists",
                       "kd_diff", "kast", "adr", "hs_percent", "first_kills",
                       "first_deaths", "fk_fd_diff"]

print("\nPERFORMANCE METRICS SUMMARY:")
print(df[performance_columns].describe().to_string())
