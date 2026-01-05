import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# =========================
# PATH SETUP
# =========================
BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "results"

INPUT_FILE = RESULTS_DIR / "anomaly_results.csv"
OUTPUT_FILE = RESULTS_DIR / "anomaly_plot.png"

# =========================
# LOAD DATA
# =========================
print("[INFO] Loading anomaly results...")
df = pd.read_csv(INPUT_FILE)

df["timestamp"] = pd.to_datetime(df["timestamp"])

# =========================
# SPLIT DATA
# =========================
normal = df[df["anomaly"] == "Normal"]
anomaly = df[df["anomaly"] == "Anomaly"]

# =========================
# PLOT
# =========================
plt.figure(figsize=(10, 5))

plt.scatter(
    normal["timestamp"],
    normal["latency_avg_ms"],
    label="Normal",
    alpha=0.7
)

plt.scatter(
    anomaly["timestamp"],
    anomaly["latency_avg_ms"],
    label="Anomaly",
    marker="x",
    s=100
)

plt.xlabel("Time")
plt.ylabel("Latency (ms)")
plt.title("Network Latency Anomaly Detection")
plt.legend()
plt.tight_layout()

# =========================
# SAVE FIGURE
# =========================
plt.savefig(OUTPUT_FILE)
plt.close()

print("[SUCCESS] Visualization generated")
print(f"          Saved to : {OUTPUT_FILE}")
