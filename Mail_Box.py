import imaplib
import email
from io import StringIO

def get_subject(msg):
    return msg['Subject']
MAILBOX = 'your_email@yahoo.com'
PASSWD = 'your_password'

s = imaplib.IMAP4_SSL('imap.mail.yahoo.com', 993)
s.login(MAILBOX, PASSWD)
rsp, msgs = s.select('INBOX', True)
rsp, data = s.fetch(msgs[0], '(RFC822)')
raw_email = data[0][1]
email_message = email.message_from_bytes(raw_email)
subject = get_subject(email_message)
print(subject)
s.close()
s.logout()S