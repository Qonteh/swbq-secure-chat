#!/usr/bin/env python3
"""
🔥 SWBQ DOMAIN CLIENT 🔥
Brother_Qonteh's Domain-Ready Client
Connects to domains, public IPs, and NGROK!
"""
import socket
import base64
import sys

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
    print("\n🔥🔥🔥 SWBQ DOMAIN CLIENT 🔥🔥🔥")
    print("💻 Connect to DOMAINS, PUBLIC IPs, and NGROK!")
    print("💻 Developed by Brother_Qonteh")
    print("="*70 + "\n")

    print("🌍 CONNECTION EXAMPLES:")
    print("   • Domain: mydomain.com")
    print("   • Public IP: 203.0.113.1")
    print("   • NGROK: 0.tcp.ngrok.io")
    print("   • Local: 192.168.1.100")
    print()

    # Get connection details
    server_input = input("🌐 Enter DOMAIN or IP: ").strip()
    if not server_input:
        print("❌ Domain/IP required!")
        return

    # Check if it includes port
    if ':' in server_input:
        try:
            host, port_str = server_input.split(':')
            port = int(port_str)
        except ValueError:
            print("❌ Invalid format! Use: domain.com:port or ip:port")
            return
    else:
        host = server_input
        port_input = input("🔌 Enter PORT (default 12345): ").strip()
        port = int(port_input) if port_input else 12345

    # Get encryption key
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

    print(f"\n🌍 Connecting to: {host}:{port}")
    
    # Determine connection type
    if '.ngrok.io' in host:
        print("🚀 NGROK connection detected!")
        timeout = 20
    elif any(host.endswith(tld) for tld in ['.com', '.net', '.org', '.io', '.dev']):
        print("🌐 DOMAIN connection detected!")
        timeout = 15
    elif host.replace('.', '').isdigit():
        if host.startswith('192.168.') or host.startswith('10.') or host.startswith('172.'):
            print("🏠 LOCAL network detected!")
            timeout = 10
        else:
            print("🌍 PUBLIC IP detected!")
            timeout = 15
    else:
        print("🔍 Unknown host type - trying connection...")
        timeout = 15

    try:
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.settimeout(timeout)
        
        print(f"🔄 Connecting... (timeout: {timeout} seconds)")
        client.connect((host, port))
        client.settimeout(None)  # Remove timeout after connection
        
        print("✅ CONNECTED SUCCESSFULLY!")
        print(f"🌍 Connected to: {host}:{port}")
        print("💬 Start chatting! Type 'quit' to exit.\n")
        print("-" * 60)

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
                        print(f"🌍 Server: {decrypted_message}")
                    else:
                        print("🔌 Server disconnected")
                        break
            
            except KeyboardInterrupt:
                print("\n👋 Disconnecting...")
                break
            except Exception as e:
                print(f"❌ Communication error: {e}")
                break

    except socket.timeout:
        print("❌ CONNECTION TIMEOUT!")
        print("\n💡 POSSIBLE CAUSES:")
        if '.ngrok.io' in host:
            print("   - NGROK tunnel might be down")
            print("   - Check if server is running")
            print("   - Verify NGROK URL is correct")
        elif any(host.endswith(tld) for tld in ['.com', '.net', '.org']):
            print("   - Domain might be down")
            print("   - DNS resolution issues")
            print("   - Server not running on domain")
            print("   - Port might be blocked")
        else:
            print("   - IP address unreachable")
            print("   - Server not running")
            print("   - Firewall blocking connection")
            print("   - Wrong port number")
        
    except ConnectionRefusedError:
        print("❌ CONNECTION REFUSED!")
        print("💡 SERVER ISSUES:")
        print("   - Server is not running")
        print("   - Wrong port number")
        print("   - Server at capacity")
        print("   - Firewall blocking connections")
        
    except socket.gaierror as e:
        print("❌ DOMAIN/DNS ERROR!")
        print(f"   Error: {e}")
        print("💡 POSSIBLE FIXES:")
        print("   - Check domain spelling")
        print("   - Verify domain exists")
        print("   - Check internet connection")
        print("   - Try using IP instead of domain")
        
    except Exception as e:
        print(f"❌ Connection error: {e}")
        
        if "timed out" in str(e).lower():
            print("\n💡 TIMEOUT SOLUTIONS:")
            print("   - Verify host/domain is correct")
            print("   - Check internet connection")
            print("   - Try different port")
            print("   - Contact server administrator")

    finally:
        try:
            client.close()
        except:
            pass
        print("\n🔐 SWBQ Domain Client closed!")
        print("💻 Developed by Brother_Qonteh")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
