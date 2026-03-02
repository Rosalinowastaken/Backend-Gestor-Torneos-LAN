from dataclasses import dataclass
import re
import smtplib
import ssl
from email.message import EmailMessage
import mimetypes

import os

from modules.singleton import ThreadSafeSingleton



@dataclass
class MailLoginData():
    host: str
    port: str
    user: str
    password: str

class MailClient(metaclass=ThreadSafeSingleton):
    
    def __init__(self, login_data: MailLoginData=None):
        if not login_data:
            login_data = MailLoginData(
                host=os.getenv('MAIL_HOST'),
                port=os.getenv('MAIL_PORT'),
                user=os.getenv('MAIL_USER'),
                password=os.getenv('MAIL_PASSWORD')
            )
        
        context = ssl.create_default_context()
        self.user = login_data.user
        try:
            smtp_client = smtplib.SMTP(host=login_data.host, port=login_data.port)
            smtp_client.ehlo()
            smtp_client.starttls(context=context)
            smtp_client.ehlo()
            smtp_client.login(user=login_data.user, password=login_data.password)
            self.smtp_client = smtp_client
            print("Login correcto.")
        except Exception as e:
            print(f"Error en login: {e}")

    def send_mail(self, subject, body, to, pdfs=None, attachment_paths=None):
        try:
            msg = EmailMessage()
            msg["From"] = self.user
            msg["To"] = to
            msg["Subject"] = subject
            msg.set_content(body)

            if attachment_paths:
                for attachment_path in attachment_paths:
                    with open(attachment_path, "rb") as f:
                        ctype, encoding = mimetypes.guess_type(attachment_path)
                        if ctype is None or encoding is not None:
                            ctype = "application/octet-stream"
                        maintype, subtype = ctype.split("/", 1)
                        msg.add_attachment(f.read(), maintype=maintype, subtype=subtype, filename=attachment_path)

            if pdfs:
                for pdf_data in pdfs:
                    for filename, pdf_bytes in pdf_data.items():
                        msg.add_attachment(pdf_bytes, maintype="application", subtype="pdf", filename=filename)

            self.smtp_client.send_message(msg)
            print(f"Email sent to {to}.")
        except Exception as e:
            print(f"Error sending email: {e}")

    def close(self):
        if self.smtp_client:
            self.smtp_client.quit()
            print("Conexion cerrada.")


def validate_email(email: str) -> bool:
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)