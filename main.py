from datetime import datetime
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

SCOPES = ["https://www.googleapis.com/auth/calendar"]

creds = None

# Load saved token if it exists
if os.path.exists("token.json"):
    creds = Credentials.from_authorized_user_file("token.json", SCOPES)

# Log in if needed
if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json",
            SCOPES,
        )
        creds = flow.run_local_server(port=0)

    with open("token.json", "w") as token:
        token.write(creds.to_json())

service = build("calendar", "v3", credentials=creds)

event = {
    "summary": "Test event",
    "start": {
        "dateTime": "2026-06-25T06:00:00",
        "timeZone": "America/New_York"
    },
    "end": {
        "dateTime": "2026-06-25T07:00:00",
        "timeZone": "America/New_York"
    }
}

created_event = service.events().insert(
    calendarId="primary",
    body=event
).execute()

print("Event created:")
print(created_event.get("htmlLink"))
