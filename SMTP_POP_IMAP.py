import sys
import smtplib
from email.mime.text import MIMEText
from smtplib import SMTP_SSL, SMTPServerDisconnected
from socket import error as socket_error

# Assuming you have a separate file `secret.py` with:
# MAILBOX = 'your_email@yahoo.com'
# PASSWD = 'your_app_password'

from secret import MAILBOX, PASSWD  # Make sure this file is safe and .gitignored

def get_subject(msg_lines, default='(no Subject line)'):
    """Extract the Subject line from a raw list of message headers."""
    for line in msg_lines:
        if line.startswith('Subject:'):
            return line.strip()
        if line.strip() == '':
            break  # end of headers
    return default

def send_email_ssl(from_, to, subject, body):
    print("Doing SMTP send via SSL...")

    try:
        msg = MIMEText(body)
        msg['Subject'] = subject
        msg['From'] = from_
        msg['To'] = to

        with SMTP_SSL('smtp.mail.yahoo.com', 465) as server:
            server.login(MAILBOX, PASSWD)
            server.sendmail(from_, [to], msg.as_string())
            print("SSL mail sent!")

    except SMTPServerDisconnected:
        print("Error: SMTP server disconnected.")
    except socket_error as e:
        print(f"Socket error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

# Example usage
if __name__ == '__main__':
    TO = 'recipient@example.com'
    SUBJECT = 'Test Email from Python'
    BODY = 'Hello from a clean SMTP/SSL Yahoo Mail script.'

    send_email_ssl(MAILBOX, TO, SUBJECT, BODY)
