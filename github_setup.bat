@echo off
REM 🔥 SWBQ - GitHub Repository Setup Script for Windows 🔥
REM Automated setup for GitHub hosting

echo 🔥🔥🔥 SWBQ - GITHUB REPOSITORY SETUP 🔥🔥🔥
echo =================================================
echo 🚀 Setting up GitHub repository for SWBQ...
echo =================================================

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Git not found!
    echo 📥 Please install Git from: https://git-scm.com
    pause
    exit /b 1
)

echo ✅ Git detected
git --version

REM Check if we're in a git repository
if not exist ".git" (
    echo 🔧 Initializing Git repository...
    git init
    echo ✅ Git repository initialized
) else (
    echo ✅ Git repository already exists
)

REM Add all files
echo 📁 Adding files to Git...
git add .

REM Create initial commit
echo 💾 Creating initial commit...
git commit -m "🔥 Initial SWBQ release - Secure Chat by Brother_Qonteh

Features:
- 🔐 XOR encryption for secure messaging
- 🌍 Worldwide access via quantisbroker.com
- 📱 Android client application
- 🖥️ Python server with Bluehost support
- ⚡ Real-time socket communication
- 🛡️ No message storage for privacy

Connection Details:
- Domain: quantisbroker.com
- Port: 12345
- Encryption: XOR + Base64

Developed by Brother_Qonteh 🔥"

echo ✅ Initial commit created

REM Instructions for GitHub setup
echo.
echo 🔥🔥🔥 GITHUB SETUP INSTRUCTIONS 🔥🔥🔥
echo =================================================
echo.
echo 📋 STEP 1: Create GitHub Repository
echo    1. Go to: https://github.com
echo    2. Click 'New Repository'
echo    3. Repository name: 'swbq-secure-chat'
echo    4. Description: 'SWBQ - Secure Chat by Brother_Qonteh'
echo    5. Make it PUBLIC
echo    6. Don't initialize with README (we have one)
echo    7. Click 'Create repository'
echo.
echo 📋 STEP 2: Connect Local Repository
echo    Run these commands (replace USERNAME):
echo    git remote add origin https://github.com/USERNAME/swbq-secure-chat.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 📋 STEP 3: Create First Release
echo    1. Go to your repository on GitHub
echo    2. Click 'Releases' tab
echo    3. Click 'Create a new release'
echo    4. Tag version: v1.0.0
echo    5. Release title: 'SWBQ v1.0.0 - Secure Chat'
echo    6. Upload these files as assets:
echo       - app\build\outputs\flutter-apk\app-release.apk (rename to swbq.apk)
echo       - quantisbroker_bluehost_server.py
echo       - bluehost_deploy.sh
echo    7. Click 'Publish release'
echo.
echo 🔗 YOUR DOWNLOAD LINKS WILL BE:
echo 📱 APK: https://github.com/USERNAME/swbq-secure-chat/releases/download/v1.0.0/swbq.apk
echo 🖥️ Server: https://github.com/USERNAME/swbq-secure-chat/releases/download/v1.0.0/quantisbroker_bluehost_server.py
echo.
echo =================================================
echo 🎉 GitHub repository ready for deployment!
echo 🔥 Follow the steps above to go LIVE!
echo =================================================

REM Check if APK exists
if exist "app\build\outputs\flutter-apk\app-release.apk" (
    echo ✅ APK found: app\build\outputs\flutter-apk\app-release.apk
) else if exist "build\app\outputs\flutter-apk\app-release.apk" (
    echo ✅ APK found: build\app\outputs\flutter-apk\app-release.apk
) else (
    echo ⚠️ APK not found! Build it first:
    echo    cd app ^&^& flutter build apk --release
)

REM Check for server file
if exist "quantisbroker_bluehost_server.py" (
    echo ✅ Server file ready: quantisbroker_bluehost_server.py
) else (
    echo ⚠️ Server file not found!
)

echo.
echo 🔧 Next Steps:
echo 1. Build Flutter APK if not done
echo 2. Create GitHub repository
echo 3. Push code to GitHub
echo 4. Create release with APK
echo 5. Share download links!
echo.
echo 🌍 Your app will be accessible worldwide!

pause
