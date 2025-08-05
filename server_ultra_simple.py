import socket
import base64
import subprocess
import platform

# Generate a simple key for XOR encryption
key = "Brother_Qonteh_Secret_Key_2025"
key_b64 = base64.b64encode(key.encode()).decode()

def get_local_ip():
    """Get the local IP address of this computer"""
    try:
        import socket
        # Connect to a remote address to get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "127.0.0.1"

def print_connection_info():
    """Print beautiful connection information for users"""
    local_ip = get_local_ip()
    
    print("\n" + "="*60)
    print("🔥🔥🔥 SWBQ - SECURE WITH BROTHER_QONTEH 🔥🔥🔥")
    print("="*60)
    print("\n📱 SHARE THESE DETAILS WITH YOUR FRIENDS:")
    print("\n┌─────────────────────────────────────────────────────┐")
    print("│                CONNECTION DETAILS                   │")
    print("├─────────────────────────────────────────────────────┤")
    print(f"│ 🌐 Server IP: {local_ip:<35} │")
    print(f"│ 🔌 Port: {port:<42} │")
    print("│ 🔐 Encryption Key (COPY THIS):                     │")
    print(f"│ {key_b64:<51} │")
    print("└─────────────────────────────────────────────────────┘")
    print("\n� STEP-BY-STEP FOR YOUR FRIENDS:")
    print("1. ✅ Install SWBQ app on their phone")
    print("2. ✅ Open the app")
    print(f"3. ✅ Enter IP: {local_ip}")
    print("4. ✅ Enter Port: 12345")
    print("5. ✅ Copy & paste this key:")
    print(f"   📋 {key_b64}")
    print("6. ✅ Click 'Connect to Server'")
    print("7. 🎉 Start chatting securely!")
    print("\n💡 TIP: Send a screenshot of this info to your friends!")
    print("="*60)
    print("🔐 Developed by Brother_Qonteh - Ultimate Security! 🔐")
    print("="*60 + "\n")

def simple_encrypt_decrypt(data, key):
    """Simple XOR encryption/decryption - works both ways"""
    if isinstance(data, str):
        data = data.encode()
    
    key_bytes = key.encode() if isinstance(key, str) else key
    result = bytearray()
    
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % len(key_bytes)])
    
    return bytes(result)

# Print connection info before starting
print_connection_info()

# Try different ports if 12345 is busy
port = 12345
server = None
for attempt in range(5):
    try:
        server = socket.socket()
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow port reuse
        server.bind(("0.0.0.0", port))
        server.listen(1)
        print(f"✅ Server successfully started on port {port}")
        break
    except OSError as e:
        if e.errno == 10048:  # Port already in use
            print(f"⚠️ Port {port} is busy, trying {port + 1}...")
            server.close()
            port += 1
        else:
            print(f"❌ Server error: {e}")
            break
else:
    print("❌ Could not find an available port after 5 attempts")
    input("Press Enter to exit...")
    exit(1)

print("🟡 Server is running... Waiting for connections!")
print("📱 Share the details above with your friends to connect!")
print("-" * 60)

while True:
    try:
        conn, addr = server.accept()
        print(f"\n🎉 NEW CONNECTION! {addr[0]} joined the chat!")
        print(f"💬 Ready to chat with {addr[0]}")
        print("-" * 40)
        
        while True:
            try:
                data = conn.recv(4096)
                if not data:
                    break
                
                # Decrypt the message
                decrypted_bytes = simple_encrypt_decrypt(data, key)
                decrypted_message = decrypted_bytes.decode('utf-8')
                print(f"📱 {addr[0]}: {decrypted_message}")
                
                # Get response
                msg = input("💻 You: ")
                if msg.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Disconnecting...")
                    break
                
                # Encrypt and send response
                encrypted_msg = simple_encrypt_decrypt(msg, key)
                conn.send(encrypted_msg)
                
            except Exception as e:
                print(f"❌ Chat error: {e}")
                break
        
        conn.close()
        print(f"🔌 {addr[0]} disconnected")
        print("\n🟡 Waiting for new connections...")
        print("📱 Share connection details with more friends!")
        
    except KeyboardInterrupt:
        print("\n\n👋 Server shutting down...")
        break
    except Exception as e:
        print(f"❌ Server error: {e}")
        print("🔄 Restarting server...")

server.close()
print("� SWBQ Server closed - Developed by Brother_Qonteh!")
