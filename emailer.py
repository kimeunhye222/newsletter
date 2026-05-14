import os
import ssl
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
from typing import List


def _get_env_variable(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if not value:
        raise EnvironmentError(f"환경 변수가 설정되지 않았습니다: {name}")
    return value


def send_email(subject: str, text_content: str, html_content: str, recipients: List[str]) -> None:
    sender_email = _get_env_variable("GMAIL_USER")
    app_password = _get_env_variable("GMAIL_APP_PASSWORD")
    sender_name = os.getenv("EMAIL_SENDER_NAME", "비전공자의 터미널 - 김은혜")
    smtp_host = os.getenv("GMAIL_SMTP_HOST", "smtp.gmail.com")
    smtp_port = int(os.getenv("GMAIL_SMTP_PORT", "465"))

    if not recipients:
        raise ValueError("발송할 수신자가 없습니다.")

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = formataddr((sender_name, sender_email))
    message["To"] = ", ".join(recipients)
    message.set_content(text_content)
    message.add_alternative(html_content, subtype="html")

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_host, smtp_port, context=context) as server:
        server.login(sender_email, app_password)
        server.send_message(message)
