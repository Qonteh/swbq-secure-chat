#!/bin/bash
# 🔥 QUANTISBROKER.COM - BLUEHOST VPS DEPLOYMENT SCRIPT 🔥
# Automated setup for Bluehost VPS deployment

echo "🔥🔥🔥 QUANTISBROKER.COM - BLUEHOST DEPLOYMENT 🔥🔥🔥"
echo "============================================================"
echo "🏠 Setting up SWBQ on your Bluehost VPS..."
echo "🌐 Domain: quantisbroker.com"
echo "============================================================"

# Check if we're on Bluehost (basic check)
if [[ -f /etc/bluehost ]] || [[ $(hostname) == *"bluehost"* ]]; then
    echo "✅ Detected Bluehost environment"
else
    echo "⚠️ Warning: This script is optimized for Bluehost VPS"
    echo "🔄 Continuing with generic Linux setup..."
fi

# Update system
echo "📦 Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install required packages for Bluehost VPS
echo "🔧 Installing Python, Nginx, and dependencies..."
sudo apt install python3 python3-pip nginx ufw htop screen -y

# Install Python packages
echo "🐍 Installing Python dependencies..."
pip3 install --user socket threading logging

# Configure firewall for Bluehost
echo "🔒 Configuring firewall..."
sudo ufw allow ssh
sudo ufw allow 'Nginx Full'
sudo ufw allow 12345/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw --force enable

# Create SWBQ directory
echo "📁 Creating SWBQ directory..."
sudo mkdir -p /home/swbq
sudo chown $(whoami):$(whoami) /home/swbq

# Create the Bluehost-optimized SWBQ server file
echo "🐍 Creating Bluehost SWBQ server script..."
cat > /home/swbq/quantisbroker_bluehost_server.py << 'EOF'
#!/usr/bin/env python3
"""
🔥 QUANTISBROKER.COM - SWBQ Server for Bluehost VPS 🔥
"""

import socket
import threading
import base64
import signal
import sys
import time
import logging
import os
from datetime import datetime

log_dir = "/var/log"
if not os.path.exists(log_dir):
    log_dir = "/tmp"

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'{log_dir}/swbq_bluehost.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

class SWBQBluehostServer:
    def __init__(self):
        self.clients = []
        self.running = True
        self.server_socket = None
        self.encryption_key = "Brother_Qonteh_Secret_Key_2025"
        self.port = 12345
        self.host = "0.0.0.0"
        self.max_clients = 25
        self.client_timeout = 300
        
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
            client_socket.settimeout(self.client_timeout)
            
            self.clients.append({
                'socket': client_socket,
                'address': client_address,
                'id': client_id,
                'connected_at': datetime.now()
            })
            
            if len(self.clients) > self.max_clients:
                logger.warning(f"Max clients ({self.max_clients}) reached, disconnecting oldest")
                oldest_client = min(self.clients, key=lambda c: c['connected_at'])
                try:
                    oldest_client['socket'].close()
                except:
                    pass
                self.clients = [c for c in self.clients if c['socket'] != oldest_client['socket']]
            
            while self.running:
                try:
                    data = client_socket.recv(4096)
                    if not data:
                        break
                    
                    decrypted_bytes = self.simple_encrypt_decrypt(data, self.encryption_key)
                    message = decrypted_bytes.decode('utf-8')
                    
                    logger.info(f"📱 Message from {client_id}: {message}")
                    
                    response = f"Bluehost SWBQ: {message}"
                    encrypted_response = self.simple_encrypt_decrypt(response, self.encryption_key)
                    client_socket.send(encrypted_response)
                    
                    self.broadcast_message(f"{client_id}: {message}", exclude=client_socket)
                    
                except socket.timeout:
                    try:
                        keepalive = self.simple_encrypt_decrypt("ping", self.encryption_key)
                        client_socket.send(keepalive)
                    except:
                        break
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
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
            
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen(self.max_clients)
            
            logger.info("🔥🔥🔥 QUANTISBROKER.COM - BLUEHOST SWBQ SERVER LIVE! 🔥🔥🔥")
            logger.info("="*70)
            logger.info("🌐 SWBQ Server running on Bluehost VPS")
            logger.info(f"🏠 Domain: quantisbroker.com")
            logger.info(f"🔌 Listening on: {self.host}:{self.port}")
            logger.info(f"🔑 Encryption: {self.encryption_key[:10]}...{self.encryption_key[-5:]}")
            logger.info(f"👥 Max clients: {self.max_clients}")
            logger.info("🌍 WORLDWIDE ACCESS ENABLED!")
            logger.info("="*70)
            
            logger.info("\n📱 CLIENT CONNECTION INFO:")
            logger.info(f"🌐 Domain: quantisbroker.com")
            logger.info(f"🔌 Port: {self.port}")
            logger.info(f"🔑 Key (base64): {base64.b64encode(self.encryption_key.encode()).decode()}")
            logger.info(f"🏠 Hosted on: Bluehost VPS")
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
        logger.info("🔄 Shutting down Bluehost SWBQ server...")
        self.running = False
        
        for client in self.clients[:]:
            try:
                goodbye_msg = self.simple_encrypt_decrypt("Server shutting down", self.encryption_key)
                client['socket'].send(goodbye_msg)
                client['socket'].close()
            except:
                pass
        self.clients.clear()
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
                
        logger.info("✅ Bluehost SWBQ server shutdown complete")

