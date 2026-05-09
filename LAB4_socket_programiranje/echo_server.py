import socket
import datetime
from local_machine_info import print_machine_info

print_machine_info()

HOST = '0.0.0.0'
PORT = 65433

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:

    s.bind((HOST, PORT))

    s.listen()

    print(f"[ECHO SERVER] Listening on {HOST}:{PORT}")

    while True:

        conn, addr = s.accept()

        with conn:

            print(f"[ECHO SERVER] Connected by {addr}")
            print(datetime.datetime.now())

            while True:

                data = conn.recv(1024)

                if not data:
                    break

                message = data.decode()

                print(f"[TIME] {datetime.datetime.now()}")
print(f"[CLIENT IP] {addr[0]}")
print(f"[MESSAGE] {message}")

                if message == "vaše_ime_prezime":
                    response = "Unos nije podržan."
                else:
                    response = message

                conn.sendall(response.encode()) 