# import os
# import pickle
# import pandas as pd
# from google_auth_oauthlib.flow import InstalledAppFlow
# from google.auth.transport.requests import Request
# from googleapiclient.discovery import build
# from googleapiclient.errors import HttpError
# from googleapiclient.http import MediaFileUpload
# import requests

# # Google Calendar API setup
# SCOPES = [
#     'https://www.googleapis.com/auth/drive.file',  # For Google Drive
#     'https://www.googleapis.com/auth/calendar'    # For Google Calendar
# ]

# # Directory containing the district-wise CSVs (uploaded to Google Drive)
# # Specify the Google Drive folder ID for district CSVs
# drive_folder_id = '1_yeynHTFFQSrzkWUcs0I5iL6yShEgNqz'  # Replace with your actual folder ID

# # List of known districts in Tamil Nadu for validation (same as your existing list)
# districts_of_tamil_nadu = [
#     "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri", "Dindigul",
#     "Erode", "Kallakurichi", "Kancheepuram", "Kanyakumari", "Karur", "Krishnagiri", "Madurai",
#     "Nagapattinam", "Namakkal", "Nilgiri", "Perambalur", "Pudukkottai", "Ramanathapuram", "Ranipet",
#     "Salem", "Sivaganga", "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tiruchirappalli",
#     "Tirunelveli", "Tirupattur", "Tiruppur", "Tiruvallur", "Thiruvannamalai", "Vellore",
#     "Viluppuram", "Virudhunagar"
# ]

# # Function to authenticate and return Google Calendar and Drive API service
# def authenticate_google_api():
#     creds = None
#     if os.path.exists('token.pickle'):
#         with open('token.pickle', 'rb') as token:
#             creds = pickle.load(token)

#     if not creds or not creds.valid:
#         if creds and creds.expired and creds.refresh_token:
#             creds.refresh(Request())
#         else:
#             flow = InstalledAppFlow.from_client_secrets_file(
#                 'credentials.json', SCOPES)
#             creds = flow.run_local_server(port=0)

#         with open('token.pickle', 'wb') as token:
#             pickle.dump(creds, token)

#     # Build the Google Drive and Calendar API client
#     drive_service = build('drive', 'v3', credentials=creds)
#     calendar_service = build('calendar', 'v3', credentials=creds)
#     return drive_service, calendar_service

# # Function to create Google Calendar
# def create_google_calendar(service, calendar_name):
#     calendar = {
#         'summary': calendar_name,
#         'timeZone': 'Asia/Kolkata'
#     }
#     created_calendar = service.calendars().insert(body=calendar).execute()
#     return created_calendar['id']

# # Function to upload events from CSV to Google Calendar
# def upload_events_to_google_calendar(service, calendar_id, csv_file):
#     try:
#         df = pd.read_csv(csv_file)

#         for index, row in df.iterrows():
#             event = {
#                 'summary': row['Subject'],
#                 'location': row['Location'],
#                 'description': row.get('Description', ''),
#                 'start': {
#                     'dateTime': f"{row['Start Date']}T{row['Start Time']}:00",
#                     'timeZone': 'Asia/Kolkata',
#                 },
#                 'end': {
#                     'dateTime': f"{row['End Date']}T{row['End Time']}:00",
#                     'timeZone': 'Asia/Kolkata',
#                 },
#             }
#             event = service.events().insert(calendarId=calendar_id, body=event).execute()
#             print(f"Event '{row['Subject']}' created successfully in Google Calendar!")

#     except HttpError as error:
#         print(f"An error occurred: {error}")

# # Function to get the list of district CSVs from Google Drive folder
# def get_district_csv_files(drive_service, folder_id):
#     query = f"'{folder_id}' in parents and mimeType='application/vnd.ms-excel'"
#     results = drive_service.files().list(q=query, fields="files(id, name)").execute()
#     files = results.get('files', [])
#     return files

# # Authenticate Google services
# drive_service, calendar_service = authenticate_google_api()

# # Get all district CSV files from Google Drive folder
# district_csv_files = get_district_csv_files(drive_service, drive_folder_id)

# # Iterate through district CSV files, create calendar, and upload events
# for file in district_csv_files:
#     file_name = file['name']
#     file_id = file['id']
    
#     # Download the CSV file from Google Drive
#     request = drive_service.files().get_media(fileId=file_id)
#     file_path = f'./{file_name}'
#     with open(file_path, 'wb') as f:
#         downloader = MediaIoBaseDownload(f, request)
#         done = False
#         while done is False:
#             status, done = downloader.next_chunk()

