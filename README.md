# VALORANT Player Performance Tracker

## Overview

The VALORANT Player Performance Tracker is an independent data analytics project that uses Python and Power BI to collect, process, and visualize professional VALORANT player performance data.

Using data retrieved from VLR.gg through the VLRDevAPI Python package, the project focuses on analyzing individual player performance across professional matches and maps.

The project demonstrates the application of Python for data extraction and preparation, and Power BI for interactive data visualization and analysis.

## Objectives

The main objectives of this project are to:

- Retrieve professional VALORANT player match and performance statistics using Python.
- Clean, validate, and organize the extracted data using Pandas.
- Analyze player performance across individual maps, agents, and match dates.
- Create an interactive Power BI dashboard to visualize key performance metrics.
- Develop practical experience in data extraction, data preparation, and data visualization.

## Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python 3.12 | Data extraction and processing |
| Pandas | Data cleaning, validation, and manipulation |
| VLRDevAPI | Retrieving VALORANT esports data from VLR.gg |
| Jupyter Notebook | API exploration and documentation |
| Power BI Desktop | Data visualization and dashboard development |
| Git and GitHub | Version control and project hosting |

## Project Structure

```text
VALORANT-Player-Tracker/
│
├── data/
│   └── processed/
│       └── zekken_player_stats.csv
│
├── images/
│   └── dashboard_preview.png
│
├── notebooks/
│   └── vlr_api_notebook.ipynb
│
├── powerbi/
│   └── VALORANT_Player_Performance_Tracker.pbix
│
├── scripts/
│   ├── check_data_quality.py
│   ├── extract_player_stats.py
│   ├── inspect_api.py
│   └── verify_environment.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Directory Description

- **data/processed/** - Stores the cleaned and processed player statistics dataset.
- **images/** - Contains screenshots of the Power BI dashboard displayed in this README.
- **notebooks/** - Contains the Jupyter notebook documenting API exploration.
- **powerbi/** - Contains the Power BI dashboard file.
- **scripts/** - Contains Python scripts for environment verification, API inspection, data extraction, and data quality checks.
- **requirements.txt** - Lists the Python packages required by the project.
- **.gitignore** - Specifies files and directories excluded from Git tracking.

## Dataset Description

The dataset contains performance statistics for zekken across 20 recent matches, covering the period from May 2 to August 31, 2026. These matches produced 47 map-level records, with each row representing the player's performance on a specific map. Data  retrieved from VLR.gg using the VLRDevAPI Python package.

### Details

| Attribute | Description |
|---|---|
| Selected Player | zekken |
| Player ID | 4004 |
| Matches Retrieved | 20 |
| Total Records | 47 map-level records |
| Data Period | May 2 – August 31 2026 |
| Data Format | CSV |
| Data Grain | One record per player per map |

### Performance Metrics

The dataset includes the following player performance metrics.

- Rating
- Average Combat Score (ACS)
- Kills, Deaths, and Assists
- Kill/Death Difference (KD Difference)
- Kill, Assist, Survive, and Trade Percentage (KAST)
- Average Damage per Round (ADR)
- Headshot Percentage (HS%)
- First Kills and First Deaths
- First Kill/First Death Difference (FK/FD Difference)

Additional fields include: match information, event, stage, team, opponent, map, and agent.

## Power BI Dashboard

The Power BI dashboard provides an interactive overview of zekken's professional VALORANT performance throughout the selected match period.

![VALORANT_Player_Performance_Tracker_Dashboard](images/)

### Key Performance Indicators (KPIs)

- **Average ACS:** 211.32
- **Average Rating:** 1.02

### Visualizations

The dashboard includes the following visualizations:

- **Average ACS Over Time** - Tracks changes in Average Combat Score across match dates.
- **Average Kills, Deaths, and Assists by Map** - Compares the player's combat statistics across different maps.
- **Average ACS by Agent** - Examines performance when using different agents.
- **Average ACS by Map** - Compares Average Combat Score across maps.

### Interactive Filters

The dashboard includes two slicers:

- **Map** - Filters the dashboard by selected map.
- **Agent** - Filters the dashboard by selected agent.

Both slicers interact with the dashboard's KPI cards and visualizations, allowing users to explore player performance from different perspectives.

## Installation and Usage

### 1. Clone the Repository

Clone the repository to your local machine:

```bash 
git clone https://github.com/jrmbrnqz/VALORANT-Player-Tracker.git
```

Navigate to the project directory:

```bash
cd VALORANT-Player-Tracker
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

### 4. Verify the Environment

Run the environment verification script:

```bash
python scripts/verify_environment.py
```

### 5. Extract Player Statistics

Run the extraction script to retrieve the selected player's 20 most recent matches:

```bash
python scripts/extract_player_stats.py
```

The script exports the retrieved statistics to the `data/processed/` directory. Running the script again may update the dataset with newer matches.

### 6. Check Data Quality

Run the data quality script to inspect missing values, duplicate records, column data types, and numerical statistics:

```bash
python scripts/check_data_quality.py
```

### 7. Explore the Power BI Dashboard

Open the Power BI file located in the `powerbi/` directory:

`VALORANT_Player_Performance_Tracker.pbix`

## Limitations and Future Improvements

### Current Limitations

- The dataset currently focuses on one professional player.
- The analysis is only limited to 20 retrieved matches.
- The dashboard uses historical match data and does not provide real-time updates.
- The dataset depends on the availability and structure of data provided by VLR.gg through VLRDevAPI.
- Performance averages are calculated using map-level records rather than match-level aggregates.

### Future Improvements

- Expand the dataset to include additional professional players.
- Increase the number of matches included in the analysis.
- Automate data extraction and dataset updates.
- Develop additional performance metrics and visualizations.
- Explore player performance comparisons across teams, agents, and maps.