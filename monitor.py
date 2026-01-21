"""
UNIFIED SYSTEM & LOG MONITOR
=============================
A lightweight monitoring service that:
- Tracks CPU, RAM, Disk usage in real-time
- Parses log files to detect ERROR messages
- Generates alerts when thresholds are exceeded
- Saves metrics to CSV reports

Author: Srinivasa K
"""

import psutil
import time
import csv
import os
from datetime import datetime

# ============== CONFIGURATION ==============
# Thresholds (Alert if exceeded)
CPU_THRESHOLD = 80          # Alert if CPU > 80%
RAM_THRESHOLD = 80          # Alert if RAM > 80%
DISK_THRESHOLD = 90         # Alert if Disk > 90%
ERROR_THRESHOLD = 5         # Alert if errors > 5

# File paths
LOG_FILE = "sample_app.log"
REPORT_FILE = "metrics_report.csv"

# Monitoring interval
CHECK_INTERVAL = 5          # Check every 5 seconds


# ============== SYSTEM METRICS ==============
def get_cpu_usage():
    """Get current CPU usage percentage"""
    return psutil.cpu_percent(interval=1)


def get_ram_usage():
    """Get current RAM usage percentage"""
    return psutil.virtual_memory().percent


def get_disk_usage():
    """Get current Disk usage percentage"""
    # Windows uses C:\, Linux uses /
    if os.name == 'nt':  # Windows
        return psutil.disk_usage('C:\\').percent
    else:  # Linux/Mac
        return psutil.disk_usage('/').percent


def get_all_metrics():
    """Get all system metrics at once"""
    return {
        'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'cpu': get_cpu_usage(),
        'ram': get_ram_usage(),
        'disk': get_disk_usage()
    }


# ============== LOG PARSING ==============
def parse_log_file(log_file):
    """
    Read log file and count ERROR messages
    Returns: number of errors found
    """
    error_count = 0
    
    try:
        with open(log_file, 'r') as file:
            for line in file:
                # Check if line contains ERROR
                if 'ERROR' in line:
                    error_count += 1
    except FileNotFoundError:
        print(f"⚠️  Log file '{log_file}' not found. Creating sample...")
        create_sample_log(log_file)
    
    return error_count


def create_sample_log(log_file):
    """Create a sample log file for testing"""
    sample_logs = [
        "2026-01-21 10:00:01 INFO Application started successfully",
        "2026-01-21 10:00:05 INFO User login: user123",
        "2026-01-21 10:00:10 ERROR Database connection timeout",
        "2026-01-21 10:00:15 WARN Cache miss detected",
        "2026-01-21 10:00:20 ERROR Payment gateway failed",
        "2026-01-21 10:00:25 INFO Order #12345 processed",
        "2026-01-21 10:00:30 ERROR NullPointerException in UserService",
        "2026-01-21 10:00:35 INFO Scheduled job completed",
        "2026-01-21 10:00:40 ERROR API rate limit exceeded",
    ]
    
    with open(log_file, 'w') as file:
        for log in sample_logs:
            file.write(log + '\n')
    
    print(f"✅ Sample log file created: {log_file}")


# ============== ALERTS ==============
def check_alerts(metrics, error_count):
    """
    Check if any metric exceeds threshold
    Returns: list of alert messages
    """
    alerts = []
    
    if metrics['cpu'] > CPU_THRESHOLD:
        alerts.append(f"🚨 CPU CRITICAL: {metrics['cpu']:.1f}% (threshold: {CPU_THRESHOLD}%)")
    
    if metrics['ram'] > RAM_THRESHOLD:
        alerts.append(f"🚨 RAM CRITICAL: {metrics['ram']:.1f}% (threshold: {RAM_THRESHOLD}%)")
    
    if metrics['disk'] > DISK_THRESHOLD:
        alerts.append(f"🚨 DISK CRITICAL: {metrics['disk']:.1f}% (threshold: {DISK_THRESHOLD}%)")
    
    if error_count > ERROR_THRESHOLD:
        alerts.append(f"🚨 LOG ERRORS: {error_count} errors found (threshold: {ERROR_THRESHOLD})")
    
    return alerts


# ============== CSV REPORT ==============
def save_to_csv(metrics, error_count, report_file):
    """Save metrics to CSV file"""
    
    # Check if file exists (to write header)
    file_exists = os.path.exists(report_file)
    
    with open(report_file, 'a', newline='') as file:
        writer = csv.writer(file)
        
        # Write header if new file
        if not file_exists:
            writer.writerow(['Timestamp', 'CPU%', 'RAM%', 'Disk%', 'Errors'])
        
        # Write data row
        writer.writerow([
            metrics['timestamp'],
            metrics['cpu'],
            metrics['ram'],
            metrics['disk'],
            error_count
        ])


# ============== MAIN MONITOR ==============
def print_banner():
    """Print welcome banner"""
    print("=" * 55)
    print("       🖥️  UNIFIED SYSTEM & LOG MONITOR 🖥️")
    print("=" * 55)
    print(f"  CPU Threshold:   > {CPU_THRESHOLD}%")
    print(f"  RAM Threshold:   > {RAM_THRESHOLD}%")
    print(f"  Disk Threshold:  > {DISK_THRESHOLD}%")
    print(f"  Error Threshold: > {ERROR_THRESHOLD} errors")
    print(f"  Check Interval:  {CHECK_INTERVAL} seconds")
    print("=" * 55)
    print("  Press Ctrl+C to stop monitoring")
    print("=" * 55)
    print()


def run_monitor():
    """Main monitoring loop"""
    print_banner()
    
    cycle = 0
    
    try:
        while True:
            cycle += 1
            
            # 1. Get system metrics
            metrics = get_all_metrics()
            
            # 2. Parse log file for errors
            error_count = parse_log_file(LOG_FILE)
            
            # 3. Print current status
            print(f"[{metrics['timestamp']}] "
                  f"CPU: {metrics['cpu']:5.1f}% | "
                  f"RAM: {metrics['ram']:5.1f}% | "
                  f"Disk: {metrics['disk']:5.1f}% | "
                  f"Errors: {error_count}")
            
            # 4. Check and print alerts
            alerts = check_alerts(metrics, error_count)
            for alert in alerts:
                print(alert)
            
            # 5. Save to CSV report
            save_to_csv(metrics, error_count, REPORT_FILE)
            
            # 6. Wait before next check
            time.sleep(CHECK_INTERVAL)
            
    except KeyboardInterrupt:
        print("\n")
        print("=" * 55)
        print("  🛑 Monitor stopped by user")
        print(f"  📊 Report saved to: {REPORT_FILE}")
        print("=" * 55)


# ============== ENTRY POINT ==============
if __name__ == "__main__":
    run_monitor()
