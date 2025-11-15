import os
import msal
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
TENANT_ID = os.getenv("TENANT_ID")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["https://graph.microsoft.com/.default"]
GRAPH_URL = "https://graph.microsoft.com/v1.0/me/sendMail"


def get_access_token():
    app = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET
    )

    token = app.acquire_token_silent(SCOPE, account=None)

    if not token:
        token = app.acquire_token_for_client(scopes=SCOPE)

    if "access_token" not in token:
        raise Exception(f"Auth error: {token}")

    return token["access_token"]


def send_email(to_email, subject, body):
    access_token = get_access_token()

    email_msg = {
        "message": {
            "subject": subject,
            "body": {
                "contentType": "HTML",
                "content": body
            },
            "toRecipients": [
                {"emailAddress": {"address": to_email}}
            ]
        },
        "saveToSentItems": "true"
    }

    response = requests.post(
        GRAPH_URL,
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        },
        json=email_msg
    )

    if response.status_code not in [200, 202]:
        raise Exception(f"SendMail error: {response.status_code}, {response.text}")

    return True
