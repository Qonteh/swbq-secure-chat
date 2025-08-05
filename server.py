import socket
from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

print("\n[🔐 Secure Key] Share this key with your partner securely:\n")
print(key.decode())

server = socket.socket()
server.bind(("0.0.0.0", 12345))
server.listen(1)

print("\n[🟡 Waiting for connection...]\n")
conn, addr = server.accept()
print(f"[✅ Connected to] {addr}\n")

while True:
    data = conn.recv(4096)
    if not data:
        break
    print("Client:", cipher.decrypt(data).decode())
    msg = input("You: ")
    conn.send(cipher.encrypt(msg.encode()))
