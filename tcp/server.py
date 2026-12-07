import socket
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5000))
server.listen(1)

print("TCP Server waiting for connection...")

conn, addr = server.accept()
print("Connected to:", addr)

filename = conn.recv(1024).decode()

if os.path.isfile(filename):
    with open(filename, 'rb') as f:
        data = f.read()
    conn.sendall(data)
else:
    conn.sendall(b"File not found")

conn.close()
server.close()