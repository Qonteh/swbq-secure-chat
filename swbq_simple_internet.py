#!/usr/bin/env python3
"""
🔥 SWBQ NO-NGROK INTERNET SERVER 🔥
Brother_Qonteh's Simple Internet Server
Works with port forwarding or public IP
"""
import socket
import threading
import base64
import time
from datetime import datetime

def get_local_ip():
    """Get the local IP address"""
    try:
        # Connect to a remote server to get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "127.0.0.1"

def simple_encrypt_decrypt(data, key):
    """Simple XOR encryption/decryption"""
    if isinstance(data, str):
        data = data.encode()
    
    key_bytes = key.encode() if isinstance(key, str) else key
    result = bytearray()
    
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % len(key_bytes)])
    
    return bytes(result)

def main():
    print("\n🔥🔥🔥 SWBQ INTERNET SERVER 🔥🔥🔥")
    print("💻 Simple Internet Server - No NGROK needed!")
    print("💻 Developed by Brother_Qonteh")
    print("="*60)
    
    # Server settings
    encryption_key = "Brother_Qonteh_Secret_Key_2025"
    base64_key = base64.b64encode(encryption_key.encode()).decode()
    port = 12345
    local_ip = get_local_ip()
    
    # Create server
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(('0.0.0.0', port))
        server.listen(1)
        
        print(f"✅ Server started successfully!")
        print("\n🌍 CONNECTION INFORMATION:")
        print("="*50)
        print(f"🏠 Local IP: {local_ip}:{port}")
        print(f"🌐 Internet: [Your Public IP]:{port}")
        print(f"🔐 Key: {base64_key}")
        print("="*50)
        
        print("\n📋 SHARE WITH FRIENDS (Internet Access):")
        print("1. Find your public IP: https://whatismyipaddress.com/")
        print("2. Setup port forwarding on your router (port 12345)")
        print("3. Share: YourPublicIP:12345")
        print(f"4. Share key: {base64_key}")
        
        print("\n📋 SHARE WITH FRIENDS (Local Network):")
        print(f"1. Share IP: {local_ip}")
        print(f"2. Share port: {port}")
        print(f"3. Share key: {base64_key}")
        
        print(f"\n⏰ Waiting for connections...")
        print("💡 Press Ctrl+C to stop server")
        
        while True:
            try:
                client, addr = server.accept()
                print(f"\n🎉 NEW CONNECTION from {addr}!")
                print(f"⏰ Connected at: {datetime.now().strftime('%H:%M:%S')}")
                
                while True:
                    try:
                        # Receive message
                        data = client.recv(4096)
                        if not data:
                            break
                            
                        # Decrypt and display
                        decrypted = simple_encrypt_decrypt(data, encryption_key).decode('utf-8')
                        print(f"💻 Client: {decrypted}")
                        
                        # Get response
                        response = input("📱 Reply: ")
                        if response.strip():
                            encrypted_response = simple_encrypt_decrypt(response, encryption_key)
                            client.send(encrypted_response)
                            
                    except Exception as e:
                        print(f"❌ Communication error: {e}")
                        break
                        
                print(f"🔌 Client {addr} disconnected")
                client.close()
                
            except KeyboardInterrupt:
                print("\n👋 Shutting down server...")
                break
            except Exception as e:
                print(f"❌ Connection error: {e}")
                
    except Exception as e:
        print(f"❌ Server error: {e}")
        if "already in use" in str(e).lower():
            print("💡 Port 12345 is busy. Try closing other SWBQ servers.")
        elif "permission denied" in str(e).lower():
            print("💡 Permission denied. Try running as administrator.")
        
    finally:
        try:
            server.close()
        except:
            pass
        print("\n🔐 SWBQ Internet Server closed!")
        print("💻 Developed by Brother_Qonteh")

if __name__ == "__main__":
    main()
