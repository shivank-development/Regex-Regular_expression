import re
s=re.findall('car', 'car')
print(s)
p=re.findall('car', 'scary')
print(p)
q=re.findall('car', 'carry the barcardi to the car')
print(q)
yu=re.findall(r'(?i)yes', 'yes? yes. YES!!')
print(yu)
er=re.findall(r'(?i)th\w+', 'The quickest way is through this tunnel.')
print(er)



s='this and that.'
a=re.findall(r'(th\w+) and (th\w+)', s, re.I)
print(a)
k=re.finditer(r'(th\w+) and (th\w+)', s, re.I).__next__().group()
print(k)
l=re.finditer(r'(th\w+) and (th\w+)', s, re.I).__next__().group(1)
print(l)
o=re.finditer(r'(th\w+) and (th\w+)', s, re.I).__next__().group(2)
print(o)
w=[g.group() for g in re.finditer(r'(th\w+) and (th\w+)',s ,re.I)]
print(w)
kl=re.finditer(r'(th\w+) and (th\w+)', s, re.I)
print(kl)
kp=re.finditer(r'(th\w+)', s, re.I)
print(kp)
f=kp.__next__()
print(f.group())
print(f.group(1))
fs=kp.__next__()
print(fs.group())
print(fs.group(1))
lh=[g.group(1) for g in re.finditer(r'(th\w+)',s ,re.I)]
print(lh)