import os
import smtplib
from email.message import EmailMessage


def send_email(subject, body, recipients):
    if not recipients:
        return {"sent": False, "reason": "No recipients configured"}

    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", 587))
    username = os.getenv("SMTP_USERNAME")
    password = os.getenv("SMTP_PASSWORD")
    sender = os.getenv("MAIL_FROM", username or "no-reply@school-management.local")
    use_tls = os.getenv("SMTP_USE_TLS", "true").lower() == "true"

    if not host:
        return {"sent": False, "reason": "SMTP_HOST not configured"}

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = ", ".join(recipients)
    message.set_content(body)

    try:
        with smtplib.SMTP(host, port, timeout=10) as server:
            if use_tls:
                server.starttls()
            if username and password:
                server.login(username, password)
            server.send_message(message)
        return {"sent": True}
    except Exception as exc:
        return {"sent": False, "reason": str(exc)}
