from random import randrange, choice
from string import ascii_lowercase as lc
from sys import maxint
from time import ctime
tlds=('com', 'edu', 'net', 'org', 'gov')
for i in xrange(randrange(5, 11)):
    d=randrange(maxint)
    h=ctime(d)
    l=randrange(4, 8)
    login=''.join(choice(lc) for j in range(l))
    dl=randrange(l, 13)
    dom=''.join(choice(lc) for j in xrange(dl))
    print('%s::%s@%s.%s::%d-%d-%d' % (h, login,dom, choice(tlds),d, l, dl))