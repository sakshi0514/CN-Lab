capacity = 10
rate = 3
bucket = 0

for p in map(int, input("Packets: ").split()):
    if bucket + p > capacity:
        print("Packet dropped")
    else:
        bucket += p

    sent = min(bucket, rate)
    bucket -= sent
    print("Sent:", sent, "Remaining:", bucket)

