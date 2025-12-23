import re
m=re.search('foo', 'seafood')
print(m)
if m is not None:
    m.group()


u=re.search(r'''(?x)
          \((\d{3})\)  #area code
          [ ]          #space
          (\d{3})      #prefix
          -            #dash
          (\d{4})      #endpoint number
           ''', '(800) 555-1212').group()  
print(u)