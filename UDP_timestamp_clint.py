from socket import*
Host='localhost'
Port=21567
Bufsiz=1024
Addr=(Host, Port)
udp=socket(AF_INET6, SOCK_DGRAM)
while True:
    data=raw_input('> ')
    while True:
        if not data:
            break
        udp.sendto(data,Addr)
        data, Addr=udp.recvfrom(Bufsiz)
        if not data:
            break
        print(data)
    
    udp.close()   