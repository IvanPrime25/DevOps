# Campaign Report

## Overview
This repository contains a Python script (`campaign_report.py`) that analyzes outbound campaign call center data from a CSV file.

## Data Source
- `case4_outbound_campaign_hourly.csv` — hourly campaign metrics for the "RETAIL_UPSELL_Q3" outbound campaign (predictive dialing mode), covering working hours 09:00–19:00 local time (Kyiv).

## Columns (from case4_README.txt)
| Column | Description |
|---|---|
| `hour` | Hour (start of interval) |
| `agents_logged_in` | Average number of agents in the campaign at this hour |
| `attempts` | Number of dial attempts |
| `connects` | Number of answered calls |
| `live_voice` | Classified as live human |
| `machine_detected` | Classified as answering machine/voicemail |
| `no_answer / busy` | Response results |
| `sit_invalid` | SIT tone / invalid number |
| `abandoned` | Calls abandoned after customer answer |
| `abandon_rate_pct` | abandoned / connects * 100 |
| `avg_agent_idle_sec` | Average agent idle time between calls |
| `avg_talk_time_sec` | Average call duration |
| `pace_ratio` | Simultaneous calls per available agent |
| `rpc` | Right Party Connects |

## Script Functionality
`campaign_report.py` performs two analyses:

1. **High abandon rate** — prints hours where `abandon_rate_pct` exceeds 3%.
2. **Outlier talk time** — prints hours where `avg_talk_time_sec` deviates from the median across all hours by more than 40% (i.e., below 60% or above 140% of the median).

## How to Run
```bash
# 1. Clone the repo and enter it
git clone IvanPrime25/DevOps

cd "name of folder"

# 2. Ensure Python 3 is available
python3 --version

# 3. Run the script
python3 campaign_report.py
```

## Output Example
The script will print two sections:
- Hours with `abandon_rate_pct > 3%`
- Hours with `avg_talk_time_sec` deviating from median by >40%