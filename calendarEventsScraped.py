from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import csv
from datetime import datetime

# Configure WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
url = "https://utsav.gov.in/calendar/33"
driver.get(url)

try:
    # Wait for events to load
    WebDriverWait(driver, 20).until(
        EC.presence_of_all_elements_located((By.XPATH, "//a[contains(@class, 'fc-daygrid-event')]"))
    )
    print("Page loaded successfully.")

    # Extract all event links
    events = driver.find_elements(By.XPATH, "//a[contains(@class, 'fc-daygrid-event') and contains(@href, 'utsav.gov.in')]")
    print(f"Found {len(events)} events.")

    # Prepare CSV
    with open("all_events.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = ['Subject', 'Start Date', 'Start Time', 'End Date', 'End Time', 'Location', 'Private']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for event in events:
            href = event.get_attribute("href")
            driver.execute_script(f"window.open('{href}', '_blank');")
            driver.switch_to.window(driver.window_handles[-1])

            try:
                # Extract event details
                event_name = driver.find_element(By.XPATH, "//h1").text
                event_location = driver.find_element(By.XPATH, "//div[contains(@class, 'address')]").text
                event_date = datetime.now().strftime("%Y-%m-%d")  # Placeholder

                # Write the event details in the specified format
                writer.writerow({
                    'Subject': event_name,
                    'Start Date': event_date,
                    'Start Time': '',
                    'End Date': event_date,
                    'End Time': '',
                    'Location': event_location,
                    'Private': 'FALSE'
                })

                print(f"Saved event: {event_name}")

            except Exception as e:
                print(f"Error extracting event: {e}")
            finally:
                # Close the event tab and switch back to the calendar tab
                driver.close()
                driver.switch_to.window(driver.window_handles[0])

    print("CSV successfully created.")
except Exception as e:
    print(f"Error: {e}")
finally:
    driver.quit()

