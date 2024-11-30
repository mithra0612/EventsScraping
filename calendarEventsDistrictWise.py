import os
import csv
from datetime import datetime
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Setup WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the calendar page
url = "https://utsav.gov.in/calendar/33"
driver.get(url)

# List of all Tamil Nadu districts
districts_of_interest = [
    "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri", "Dindigul",
    "Erode", "Kallakurichi", "Kancheepuram", "Kanyakumari", "Karur", "Krishnagiri", "Madurai",
    "Nagapattinam", "Namakkal", "Nilgiri", "Perambalur", "Pudukkottai", "Ramanathapuram", "Ranipet",
    "Salem", "Sivaganga", "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tiruchirappalli",
    "Tirunelveli", "Tirupattur", "Tiruppur", "Tiruvallur", "Thiruvannamalai", "Vellore",
    "Viluppuram", "Virudhunagar"
]

# Directory to save CSV files
save_directory = r"C:\Users\sugan\OneDrive\Documents\Desktop\Other stuff\sql-py\EventsScraping\districts_csvs"

# Ensure the directory exists
os.makedirs(save_directory, exist_ok=True)

try:
    # Wait for the calendar to load
    WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, "//a[@class='fc-daygrid-day-number']"))
    )
    print("Page has loaded successfully.")

    # Scroll to the bottom of the page to ensure all events are loaded
    def scroll_to_bottom():
        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height

    scroll_to_bottom()

    # Collect all date elements
    dates = driver.find_elements(By.XPATH, "//td[contains(@class, 'fc-daygrid-day')]")
    print(f"Total dates found: {len(dates)}")

    # Prepare CSV files
    with open(os.path.join(save_directory, 'all_events_for_google_calendar.csv'), mode='w', newline='', encoding='utf-8') as all_csvfile:
        all_fieldnames = ['Subject', 'Start Date', 'Start Time', 'End Date', 'End Time', 'Location', 'Private']
        all_writer = csv.DictWriter(all_csvfile, fieldnames=all_fieldnames)
        all_writer.writeheader()

        district_wise_files = {district: open(os.path.join(save_directory, f"{district}_events.csv"), mode='w', newline='', encoding='utf-8') for district in districts_of_interest}
        district_wise_writers = {district: csv.DictWriter(file, fieldnames=all_fieldnames) for district, file in district_wise_files.items()}
        for writer in district_wise_writers.values():
            writer.writeheader()

        # Process each date element
        for date_element in dates:
            # Extract date from the "data-date" attribute
            try:
                event_date = date_element.get_attribute("data-date")
                if not event_date:
                    continue

                formatted_date = datetime.strptime(event_date, "%Y-%m-%d").strftime('%m/%d/%Y')
            except Exception as e:
                print(f"Error processing date: {e}")
                continue

            # Find events within this date cell
            events = date_element.find_elements(By.XPATH, ".//div[contains(@class, 'custom-dot')]")
            for event in events:
                event_name = event.text.strip()
                event_details = event.get_attribute("title")

                # Parse multi-day events (if applicable)
                start_date, end_date = formatted_date, formatted_date
                if "(" in event_details and "-" in event_details:
                    try:
                        date_range = event_details.split("(")[-1].split(")")[0]
                        if " - " in date_range:
                            start_date_str, end_date_str = date_range.split(" - ")
                            start_date = datetime.strptime(start_date_str.strip(), "%B %d").strftime('%m/%d') + f"/{formatted_date.split('/')[-1]}"
                            end_date = datetime.strptime(end_date_str.strip(), "%B %d").strftime('%m/%d') + f"/{formatted_date.split('/')[-1]}"
                    except Exception as e:
                        print(f"Error parsing multi-day event: {e}")

                # Write to the master CSV file
                all_writer.writerow({
                    'Subject': event_name,
                    'Start Date': start_date,
                    'Start Time': '',
                    'End Date': end_date,
                    'End Time': '',
                    'Location': '',
                    'Private': 'FALSE'
                })

                # Write to district-specific CSV files
                for district in districts_of_interest:
                    if district.lower() in event_name.lower():
                        district_wise_writers[district].writerow({
                            'Subject': event_name,
                            'Start Date': start_date,
                            'Start Time': '',
                            'End Date': end_date,
                            'End Time': '',
                            'Location': '',
                            'Private': 'FALSE'
                        })

    print("CSV files created successfully.")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    # Close district-specific files and browser
    for file in district_wise_files.values():
        file.close()
    driver.quit()
