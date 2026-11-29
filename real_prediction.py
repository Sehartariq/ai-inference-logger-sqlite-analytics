

import sqlite3
import time
from datetime import datetime

# ---------------------------------------------------------------
# 1) Configure — point these at your real model / input from a prior lab
# ---------------------------------------------------------------
model_name = "MobileNetV2"
input_name = "real_sample_01.jpg"

# ---------------------------------------------------------------
# 2) Run inference (or use the placeholder values if no model loaded)
# ---------------------------------------------------------------
start = time.perf_counter()



# --- Placeholder values (used when the block above is commented) ---
predicted_class = "dog"
confidence = 0.913

inference_ms = round((time.perf_counter() - start) * 1000, 2)

# ---------------------------------------------------------------
# 3) Log the real prediction with is_simulated = 0
# ---------------------------------------------------------------
conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

cur.execute("""
    INSERT INTO predictions
    (timestamp, model_name, input_name, predicted_class,
     confidence, inference_ms, device_type, is_simulated)
    VALUES (?, ?, ?, ?, ?, ?, ?, 0)
    """, (
        datetime.now().isoformat(timespec="seconds"),
        model_name,
        input_name,
        predicted_class,
        confidence,
        inference_ms,
        "local-cpu",
    ))

conn.commit()
print(f"Real prediction logged: class={predicted_class} "
      f"confidence={confidence} inference_ms={inference_ms}")
conn.close()

# ---------------------------------------------------------------
# 4) Verify the separation
# ---------------------------------------------------------------
conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()
cur.execute("""
    SELECT is_simulated, COUNT(*)
    FROM predictions
    GROUP BY is_simulated
    ORDER BY is_simulated DESC
""")
print("\nPredictions by is_simulated (1 = simulated, 0 = real):")
for row in cur.fetchall():
    label = "simulated" if row[0] == 1 else "real"
    print(f"  {row[0]} ({label}): {row[1]} rows")

# Show the real row(s)
cur.execute("""
    SELECT id, timestamp, model_name, predicted_class, confidence,
           inference_ms, device_type
    FROM predictions
    WHERE is_simulated = 0
""")
print("\nReal records:")
for row in cur.fetchall():
    print(" ", row)

conn.close()