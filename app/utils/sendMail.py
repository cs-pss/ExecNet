import os
import smtplib
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

load_dotenv()

def send_email_async(to, subject, body):
    thread = threading.Thread(target=send_email, args=(to, subject, body))
    thread.start()

def send_email(to, subject, body):
    sender = os.getenv("ZOHOMAIL_USER")
    password = os.getenv("ExecNet_PASSWORD")

    if not sender or not password:
        return

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = to
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.zoho.in", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)
            print(f"Email sent to {to}")
    except Exception as e:
        print(f"Email failed: {e}")
