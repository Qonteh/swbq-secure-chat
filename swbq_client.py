import socket
import base64

# Get connection details from user
print("\n🔥🔥🔥 SWBQ - SECURE WITH BROTHER_QONTEH 🔥🔥🔥")
print("="*60)
print("📱 SWBQ Client - Connect to Secure Chat")
print("="*60 + "\n")

server_ip = input("🌐 Enter server address (quantisbroker.com or IP): ").strip()
if not server_ip:
    server_ip = "quantisbroker.com"  # Default to your domain!
    print(f"Using default domain: {server_ip}")

port_input = input("🔌 Enter port (default 12345): ").strip()
port = int(port_input) if port_input else 12345

key_b64 = input("🔐 Enter encryption key: ").strip()
if not key_b64:
    # Default key for testing
    key_b64 = "QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1"
    print(f"Using default key: {key_b64}")

def simple_encrypt_decrypt(data, key):
    """Simple XOR encryption/decryption - works both ways"""
    if isinstance(data, str):
        data = data.encode()
    
    key_bytes = key.encode() if isinstance(key, str) else key
    result = bytearray()
    
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % len(key_bytes)])
    
    return bytes(result)

try:
    # Decode the base64 key to get the original string
    key = base64.b64decode(key_b64).decode('utf-8')
    print(f"\n🔑 Using key: {key[:10]}... ({len(key)} chars)")
except:
    print("❌ Invalid base64 key, using as-is")
    key = key_b64

print(f"\n🔄 Connecting to {server_ip}:{port}...")

try:
    client = socket.socket()
    client.settimeout(10)  # 10 second timeout
    print("🔄 Connecting... (timeout: 10 seconds)")
    client.connect((server_ip, port))
    client.settimeout(None)  # Remove timeout after connection
    print("✅ Connected securely to server!\n")
    print("💬 Start chatting! Type 'quit' to exit.\n")
    print("-" * 40)

    while True:
        try:
            # Send message
            msg = input("💻 You: ")
            if msg.lower() in ['quit', 'exit', 'bye']:
                print("👋 Disconnecting...")
                break
            
            if msg.strip():
                encrypted_msg = simple_encrypt_decrypt(msg, key)
                client.send(encrypted_msg)
                
                # Receive response
                data = client.recv(4096)
                if data:
                    decrypted_bytes = simple_encrypt_decrypt(data, key)
                    decrypted_message = decrypted_bytes.decode('utf-8')
                    print(f"📱 Server: {decrypted_message}")
                else:
                    print("🔌 Server disconnected")
                    break
        
        except KeyboardInterrupt:
            print("\n👋 Disconnecting...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            break

except ConnectionRefusedError:
    print("❌ Connection failed! Check if:")
    print("   - Server is running on the phone")
    print("   - IP address is correct")
    print("   - Port 12345 is correct")
    print("   - Both devices on SAME WiFi network")
    print("   - Phone's firewall allows connections")
except socket.timeout:
    print("❌ Connection TIMEOUT! This means:")
    print("   - Server IP might be wrong")
    print("   - You're not on the same WiFi network")
    print("   - Firewall is blocking the connection")
    print("   - Server is not running")
    print("\n💡 TROUBLESHOOTING STEPS:")
    print("   1. Check both devices on SAME WiFi")
    print("   2. Double-check the IP address")
    print("   3. Make sure server is running on phone")
    print("   4. Try disabling firewall temporarily")
except Exception as e:
    print(f"❌ Connection error: {e}")
    if "timed out" in str(e).lower():
        print("\n💡 TIMEOUT ERROR - Try these fixes:")
        print("   1. Check WiFi connection on both devices")
        print("   2. Verify IP address is correct")
        print("   3. Restart the server on phone")
        print("   4. Check firewall settings")

finally:
    try:
        client.close()
    except:
        pass
    print("\n🔐 SWBQ Client closed - Developed by Brother_Qonteh!")
    input("Press Enter to exit...")
