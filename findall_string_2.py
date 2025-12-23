import re
gh=re.findall(r'(?im)(^th[\w]+)', """
This ine is the first,
another line,
that line, it's the best
""")
print(gh)


df=re.findall(r'th.+', '''
              The first line
              The second line
              The third line
              ''')
print(df)


fg=re.findall(r'(?s)th.+', '''
              The first line
              The second line
              The third line
              ''')
print(fg)