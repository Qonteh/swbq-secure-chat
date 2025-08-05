#!/bin/bash
# 🔥 QUANTISBROKER.COM - SWBQ Auto Deployment Script 🔥
# Automated setup for Hostinger VPS deployment

echo "🔥🔥🔥 QUANTISBROKER.COM - SWBQ DEPLOYMENT 🔥🔥🔥"
echo "=========================================================="
echo "🌐 Setting up SWBQ on your Hostinger VPS..."
echo "=========================================================="

# Update system
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install required packages
echo "🔧 Installing Python, Nginx, and dependencies..."
sudo apt install python3 python3-pip nginx ufw certbot python3-certbot-nginx -y

# Configure firewall
echo "🔒 Configuring firewall..."
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw allow 12345
sudo ufw --force enable

# Create SWBQ directory
echo "📁 Creating SWBQ directory..."
sudo mkdir -p /home/swbq
sudo chown $(whoami):$(whoami) /home/swbq

# Create the SWBQ server file
echo "🐍 Creating SWBQ server script..."
cat > /home/swbq/quantisbroker_server.py << 'EOF'
#!/usr/bin/env python3
"""
🔥 QUANTISBROKER.COM - SWBQ Production Server 🔥
"""

import socket
import threading
import base64
import signal
import sys
import time
import logging
from datetime import datetime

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
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.port = 12345
        self.host = "0.0.0.0"
        
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
        
    def signal_handler(self, signum, frame):
        logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.running = False
        self.shutdown_server()

    def simple_encrypt_decrypt(self, data, key):
        if isinstance(data, str):
            data = data.encode()
        
        key_bytes = key.encode() if isinstance(key, str) else key
        result = bytearray()
        
        for i, byte in enumerate(data):
            result.append(byte ^ key_bytes[i % len(key_bytes)])
        
        return bytes(result)

    def handle_client(self, client_socket, client_address):
        client_id = f"{client_address[0]}:{client_address[1]}"
        logger.info(f"🔥 New client connected: {client_id}")
        
        try:
            self.clients.append({
                'socket': client_socket,
                'address': client_address,
                'id': client_id,
                'connected_at': datetime.now()
            })
            
            while self.running:
                try:
                    data = client_socket.recv(4096)
                    if not data:
                        break
                    
                    decrypted_bytes = self.simple_encrypt_decrypt(data, self.encryption_key)
                    message = decrypted_bytes.decode('utf-8')
                    
                    logger.info(f"📱 Message from {client_id}: {message}")
                    
                    response = f"SWBQ Server: {message}"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                    self.broadcast_message(f"{client_id}: {message}", exclude=client_socket)
                    
                except socket.timeout:
                    continue
                except Exception as e:
                    logger.error(f"Error handling client {client_id}: {e}")
                    break
                    
        except Exception as e:
            logger.error(f"Client handler error for {client_id}: {e}")
        finally:
            self.clients = [c for c in self.clients if c['socket'] != client_socket]
            try:
                client_socket.close()
            except:
                pass
            logger.info(f"👋 Client disconnected: {client_id}")

    def broadcast_message(self, message, exclude=None):
        encrypted_msg = self.simple_encrypt_decrypt(message, self.encryption_key)
        
        for client in self.clients[:]:
            if client['socket'] != exclude:
                try:
                    client['socket'].send(encrypted_msg)
                except:
                    self.clients.remove(client)

    def start_server(self):
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(50)
            
            logger.info("🔥🔥🔥 QUANTISBROKER.COM - SWBQ SERVER LIVE! 🔥🔥🔥")
            logger.info("="*70)
            logger.info("🌐 SWBQ Server running on QUANTISBROKER.COM")
            logger.info(f"🔌 Listening on: {self.host}:{self.port}")
            logger.info(f"🔑 Encryption: {self.encryption_key[:10]}...{self.encryption_key[-5:]}")
            logger.info("🌍 WORLDWIDE ACCESS ENABLED!")
            logger.info("="*70)
            
            logger.info("\n📱 CLIENT CONNECTION INFO:")
            logger.info(f"🌐 Domain: quantisbroker.com")
            logger.info(f"🔌 Port: {self.port}")
            logger.info(f"🔑 Key (base64): {base64.b64encode(self.encryption_key.encode()).decode()}")
            logger.info("="*70)
            
            while self.running:
                try:
                    self.server_socket.settimeout(1.0)
                    client_socket, client_address = self.server_socket.accept()
                    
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
        logger.info("🔄 Shutting down SWBQ server...")
        self.running = False
        
        for client in self.clients[:]:
            try:
                client['socket'].close()
            except:
                pass
        self.clients.clear()
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
                
        logger.info("✅ SWBQ server shutdown complete")

