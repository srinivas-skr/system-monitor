"""
LOG GENERATOR
=============
Simulates real-time log generation with random errors
Use this to demo the monitor detecting new errors

Author: Srinivasa K
"""

import random
import time
from datetime import datetime

LOG_FILE = "sample_app.log"

# Log message templates
INFO_MESSAGES = [
    "User login successful: user_{id}",
    "Order #{id} processed successfully",
    "Cache hit for session_{id}",
    "API request completed in {ms}ms",
    "Database query executed: SELECT * FROM users",
    "Health check passed: all services operational",
    "Email sent to user_{id}@example.com",
    "File uploaded: document_{id}.pdf",
    "Payment processed: ${amount}",
    "Scheduled job completed successfully",
]

WARN_MESSAGES = [
    "Slow query detected: {ms}ms execution time",
    "Cache miss for key: user_session_{id}",
    "Memory usage above 70%",
    "Deprecated API endpoint called: /api/v1/users",
    "Rate limit warning: 80% capacity reached",
    "Connection pool running low: 3 remaining",
]

ERROR_MESSAGES = [
    "Database connection timeout after 30 seconds",
    "Payment gateway timeout: Razorpay API unreachable",
    "NullPointerException in UserService.getProfile()",
    "API rate limit exceeded for client: mobile_app",
    "Connection refused: Redis server at 127.0.0.1:6379",
    "SSL certificate validation failed for external API",
    "OutOfMemoryError: Java heap space",
    "FileNotFoundException: config.yaml not found",
    "Authentication failed: Invalid JWT token",
    "Socket timeout: upstream server not responding",
]


def generate_log_entry():
    """Generate a random log entry"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Weighted random: 60% INFO, 25% WARN, 15% ERROR
    rand = random.random()
    
    if rand < 0.60:
        level = "INFO"
        message = random.choice(INFO_MESSAGES)
    elif rand < 0.85:
        level = "WARN"
        message = random.choice(WARN_MESSAGES)
    else:
        level = "ERROR"
        message = random.choice(ERROR_MESSAGES)
    
    # Replace placeholders
    message = message.format(
        id=random.randint(100, 999),
        ms=random.randint(50, 5000),
        amount=random.randint(10, 500)
    )
    
    return f"{timestamp} {level} {message}"


def main():
    print("=" * 50)
    print("       📝 LOG GENERATOR (Simulator) 📝")
    print("=" * 50)
    print(f"Writing logs to: {LOG_FILE}")
    print("Press Ctrl+C to stop\n")
    
    try:
        while True:
            # Generate log entry
            log_entry = generate_log_entry()
            
            # Append to log file
            with open(LOG_FILE, 'a') as file:
                file.write(log_entry + '\n')
            
            # Print to console
            if "ERROR" in log_entry:
                print(f"🔴 {log_entry}")
            elif "WARN" in log_entry:
                print(f"🟡 {log_entry}")
            else:
                print(f"🟢 {log_entry}")
            
            # Wait 1-3 seconds before next log
            time.sleep(random.uniform(1, 3))
            
    except KeyboardInterrupt:
        print("\n🛑 Log generator stopped")


if __name__ == "__main__":
    main()
