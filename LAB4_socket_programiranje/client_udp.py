import socket
from local_machine_info import print_machine_info

print_machine_info()

HOST = 'localhost'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:

    message = input("Unesi UDP poruku: ")

    s.sendto(message.encode(), (HOST, PORT))

    data, server = s.recvfrom(1024)

    print(f"[UDP CLIENT] Received: {data.decode()}")