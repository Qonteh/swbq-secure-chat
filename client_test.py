#!/usr/bin/env python3
"""
🔥 SWBQ Client Test Tool 🔥
Brother_Qonteh's Connection Test Client
"""
import socket
import sys

def test_connection():
    print("\n🔥🔥🔥 SWBQ CONNECTION TEST 🔥🔥🔥")
    print("="*50)
    
    # Get server details
    server_ip = input("🌐 Enter server IP to test: ").strip()
    if not server_ip:
        print("❌ IP address required!")
        return
    
    port = 12345
    
    print(f"\n🔍 Testing connection to {server_ip}:{port}...")
    
    try:
        # Create socket with timeout
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.settimeout(5)  # 5 second timeout
        
        print("🔄 Attempting connection...")
        test_socket.connect((server_ip, port))
        
        print("✅ CONNECTION SUCCESS!")
        print("📡 Server is reachable and accepting connections")
        
        # Try to receive test message
        try:
            data = test_socket.recv(1024)
            if data:
                print(f"📱 Received: {data.decode()}")
        except:
            pass
            
        test_socket.close()
        
    except socket.timeout:
        print("❌ CONNECTION TIMEOUT!")
        print("💡 Possible causes:")
        print("   - Server is not running")
        print("   - Wrong IP address")
        print("   - Firewall blocking connection")
        print("   - Not on same WiFi network")
        
    except ConnectionRefusedError:
        print("❌ CONNECTION REFUSED!")
        print("💡 Server is not accepting connections on this port")
        print("   - Check if server is running")
        print("   - Check if port 12345 is correct")
        
    except Exception as e:
        print(f"❌ CONNECTION ERROR: {e}")
        print("💡 Check network settings and try again")

if __name__ == "__main__":
    test_connection()
    input("\nPress Enter to exit...")
