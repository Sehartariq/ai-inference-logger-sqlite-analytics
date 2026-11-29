# main.py
import sqlite3
from datetime import datetime, timedelta
import random

conn = sqlite3.connect("ai_events.db")
cur = conn.cursor()

# --- Safety guard: wipe old rows so re-runs stay clean (idempotent) ---
cur.execute("DELETE FROM predictions")
cur.execute("DELETE FROM ai_events")
print("Cleared old rows (if any).")

# Simulated value pools
classes = ["cat", "dog", "car", "person"]
models = ["MobileNetV2", "ResNet50", "CustomCNN"]
device_types = ["edge-device", "cloud-gpu", "local-cpu"]

# ---- Insert 30 simulated predictions ----
for i in range(30):
    event_time = datetime.now() - timedelta(hours=i)
    predicted_class = random.choice(classes)
    confidence = round(random.uniform(0.45, 0.99), 3)
    inference_ms = round(random.uniform(12, 180), 2)
    model_name = random.choice(models)
    device_type = random.choice(device_types)

    # ? placeholders safely bind values (7 columns → 7 placeholders)
    cur.execute("""
        INSERT INTO predictions
        (timestamp, model_name, input_name, predicted_class,
         confidence, inference_ms, device_type, is_simulated)
        VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """, (
            event_time.isoformat(timespec="seconds"),
            model_name,
            f"image_{i+1}.jpg",
            predicted_class,
            confidence,
            inference_ms,
            device_type,
        ))

# ---- Insert 4 application events ----
events = [
    ("STARTUP", "Application started", "INFO"),
    ("PREDICTION", "Prediction completed", "INFO"),
    ("LOW_CONFIDENCE", "Low confidence output", "WARNING"),
    ("INPUT_ERROR", "Input file could not be read", "ERROR"),
]

for event_type, description, severity in events:
    cur.execute("""
        INSERT INTO ai_events
        (timestamp, event_type, description, severity)
        VALUES (?, ?, ?, ?)
        """, (
            datetime.now().isoformat(timespec="seconds"),
            event_type,
            description,
            severity,
        ))

conn.commit()
print("Sample records inserted: 30 predictions, 4 events.")
conn.close()