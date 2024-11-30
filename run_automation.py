import subprocess
import time
from datetime import datetime

# Logs execution
def log(message):
    with open("automation_log.txt", "a") as log_file:
        log_file.write(f"[{datetime.now()}] {message}\n")

try:
    # Step 1: Run Web Scraping Program
    log("Starting web scraping program...")
    subprocess.run(["python", "calendarEventsScraped.py"], check=True)
    log("Web scraping program completed successfully.")
    
    # Step 2: Run District-Wise Events Processor
    log("Starting district-wise events program...")
    subprocess.run(["python", "calendarEventsDistrictWise.py"], check=True)
    log("District-wise events program completed successfully.")
    
    # Step 3: Run Google Calendar Integration
    log("Starting Google Calendar integration program...")
    subprocess.run(["python", "finalCalendarFile.py"], check=True)
    log("Google Calendar integration completed successfully.")
    
except subprocess.CalledProcessError as e:
    log(f"Error: Program failed with exit code {e.returncode}. Command: {e.cmd}")
except Exception as e:
    log(f"Unexpected error: {e}")