def main():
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
EOF

# Make server executable
chmod +x /home/swbq/quantisbroker_server.py

# Create systemd service
echo "⚙️ Creating systemd service..."
sudo cat > /etc/systemd/system/swbq.service << EOF
[Unit]
Description=SWBQ Secure Chat Server for QuantisBroker.com
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/home/swbq
ExecStart=/usr/bin/python3 /home/swbq/quantisbroker_server.py
Restart=always
RestartSec=3
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd and enable service
sudo systemctl daemon-reload
sudo systemctl enable swbq
sudo systemctl start swbq

# Configure Nginx for domain
echo "🌐 Configuring Nginx for quantisbroker.com..."
sudo cat > /etc/nginx/sites-available/quantisbroker.com << EOF
server {
    listen 80;
    server_name quantisbroker.com www.quantisbroker.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://\$server_name\$request_uri;
}

server {
    listen 443 ssl;
    server_name quantisbroker.com www.quantisbroker.com;
    
    # SSL configuration (will be added by certbot)
    
    # Proxy for SWBQ chat
    location /chat {
        proxy_pass http://localhost:12345;
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host \$host;
        proxy_cache_bypass \$http_upgrade;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
    
    # Main website
    location / {
        root /var/www/quantisbroker.com;
        index index.html;
        try_files \$uri \$uri/ =404;
    }
}
EOF

# Enable site
sudo ln -sf /etc/nginx/sites-available/quantisbroker.com /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Create website directory
sudo mkdir -p /var/www/quantisbroker.com
sudo cat > /var/www/quantisbroker.com/index.html << EOF
<!DOCTYPE html>
<html>
<head>
    <title>QuantisBroker - SWBQ Secure Chat</title>
    <style>
        body { font-family: Arial, sans-serif; background: #1a1a1a; color: #fff; text-align: center; padding: 50px; }
        .container { max-width: 800px; margin: 0 auto; }
        .logo { font-size: 3em; margin-bottom: 20px; }
        .info { background: #333; padding: 20px; border-radius: 10px; margin: 20px 0; }
        .key { background: #555; padding: 10px; border-radius: 5px; font-family: monospace; }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">🔥 QuantisBroker.com 🔥</div>
        <h1>SWBQ - Secure Chat Platform</h1>
        <p>Welcome to the world's most secure chat platform by Brother_Qonteh!</p>
        
        <div class="info">
            <h3>📱 Connection Details:</h3>
            <p><strong>Domain:</strong> quantisbroker.com</p>
            <p><strong>Port:</strong> 12345</p>
            <p><strong>Encryption Key:</strong></p>
            <div class="key">QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1</div>
        </div>
        
        <div class="info">
            <h3>🌍 Worldwide Access</h3>
            <p>Connect from anywhere in the world!</p>
            <p>No more "same network" limitations!</p>
            <p>24/7 uptime guaranteed!</p>
        </div>
    </div>
</body>
</html>
EOF

sudo chown -R www-data:www-data /var/www/quantisbroker.com

# Test nginx configuration
sudo nginx -t

# Restart nginx
sudo systemctl restart nginx

# Setup SSL certificate
echo "🔒 Setting up SSL certificate..."
sudo certbot --nginx -d quantisbroker.com -d www.quantisbroker.com --non-interactive --agree-tos --email admin@quantisbroker.com

# Show status
echo ""
echo "🔥🔥🔥 DEPLOYMENT COMPLETE! 🔥🔥🔥"
echo "=========================================="
echo "🌐 Domain: https://quantisbroker.com"
echo "🔌 SWBQ Port: 12345"
echo "🔑 Encryption Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1"
echo "=========================================="
echo ""
echo "✅ SWBQ Server Status:"
sudo systemctl status swbq --no-pager
echo ""
echo "✅ Nginx Status:"
sudo systemctl status nginx --no-pager
echo ""
echo "🎉 YOUR SWBQ CHAT IS NOW LIVE WORLDWIDE!"
echo "🔥 Developed by Brother_Qonteh!"
