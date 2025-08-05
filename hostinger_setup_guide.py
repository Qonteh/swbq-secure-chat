#!/usr/bin/env python3
"""
🔥 SWBQ HOSTINGER DEPLOYMENT GUIDE 🔥
Brother_Qonteh's Complete Hostinger Setup
"""

def hostinger_setup_guide():
    print("\n🔥🔥🔥 SWBQ HOSTINGER HOSTING GUIDE 🔥🔥🔥")
    print("💻 Host your SWBQ server on Hostinger VPS!")
    print("💻 Developed by Brother_Qonteh")
    print("="*80)
    
    print("\n🌍 WHY HOSTINGER IS PERFECT:")
    print("="*50)
    print("✅ 24/7 uptime (your server never goes down)")
    print("✅ Real domain name (mydomain.com)")
    print("✅ Global access (friends connect worldwide)")
    print("✅ Fast servers (low latency)")
    print("✅ Cheap ($3-5/month for VPS)")
    print("✅ Easy setup (beginner friendly)")
    
    print("\n🚀 STEP-BY-STEP SETUP:")
    print("="*50)
    
    print("\n1️⃣ GET HOSTINGER VPS:")
    print("   • Go to: https://hostinger.com/vps-hosting")
    print("   • Choose VPS plan ($3-5/month)")
    print("   • Select Ubuntu 20.04/22.04")
    print("   • Choose location closest to your users")
    print("   • Complete purchase & setup")
    
    print("\n2️⃣ CONNECT TO YOUR VPS:")
    print("   • Get your VPS IP from Hostinger panel")
    print("   • Use SSH: ssh root@your-vps-ip")
    print("   • Or use Hostinger's web terminal")
    
    print("\n3️⃣ INSTALL PYTHON ON VPS:")
    print("   • sudo apt update")
    print("   • sudo apt install python3 python3-pip")
    print("   • python3 --version (confirm installation)")
    
    print("\n4️⃣ UPLOAD SWBQ SERVER:")
    print("   • Create folder: mkdir /opt/swbq")
    print("   • Upload: swbq_hostinger_server.py")
    print("   • Make executable: chmod +x swbq_hostinger_server.py")
    
    print("\n5️⃣ CONFIGURE FIREWALL:")
    print("   • Open port: sudo ufw allow 12345")
    print("   • Enable firewall: sudo ufw enable")
    print("   • Check status: sudo ufw status")
    
    print("\n6️⃣ SETUP DOMAIN (OPTIONAL):")
    print("   • Point your domain to VPS IP")
    print("   • Add A record: mydomain.com → VPS-IP")
    print("   • Wait for DNS propagation (24 hours)")
    
    print("\n7️⃣ RUN SWBQ SERVER:")
    print("   • cd /opt/swbq")
    print("   • python3 swbq_hostinger_server.py")
    print("   • Server starts on port 12345")
    
    print("\n8️⃣ MAKE IT PERMANENT:")
    print("   • Install screen: sudo apt install screen")
    print("   • Start screen: screen -S swbq")
    print("   • Run server: python3 swbq_hostinger_server.py")
    print("   • Detach: Ctrl+A then D")
    print("   • Server runs forever!")
    
    print("\n📱 FLUTTER APP SETUP:")
    print("="*50)
    print("✅ Your Flutter app connects to:")
    print("   • Domain: mydomain.com (or VPS IP)")
    print("   • Port: 12345")
    print("   • Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1")
    
    print("\n🌍 SHARE WITH FRIENDS:")
    print("="*50)
    print("📋 Connection Details:")
    print("   Domain: mydomain.com:12345")
    print("   Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1")
    print("   Status: 24/7 Online ✅")
    
    print("\n💰 HOSTING COSTS:")
    print("="*50)
    print("🌟 Hostinger VPS: $3-5/month")
    print("🌟 Domain: $10/year (optional)")
    print("🌟 Total: ~$50/year for worldwide chat!")
    
    print("\n🔥 ADVANCED FEATURES:")
    print("="*50)
    print("✅ SSL/HTTPS (secure connections)")
    print("✅ Multiple users (unlimited connections)")
    print("✅ Log files (message history)")
    print("✅ Auto-restart (if server crashes)")
    print("✅ Monitoring (server health)")
    
    print("\n🛠️ QUICK DEPLOYMENT COMMANDS:")
    print("="*50)
    print("# On your VPS:")
    print("sudo apt update && sudo apt install python3 python3-pip")
    print("mkdir /opt/swbq && cd /opt/swbq")
    print("wget https://yoursite.com/swbq_hostinger_server.py")
    print("sudo ufw allow 12345")
    print("screen -S swbq")
    print("python3 swbq_hostinger_server.py")
    
    print("\n🎯 RESULT:")
    print("="*50)
    print("🌍 Your SWBQ server runs 24/7 on Hostinger")
    print("📱 Your Flutter app connects worldwide")
    print("🔐 Secure, fast, and professional")
    print("💰 Costs less than a coffee per month")
    print("🚀 Friends connect from anywhere!")
    
    print("\n💻 Brother_Qonteh - Hostinger Hosting Master!")
    print("="*80)

def create_deployment_script():
    """Create deployment script for Hostinger"""
    script = """#!/bin/bash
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
"""
    
    with open("c:/SECURE_CHAT/hostinger_deploy.sh", "w") as f:
        f.write(script)
    
    print("✅ Created hostinger_deploy.sh")
    print("📤 Upload this script to your Hostinger VPS")

if __name__ == "__main__":
    hostinger_setup_guide()
    
    choice = input("\n🚀 Create deployment script? (y/n): ").lower()
    if choice == 'y':
        create_deployment_script()
        print("\n📤 Upload hostinger_deploy.sh to your VPS and run:")
        print("   chmod +x hostinger_deploy.sh")
        print("   ./hostinger_deploy.sh")
    
    print("\n💡 Next steps:")
    print("1. Buy Hostinger VPS")
    print("2. Upload swbq_hostinger_server.py")
    print("3. Run the server")
    print("4. Update your Flutter app with the domain!")
    
    input("\nPress Enter to exit...")
