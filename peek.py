# peek.py — eyeball the newest rows
import sqlite3

conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

print("=== Newest 5 predictions ===")
cur.execute("""
SELECT id, timestamp, model_name, predicted_class, confidence, inference_ms, device_type
FROM predictions
ORDER BY timestamp DESC
LIMIT 5
""")
for row in cur.fetchall():
    print(row)

print("\n=== All events ===")
cur.execute("""
SELECT id, timestamp, event_type, description, severity
FROM ai_events
ORDER BY id
""")
for row in cur.fetchall():
    print(row)

conn.close()