def main():
    print("\n🔥🔥🔥 STARTING QUANTISBROKER.COM ON BLUEHOST 🔥🔥🔥")
    
    hostname = os.uname().nodename if hasattr(os, 'uname') else 'unknown'
    logger.info(f"Starting on hostname: {hostname}")
    
    server = SWBQBluehostServer()
    
    try:
        server.start_server()
    except KeyboardInterrupt:
        logger.info("Server interrupted by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        if "permission denied" in str(e).lower():
            logger.error("Permission denied - make sure you're running with proper privileges")
            logger.error("Try: sudo python3 quantisbroker_bluehost_server.py")
        elif "address already in use" in str(e).lower():
            logger.error("Port 12345 already in use - another server might be running")
            logger.error("Try: sudo lsof -i :12345")
    finally:
        server.shutdown_server()
        print("\n👋 Bluehost SWBQ Server stopped - Developed by Brother_Qonteh!")

if __name__ == "__main__":
    main()
EOF

# Make server executable
chmod +x /home/swbq/quantisbroker_bluehost_server.py

# Create systemd service for Bluehost
echo "⚙️ Creating systemd service..."
sudo cat > /etc/systemd/system/swbq-bluehost.service << EOF
[Unit]
Description=SWBQ Secure Chat Server for QuantisBroker.com on Bluehost
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/home/swbq
ExecStart=/usr/bin/python3 /home/swbq/quantisbroker_bluehost_server.py
Restart=always
RestartSec=5
StandardOutput=journal
StandardError=journal
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd and enable service
sudo systemctl daemon-reload
sudo systemctl enable swbq-bluehost
sudo systemctl start swbq-bluehost

# Configure Nginx for Bluehost (optional web interface)
echo "🌐 Configuring Nginx..."
sudo cat > /etc/nginx/sites-available/quantisbroker.com << EOF
server {
    listen 80;
    server_name quantisbroker.com www.quantisbroker.com;
    
    root /var/www/quantisbroker.com;
    index index.html;
    
    # SWBQ status page
    location /status {
        proxy_pass http://localhost:8080;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
    }
    
    # Main website
    location / {
        try_files \$uri \$uri/ =404;
    }
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN";
    add_header X-XSS-Protection "1; mode=block";
    add_header X-Content-Type-Options "nosniff";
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
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { 
            font-family: 'Segoe UI', Arial, sans-serif; 
            background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%); 
            color: #fff; 
            text-align: center; 
            padding: 50px; 
            margin: 0;
        }
        .container { max-width: 900px; margin: 0 auto; }
        .logo { font-size: 4em; margin-bottom: 20px; text-shadow: 2px 2px 4px rgba(255,165,0,0.5); }
        .subtitle { font-size: 1.5em; color: #ff6600; margin-bottom: 30px; }
        .info { 
            background: rgba(51,51,51,0.8); 
            padding: 25px; 
            border-radius: 15px; 
            margin: 25px 0; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            border: 2px solid #ff6600;
        }
        .key { 
            background: #444; 
            padding: 15px; 
            border-radius: 8px; 
            font-family: 'Courier New', monospace; 
            word-break: break-all;
            border: 1px solid #ff6600;
        }
        .status { color: #00ff00; font-weight: bold; }
        .bluehost { color: #0073aa; font-weight: bold; }
        .feature { 
            display: inline-block; 
            margin: 10px; 
            padding: 10px 20px; 
            background: #ff6600; 
            color: #fff; 
            border-radius: 20px; 
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="logo">🔥 QuantisBroker.com 🔥</div>
        <div class="subtitle">SWBQ - Secure Chat Platform</div>
        <p>The world's most secure chat platform by <strong>Brother_Qonteh</strong>!</p>
        <p class="bluehost">🏠 Powered by Bluehost VPS Hosting</p>
        
        <div class="info">
            <h3>📱 Connection Details:</h3>
            <p><strong>Domain:</strong> quantisbroker.com</p>
            <p><strong>Port:</strong> 12345</p>
            <p><strong>Status:</strong> <span class="status">🟢 LIVE</span></p>
            <p><strong>Encryption Key:</strong></p>
            <div class="key">QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1</div>
        </div>
        
        <div class="info">
            <h3>🌍 Features</h3>
            <div class="feature">Worldwide Access</div>
            <div class="feature">XOR Encryption</div>
            <div class="feature">24/7 Uptime</div>
            <div class="feature">Multi-Platform</div>
            <div class="feature">Bluehost Hosting</div>
        </div>
        
        <div class="info">
            <h3>🚀 How to Connect</h3>
            <p>1. Download SWBQ client app</p>
            <p>2. Enter domain: <strong>quantisbroker.com</strong></p>
            <p>3. Use port: <strong>12345</strong></p>
            <p>4. Paste encryption key above</p>
            <p>5. Start chatting securely!</p>
        </div>
        
        <p style="margin-top: 50px; color: #888;">
            Developed by Brother_Qonteh | Hosted on Bluehost VPS
        </p>
    </div>
</body>
</html>
EOF

sudo chown -R www-data:www-data /var/www/quantisbroker.com

# Test nginx configuration
sudo nginx -t

# Restart nginx
sudo systemctl restart nginx

# Create a simple status checker
echo "📊 Creating status checker..."
cat > /home/swbq/check_status.py << EOF
#!/usr/bin/env python3
import socket
import subprocess
import sys

def check_swbq_server():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('localhost', 12345))
        sock.close()
        return result == 0
    except:
        return False

def check_service():
    try:
        result = subprocess.run(['systemctl', 'is-active', 'swbq-bluehost'], 
                              capture_output=True, text=True)
        return result.stdout.strip() == 'active'
    except:
        return False

print("🔥 QUANTISBROKER.COM - SWBQ STATUS CHECK 🔥")
print("=" * 50)
print(f"🔌 SWBQ Server Port 12345: {'✅ ONLINE' if check_swbq_server() else '❌ OFFLINE'}")
print(f"⚙️ System Service: {'✅ ACTIVE' if check_service() else '❌ INACTIVE'}")
print("=" * 50)

if not check_swbq_server():
    print("🔧 Try: sudo systemctl restart swbq-bluehost")
    sys.exit(1)
else:
    print("🎉 All systems operational!")
EOF

chmod +x /home/swbq/check_status.py

# Show final status
echo ""
echo "🔥🔥🔥 BLUEHOST DEPLOYMENT COMPLETE! 🔥🔥🔥"
echo "=================================================="
echo "🌐 Domain: https://quantisbroker.com"
echo "🔌 SWBQ Port: 12345"
echo "🔑 Encryption Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1"
echo "🏠 Hosting: Bluehost VPS"
echo "=================================================="
echo ""
echo "✅ SWBQ Server Status:"
sudo systemctl status swbq-bluehost --no-pager -l
echo ""
echo "✅ Nginx Status:"
sudo systemctl status nginx --no-pager
echo ""
echo "🔍 Check status anytime with: /home/swbq/check_status.py"
echo ""
echo "🎉 YOUR SWBQ CHAT IS NOW LIVE ON BLUEHOST!"
echo "🔥 Developed by Brother_Qonteh!"
