import re
m=re.match('[cr][23][dp][o2]', 'c2do')
print(m)
r=re.match('r2d2|c3po', 'c2do')
print(r)
s=re.match('r2d2|c3po', 'c2d2')