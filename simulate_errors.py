"""
ERROR LOG SIMULATOR
===================
Simulates real-time error generation in log file
Use this during demo to show alerts triggering

Run: python simulate_errors.py
"""

import time
import random
from datetime import datetime

LOG_FILE = "sample_app.log"

# Sample log messages
INFO_MESSAGES = [
    "User login successful: user_{id}",
    "Order #{id} processed successfully",
    "Cache refreshed: {id} items",
    "Health check passed",
    "API request completed in {id}ms",
    "Database query executed successfully",
    "Email notification sent",
    "Scheduled job completed",
]

WARN_MESSAGES = [
    "Slow query detected: {id}ms",
    "Cache miss for key: session_{id}",
    "Memory usage above 70%",
    "Deprecated API endpoint called",
    "Rate limit approaching for client_{id}",
]

ERROR_MESSAGES = [
    "Database connection timeout after 30 seconds",
    "Payment gateway timeout: API unreachable",
    "NullPointerException in UserService.getProfile()",
    "API rate limit exceeded for client: mobile_app",
    "Connection refused: Redis server at 127.0.0.1:6379",
    "SSL certificate validation failed",
    "OutOfMemoryError: Java heap space",
    "FileNotFoundException: config.yaml not found",
    "Authentication failed: invalid token",
    "Socket timeout: external API not responding",
]


def get_timestamp():
    """Get current timestamp in log format"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def generate_log_entry():
    """Generate a random log entry"""
    # Weighted random: 60% INFO, 25% WARN, 15% ERROR
    rand = random.random()
    random_id = random.randint(100, 999)
    
    if rand < 0.60:
        level = "INFO"
        message = random.choice(INFO_MESSAGES).format(id=random_id)
    elif rand < 0.85:
        level = "WARN"
        message = random.choice(WARN_MESSAGES).format(id=random_id)
    else:
        level = "ERROR"
        message = random.choice(ERROR_MESSAGES)
    
    return f"{get_timestamp()} {level} {message}"


def simulate_errors():
    """Continuously add log entries to simulate real application"""
    print("=" * 50)
    print("       🔴 ERROR LOG SIMULATOR 🔴")
    print("=" * 50)
    print(f"Writing to: {LOG_FILE}")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            # Generate 1-3 log entries
            num_entries = random.randint(1, 3)
            
            with open(LOG_FILE, 'a') as file:
                for _ in range(num_entries):
                    entry = generate_log_entry()
                    file.write(entry + '\n')
                    
                    # Color-code output
                    if "ERROR" in entry:
                        print(f"🔴 {entry}")
                    elif "WARN" in entry:
                        print(f"🟡 {entry}")
                    else:
                        print(f"🟢 {entry}")
            
            # Wait 2-5 seconds between batches
            time.sleep(random.uniform(2, 5))
            
    except KeyboardInterrupt:
        print("\n🛑 Simulator stopped")


def burst_errors(count=10):
    """Generate a burst of errors (for demo)"""
    print(f"💥 Generating {count} ERROR entries...")
    
    with open(LOG_FILE, 'a') as file:
        for _ in range(count):
            timestamp = get_timestamp()
            message = random.choice(ERROR_MESSAGES)
            entry = f"{timestamp} ERROR {message}"
            file.write(entry + '\n')
            print(f"🔴 {entry}")
    
    print(f"✅ Added {count} errors to {LOG_FILE}")


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--burst":
        # Quick burst mode: python simulate_errors.py --burst
        burst_errors(10)
    else:
        # Continuous mode
        simulate_errors()
