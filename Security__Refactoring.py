from imaplib import IMAP4_SSL
from poplib import POP3_SSL
from smtplib import SMTP_SSL
from secrets import *
who=...#xxx@yahoo/gmail.com where MAILBOX = xxx
from_=who
to=[who]
headers=[
    'From: %s' % from_,
    'To: %s' % ', '.join(to),
    'subject:test SMTP send via 465/SSL',
]
body=[
    'Hello',
    'World!',
]
msg='\r\n\r\n'.join(('\r\n'.join(headers),'\r\n'.join(body)))
print(msg)