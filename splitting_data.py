import re 
Data=(
    'mountain View, CA 94040',
    'Sunnyvale, CA',
    'Los Altos, 94023',
    'Cupertino 95014',
    'Palo Alto CA',
)
for datum in Data:
    print(re.split(',|(?=(?:\d{5}|[A-Z]{2}))', datum))


d=re.split(':', 'str1:str2:str3')    
print(d)