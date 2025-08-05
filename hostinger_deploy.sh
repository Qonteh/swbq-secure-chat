#!/bin/bash
# 🔥 SWBQ Hostinger Deployment Script 🔥
# Brother_Qonteh's Auto-Deployment

echo "🔥 SWBQ Hostinger Deployment Starting..."

# Update system
echo "📦 Updating system..."
sudo apt update && sudo apt upgrade -y

# Install Python
echo "🐍 Installing Python..."
sudo apt install python3 python3-pip screen ufw -y

# Create SWBQ directory
echo "📁 Creating SWBQ directory..."
sudo mkdir -p /opt/swbq
cd /opt/swbq

# Configure firewall
echo "🔥 Configuring firewall..."
sudo ufw allow ssh
sudo ufw allow 12345
sudo ufw --force enable

# Download SWBQ server (you need to upload manually)
echo "📥 Ready for SWBQ server upload..."
echo "Upload swbq_hostinger_server.py to /opt/swbq/"

# Create service file for auto-start
echo "🚀 Creating systemd service..."
sudo tee /etc/systemd/system/swbq.service > /dev/null <<EOF
[Unit]
Description=SWBQ Hostinger Server
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/opt/swbq
ExecStart=/usr/bin/python3 /opt/swbq/swbq_hostinger_server.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Enable service
sudo systemctl daemon-reload
sudo systemctl enable swbq

echo "✅ SWBQ deployment complete!"
echo "📱 Upload swbq_hostinger_server.py and run:"
echo "   sudo systemctl start swbq"
echo "   sudo systemctl status swbq"
