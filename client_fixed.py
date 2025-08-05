import socket
import base64

# Fixed client using XOR encryption (compatible with new server)
def simple_encrypt_decrypt(data, key):
    """Simple XOR encryption/decryption - works both ways"""
    if isinstance(data, str):
        data = data.encode()
    
    key_bytes = key.encode() if isinstance(key, str) else key
    result = bytearray()
    
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % len(key_bytes)])
    
    return bytes(result)

print("🔥 SWBQ Compatible Client 🔥")
print("="*40)

# Get connection details
key_b64 = input("Enter the key given by server: ").strip()
server_ip = input("Enter server IP address: ").strip()

try:
    # Decode the base64 key to get the original string
    key = base64.b64decode(key_b64).decode('utf-8')
    print(f"✅ Using key: {key[:10]}...")
except:
    print("❌ Invalid base64 key format")
    exit(1)

try:
    client = socket.socket()
    client.connect((server_ip, 12345))
    print("\n✅ Connected securely to server!\n")

    while True:
        msg = input("You: ")
        if msg.lower() == 'quit':
            break
            
        # Encrypt and send
        encrypted_msg = simple_encrypt_decrypt(msg, key)
        client.send(encrypted_msg)
        
        # Receive and decrypt
        data = client.recv(4096)
        if data:
            decrypted_bytes = simple_encrypt_decrypt(data, key)
            decrypted_message = decrypted_bytes.decode('utf-8')
            print("Server:", decrypted_message)

except Exception as e:
    print(f"Connection error: {e}")

finally:
    try:
        client.close()
    except:
        pass
    print("Connection closed.")
