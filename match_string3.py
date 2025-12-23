import re
patt='\w+@(\w+\.)*\w+\.com'
s=re.match(patt, 'nobody@www.xxx.yyy.zzz.com').group()
print(s)
t=re.match('(\w\w\w)-(\d\d\d)', 'abc-123').group()
print(t)
q=re.match('(\w\w\w)-(\d\d\d)', 'abc-123').group(1)
print(q)
i=re.match('(\w\w\w)-(\d\d\d)', 'abc-123').group(2)
print(i)