**NetPulse ML** is an AI-assisted network monitoring project that collects ICMP telemetry and applies machine learning to detect anomalous network behavior.

**Key highlights:**
- Automated ICMP latency & packet loss collection
- Unsupervised anomaly detection (Isolation Forest)
- Alerting and visualization pipeline
- Clean, automation-ready architecture

# NetPulse ML

AI-assisted network monitoring and anomaly detection using ICMP telemetry

NetPulse ML is a lightweight network monitoring project that combines networking fundamentals, automation, and machine learning to detect anomalous network behavior based on real ICMP latency and packet loss data.

This project demonstrates practical skills in:
- Network telemetry collection
- Data preprocessing pipelines
- Unsupervised machine learning
- Automation and alerting
- Clean GitHub engineering practices

---

## Project Overview

Traditional network monitoring often relies on static thresholds.  
NetPulse ML explores how machine learning can be used to detect unusual network behavior without predefined rules.

The system:
1. Collects ICMP ping telemetry (latency and packet loss)
2. Cleans and prepares the data
3. Applies an unsupervised ML model (Isolation Forest)
4. Flags anomalous network conditions
5. Generates visualizations and alert logs

---

## System Architecture

ICMP Ping  
↓  
collect_ping.py  
↓  
network_logs.csv  
↓  
preprocess.py  
↓  
processed_logs.csv  
↓  
detect_anomaly.py  
↓  
Anomaly Results and Alerts  
↓  
visualize.py  

---

## Project Structure

netpulse-ml/
├─ scripts/
│  ├─ collect_ping.py        # Network telemetry collection
│  ├─ preprocess.py          # Data cleaning and preparation
│  ├─ detect_anomaly.py      # ML anomaly detection and alerting
│  └─ visualize.py           # Visualization of results
│
├─ data/                     # Generated (ignored by Git)
├─ results/                  # Generated (ignored by Git)
└─ .gitignore

Generated data and results are intentionally excluded from version control to keep the repository clean and reproducible.

---

## Technologies Used

- Python 3
- ICMP (Ping)
- pandas
- scikit-learn
- matplotlib
- Isolation Forest (Unsupervised ML)
- Git and GitHub

---

## Machine Learning Approach

Model: Isolation Forest  
Type: Unsupervised anomaly detection  

Features:
- Average latency (ms)
- Packet loss (%)

Isolation Forest is suitable for network monitoring because anomalies are rare, labels are unavailable, and the model is efficient and explainable.

---

## Alerting Mechanism

When anomalous behavior is detected:
- A warning is printed to the console
- An alert entry is appended to a log file

This design allows easy future integration with external notification systems such as email or messaging platforms.

---

## Visualization

Latency trends and anomalies are visualized using scatter plots to provide quick insight into network behavior over time.

---

## How to Run

Collect network data:
python scripts/collect_ping.py

Preprocess data:
python scripts/preprocess.py

Detect anomalies:
python scripts/detect_anomaly.py

Visualize results:
python scripts/visualize.py

---

## Key Learnings

- Applying networking fundamentals to real telemetry data
- Building modular data pipelines
- Using machine learning for infrastructure monitoring
- Designing automation-friendly systems
- Maintaining clean and professional Git repositories

---

## Future Improvements

- Scheduled auto-execution (cron or Task Scheduler)
- Real-time monitoring
- Dashboard integration
- External alert notifications
- Model retraining strategies

---

## Author

Developed as a hands-on project to demonstrate networking, automation, and machine learning skills for real-world infrastructure monitoring.
