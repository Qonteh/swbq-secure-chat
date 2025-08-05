import socket
from cryptography.fernet import Fernet

key = input("Enter the key given by server: ").strip().encode()
cipher = Fernet(key)

server_ip = input("Enter server IP address: ").strip()

client = socket.socket()
client.connect((server_ip, 12345))
print("\n[✅ Connected securely to server]\n")

while True:
    msg = input("You: ")
    client.send(cipher.encrypt(msg.encode()))
    data = client.recv(4096)
    print("Server:", cipher.decrypt(data).decode())
