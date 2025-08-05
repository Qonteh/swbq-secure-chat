#!/usr/bin/env python3
"""
🔥 SWBQ FLUTTER INTERNET SETUP 🔥
Brother_Qonteh's Flutter App Internet Guide
"""

def flutter_internet_guide():
    print("\n🔥🔥🔥 SWBQ FLUTTER INTERNET SETUP 🔥🔥🔥")
    print("💻 Make your Flutter app work WORLDWIDE!")
    print("💻 Developed by Brother_Qonteh")
    print("="*80)
    
    print("\n🚀 QUICK SETUP (5 MINUTES):")
    print("="*50)
    
    print("\n1️⃣ DOWNLOAD NGROK (FREE):")
    print("   • Go to: https://ngrok.com/download")
    print("   • Sign up for free account")
    print("   • Download ngrok.exe")
    print("   • Put ngrok.exe in your C:\\SECURE_CHAT folder")
    
    print("\n2️⃣ START FLUTTER SERVER:")
    print("   • Run: python swbq_flutter_server.py")
    print("   • Server will start on port 12345")
    print("   • Keep this running!")
    
    print("\n3️⃣ START NGROK TUNNEL (NEW TERMINAL):")
    print("   • Open new terminal/command prompt")
    print("   • Run: ngrok tcp 12345")
    print("   • You'll see: 0.tcp.ngrok.io:12345")
    print("   • Copy this URL!")
    
    print("\n4️⃣ USE IN YOUR FLUTTER APP:")
    print("   • Open your SWBQ Flutter app")
    print("   • Tap 'Connect to Server'")
    print("   • Enter Domain: 0.tcp.ngrok.io")
    print("   • Enter Port: 12345")
    print("   • Enter Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1")
    print("   • Tap Connect!")
    
    print("\n5️⃣ SHARE WITH FRIENDS:")
    print("   • Share: 0.tcp.ngrok.io:12345")
    print("   • Share key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1")
    print("   • They can connect from ANYWHERE in the world!")
    
    print("\n🌍 WHAT THIS ACHIEVES:")
    print("="*50)
    print("✅ Your Flutter app works worldwide")
    print("✅ No more 'same network' requirement")
    print("✅ No more timeout errors")
    print("✅ Professional domain names")
    print("✅ Friends connect from any country")
    print("✅ Works on mobile data & any WiFi")
    
    print("\n📱 FLUTTER APP FEATURES:")
    print("="*50)
    print("✅ Beautiful orange UI (already done)")
    print("✅ Connection status icons (already done)")
    print("✅ Keyboard overflow fixed (already done)")
    print("✅ Domain/NGROK support (just added)")
    print("✅ Internet timeout handling (just added)")
    print("✅ Professional connection examples (just added)")
    
    print("\n🔥 COMMANDS TO RUN:")
    print("="*50)
    print("Terminal 1: python swbq_flutter_server.py")
    print("Terminal 2: ngrok tcp 12345")
    print("Flutter App: Connect to 0.tcp.ngrok.io:12345")
    
    print("\n🎯 RESULT:")
    print("="*50)
    print("🌍 Your Flutter app becomes a WORLDWIDE chat app!")
    print("📱 Beautiful UI + Internet connectivity")
    print("🔐 Secure encryption over the internet")
    print("🚀 Friends connect from anywhere!")
    
    print("\n💻 Brother_Qonteh - Flutter Internet Master!")
    print("="*80)

if __name__ == "__main__":
    flutter_internet_guide()
    
    choice = input("\n🚀 Ready to start the Flutter server? (y/n): ").lower()
    if choice == 'y':
        print("\n🔥 Starting Flutter server...")
        print("💡 After this starts, run 'ngrok tcp 12345' in another terminal")
        print("💡 Then use the NGROK URL in your Flutter app!")
        print("\nPress Enter to continue...")
        input()
        
        # Import and run the server
        try:
            from swbq_flutter_server import SWBQFlutterServer
            server = SWBQFlutterServer()
            server.run()
        except ImportError:
            print("❌ Run: python swbq_flutter_server.py")
    else:
        print("\n💡 When ready, run:")
        print("   python swbq_flutter_server.py")
        print("   Then: ngrok tcp 12345")
    
    input("\nPress Enter to exit...")
