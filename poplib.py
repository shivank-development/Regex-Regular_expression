from poplib import POP3
p=POP3('pop.python.is.cool')
p.user(...)
p.pass_(...)
...
p.quit()




from poplib import POP3
p=POP3('pop.python.is.cool')
p.user('wesley')
p.pass_('youllNeverGuess')
p.stat()
print(p)
rsp, msg,siz=p.retr(102)
print(rsp,siz)
for eachline in msg:
    print(eachline)
p.quit()    