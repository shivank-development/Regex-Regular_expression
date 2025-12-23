from socket import*
Host='localhost'
Port=21567
Bufsiz=1024
Addr=(Host, Port)
while True:
    tcp=socket(AF_INET, SOCK_STREAM)
    tcp.connect(Addr)
    data=raw_input('> ')
    if not data:
        break
    tcp.send('%s\r\n' % data)
    data=tcp.recv(Bufsiz)
    if not data:
        break
    print(data.strip())
    
tcp.close()