import socket
from blockchain import Blockchain
blockchain = Blockchain()
HOST = '0.0.0.0'
PORT = 514
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))
print("Syslog Server Running...")
while True:
    data, addr = sock.recvfrom(1024)
    message = data.decode()
    print("Received Log:", message)
    blockchain.add_block(message)
    print("Block Added Successfully")
    print('--------------------------------')
