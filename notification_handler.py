import base64
from email.message import EmailMessage
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
import os
import logging
from settings import Settings
from retry import retry


settings = Settings()
SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

def get_credentials():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
                logging.info("Gmail token refreshed successfully.")
            except Exception as e:
                logging.error(f"Token refresh failed. {e}")
                creds = None
        if not creds:
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_local_server(port=0)
            logging.info("New Gmail OAuth token generated.")

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return creds

def create_message(df):
    message = EmailMessage()
    names = df['name'].tolist()
    message.set_content(f"Hello User,\nThere are {len(names)} products running out soon : {', '.join(names)}. "
                        "Don't forget to re-stock them.\n\nBest regards,\nPyDev")

    message["To"] = settings.TO_EMAIL
    message["From"] = settings.FROM_EMAIL
    message["Subject"] = settings.SUBJECT

    encoded_message = base64.urlsafe_b64encode(message.as_bytes()).decode()

    return {"raw": encoded_message}

def send_to_gmail(df):
    """Create and send an email message
    Print the returned  message id
    Returns: Message object, including message id
    """
    send_message = None
    creds = get_credentials()

    service = build("gmail", "v1", credentials=creds)
    
    send_message = retry(
        lambda: service.users()
        .messages()
        .send(userId="me", body=create_message(df))
        .execute(), 'Gmail notification')
    logging.info(f'Notification was sent to Gmail, message Id: {send_message["id"]}')
   
    return send_message