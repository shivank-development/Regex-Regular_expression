from smtplib import SMTP
n=SMTP('smtp.yourdomain.com')
n.quit()




s=SMTP('smtp.python.is.cool')
s.set_debuglevel(1)
s.sendmail('wesley@python.is.cool',('wesley@python.is.cool','chun@python.is.cool'),'''FROM: wesley@python.is.cool\r\nTo:wesley@python.is.cool, chun@python.is.cool\r\nSubject: test msg\r\n\r\nxxx\r\n.''')
print(s)