# migrate.py — one-time: add is_simulated column for Task 7
import sqlite3

conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

# Check if the column already exists (makes this script safe to re-run)
cur.execute("PRAGMA table_info(predictions)")
existing = {row[1] for row in cur.fetchall()}

if "is_simulated" in existing:
    print("Column 'is_simulated' already exists — nothing to do.")
else:
    cur.execute(
        "ALTER TABLE predictions ADD COLUMN is_simulated INTEGER DEFAULT 1"
    )
    conn.commit()
    print("Added column 'is_simulated' (default 1 = simulated).")

cur.execute("SELECT is_simulated, COUNT(*) FROM predictions GROUP BY is_simulated")
print("Current breakdown:", cur.fetchall())
conn.close()