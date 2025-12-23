from imaplib import IMAP4_SSL
from poplib import POP3_SSL
from smtplib import SMTP_SSL
from secrets import *
s=SMTP_SSL('smtp.mail.yahoo.com', 465)
s.login(MAILBOX, PASSWD)
s.sendmail(from_, to, msg)
s.quit()
print('SSL:mail sent!')
s=POP3_SSL('pop.mail.yahoo.com',995)
s.user(MAILBOX)
s.pass_(PASSWD)
rv,msg,sz=s.retr(s.stat()[0])
s.quit()