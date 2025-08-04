import aiosmtplib
from email.message import EmailMessage

async def send_email(recipient, subject, body):
    msg = EmailMessage()
    msg["From"] = "dipanshshanker@gmail.com"
    msg["To"] = recipient
    msg["Subject"] = subject
    msg.set_content(body)

    await aiosmtplib.send(
        msg,
        hostname="smtp.gmail.com",
        port=587,
        start_tls=True,
        username="dipanshshanker@gmail.com",
        password="tzxmtgtqjsuetqkm"
    )
