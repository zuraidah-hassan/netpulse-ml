import pandas as pd
from pathlib import Path
from sklearn.ensemble import IsolationForest
from datetime import datetime

# =========================
# PATH SETUP
# =========================
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"

INPUT_FILE = DATA_DIR / "processed_logs.csv"
OUTPUT_FILE = RESULTS_DIR / "anomaly_results.csv"
ALERT_FILE = RESULTS_DIR / "anomaly_alerts.log"

# =========================
# LOAD DATA
# =========================
print("[INFO] Loading processed data...")
df = pd.read_csv(INPUT_FILE)

features = df[["latency_avg_ms", "packet_loss_percent"]]

# =========================
# TRAIN MODEL
# =========================
print("[INFO] Running anomaly detection...")

model = IsolationForest(
    n_estimators=100,
    contamination=0.1,
    random_state=42
)

df["anomaly_flag"] = model.fit_predict(features)

df["anomaly"] = df["anomaly_flag"].map({1: "Normal", -1: "Anomaly"})

# =========================
# SAVE RESULTS
# =========================
RESULTS_DIR.mkdir(exist_ok=True)
df.to_csv(OUTPUT_FILE, index=False)

# =========================
# ALERT SYSTEM
# =========================
alerts = df[df["anomaly"] == "Anomaly"]

if not alerts.empty:
    print("🚨 ALERT: Network anomaly detected!")

    with open(ALERT_FILE, "a") as f:
        for _, row in alerts.iterrows():
            alert_msg = (
                f"[{datetime.now()}] "
                f"Latency={row['latency_avg_ms']}ms, "
                f"PacketLoss={row['packet_loss_percent']}%\n"
            )
            f.write(alert_msg)
            print(alert_msg.strip())
else:
    print("[OK] No anomaly detected.")

print(f"[DONE] Results saved to {OUTPUT_FILE}")