#     # Create a new Google Calendar for the district
#     calendar_name = file_name.replace('.csv', '')
#     calendar_id = create_google_calendar(calendar_service, calendar_name)
#     print(f"Created Google Calendar: {calendar_name}")

#     # Upload events from the CSV to the created calendar
#     upload_events_to_google_calendar(calendar_service, calendar_id, file_path)

#     # Remove the downloaded CSV after processing
#     os.remove(file_path)

# print("CSV files imported and events uploaded to Google Calendar successfully!")


# import os
# import pickle
# import pandas as pd
# from google_auth_oauthlib.flow import InstalledAppFlow
# from google.auth.transport.requests import Request
# from googleapiclient.discovery import build
# from googleapiclient.errors import HttpError
# import requests

# # Google API setup
# SCOPES = [
#     'https://www.googleapis.com/auth/drive.file',  # For Google Drive
#     'https://www.googleapis.com/auth/calendar',   # Full access to Google Calendar
#     'https://www.googleapis.com/auth/calendar.events',   # Full access to Google Calendar
# ]

# # Path to your all_events.csv
# all_events_path = r'C:\Users\sugan\OneDrive\Documents\Desktop\Other stuff\sql-py\all_events.csv'

# # Directory containing the district-wise CSVs
# district_folder = r'C:\Users\sugan\OneDrive\Documents\Desktop\Other stuff\sql-py\EventsScraping\districts_csvs'

# # List of known districts in Tamil Nadu for validation
# districts_of_tamil_nadu = [
#     "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri", "Dindigul",
#     "Erode", "Kallakurichi", "Kancheepuram", "Kanyakumari", "Karur", "Krishnagiri", "Madurai",
#     "Nagapattinam", "Namakkal", "Perambalur", "Pudukkottai", "Ramanathapuram", "Salem", "Sivaganga",
#     "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tirunelveli", "Tiruppur", "Tiruvallur", "Tiruvannamalai",
#     "Vellore", "Viluppuram", "Virudhunagar"
# ]

# # Function to authenticate and return Google Calendar API service
# def authenticate_google_calendar():
#     creds = None
#     # Check if token.pickle file exists for storing user credentials
#     if os.path.exists('token.pickle'):
#         with open('token.pickle', 'rb') as token:
#             creds = pickle.load(token)

#     # If credentials are not valid or don't exist, re-authenticate
#     if not creds or not creds.valid:
#         if creds and creds.expired and creds.refresh_token:
#             creds.refresh(Request())
#         else:
#             flow = InstalledAppFlow.from_client_secrets_file(
#                 'credentials/credentials.json', SCOPES)
#             creds = flow.run_local_server(port=0)

#         # Save credentials to a file for next use
#         with open('token.pickle', 'wb') as token:
#             pickle.dump(creds, token)

#     # Build the Google Calendar service
#     service = build('calendar', 'v3', credentials=creds)
#     return service

# # Function to check if a Google Calendar already exists by name
# def get_existing_calendar_id(service, calendar_name):
#     try:
#         calendars = service.calendarList().list().execute()
#         for calendar in calendars['items']:
#             if calendar['summary'] == calendar_name:
#                 print(f"Found existing calendar: {calendar_name}, Calendar ID: {calendar['id']}")
#                 return calendar['id']
#         return None
#     except HttpError as error:
#         print(f"Error fetching calendars: {error}")
#         return None

# # Function to create a Google Calendar for a district
# def create_google_calendar(service, calendar_name):
#     existing_calendar_id = get_existing_calendar_id(service, calendar_name)
#     if existing_calendar_id:
#         return existing_calendar_id  # Return existing calendar ID if it exists

#     calendar = {
#         'summary': calendar_name,
#         'timeZone': 'Asia/Kolkata'
#     }
#     try:
#         created_calendar = service.calendars().insert(body=calendar).execute()
#         print(f"Created new calendar with ID: {created_calendar['id']}")
#         return created_calendar['id']
#     except HttpError as error:
#         print(f"Failed to create calendar: {error}")
#         return None

# # Function to upload events from CSV to Google Calendar
# # Function to upload events from CSV to Google Calendar
# def upload_events_to_google_calendar(service, calendar_id, csv_file):
#     try:
#         df = pd.read_csv(csv_file)

#         for index, row in df.iterrows():
#             # Print event details for debugging
#             print(f"Uploading event: {row['Subject']}")
#             print(f"Start DateTime: {row['Start Date']}T{row['Start Time']}")
#             print(f"End DateTime: {row['End Date']}T{row['End Time']}")

#             # Validate start and end times
#             start_datetime = f"{row['Start Date']}T{row['Start Time']}:00"
#             end_datetime = f"{row['End Date']}T{row['End Time']}:00"

