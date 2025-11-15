import os
import requests
from dotenv import load_dotenv

load_dotenv()

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
SENDER_EMAIL = os.getenv("SENDER_EMAIL")


def send_email(to_email: str, subject: str, body_html: str):
    """
    Envoie un email via l'API SendGrid.
    body_html : contenu HTML (ex : texte avec <br>).
    """

    if not SENDGRID_API_KEY:
        raise ValueError("SENDGRID_API_KEY manquant dans le fichier .env")
    if not SENDER_EMAIL:
        raise ValueError("SENDER_EMAIL manquant dans le fichier .env")

    url = "https://api.sendgrid.com/v3/mail/send"

    payload = {
        "personalizations": [
            {
                "to": [{"email": to_email}],
            }
        ],
        "from": {"email": SENDER_EMAIL},
        "subject": subject,
        "content": [
            {
                "type": "text/html",
                "value": body_html,
            }
        ],
    }

    headers = {
        "Authorization": f"Bearer {SENDGRID_API_KEY}",
        "Content-Type": "application/json",
    }

    response = requests.post(url, json=payload, headers=headers)

    # SendGrid renvoie en général 202 Accepted si OK
    if response.status_code not in (200, 202):
        raise Exception(f"SendGrid error {response.status_code}: {response.text}")
