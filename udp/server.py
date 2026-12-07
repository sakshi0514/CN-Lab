

import socket
import os

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(('127.0.0.1', 5001))

print("UDP Server waiting...")

while True:
    filename, addr = server.recvfrom(1024)
    filename = filename.decode()

    print("Requested file:", filename)

    if os.path.isfile(filename):
        with open(filename, 'rb') as f:
            data = f.read()
        response = data
    else:
        response = b"File not found"

    server.sendto(response, addr)

    break

server.close()