#             # Ensure both start and end are in proper ISO format (with timezone)
#             event = {
#                 'summary': row['Subject'],
#                 'location': row['Location'],
#                 'description': row.get('Description', ''),
#                 'start': {
#                     'dateTime': start_datetime,
#                     'timeZone': 'Asia/Kolkata',
#                 },
#                 'end': {
#                     'dateTime': end_datetime,
#                     'timeZone': 'Asia/Kolkata',
#                 },
#             }

#             # Log the full event before sending to Google Calendar
#             print(f"Event Details: {event}")

#             # Insert event into calendar
#             event = service.events().insert(calendarId=calendar_id, body=event).execute()
#             print(f"Event '{row['Subject']}' created successfully in Google Calendar!")

#     except HttpError as error:
#         print(f"An error occurred while uploading events: {error}")
#         # Further debugging: Print the response to understand the error
#         print(f"Error details: {error.content}")


# # Function to list all calendars in the Google Calendar account
# def list_google_calendars(service):
#     try:
#         calendars = service.calendarList().list().execute()
#         print("Existing Calendars:")
#         for calendar in calendars['items']:
#             print(f"Calendar Name: {calendar['summary']}, Calendar ID: {calendar['id']}")
#     except HttpError as error:
#         print(f"Error fetching calendars: {error}")

# # Authenticate Google Calendar API
# calendar_service = authenticate_google_calendar()

# # Read the all_events.csv and create a dictionary mapping Subject to Location
# all_events = pd.read_csv(all_events_path)
# event_to_location = dict(zip(all_events['Subject'], all_events['Location']))

# # Iterate through all files in the district folder and update locations
# for file_name in os.listdir(district_folder):
#     if file_name.endswith('.csv'):
#         district_path = os.path.join(district_folder, file_name)

#         # Read the district-wise CSV
#         district_data = pd.read_csv(district_path)

#         # Update the 'Location' column by mapping 'Subject' to 'Location' from all_events.csv
#         district_data['Location'] = district_data['Subject'].map(event_to_location)

#         # Save the updated district CSV directly
#         try:
#             district_data.to_csv(district_path, index=False)
#             print(f"Updated file: {file_name}")

#             # Now upload the events from this district file to Google Calendar
#             calendar_name = file_name.replace('.csv', '')
#             calendar_id = create_google_calendar(calendar_service, calendar_name)
#             if calendar_id:
#                 print(f"Uploading events to Google Calendar: {calendar_name}")
#                 upload_events_to_google_calendar(calendar_service, calendar_id, district_path)
#             else:
#                 print(f"Failed to create or find calendar for {calendar_name}")

#         except Exception as e:
#             print(f"Error saving {file_name}: {e}")

# # List all calendars created after uploading events
# list_google_calendars(calendar_service)

# print("Locations updated and events uploaded successfully!")
import os
import pickle
import pandas as pd
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import requests
from datetime import datetime

# Google API setup
SCOPES = [
    'https://www.googleapis.com/auth/drive.file',  # For Google Drive
    'https://www.googleapis.com/auth/calendar',   # Full access to Google Calendar
    'https://www.googleapis.com/auth/calendar.events',   # Full access to Google Calendar
]

# Path to your all_events.csv (no updates will be done to this file)
all_events_path = r'C:\Users\sugan\OneDrive\Documents\Desktop\Other stuff\sql-py\all_events.csv'

# Directory containing the district-wise CSVs
district_folder = r'C:\Users\sugan\OneDrive\Documents\Desktop\Other stuff\sql-py\EventsScraping\districts_csvs'

# List of known districts in Tamil Nadu for validation
districts_of_tamil_nadu = [
    "Ariyalur", "Chengalpattu", "Chennai", "Coimbatore", "Cuddalore", "Dharmapuri", "Dindigul",
    "Erode", "Kallakurichi", "Kancheepuram", "Kanyakumari", "Karur", "Krishnagiri", "Madurai",
    "Nagapattinam", "Namakkal", "Perambalur", "Pudukkottai", "Ramanathapuram", "Salem", "Sivaganga",
    "Tenkasi", "Thanjavur", "Theni", "Thoothukudi", "Tirunelveli", "Tiruppur", "Tiruvallur", "Tiruvannamalai",
    "Vellore", "Viluppuram", "Virudhunagar"
]

# Function to authenticate and return Google Calendar API service
def authenticate_google_calendar():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials/credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    service = build('calendar', 'v3', credentials=creds)
    return service

# Function to check if a calendar exists
def check_if_calendar_exists(service, calendar_name):
    try:
        calendars = service.calendarList().list().execute()
        for calendar in calendars['items']:
            if calendar['summary'] == calendar_name:
                print(f"Calendar '{calendar_name}' already exists.")
                return calendar['id']
        return None  # Calendar doesn't exist
    except HttpError as error:
        print(f"Error checking calendars: {error}")
        return None

