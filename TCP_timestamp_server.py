from socket import*
from time import ctime
Host=''
Port=21567
Bufsiz=1024
Addr=(Host, Port)
tcp=socket(AF_INET, SOCK_STREAM)
tcp.bind(Addr)
tcp.listen(5)
while True:
    print('Waiting for connection.....')
    tcps, Addr=tcp.accept()
    print('....connection from:', Addr)
    while True:
        data=tcps.recv(Bufsiz)
        if not data:
            break
        #tcps.send('[%s] %s' % (ctime(), data))
        tcps.send('[%s] %s' % (bytes(ctime(),'utf-8'), data))
    tcps.close()
    tcp.close()        