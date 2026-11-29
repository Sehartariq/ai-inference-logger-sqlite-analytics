# SQLite AI Analytics Pipeline

A local data-logging and analytics pipeline for AI predictions, built with Python's standard-library `sqlite3`, **Pandas**, and **Matplotlib**. Predictions are persisted in a SQLite database, queried with SQL, loaded into a Pandas DataFrame for statistics, exported to CSV, and visualized in six historical charts.

Week 08 lab project (AI Analytics). All seven student tasks completed.

---

## What this project does

1. Creates two tables in a local SQLite file — `predictions` and `ai_events`
2. Inserts 30 simulated AI predictions + 4 application events (idempotent: re-runs start clean)
3. Runs SQL queries for retrieval, filtering, grouping, and aggregation
4. Loads the data into Pandas, produces descriptive statistics, and exports a filtered CSV
5. Generates six historical charts (class distribution, confidence histogram, per-hour trend, confidence-vs-latency scatter, event severity, per-day trend)
6. Logs one real prediction separately from the simulated ones (`is_simulated = 0`)

**Pipeline:** `AI predictions → SQLite records → Pandas analytics → Charts & insights`

---

## Tech stack

- Python 3.x
- `sqlite3` — Python standard library, no separate installation needed
- `pandas` — DataFrame statistics and CSV export
- `matplotlib` — chart generation

---

## Setup

```bash
python -m venv .venv

## How to run
##Run the scripts in order:

bash
python main.py             # create tables + insert 30 simulated predictions and 4 events
python migrate.py          # add is_simulated flag (idempotent)
python queries.py          # retrieve, filter, group, aggregate via SQL
python analytics.py        # Pandas statistics, CSV export, six charts
python real_prediction.py  # log ONE real prediction with is_simulated=0