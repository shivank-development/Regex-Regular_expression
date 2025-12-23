from nntplib import NNTP
n=NNTP('your.nntp.server')
r,c,f,l,g=n.group('comp.lang.python')
...
n.quit()