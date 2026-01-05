import subprocess
import re
import csv
from datetime import datetime
from pathlib import Path

# =========================
# CONFIGURATION
# =========================
TARGET_HOST = "8.8.8.8"
PING_COUNT = 10

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_FILE = DATA_DIR / "network_logs.csv"

# =========================
# FUNCTIONS
# =========================
def run_ping(target: str, count: int) -> str:
    """
    Run ICMP ping command and return raw output
    """
    command = ["ping", "-n", str(count), target]
    result = subprocess.run(command, capture_output=True, text=True)
    return result.stdout


def parse_ping_output(output: str) -> tuple:
    """
    Extract average latency (ms) and packet loss (%) from ping output
    """
    loss_match = re.search(r"(\d+)% loss", output)
    latency_match = re.search(r"Average = (\d+)ms", output)

    packet_loss = int(loss_match.group(1)) if loss_match else None
    avg_latency = int(latency_match.group(1)) if latency_match else None

    return avg_latency, packet_loss


def write_to_csv(timestamp, target, latency, loss):
    """
    Write ping result to CSV file
    """
    DATA_DIR.mkdir(exist_ok=True)

    file_exists = OUTPUT_FILE.exists()

    with open(OUTPUT_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "target",
                "latency_avg_ms",
                "packet_loss_percent"
            ])

        writer.writerow([
            timestamp,
            target,
            latency,
            loss
        ])


# =========================
# MAIN
# =========================
def main():
    print(f"[INFO] Pinging {TARGET_HOST} ({PING_COUNT} packets)...")

    raw_output = run_ping(TARGET_HOST, PING_COUNT)
    latency, loss = parse_ping_output(raw_output)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    write_to_csv(timestamp, TARGET_HOST, latency, loss)

    print("[SUCCESS] Ping data collected")
    print(f"          Latency Avg : {latency} ms")
    print(f"          Packet Loss : {loss} %")
    print(f"          Saved to    : {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
