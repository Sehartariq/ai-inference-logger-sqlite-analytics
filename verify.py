# verify.py — quick sanity checks for the database
import sqlite3

conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

# 1) List all user tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [row[0] for row in cur.fetchall()]
print("Tables:", tables)

# 2) Show schema of predictions
cur.execute("PRAGMA table_info(predictions)")
print("\nColumns in 'predictions':")
for col in cur.fetchall():
    print(" ", col)

# 3) Show schema of ai_events
cur.execute("PRAGMA table_info(ai_events)")
print("\nColumns in 'ai_events':")
for col in cur.fetchall():
    print(" ", col)

# 4) Row counts
cur.execute("SELECT COUNT(*) FROM predictions")
print("\nPredictions rows:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM ai_events")
print("ai_events rows:", cur.fetchone()[0])

conn.close()