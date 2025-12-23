"""from socket import*
from time import ctime
Host='127.0.0.1'
Port=21567
Bufsiz=1024
Addr=(Host, Port)
tcp=socket(AF_INET, SOCK_STREAM)
tcp.connect(Addr)
while True:
    data=input('> ')
    while True:
        if not data:
            break
        tcp.send(data)
        data=tcp.recv(Bufsiz)
        if not data:
            break
        print(data.decode('utf-8'))
    
tcp.close()
"""


from socket import*
Host='::1'
Port=21567
Bufsiz=1024
Addr=(Host, Port)
tcp=socket(AF_INET6, SOCK_STREAM)
tcp.connect(Addr)
while True:
    data=raw_input('>')
    while True:
        if not data:
            break
        tcp.send(data)
        data=tcp.recv(Bufsiz)
        if not data:
            break
        print(data)
    
    tcp.close()    