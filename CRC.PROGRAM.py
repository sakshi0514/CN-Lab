def crc(data):
    poly = 0x1021
    c = 0xFFFF

    for b in data.encode():
        c ^= b << 8
        for i in range(8):
            if c & 0x8000:
                c = (c << 1) ^ poly
            else:
                c <<= 1
            c &= 0xFFFF
    return c

data = input("Enter data: ")
print("CRC:", hex(crc(data)))

received = input("Received data: ")
print("No error" if crc(data) == crc(received) else "Error detected")