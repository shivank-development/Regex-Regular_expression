from imaplib import IMAP4
s=IMAP4('imap.python.is.cool')
...
s.close()
s.logout()




s=IMAP4('imap.python.is.cool')
s.login('wesley', 'youllneverguess')
rsp,msgs=s.select('INBOX', True)
print(rsp, msgs)
rsp,data=s.fetch(msgs[0], '(RFC822)')
print(rsp)
for line in data[0][1].splitlines()[:5]:
    print(line)
s.close()
s.logout()    