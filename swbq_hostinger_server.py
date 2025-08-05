#!/usr/bin/env python3
"""
🔥 SWBQ HOSTINGER SERVER 🔥
Brother_Qonteh's Hostinger-Ready Server
Perfect for hosting on Hostinger VPS!
"""
import socket
import threading
import base64
import json
import os
import signal
import sys
from datetime import datetime

class SWBQHostingerServer:
    def __init__(self):
        self.server_socket = None
        self.clients = []
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.base64_key = base64.b64encode(self.encryption_key.encode()).decode()
        self.port = int(os.environ.get('PORT', 12345))  # Hostinger port
        self.host = '0.0.0.0'  # Bind to all interfaces
        self.running = True
        
    def simple_encrypt_decrypt(self, data, key):
        """Simple XOR encryption/decryption"""
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)
    
    def signal_handler(self, sig, frame):
        """Handle shutdown signals"""
        print("\n🛑 Received shutdown signal")
        self.running = False
        self.cleanup()
        sys.exit(0)
    
    def start_server(self):
        """Start Hostinger-ready server"""
        try:
            # Register signal handlers for graceful shutdown
            signal.signal(signal.SIGINT, self.signal_handler)
            signal.signal(signal.SIGTERM, self.signal_handler)
            
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(10)  # More connections for public server
            
            print("🔥🔥🔥 SWBQ HOSTINGER SERVER LIVE 🔥🔥🔥")
            print("💻 Developed by Brother_Qonteh")
            print("="*60)
            print(f"✅ Server running on Hostinger VPS")
            print(f"🌐 Host: {self.host}")
            print(f"🔌 Port: {self.port}")
            print(f"🔐 Encryption Key: {self.base64_key}")
            print("="*60)
            
            # Get server info
            hostname = os.environ.get('HOSTNAME', 'your-hostinger-domain.com')
            
            print(f"\n🌍 PUBLIC ACCESS:")
            print(f"   🌐 Domain: {hostname}")
            print(f"   🔌 Port: {self.port}")
            print(f"   🔐 Key: {self.base64_key}")
            
            print(f"\n📱 FLUTTER APP SETTINGS:")
            print(f"   Domain: {hostname}")
            print(f"   Port: {self.port}")
            print(f"   Key: {self.base64_key}")
            
            print(f"\n📋 SHARE WITH USERS:")
            share_info = {
                "domain": hostname,
                "port": self.port,
                "key": self.base64_key,
                "server": "SWBQ Hostinger Server",
                "developer": "Brother_Qonteh"
            }
            
            print(f"   Copy this JSON:")
            print(f"   {json.dumps(share_info, indent=2)}")
            
            print(f"\n⏰ Server started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print("💡 Ready for worldwide connections...")
            print("💡 Server will run 24/7 on Hostinger")
            print("-" * 60)
            
            return True
            
        except Exception as e:
            print(f"❌ Server startup error: {e}")
            if "address already in use" in str(e).lower():
                print("💡 Port busy - Hostinger might be restarting")
            elif "permission denied" in str(e).lower():
                print("💡 Permission denied - check Hostinger settings")
            return False
    
    def handle_client(self, client_socket, addr):
        """Handle client connections"""
        client_id = f"User-{addr[0]}:{addr[1]}"
        print(f"🌍 NEW GLOBAL CONNECTION: {client_id}")
        
        client_info = {
            'socket': client_socket,
            'addr': addr,
            'id': client_id,
            'connected_at': datetime.now(),
            'messages_sent': 0
        }
        self.clients.append(client_info)
        
        # Send welcome message
        try:
            welcome = "🔥 Welcome to SWBQ Hostinger Server! 🔥"
            encrypted_welcome = self.simple_encrypt_decrypt(welcome, self.encryption_key)
            client_socket.send(encrypted_welcome)
        except:
            pass
        
        try:
            while self.running:
                client_socket.settimeout(1.0)  # Check running status frequently
                
                try:
                    data = client_socket.recv(4096)
                    if not data:
                        break
                        
                    # Decrypt and process message
                    decrypted_message = self.simple_encrypt_decrypt(data, self.encryption_key).decode('utf-8')
                    timestamp = datetime.now().strftime('%H:%M:%S')
                    
                    print(f"[{timestamp}] 🌍 {client_id}: {decrypted_message}")
                    
                    # Update client stats
                    for client in self.clients:
                        if client['id'] == client_id:
                            client['messages_sent'] += 1
                            break
                    
                    # Echo response
                    response = f"Hostinger Server: Message received! ✅"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                except socket.timeout:
                    continue  # Keep checking if server is running
                except Exception as e:
                    print(f"❌ Message processing error: {e}")
                    break
                    
        except Exception as e:
            print(f"❌ Client handling error: {e}")
        finally:
            self.disconnect_client(client_socket, client_id)
    
    def disconnect_client(self, client_socket, client_id):
        """Clean up disconnected client"""
        print(f"🌍 GLOBAL DISCONNECTION: {client_id}")
        
        # Remove from clients list
        self.clients = [c for c in self.clients if c['id'] != client_id]
        
        try:
            client_socket.close()
        except:
            pass
    
    def log_stats(self):
        """Log server statistics"""
        total_clients = len(self.clients)
        total_messages = sum(c.get('messages_sent', 0) for c in self.clients)
        
        print(f"\n📊 SERVER STATS:")
        print(f"   🌍 Active connections: {total_clients}")
        print(f"   💬 Total messages: {total_messages}")
        print(f"   ⏰ Uptime: {datetime.now()}")
    
    def run(self):
        """Main server loop"""
        if not self.start_server():
            return
            
        try:
            while self.running:
                try:
                    self.server_socket.settimeout(1.0)
                    client_socket, addr = self.server_socket.accept()
                    
                    # Handle each client in separate thread
                    client_thread = threading.Thread(
                        target=self.handle_client, 
                        args=(client_socket, addr)
                    )
                    client_thread.daemon = True
                    client_thread.start()
                    
                except socket.timeout:
                    continue  # Keep checking if running
                except Exception as e:
                    if self.running:
                        print(f"❌ Accept error: {e}")
                    
        except KeyboardInterrupt:
            print("\n👋 Shutting down Hostinger server...")
        except Exception as e:
            print(f"❌ Server error: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        print("🧹 Cleaning up Hostinger server...")
        self.running = False
        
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
        
        print("✅ Hostinger server stopped cleanly")

def main():
    print("🌍 Starting SWBQ Hostinger Server...")
    print("💡 Perfect for 24/7 hosting on Hostinger VPS!")
    print()
    
    server = SWBQHostingerServer()
    server.run()

if __name__ == "__main__":
    main()
