#!/usr/bin/env python3
"""
🔥 SWBQ INTERNET SERVER 🔥
Brother_Qonteh's Internet-Connected Server
Uses NGROK for worldwide access!
"""
import socket
import threading
import base64
import subprocess
import json
import requests
import time
from datetime import datetime

class SWBQInternetServer:
    def __init__(self):
        self.server_socket = None
        self.client_socket = None
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.base64_key = base64.b64encode(self.encryption_key.encode()).decode()
        self.local_port = 12345
        self.ngrok_process = None
        self.public_url = None
        
    def simple_encrypt_decrypt(self, data, key):
        """Simple XOR encryption/decryption"""
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)
    
    def start_ngrok_tunnel(self):
        """Start NGROK tunnel for internet access"""
        try:
            print("🌐 Starting NGROK tunnel for internet access...")
            
            # Start ngrok
            self.ngrok_process = subprocess.Popen([
                'ngrok', 'tcp', str(self.local_port), '--log=stdout'
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            
            # Wait for ngrok to start
            time.sleep(3)
            
            # Get public URL from ngrok API
            try:
                response = requests.get('http://127.0.0.1:4040/api/tunnels')
                tunnels = response.json()
                
                if tunnels['tunnels']:
                    self.public_url = tunnels['tunnels'][0]['public_url']
                    # Extract host and port
                    url_parts = self.public_url.replace('tcp://', '').split(':')
                    public_host = url_parts[0]
                    public_port = int(url_parts[1])
                    
                    print("🎉 NGROK TUNNEL ACTIVE!")
                    print("="*60)
                    print(f"🌍 PUBLIC ACCESS: {public_host}:{public_port}")
                    print("="*60)
                    return public_host, public_port
                    
            except Exception as e:
                print(f"❌ Could not get ngrok URL: {e}")
                
        except FileNotFoundError:
            print("❌ NGROK not found! Install it first:")
            print("   1. Go to https://ngrok.com/")
            print("   2. Sign up for free account")
            print("   3. Download ngrok.exe")
            print("   4. Put ngrok.exe in your PATH")
            return None, None
            
        except Exception as e:
            print(f"❌ NGROK error: {e}")
            return None, None
    
    def start_server(self):
        """Start the local server"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('0.0.0.0', self.local_port))
            self.server_socket.listen(1)
            
            print(f"🔥 SWBQ Server listening on port {self.local_port}")
            return True
            
        except Exception as e:
            print(f"❌ Server error: {e}")
            return False
    
    def print_connection_info(self, public_host=None, public_port=None):
        """Print beautiful connection information"""
        print("\n" + "🔥"*20)
        print("🔥 SWBQ INTERNET SERVER ACTIVE 🔥")
        print("🔥"*20)
        
        if public_host and public_port:
            print(f"\n🌍 WORLDWIDE ACCESS:")
            print(f"   📡 Host: {public_host}")
            print(f"   🔌 Port: {public_port}")
            print(f"   🔐 Key: {self.base64_key}")
            
            print(f"\n📋 SHARE WITH FRIENDS:")
            share_text = f"""
🔥 Join My SWBQ Chat! 🔥
📡 Host: {public_host}
🔌 Port: {public_port}
🔐 Key: {self.base64_key}

Download SWBQ app and connect!
"""
            print(share_text)
            
        print(f"\n🏠 LOCAL ACCESS:")
        print(f"   📡 Host: 127.0.0.1")
        print(f"   🔌 Port: {self.local_port}")
        print(f"   🔐 Key: {self.base64_key}")
        
        print("\n💻 Developed by Brother_Qonteh")
        print("="*50)
    
    def handle_client(self):
        """Handle client connection"""
        while True:
            try:
                self.client_socket, addr = self.server_socket.accept()
                print(f"\n🎉 NEW CONNECTION from {addr}!")
                
                while True:
                    try:
                        data = self.client_socket.recv(4096)
                        if not data:
                            break
                            
                        # Decrypt message
                        decrypted_message = self.simple_encrypt_decrypt(data, self.encryption_key).decode('utf-8')
                        print(f"💻 Client: {decrypted_message}")
                        
                        # Get response
                        response = input("📱 Reply: ")
                        if response.strip():
                            encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                            self.client_socket.send(encrypted_response)
                            
                    except Exception as e:
                        print(f"❌ Communication error: {e}")
                        break
                        
                print(f"🔌 Client {addr} disconnected")
                self.client_socket.close()
                
            except Exception as e:
                print(f"❌ Connection error: {e}")
                break
    
    def run(self):
        """Run the internet server"""
        print("\n🔥🔥🔥 SWBQ INTERNET SERVER 🔥🔥🔥")
        print("💻 Developed by Brother_Qonteh")
        print("="*50)
        
        # Start local server
        if not self.start_server():
            return
            
        # Start NGROK tunnel
        public_host, public_port = self.start_ngrok_tunnel()
        
        # Print connection info
        self.print_connection_info(public_host, public_port)
        
        # Handle clients
        print("\n⏰ Waiting for connections...")
        try:
            self.handle_client()
        except KeyboardInterrupt:
            print("\n👋 Shutting down server...")
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Cleanup resources"""
        if self.client_socket:
            self.client_socket.close()
        if self.server_socket:
            self.server_socket.close()
        if self.ngrok_process:
            self.ngrok_process.terminate()

if __name__ == "__main__":
    server = SWBQInternetServer()
    server.run()
