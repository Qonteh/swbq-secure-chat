#!/usr/bin/env python3
"""
🔥 SWBQ DOMAIN SERVER 🔥
Brother_Qonteh's Domain-Ready Server
Works with any domain or public IP!
"""
import socket
import threading
import base64
import json
from datetime import datetime

class SWBQDomainServer:
    def __init__(self):
        self.server_socket = None
        self.clients = []
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.base64_key = base64.b64encode(self.encryption_key.encode()).decode()
        self.port = 12345
        
    def simple_encrypt_decrypt(self, data, key):
        """Simple XOR encryption/decryption"""
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)
    
    def start_server(self, host='0.0.0.0'):
        """Start server - binds to all interfaces for domain use"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            
            # Bind to all interfaces (0.0.0.0) for domain/public access
            self.server_socket.bind((host, self.port))
            self.server_socket.listen(5)  # Allow multiple connections
            
            print("🔥🔥🔥 SWBQ DOMAIN SERVER ACTIVE 🔥🔥🔥")
            print("💻 Developed by Brother_Qonteh")
            print("="*60)
            print(f"✅ Server listening on ALL interfaces")
            print(f"🔌 Port: {self.port}")
            print(f"🔐 Encryption Key: {self.base64_key}")
            print("="*60)
            
            print("\n🌍 DOMAIN SETUP INSTRUCTIONS:")
            print("1. 🌐 Point your domain to this server's IP")
            print("2. 📡 Ensure port 12345 is open in firewall")
            print("3. 🔒 Use reverse proxy (nginx) for HTTPS (optional)")
            print("4. 📱 Share: yourdomain.com:12345")
            
            print("\n🏠 OR USE PUBLIC IP:")
            print("1. 🔍 Find public IP: curl ifconfig.me")
            print("2. 🔧 Setup port forwarding (router → this server)")
            print("3. 📱 Share: YourPublicIP:12345")
            
            print(f"\n📋 SHARE WITH USERS:")
            print(f"   🌐 Domain/IP: [YOUR_DOMAIN_OR_PUBLIC_IP]")
            print(f"   🔌 Port: {self.port}")
            print(f"   🔐 Key: {self.base64_key}")
            
            print(f"\n⏰ Server started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("💡 Waiting for connections... (Ctrl+C to stop)")
            print("-" * 60)
            
            return True
            
        except Exception as e:
            print(f"❌ Server error: {e}")
            if "already in use" in str(e).lower():
                print("💡 Port 12345 is busy. Stop other servers first.")
            elif "permission denied" in str(e).lower():
                print("💡 Permission denied. Run as administrator/sudo.")
            return False
    
    def handle_client(self, client_socket, addr):
        """Handle individual client in separate thread"""
        client_id = f"{addr[0]}:{addr[1]}"
        print(f"🎉 NEW CONNECTION: {client_id}")
        
        self.clients.append({
            'socket': client_socket,
            'addr': addr,
            'id': client_id,
            'connected_at': datetime.now()
        })
        
        try:
            while True:
                # Receive message
                data = client_socket.recv(4096)
                if not data:
                    break
                    
                # Decrypt message
                try:
                    decrypted_message = self.simple_encrypt_decrypt(data, self.encryption_key).decode('utf-8')
                    timestamp = datetime.now().strftime('%H:%M:%S')
                    print(f"[{timestamp}] 💻 {client_id}: {decrypted_message}")
                    
                    # Broadcast to all other clients (optional)
                    # self.broadcast_message(decrypted_message, client_socket)
                    
                    # Echo back to sender (current behavior)
                    response = f"Server received: {decrypted_message}"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                except Exception as e:
                    print(f"❌ Decryption error from {client_id}: {e}")
                    break
                    
        except Exception as e:
            print(f"❌ Communication error with {client_id}: {e}")
        finally:
            self.disconnect_client(client_socket, client_id)
    
    def broadcast_message(self, message, sender_socket):
        """Broadcast message to all connected clients except sender"""
        encrypted_msg = self.simple_encrypt_decrypt(f"Broadcast: {message}", self.encryption_key)
        
        for client in self.clients[:]:  # Copy list to avoid modification during iteration
            if client['socket'] != sender_socket:
                try:
                    client['socket'].send(encrypted_msg)
                except:
                    # Remove disconnected client
                    self.clients.remove(client)
    
    def disconnect_client(self, client_socket, client_id):
        """Clean up disconnected client"""
        print(f"🔌 DISCONNECTED: {client_id}")
        
        # Remove from clients list
        self.clients = [c for c in self.clients if c['socket'] != client_socket]
        
        try:
            client_socket.close()
        except:
            pass
    
    def run(self):
        """Main server loop"""
        if not self.start_server():
            return
            
        try:
            while True:
                client_socket, addr = self.server_socket.accept()
                
                # Start new thread for each client
                client_thread = threading.Thread(
                    target=self.handle_client, 
                    args=(client_socket, addr)
                )
                client_thread.daemon = True
                client_thread.start()
                
        except KeyboardInterrupt:
            print("\n👋 Shutting down server...")
        except Exception as e:
            print(f"❌ Server error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        print("🧹 Cleaning up...")
        
        # Close all client connections
        for client in self.clients:
            try:
                client['socket'].close()
            except:
                pass
        
        # Close server socket
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        
        print("✅ Server stopped cleanly")

if __name__ == "__main__":
    server = SWBQDomainServer()
    server.run()
