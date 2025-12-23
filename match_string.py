import re
#m=re.match('foo', 'foo')
#m=re.match('foo', 'boo')
m=re.match('foo', 'food in the table')
print(m)
if m is not None:
    m.group()
print(m)   



