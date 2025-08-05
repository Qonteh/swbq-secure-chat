import socket
import base64
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os

# Generate a simple base64 key
key_bytes = os.urandom(32)  # 32 random bytes
key_b64 = base64.b64encode(key_bytes).decode()

print("\n[🔐 Simple Secure Key] Share this key with your partner securely:\n")
print(key_b64)

# Use first 16 bytes for AES-128 (same as Flutter app)
aes_key = key_bytes[:16]

def simple_encrypt(message, key):
    """Simple AES encryption compatible with Flutter app"""
    # Fixed IV (not secure for production, but works for testing)
    iv = b'\x00' * 16  # 16 zero bytes
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    
    # Pad message to 16-byte blocks
    message_bytes = message.encode('utf-8')
    padding_length = 16 - (len(message_bytes) % 16)
    padded_message = message_bytes + bytes([padding_length] * padding_length)
    
    return encryptor.update(padded_message) + encryptor.finalize()

def simple_decrypt(encrypted_data, key):
    """Simple AES decryption compatible with Flutter app"""
    # Fixed IV (same as encryption)
    iv = b'\x00' * 16  # 16 zero bytes
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    
    decrypted_padded = decryptor.update(encrypted_data) + decryptor.finalize()
    
    # Remove padding
    padding_length = decrypted_padded[-1]
    return decrypted_padded[:-padding_length].decode('utf-8')

server = socket.socket()
server.bind(("0.0.0.0", 12345))
server.listen(1)

print("\n[🟡 Waiting for connection...]\n")
conn, addr = server.accept()
print(f"[✅ Connected to] {addr}\n")

while True:
    try:
        data = conn.recv(4096)
        if not data:
            break
        
        print(f"[📥] Received {len(data)} bytes")
        decrypted_message = simple_decrypt(data, aes_key)
        print("Client:", decrypted_message)
        
        msg = input("You: ")
        if msg.lower() == 'quit':
            break
            
        encrypted_msg = simple_encrypt(msg, aes_key)
        conn.send(encrypted_msg)
        print(f"[📤] Sent {len(encrypted_msg)} bytes")
        
    except Exception as e:
        print(f"[❌] Error: {e}")
        break

conn.close()
server.close()
print("\n[👋] Server closed")
