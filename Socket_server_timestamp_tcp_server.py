from socketserver import (TCPServer as TCP, StreamRequestHandler as SRH)
from time import ctime
Host=''
Port=21567
Addr=(Host, Port)
class MyRequestHandler(SRH):
    def handle(self):
        print('connected from:', self.client_address)
        self.wfile.write('[%s] %s ' % (ctime(), self.rfile.readline()))
tcp=TCP(Addr, MyRequestHandler)        
print('waiting for connection.....')
tcp.serve_forever()
    