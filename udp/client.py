

import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

filename = input("Enter filename: ")

client.sendto(filename.encode(), ('127.0.0.1', 5001))

data, addr = client.recvfrom(65507)

print("Server Response:")
print(data.decode(errors='replace'))

client.close()