# analytics.py — Activities F & G + Tasks 4, 5, 6
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # headless backend: savefig always works
import matplotlib.pyplot as plt

conn = sqlite3.connect("ai_events.db")

# ================= Activity F.1: load predictions into a DataFrame =================
df = pd.read_sql_query("""
    SELECT id, timestamp, model_name, input_name,
           predicted_class, confidence, inference_ms, device_type
    FROM predictions
""", conn)

# ================= Activity F.2: descriptive statistics =================
print("=" * 60)
print("DataFrame preview (head):")
print("=" * 60)
print(df.head())

print("\n" + "=" * 60)
print("Descriptive statistics for confidence & inference_ms:")
print("=" * 60)
print(df[["confidence", "inference_ms"]].describe())

# Convert the ISO-8601 text timestamps into real datetime objects.
df["timestamp"] = pd.to_datetime(df["timestamp"])

# ================= Activity F.3: filter low-confidence rows =================
low_confidence = df[df["confidence"] < 0.60]
print("\nLow-confidence rows (confidence < 0.60):", len(low_confidence))

# ================= Task 6: export filtered DataFrame to CSV =================
# Filtering at < 0.70 (the Task 2 audit threshold) to keep the report consistent.
report = df[df["confidence"] < 0.70].copy()
report.to_csv("predictions_report.csv", index=False)
print(f"Exported predictions_report.csv ({len(report)} rows)")

conn.close()

# ================= Activity G: charts =================
# Re-open and load *everything* (we closed earlier to free the connection).
conn = sqlite3.connect("ai_events.db")
df = pd.read_sql_query("SELECT * FROM predictions", conn)
events_df = pd.read_sql_query("SELECT * FROM ai_events", conn)
conn.close()

df["timestamp"] = pd.to_datetime(df["timestamp"])

# ---------- Chart 1: predictions by class ----------
print("\nGenerating charts...")
df["predicted_class"].value_counts().plot(kind="bar", figsize=(7, 4))
plt.title("Predictions by Class")
plt.xlabel("Predicted class")
plt.ylabel("Number of predictions")
plt.tight_layout()
plt.savefig("chart1_predictions_by_class.png", dpi=150)
plt.close()

# ---------- Chart 2: confidence distribution ----------
df["confidence"].plot(kind="hist", bins=10, figsize=(7, 4))
plt.title("Confidence Distribution")
plt.xlabel("Confidence")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("chart2_confidence_histogram.png", dpi=150)
plt.close()

# ---------- Chart 3: predictions per hour (Task 5) ----------
hourly = df.set_index("timestamp").resample("h").size()
hourly.plot(kind="line", marker="o", figsize=(8, 4))
plt.title("Predictions per Hour")
plt.xlabel("Time")
plt.ylabel("Prediction count")
plt.tight_layout()
plt.savefig("chart3_predictions_per_hour.png", dpi=150)
plt.close()

# ---------- Chart 4: confidence vs inference time ----------
df.plot(kind="scatter", x="confidence", y="inference_ms",
        figsize=(7, 4), alpha=0.7)
plt.title("Confidence vs Inference Time")
plt.xlabel("Confidence")
plt.ylabel("Inference time (ms)")
plt.tight_layout()
plt.savefig("chart4_confidence_vs_latency.png", dpi=150)
plt.close()

# ---------- Chart 5: event severity counts (Task 4) ----------
events_df["severity"].value_counts().plot(kind="bar", figsize=(6, 4), color="steelblue")
plt.title("Application Events by Severity")
plt.xlabel("Severity")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("chart5_event_severity.png", dpi=150)
plt.close()

# ---------- Chart 6: predictions per day (Task 5) ----------
daily = df.set_index("timestamp").resample("D").size()
daily.plot(kind="line", marker="o", figsize=(8, 4))
plt.title("Predictions per Day")
plt.xlabel("Date")
plt.ylabel("Prediction count")
plt.tight_layout()
plt.savefig("chart6_predictions_per_day.png", dpi=150)
plt.close()

print("All charts saved:")
for name in [
    "chart1_predictions_by_class.png",
    "chart2_confidence_histogram.png",
    "chart3_predictions_per_hour.png",
    "chart4_confidence_vs_latency.png",
    "chart5_event_severity.png",
    "chart6_predictions_per_day.png",
]:
    print("  -", name)