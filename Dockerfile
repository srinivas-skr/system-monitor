# Dockerfile for Unified System & Log Monitor
# Base image: Python 3.9 (slim version for smaller size)
FROM python:3.9-slim

# Set working directory inside container
WORKDIR /app

# Copy all files to container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run the monitor script
CMD ["python", "monitor.py"]
