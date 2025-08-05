#!/usr/bin/env python3
"""
🔥 SWBQ FLUTTER INTERNET SERVER 🔥
Brother_Qonteh's Flutter-Compatible Internet Server
Perfect for your Flutter app with NGROK!
"""
import socket
import threading
import base64
import time
from datetime import datetime

class SWBQFlutterServer:
    def __init__(self):
        self.server_socket = None
        self.clients = []
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.base64_key = base64.b64encode(self.encryption_key.encode()).decode()
        self.port = 12345
        
    def simple_encrypt_decrypt(self, data, key):
        """Simple XOR encryption/decryption - Flutter compatible"""
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)
    
    def start_server(self):
        """Start server for Flutter app connections"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('0.0.0.0', self.port))
            self.server_socket.listen(5)
            
            print("🔥🔥🔥 SWBQ FLUTTER SERVER ACTIVE 🔥🔥🔥")
            print("💻 Developed by Brother_Qonteh")
            print("="*60)
            print(f"✅ Server ready for Flutter app connections")
            print(f"🔌 Port: {self.port}")
            print(f"🔐 Encryption Key: {self.base64_key}")
            print("="*60)
            
            print("\n🚀 STEP 1: START NGROK TUNNEL")
            print("   Run in another terminal: ngrok tcp 12345")
            print("   You'll get: 0.tcp.ngrok.io:12345")
            
            print("\n📱 STEP 2: USE IN FLUTTER APP")
            print("   Open your SWBQ Flutter app")
            print("   Tap 'Connect to Server'")
            print("   Enter NGROK domain (e.g., 0.tcp.ngrok.io)")
            print("   Enter port: 12345")
            print(f"   Enter key: {self.base64_key}")
            
            print("\n🌍 STEP 3: SHARE WITH FRIENDS")
            print("   Share NGROK URL: 0.tcp.ngrok.io:12345")
            print(f"   Share key: {self.base64_key}")
            print("   Friends can connect from ANYWHERE!")
            
            print(f"\n⏰ Server started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("💡 Waiting for Flutter app connections...")
            print("💡 Press Ctrl+C to stop")
            print("-" * 60)
            
            return True
            
        except Exception as e:
            print(f"❌ Server error: {e}")
            return False
    
    def handle_flutter_client(self, client_socket, addr):
        """Handle Flutter app client"""
        client_id = f"Flutter-{addr[0]}:{addr[1]}"
        print(f"📱 FLUTTER APP CONNECTED: {client_id}")
        
        self.clients.append({
            'socket': client_socket,
            'addr': addr,
            'id': client_id,
            'connected_at': datetime.now()
        })
        
        try:
            while True:
                data = client_socket.recv(4096)
                if not data:
                    break
                    
                try:
                    # Decrypt message from Flutter app
                    decrypted_message = self.simple_encrypt_decrypt(data, self.encryption_key).decode('utf-8')
                    timestamp = datetime.now().strftime('%H:%M:%S')
                    print(f"[{timestamp}] 📱 {client_id}: {decrypted_message}")
                    
                    # Send response back to Flutter app
                    response = f"Server received: {decrypted_message} ✅"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                except Exception as e:
                    print(f"❌ Message processing error: {e}")
                    break
                    
        except Exception as e:
            print(f"❌ Communication error with {client_id}: {e}")
        finally:
            self.disconnect_client(client_socket, client_id)
    
    def disconnect_client(self, client_socket, client_id):
        """Clean up disconnected Flutter client"""
        print(f"📱 FLUTTER APP DISCONNECTED: {client_id}")
        self.clients = [c for c in self.clients if c['socket'] != client_socket]
        
        try:
            client_socket.close()
        except:
            pass
    
    def run(self):
        """Main server loop for Flutter apps"""
        if not self.start_server():
            return
            
        try:
            while True:
                client_socket, addr = self.server_socket.accept()
                
                # Handle each Flutter app in separate thread
                client_thread = threading.Thread(
                    target=self.handle_flutter_client, 
                    args=(client_socket, addr)
                )
                client_thread.daemon = True
                client_thread.start()
                
        except KeyboardInterrupt:
            print("\n👋 Shutting down Flutter server...")
        except Exception as e:
            print(f"❌ Server error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        print("🧹 Cleaning up Flutter server...")
        
        for client in self.clients:
            try:
                client['socket'].close()
            except:
                pass
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        
        print("✅ Flutter server stopped cleanly")

if __name__ == "__main__":
    print("🔥 Starting SWBQ Flutter Internet Server...")
    print("💡 This server works perfectly with your Flutter app!")
    print()
    
    server = SWBQFlutterServer()
    server.run()
