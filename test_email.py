import smtplib
from email.message import EmailMessage
import os

try:
    with open('/home/baro/.openclaw/workspace/.creds.env', 'r') as f:
        lines = f.readlines()
        creds = {}
        for line in lines:
            if '=' in line:
                key, value = line.split('=', 1)
                creds[key.strip()] = value.strip()

    user = creds['GMAIL_USER']
    password = creds['GMAIL_PASS'].replace(" ", "")  # Strip spaces just in case

    msg = EmailMessage()
    msg.set_content("This is a test email from Baro the Creator's automated system.")
    msg['Subject'] = 'Test from Baro'
    msg['From'] = user
    msg['To'] = 'razifdjamaludin@gmail.com'

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(user, password)
        smtp.send_message(msg)
    print("Success")
except Exception as e:
    print(f"Error: {e}")
