import pandas as pd
from pathlib import Path

# =========================
# PATH CONFIG
# =========================
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

INPUT_FILE = DATA_DIR / "network_logs.csv"
OUTPUT_FILE = DATA_DIR / "processed_logs.csv"

# =========================
# LOAD DATA
# =========================
print("[INFO] Loading raw network logs...")
df = pd.read_csv(INPUT_FILE)

# =========================
# CLEAN & PREPARE
# =========================
print("[INFO] Preprocessing data...")

# Remove rows with missing values
df = df.dropna()

# Ensure numeric columns
df["latency_avg_ms"] = df["latency_avg_ms"].astype(float)
df["packet_loss_percent"] = df["packet_loss_percent"].astype(float)

# =========================
# SAVE OUTPUT
# =========================
df.to_csv(OUTPUT_FILE, index=False)

print("[SUCCESS] Preprocessing completed")
print(f"          Rows processed : {len(df)}")
print(f"          Output file    : {OUTPUT_FILE}")
