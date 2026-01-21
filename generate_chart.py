"""
CHART GENERATOR
===============
Generates visual charts from metrics_report.csv
Shows CPU, RAM, Disk trends over time

Author: Srinivasa K
"""

import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime

REPORT_FILE = "metrics_report.csv"
CHART_FILE = "system_metrics_chart.png"


def read_metrics_from_csv():
    """Read metrics data from CSV file"""
    timestamps = []
    cpu_data = []
    ram_data = []
    disk_data = []
    errors_data = []
    
    if not os.path.exists(REPORT_FILE):
        print(f"❌ Report file '{REPORT_FILE}' not found!")
        print("💡 Run monitor.py first to generate data.")
        return None
    
    with open(REPORT_FILE, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            timestamps.append(row['Timestamp'])
            cpu_data.append(float(row['CPU%']))
            ram_data.append(float(row['RAM%']))
            disk_data.append(float(row['Disk%']))
            errors_data.append(int(row['Errors']))
    
    return {
        'timestamps': timestamps,
        'cpu': cpu_data,
        'ram': ram_data,
        'disk': disk_data,
        'errors': errors_data
    }


def generate_chart(data):
    """Generate a chart showing system metrics over time"""
    
    # Create figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    fig.suptitle('🖥️ System Metrics Dashboard', fontsize=16, fontweight='bold')
    
    # X-axis: Use index instead of timestamps for cleaner look
    x = range(len(data['timestamps']))
    
    # ===== SUBPLOT 1: CPU, RAM, Disk =====
    ax1.plot(x, data['cpu'], 'b-', label='CPU %', linewidth=2, marker='o', markersize=4)
    ax1.plot(x, data['ram'], 'r-', label='RAM %', linewidth=2, marker='s', markersize=4)
    ax1.plot(x, data['disk'], 'g-', label='Disk %', linewidth=2, marker='^', markersize=4)
    
    # Add threshold lines
    ax1.axhline(y=80, color='orange', linestyle='--', label='Alert Threshold (80%)', alpha=0.7)
    ax1.axhline(y=90, color='red', linestyle='--', label='Critical Threshold (90%)', alpha=0.7)
    
    ax1.set_xlabel('Time (readings)')
    ax1.set_ylabel('Usage (%)')
    ax1.set_title('CPU / RAM / Disk Usage Over Time')
    ax1.legend(loc='upper right')
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(0, 100)
    
    # ===== SUBPLOT 2: Error Count =====
    ax2.bar(x, data['errors'], color='crimson', alpha=0.7, label='Errors')
    ax2.axhline(y=5, color='orange', linestyle='--', label='Error Threshold (5)', alpha=0.7)
    
    ax2.set_xlabel('Time (readings)')
    ax2.set_ylabel('Error Count')
    ax2.set_title('Log Errors Detected')
    ax2.legend(loc='upper right')
    ax2.grid(True, alpha=0.3)
    
    # Adjust layout
    plt.tight_layout()
    
    # Save chart
    plt.savefig(CHART_FILE, dpi=150, bbox_inches='tight')
    print(f"✅ Chart saved: {CHART_FILE}")
    
    # Show chart
    plt.show()


def main():
    print("=" * 50)
    print("       📊 METRICS CHART GENERATOR 📊")
    print("=" * 50)
    
    # Read data
    data = read_metrics_from_csv()
    
    if data is None:
        return
    
    if len(data['timestamps']) == 0:
        print("❌ No data found in CSV file!")
        return
    
    print(f"📈 Found {len(data['timestamps'])} data points")
    print(f"📊 Generating chart...")
    
    # Generate chart
    generate_chart(data)
    
    print("=" * 50)


if __name__ == "__main__":
    main()
