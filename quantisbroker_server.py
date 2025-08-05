#!/usr/bin/env python3
"""
🔥 QUANTISBROKER.COM - SWBQ Production Server 🔥
Optimized for Hostinger VPS deployment with domain hosting
"""

import socket
import threading
import base64
import signal
import sys
import time
import logging
from datetime import datetime

# Configure logging for production
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('/var/log/swbq_server.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class SWBQServer:
    def __init__(self):
        self.clients = []
        self.running = True
        self.server_socket = None
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"  # Default key
        self.port = 12345
        self.host = "0.0.0.0"  # Listen on all interfaces for domain access
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
    def signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.running = False
        self.shutdown_server()

    def simple_encrypt_decrypt(self, data, key):
        """XOR encryption compatible with Flutter client"""
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)

    def handle_client(self, client_socket, client_address):
        """Handle individual client connections"""
        client_id = f"{client_address[0]}:{client_address[1]}"
        logger.info(f"🔥 New client connected: {client_id}")
        
        try:
            # Add client to active connections
            self.clients.append({
                'socket': client_socket,
                'address': client_address,
                'id': client_id,
                'connected_at': datetime.now()
            })
            
            while self.running:
                try:
                    # Receive encrypted message
                    data = client_socket.recv(4096)
                    if not data:
                        break
                    
                    # Decrypt message
                    decrypted_bytes = self.simple_encrypt_decrypt(data, self.encryption_key)
                    message = decrypted_bytes.decode('utf-8')
                    
                    logger.info(f"📱 Message from {client_id}: {message}")
                    
                    # Echo back with server prefix
                    response = f"SWBQ Server: {message}"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                    # Broadcast to other clients (optional)
                    self.broadcast_message(f"{client_id}: {message}", exclude=client_socket)
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    logger.error(f"Error handling client {client_id}: {e}")
                    break
                    
        except Exception as e:
            logger.error(f"Client handler error for {client_id}: {e}")
        finally:
            # Remove client from active connections
            self.clients = [c for c in self.clients if c['socket'] != client_socket]
            try:
                client_socket.close()
            except:
                pass
            logger.info(f"👋 Client disconnected: {client_id}")

    def broadcast_message(self, message, exclude=None):
        """Broadcast message to all connected clients except sender"""
        encrypted_msg = self.simple_encrypt_decrypt(message, self.encryption_key)
        
        for client in self.clients[:]:  # Copy list to avoid modification during iteration
            if client['socket'] != exclude:
                try:
                    client['socket'].send(encrypted_msg)
                except:
                    # Remove dead connections
                    self.clients.remove(client)

    def start_server(self):
        """Start the SWBQ server"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(50)  # Allow up to 50 concurrent connections
            
            logger.info("🔥🔥🔥 QUANTISBROKER.COM - SWBQ SERVER LIVE! 🔥🔥🔥")
            logger.info("="*70)
            logger.info("🌐 SWBQ Server running on QUANTISBROKER.COM")
            logger.info(f"🔌 Listening on: {self.host}:{self.port}")
            logger.info(f"🔑 Encryption: {self.encryption_key[:10]}...{self.encryption_key[-5:]}")
            logger.info("🌍 WORLDWIDE ACCESS ENABLED!")
            logger.info("="*70)
            
            # Print connection information for clients
            logger.info("\n📱 CLIENT CONNECTION INFO:")
            logger.info(f"🌐 Domain: quantisbroker.com")
            logger.info(f"🔌 Port: {self.port}")
            logger.info(f"🔑 Key (base64): {base64.b64encode(self.encryption_key.encode()).decode()}")
            logger.info("="*70)
            
            while self.running:
                try:
                    self.server_socket.settimeout(1.0)  # Short timeout to check running flag
                    client_socket, client_address = self.server_socket.accept()
                    
                    # Start new thread for each client
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, client_address),
                        daemon=True
                    )
                    client_thread.start()
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        logger.error(f"Accept error: {e}")
                    break
                    
        except Exception as e:
            logger.error(f"Server startup error: {e}")
        finally:
            self.shutdown_server()

    def shutdown_server(self):
        """Gracefully shutdown the server"""
        logger.info("🔄 Shutting down SWBQ server...")
        self.running = False
        
        # Close all client connections
        for client in self.clients[:]:
            try:
                client['socket'].close()
            except:
                pass
        self.clients.clear()
        
        # Close server socket
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
                
        logger.info("✅ SWBQ server shutdown complete")

    def get_server_status(self):
        """Get current server status"""
        return {
            'running': self.running,
            'clients_connected': len(self.clients),
            'domain': 'quantisbroker.com',
            'port': self.port,
            'uptime': time.time()
        }

def main():
    """Main server entry point"""
    print("\n🔥🔥🔥 STARTING QUANTISBROKER.COM SWBQ SERVER 🔥🔥🔥")
    
    server = SWBQServer()
    
    try:
        server.start_server()
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
    finally:
        server.shutdown_server()
        print("\n👋 SWBQ Server stopped - Developed by Brother_Qonteh!")

if __name__ == "__main__":
    main()
