# 🖥️ Unified System & Log Monitor

A lightweight, containerized monitoring service that tracks system health and application logs in real-time.

## � Screenshots

### Live Monitoring
![Monitor Running](screenshots/monitor_running.png)

### Metrics Dashboard
![Metrics Chart](screenshots/metrics_chart.png)

## 📋 Features

- **System Metrics Monitoring**: Tracks CPU, RAM, and Disk usage every 5 seconds
- **Log File Parsing**: Scans application logs to detect ERROR messages
- **Alert System**: Triggers alerts when metrics exceed configurable thresholds
- **CSV Reporting**: Saves all metrics to CSV for historical analysis
- **Visual Charts**: Generates trend graphs using matplotlib
- **Log Simulator**: Generates realistic logs for demo purposes
- **Docker Support**: Fully containerized for easy deployment

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.9 | Core programming language |
| psutil | System metrics (CPU/RAM/Disk) |
| matplotlib | Visual charts and graphs |
| Docker | Containerization |

## 📁 Project Structure

```
system-monitor/
├── monitor.py          # Main monitoring script
├── generate_chart.py   # Chart generator (matplotlib)
├── generate_logs.py    # Log simulator for demos
├── sample_app.log      # Sample log file for testing
├── Dockerfile          # Docker configuration
├── requirements.txt    # Python dependencies
└── README.md           # Documentation
```

## ⚙️ Configuration

Edit these values in `monitor.py`:

```python
CPU_THRESHOLD = 80      # Alert if CPU > 80%
RAM_THRESHOLD = 80      # Alert if RAM > 80%
DISK_THRESHOLD = 90     # Alert if Disk > 90%
ERROR_THRESHOLD = 5     # Alert if errors > 5
CHECK_INTERVAL = 5      # Check every 5 seconds
```

## 🚀 Quick Start

### Option 1: Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the monitor
python monitor.py

# Generate charts (after collecting data)
python generate_chart.py

# Simulate log generation (for demo)
python generate_logs.py
```

### Option 2: Run with Docker

```bash
# Build the Docker image
docker build -t system-monitor .

# Run the container
docker run system-monitor
```

## 📊 Sample Output

```
=======================================================
       🖥️  UNIFIED SYSTEM & LOG MONITOR 🖥️
=======================================================
  CPU Threshold:   > 80%
  RAM Threshold:   > 80%
  Disk Threshold:  > 90%
  Error Threshold: > 5 errors
  Check Interval:  5 seconds
=======================================================

[2026-01-21 14:30:05] CPU:  23.5% | RAM:  65.2% | Disk:  45.0% | Errors: 6
🚨 LOG ERRORS: 6 errors found (threshold: 5)

[2026-01-21 14:30:10] CPU:  85.2% | RAM:  65.8% | Disk:  45.0% | Errors: 6
🚨 CPU CRITICAL: 85.2% (threshold: 80%)
🚨 LOG ERRORS: 6 errors found (threshold: 5)
```

## 📈 CSV Report

Metrics are saved to `metrics_report.csv`:

| Timestamp | CPU% | RAM% | Disk% | Errors |
|-----------|------|------|-------|--------|
| 2026-01-21 14:30:05 | 23.5 | 65.2 | 45.0 | 6 |
| 2026-01-21 14:30:10 | 85.2 | 65.8 | 45.0 | 6 |

## 🎯 Use Cases

- **DevOps**: Monitor server health in production
- **System Engineers**: Track resource utilization
- **Developers**: Debug application log errors
- **Java Backend**: Understand application health monitoring

## 👤 Author

**Srinivasa K**  
- GitHub: [@srinivas-skr](https://github.com/srinivas-skr)
- LinkedIn: [srinivasa-k](https://linkedin.com/in/srinivasa-k)

## 📄 License

This project is open source and available for learning purposes.
