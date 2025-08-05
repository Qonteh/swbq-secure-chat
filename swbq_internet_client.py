#!/usr/bin/env python3
"""
🔥 SWBQ INTERNET CLIENT 🔥
Brother_Qonteh's Internet-Connected Client
Connects anywhere in the world!
"""
import socket
import base64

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
    print("\n🔥🔥🔥 SWBQ INTERNET CLIENT 🔥🔥🔥")
    print("💻 Connect to any SWBQ server worldwide!")
    print("💻 Developed by Brother_Qonteh")
    print("="*60 + "\n")

    # Get connection details
    print("🌍 Enter INTERNET server details:")
    server_host = input("📡 Enter server HOST (e.g., 0.tcp.ngrok.io): ").strip()
    if not server_host:
        print("❌ Host required!")
        return

    port_input = input("🔌 Enter PORT (e.g., 12345): ").strip()
    try:
        port = int(port_input)
    except ValueError:
        print("❌ Invalid port number!")
        return

    key_b64 = input("🔐 Enter encryption key: ").strip()
    if not key_b64:
        key_b64 = "QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1"
        print(f"Using default key: {key_b64}")

    try:
        # Decode the base64 key
        key = base64.b64decode(key_b64).decode('utf-8')
        print(f"\n🔑 Using key: {key[:10]}... ({len(key)} chars)")
    except:
        print("❌ Invalid base64 key, using as-is")
        key = key_b64

    print(f"\n🌍 Connecting to INTERNET server...")
    print(f"📡 Host: {server_host}")
    print(f"🔌 Port: {port}")

    try:
        client = socket.socket()
        client.settimeout(15)  # 15 second timeout for internet
        print("🔄 Connecting... (timeout: 15 seconds)")
        
        client.connect((server_host, port))
        client.settimeout(None)
        
        print("✅ Connected to INTERNET server!\n")
        print("🌍 You are now chatting over the internet!")
        print("💬 Start chatting! Type 'quit' to exit.\n")
        print("-" * 50)

        while True:
            try:
                # Send message
                msg = input("💻 You: ")
                if msg.lower() in ['quit', 'exit', 'bye']:
                    print("👋 Disconnecting from internet server...")
                    break
                
                if msg.strip():
                    encrypted_msg = simple_encrypt_decrypt(msg, key)
                    client.send(encrypted_msg)
                    
                    # Receive response
                    data = client.recv(4096)
                    if data:
                        decrypted_bytes = simple_encrypt_decrypt(data, key)
                        decrypted_message = decrypted_bytes.decode('utf-8')
                        print(f"🌍 Server: {decrypted_message}")
                    else:
                        print("🔌 Internet server disconnected")
                        break
            
            except KeyboardInterrupt:
                print("\n👋 Disconnecting...")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                break

    except socket.timeout:
        print("❌ CONNECTION TIMEOUT!")
        print("💡 Internet connection issues:")
        print("   - Check your internet connection")
        print("   - Verify server host and port")
        print("   - Server might be offline")
        print("   - Try again in a few minutes")
        
    except ConnectionRefusedError:
        print("❌ CONNECTION REFUSED!")
        print("💡 Server is not accepting connections:")
        print("   - Check if server is running")
        print("   - Verify host and port are correct")
        print("   - Server might be at capacity")
        
    except Exception as e:
        print(f"❌ Connection error: {e}")
        if "name or service not known" in str(e).lower():
            print("💡 HOST NOT FOUND:")
            print("   - Check the server host address")
            print("   - Make sure it's spelled correctly")
            print("   - Verify the server is online")

    finally:
        try:
            client.close()
        except:
            pass
        print("\n🔐 SWBQ Internet Client closed!")
        print("💻 Developed by Brother_Qonteh")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
