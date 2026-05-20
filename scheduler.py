import os
import sys
import time
import subprocess
import schedule
from datetime import datetime

MAIN_SCRIPT = os.path.join(os.path.dirname(__file__), 'main.py')
RECEIVER_EMAIL = "suvadeepd8@gmail.com"
RECEIVER_NAME = "Suvadeep"
LOG_FILE = os.path.join(os.path.dirname(__file__), 'scheduler.log')

def log_message(message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    formatted_msg = f"[{timestamp}] {message}\n"
    print(message)  # Keep console output
    try:
        with open(LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(formatted_msg)
    except Exception as e:
        print(f"Failed to write to log file: {e}")

def job():
    log_message("======================================")
    log_message("Triggering Scheduled Weekly Pulse...")
    log_message("======================================")
    
    # Run the full pipeline (Phase 0) via main.py CLI
    cmd = [
        sys.executable, MAIN_SCRIPT,
        "--phase", "0",
        "--email", RECEIVER_EMAIL,
        "--name", RECEIVER_NAME
    ]
    
    try:
        # Capture stderr and stdout to log
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        log_message("Pipeline run completed successfully!")
        log_message("Pipeline Output:")
        log_message(result.stdout)
    except subprocess.CalledProcessError as e:
        log_message("Scheduled pipeline execution failed!")
        log_message(f"Error details:\n{e.stderr or e.stdout}")

def start_scheduler():
    # Schedule to run every 5 minutes
    schedule.every(5).minutes.do(job)
    
    start_msg = (
        "==========================================================\n"
        "GROWW Review Insight Analyzer - Scheduler Active\n"
        "Target Time: Every 5 minutes\n"
        f"Recipient: {RECEIVER_NAME} ({RECEIVER_EMAIL})\n"
        f"Logging to: {LOG_FILE}\n"
        "=========================================================="
    )
    log_message(start_msg)
    
    # Run once immediately on start to verify it works and generate logs
    log_message("Performing initial run on startup to generate immediate log verification...")
    job()
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    start_scheduler()
