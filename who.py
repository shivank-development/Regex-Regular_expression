import re
import os
f=os.popen('who', 'r')
for line in f:
    print(re.split(r'\s\s+', line.rstrip()))
f.close()    




f=open('whodata.txt', 'r')
for line in f:
    print(re.split(r'\s\s+', line))
f.close()


from distutils import warn as printf
with os.popen('who', 'r') as f:
    for line in f:
      print(re.split(r'\s\s+|\t', line.strip()))
f.close()