# Function to create a calendar or get the existing one
def create_or_get_google_calendar(service, calendar_name):
    calendar_id = check_if_calendar_exists(service, calendar_name)
    if calendar_id:
        return calendar_id
    else:
        calendar = {
            'summary': calendar_name,
            'timeZone': 'Asia/Kolkata'
        }
        try:
            created_calendar = service.calendars().insert(body=calendar).execute()
            print(f"Created calendar with ID: {created_calendar['id']}")
            return created_calendar['id']
        except HttpError as error:
            print(f"Failed to create calendar: {error}")
            return None

# Function to check for existing events
def check_existing_event(service, calendar_id, event_summary, event_date):
    try:
        events = service.events().list(
            calendarId=calendar_id,
            timeMin=f"{event_date}T00:00:00Z",
            timeMax=f"{event_date}T23:59:59Z",
            singleEvents=True
        ).execute()
        for event in events.get('items', []):
            if event['summary'] == event_summary:
                print(f"Event '{event_summary}' already exists on {event_date}. Skipping.")
                return True
        return False
    except HttpError as error:
        print(f"Failed to check for existing events: {error}")
        return False

# Function to get district name from location using Geoapify API
def get_district_from_location_name(api_key, location_name):
    if location_name in districts_of_tamil_nadu:
        print(f"The location '{location_name}' is already a district.")
        return location_name

    location_with_state = f"{location_name}, Tamil Nadu"
    url = f"https://api.geoapify.com/v1/geocode/search?text={location_with_state}&apiKey={api_key}"

    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        try:
            state_district = data['features'][0]['properties']['state_district']
            print(f"District: {state_district}")
            return state_district
        except KeyError:
            print("District information not available.")
            return None
    else:
        print(f"Error fetching data: {response.status_code}")
        return None

# Authenticate Google Calendar API
calendar_service = authenticate_google_calendar()

# Read the all_events.csv and create a dictionary mapping Subject to Location
all_events = pd.read_csv(all_events_path)
event_to_location = dict(zip(all_events['Subject'], all_events['Location']))

# Main loop to process district-wise CSVs
for file_name in os.listdir(district_folder):
    if file_name.endswith('.csv') and file_name != 'all_events_for_google_calendar.csv':  # Skip all_events_for_google_calendar.csv
        district_path = os.path.join(district_folder, file_name)

        # Read the district-wise CSV
        district_data = pd.read_csv(district_path)

        # Skip empty files
        if district_data.empty:
            print(f"Skipping empty file: {file_name}")
            continue

        # Update the 'Location' column by mapping 'Subject' to 'Location' from all_events.csv
        district_data['Location'] = district_data['Subject'].map(event_to_location)

        # Save the updated district CSV directly
        try:
            district_data.to_csv(district_path, index=False)
            print(f"Updated file: {file_name}")

            # Create or find the calendar
            calendar_name = file_name.replace('.csv', '')
            calendar_id = create_or_get_google_calendar(calendar_service, calendar_name)
            if not calendar_id:
                print(f"Failed to create or find calendar for {calendar_name}. Skipping.")
                continue

            print(f"Using Google Calendar: {calendar_name}")

            # Process events for the current district
            for index, row in district_data.iterrows():
                try:
                    # Parse and validate event dates
                    start_date = datetime.strptime(row['Start Date'], '%m/%d/%Y').strftime('%Y-%m-%d')
                    end_date = datetime.strptime(row['End Date'], '%m/%d/%Y').strftime('%Y-%m-%d')
                except ValueError:
                    print(f"Skipping row {index} due to invalid date format")
                    continue

                # Check for duplicate events
                if check_existing_event(calendar_service, calendar_id, row['Subject'], start_date):
                    continue

                # Prepare the event
                event = {
                    'summary': row['Subject'],
                    'location': row['Location'],
                    'description': row.get('Description', ''),
                    'start': {
                        'date': start_date,
                        'timeZone': 'Asia/Kolkata',
                    },
                    'end': {
                        'date': end_date,
                        'timeZone': 'Asia/Kolkata',
                    },
                }

                # Insert the event into Google Calendar
                try:
                    calendar_service.events().insert(calendarId=calendar_id, body=event).execute()
                    print(f"Event '{row['Subject']}' created successfully.")
                except HttpError as error:
                    print(f"Failed to create event: {error}")
        except Exception as e:
            print(f"Error processing file {file_name}: {e}")

print("Locations updated and events uploaded successfully!")

