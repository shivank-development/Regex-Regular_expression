"""import re
bt='bat|bet|bit'
m=re.match(bt, 'bat')
#m=re.match(bt, 'bed')
#m=re.match(bt, 'bet_d in the table')
print(m)
if m is not None:
    m.group()
print(m) 
"""



import re
#any='.end'
any='3.14'
#m=re.match(any, 'bend')
#m=re.match(any, 'end')
m=re.match(any, '3014')
print(m)