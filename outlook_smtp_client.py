import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

OUTLOOK_EMAIL = os.getenv("OUTLOOK_EMAIL")
OUTLOOK_PASSWORD = os.getenv("OUTLOOK_PASSWORD")


def send_email(to_email: str, subject: str, body_html: str):
    """
    Envoie un email via SMTP Outlook (smtp.office365.com).
    body_html : contenu HTML (ex : texte avec <br>).
    """

    if not OUTLOOK_EMAIL or not OUTLOOK_PASSWORD:
        raise ValueError("OUTLOOK_EMAIL ou OUTLOOK_PASSWORD manquant dans le fichier .env")

    msg = MIMEText(body_html, "html", "utf-8")
    msg["Subject"] = subject
    msg["From"] = OUTLOOK_EMAIL
    msg["To"] = to_email

    with smtplib.SMTP("smtp.office365.com", 587) as server:
        server.starttls()
        server.login(OUTLOOK_EMAIL, OUTLOOK_PASSWORD)
        server.send_message(msg)
