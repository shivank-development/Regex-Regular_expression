"""
import re
bt='bat|bet|bit'
m=re.search(bt, 'bat')
#m=re.search(bt, 'bed')
#m=re.search(bt, 'bet_d in the table')
print(m)
if m is not None:
    m.group()
print(m)
"""

import re
bt='bat|cat'
ct='bat&cat'
m=re.match(bt, ct)
print(m)