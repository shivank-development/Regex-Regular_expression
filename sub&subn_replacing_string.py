import re
p=re.sub('X', 'Mr. smith', 'attn: X\n\nDear X,\n')
print(p)



s=re.subn('X', 'Mr. smith', 'attn: X\n\nDear X,\n')
print(s)



f=re.sub('[ae]', 'x', 'abcdef')
print(f)



fl=re.sub('[ae]', 'x', 'abcdef')
print(fl)



lk=re.sub(r'(\d{1,2})/(\d{1,2})/(\d{2}|\d{4})', r'\2/\1/\3', '2/20/1991')
print(lk)