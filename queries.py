# queries.py — Activities D & E, plus Tasks 2 & 3
import sqlite3

conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

# ================= QUERY 1: latest 10 predictions =================
# Concepts: SELECT columns, ORDER BY DESC (newest first), LIMIT.
print("=" * 60)
print("QUERY 1: Latest 10 predictions")
print("=" * 60)
cur.execute("""
SELECT id, timestamp, model_name, predicted_class, confidence
FROM predictions
ORDER BY timestamp DESC
LIMIT 10
""")
for row in cur.fetchall():
    print(row)

# ================= QUERY 2: total count =================
# Concept: COUNT(*) aggregate; fetchone() returns a single tuple.
print("\n" + "=" * 60)
print("QUERY 2: Total predictions")
print("=" * 60)
cur.execute("SELECT COUNT(*) FROM predictions")
print("Total predictions:", cur.fetchone()[0])

# ================= QUERY 3: low-confidence audit (Task 2) =================
# Concepts: WHERE with parameterized ? placeholder, ORDER BY ASC.
print("\n" + "=" * 60)
print("QUERY 3 (Task 2): Predictions with confidence < 0.70")
print("=" * 60)
cur.execute("""
SELECT timestamp, predicted_class, confidence
FROM predictions
WHERE confidence < ?
ORDER BY confidence ASC
""", (0.70,))
rows = cur.fetchall()
print(f"Found {len(rows)} low-confidence predictions:\n")
for row in rows:
    print(row)

# ================= QUERY 4: class-wise statistics =================
# Concepts: GROUP BY category + COUNT + AVG + ROUND.
print("\n" + "=" * 60)
print("QUERY 4: Class-wise statistics")
print("=" * 60)
cur.execute("""
SELECT predicted_class,
       COUNT(*) AS total,
       ROUND(AVG(confidence), 3) AS avg_confidence
FROM predictions
GROUP BY predicted_class
ORDER BY total DESC
""")
print(f"{'class':<10} {'total':<8} {'avg_confidence'}")
print("-" * 40)
for row in cur.fetchall():
    print(f"{row[0]:<10} {row[1]:<8} {row[2]}")

# ================= QUERY 5: model comparison (Task 3) =================
# Concepts: GROUP BY + THREE aggregate metrics in one query.
print("\n" + "=" * 60)
print("QUERY 5 (Task 3): Model comparison")
print("=" * 60)
cur.execute("""
SELECT model_name,
       COUNT(*)                    AS total_predictions,
       ROUND(AVG(confidence), 3)   AS avg_confidence,
       ROUND(AVG(inference_ms), 2) AS avg_inference_ms
FROM predictions
GROUP BY model_name
ORDER BY total_predictions DESC
""")
print(f"{'model':<14} {'count':<8} {'avg_conf':<10} {'avg_latency_ms'}")
print("-" * 55)
for row in cur.fetchall():
    print(f"{row[0]:<14} {row[1]:<8} {row[2]:<10} {row[3]}")

    # ================= BONUS: events by severity =================
print("\n" + "=" * 60)
print("BONUS: Application events by severity")
print("=" * 60)
cur.execute("""
SELECT severity, COUNT(*) AS count
FROM ai_events
GROUP BY severity
ORDER BY count DESC
""")
for row in cur.fetchall():
    print(row)

conn.close()