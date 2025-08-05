#!/usr/bin/env python3
"""
🔥 SWBQ Network Test Tool 🔥
Brother_Qonteh's Network Diagnostic Tool
"""
import socket
import threading
import time

def test_server():
    """Test if we can create a server on port 12345"""
    print("\n🔥🔥🔥 SWBQ NETWORK TEST 🔥🔥🔥")
    print("="*50)
    
    try:
        # Get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        
        print(f"📱 Your IP Address: {local_ip}")
        
        # Test server creation
        test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        test_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        test_socket.bind(('0.0.0.0', 12345))
        test_socket.listen(1)
        
        print(f"✅ Server can bind to port 12345")
        print(f"🌐 Server listening on {local_ip}:12345")
        print(f"📋 Tell your friend to connect to: {local_ip}")
        print("\n⏰ Waiting 30 seconds for connection test...")
        
        test_socket.settimeout(30)
        
        try:
            client, addr = test_socket.accept()
            print(f"🎉 SUCCESS! Connection from {addr}")
            client.send(b"SWBQ Test - Connection Working!")
            client.close()
        except socket.timeout:
            print("⚠️ No connection received in 30 seconds")
            print("💡 This might indicate firewall/network issues")
        
        test_socket.close()
        
    except Exception as e:
        print(f"❌ Network test failed: {e}")
        if "already in use" in str(e):
            print("💡 Port 12345 is busy - your SWBQ server might be running!")
        elif "Permission denied" in str(e):
            print("💡 Permission denied - try running as administrator")
        else:
            print("💡 Check your network settings and firewall")

if __name__ == "__main__":
    test_server()
