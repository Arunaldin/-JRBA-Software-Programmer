# Vaigai Parcel Service – Software Programmer Assessment

Python command-line tool for validating parcel bookings, exporting JSON reports and finding road routes.

## Setup

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary data/bookings.csv` | Shows valid/rejected bookings, charges and service counts. | 0 success, 1 error |
| `python vps.py export data/bookings.csv out/report.json` | Writes booking results to JSON. | 0 success, 1 error |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route between towns. | 0 success/no route, 1 error |

## Tests and benchmark

```powershell
python -m pytest -v
python bench.py
```
