from socket import*
from time import ctime
Host=''
Port=21567
Bufsiz=1024
Addr=(Host, Port)
udp=socket(AF_INET, SOCK_DGRAM)
udp.bind(Addr)
while True:
    print('Waiting for message.....')
    data, Addr=udp.recvfrom(Bufsiz)
    udp.sendto('[%s] %s' % (ctime(),data),Addr)
    print('recived from and returned to :', Addr)    
    udp.close()