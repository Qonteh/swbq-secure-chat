#!/usr/bin/env python3
"""
🔥🔥🔥 QUANTISBROKER.COM - SWBQ DEPLOYMENT GUIDE 🔥🔥🔥
Step-by-step guide to deploy SWBQ chat to your Hostinger domain
"""

print("\n" + "="*80)
print("🌐 QUANTISBROKER.COM - SWBQ DEPLOYMENT GUIDE")
print("🔥 Your domain is READY! Let's make it LIVE!")
print("="*80)

print("\n📋 STEP-BY-STEP DEPLOYMENT:")

print("\n1️⃣ ACCESS YOUR HOSTINGER PANEL:")
print("   • Go to: https://hpanel.hostinger.com")
print("   • Login with your Hostinger account")
print("   • Find 'quantisbroker.com' in your domains")

print("\n2️⃣ SETUP VPS (Virtual Private Server):")
print("   • In Hostinger panel, go to 'VPS' section")
print("   • Create new VPS (if not already done)")
print("   • Choose: Ubuntu 22.04 LTS")
print("   • Minimum: 1 vCPU, 1GB RAM ($3-5/month)")
print("   • Note your VPS IP address (like: 45.123.456.789)")

print("\n3️⃣ CONNECT DOMAIN TO VPS:")
print("   • In Hostinger panel, go to 'DNS Zone'")
print("   • For quantisbroker.com, add these records:")
print("     - A Record: @ → Your_VPS_IP")
print("     - A Record: www → Your_VPS_IP")
print("     - A Record: chat → Your_VPS_IP")
print("   • Save changes (takes 5-15 minutes to propagate)")

print("\n4️⃣ ACCESS YOUR VPS:")
print("   • Download PuTTY (Windows SSH client)")
print("   • Connect to your VPS IP using SSH")
print("   • Username: root (or ubuntu)")
print("   • Password: (from Hostinger VPS panel)")

print("\n5️⃣ SETUP VPS ENVIRONMENT:")
print("   • Run these commands in VPS terminal:")
print("     sudo apt update && sudo apt upgrade -y")
print("     sudo apt install python3 python3-pip nginx -y")
print("     sudo ufw allow 22")
print("     sudo ufw allow 80")
print("     sudo ufw allow 443")
print("     sudo ufw allow 12345")
print("     sudo ufw enable")

print("\n6️⃣ UPLOAD SWBQ SERVER:")
print("   • Create file: /home/swbq_server.py")
print("   • Copy the content from swbq_hostinger_server.py")
print("   • Make it executable: chmod +x /home/swbq_server.py")

print("\n7️⃣ CREATE SYSTEMD SERVICE:")
print("   • Create: /etc/systemd/system/swbq.service")
print("   • Enable auto-start on boot")
print("   • Start the service")

print("\n8️⃣ CONFIGURE NGINX (Web Server):")
print("   • Setup reverse proxy for port 12345")
print("   • Enable HTTPS with Let's Encrypt SSL")
print("   • Point quantisbroker.com to SWBQ server")

print("\n9️⃣ UPDATE FLUTTER APP:")
print("   • Change server address to: quantisbroker.com")
print("   • Port: 12345 (or 443 for HTTPS)")
print("   • Rebuild APK with new domain")

print("\n🔟 TEST WORLDWIDE ACCESS:")
print("   • Anyone can connect to: quantisbroker.com:12345")
print("   • No more 'same network' limitations!")
print("   • 24/7 availability!")

print("\n" + "="*80)
print("🚀 READY TO START? Let's do this step by step!")
print("🔥 Your SWBQ chat will be WORLDWIDE accessible!")
print("="*80)

print("\n💡 WHAT DO YOU WANT TO START WITH?")
print("A) Setup VPS environment")
print("B) Upload SWBQ server files")
print("C) Configure domain DNS")
print("D) All-in-one automated setup")
print("\nChoose option (A/B/C/D): ", end="")
