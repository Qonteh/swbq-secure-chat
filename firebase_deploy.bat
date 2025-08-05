@echo off
REM 🔥 SWBQ - Firebase Deployment Script for Windows 🔥
REM Automatic setup and deployment to Firebase Hosting

echo 🔥🔥🔥 SWBQ - FIREBASE DEPLOYMENT 🔥🔥🔥
echo =================================================
echo 🚀 Making your SWBQ app LIVE worldwide!
echo =================================================

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found!
    echo 📥 Please install Node.js from: https://nodejs.org
    echo 💡 Download LTS version and restart command prompt
    pause
    exit /b 1
)

echo ✅ Node.js detected
node --version

REM Check if npm is available
npm --version >nul 2>&1
if errorlevel 1 (
    echo ❌ npm not found!
    echo 📥 npm should come with Node.js installation
    pause
    exit /b 1
)

echo ✅ npm detected
npm --version

REM Install Firebase CLI
echo 🔧 Installing Firebase CLI...
npm install -g firebase-tools

REM Check if Firebase CLI was installed
firebase --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Firebase CLI installation failed!
    echo 💡 Try running: npm install -g firebase-tools
    pause
    exit /b 1
)

echo ✅ Firebase CLI installed
firebase --version

REM Create public directory if it doesn't exist
echo 📁 Creating public directory...
if not exist "public" mkdir public

REM Copy necessary files to public directory
echo 📋 Copying files to public directory...

REM Copy the server file
if exist "quantisbroker_bluehost_server.py" (
    copy quantisbroker_bluehost_server.py public\quantisbroker_server.py >nul
    echo ✅ Server file copied
) else (
    echo ⚠️ Server file not found, creating default...
    echo # SWBQ Server - Download from Firebase Hosting > public\quantisbroker_server.py
)

REM Copy deployment script
if exist "bluehost_deploy.sh" (
    copy bluehost_deploy.sh public\bluehost_deploy.sh >nul
    echo ✅ Deployment script copied
)

REM Check if APK exists
if exist "app\build\outputs\flutter-apk\app-release.apk" (
    copy "app\build\outputs\flutter-apk\app-release.apk" public\swbq.apk >nul
    echo ✅ APK file copied
) else if exist "build\app\outputs\flutter-apk\app-release.apk" (
    copy "build\app\outputs\flutter-apk\app-release.apk" public\swbq.apk >nul
    echo ✅ APK file copied
) else (
    echo ⚠️ APK not found! Please build Flutter APK first:
    echo    cd app ^&^& flutter build apk --release
    echo 🔄 Continuing without APK...
)

REM Login to Firebase
echo 🔑 Logging into Firebase...
echo 📱 This will open your browser for authentication...
firebase login

if errorlevel 1 (
    echo ❌ Firebase login failed!
    echo 💡 Make sure you have a Google account and try again
    pause
    exit /b 1
)

echo ✅ Firebase login successful!

REM Initialize Firebase project
echo 🏗️ Initializing Firebase project...
echo 📋 Please follow these steps:
echo    1. Choose 'Hosting: Configure files for Firebase Hosting'
echo    2. Create new project or use existing
echo    3. Public directory: public
echo    4. Single-page app: No
echo    5. Overwrite index.html: No

firebase init

if errorlevel 1 (
    echo ❌ Firebase initialization failed!
    echo 💡 Try running 'firebase init' manually
    pause
    exit /b 1
)

echo ✅ Firebase project initialized!

REM Deploy to Firebase
echo 🚀 Deploying to Firebase Hosting...
firebase deploy

if errorlevel 0 (
    echo.
    echo 🔥🔥🔥 DEPLOYMENT SUCCESSFUL! 🔥🔥🔥
    echo =================================================
    echo 🌐 Your SWBQ app is now LIVE!
    echo.
    echo 📱 Website URL:
    firebase hosting:site:get
    echo.
    echo 📥 Direct APK Download:
    echo    https://your-project.web.app/swbq.apk
    echo.
    echo 🖥️ Server Download:
    echo    https://your-project.web.app/quantisbroker_server.py
    echo.
    echo 🔑 Connection Details:
    echo    Domain: quantisbroker.com
    echo    Port: 12345
    echo    Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1
    echo.
    echo =================================================
    echo 🎉 Share your website link with users!
    echo 🔥 Developed by Brother_Qonteh!
) else (
    echo ❌ Deployment failed!
    echo 💡 Check your internet connection and try again
    pause
    exit /b 1
)

REM Show project info
echo.
echo 📊 Project Information:
firebase projects:list

echo.
echo 🔧 Useful Firebase Commands:
echo    firebase deploy          - Deploy updates
echo    firebase hosting:disable - Disable hosting
echo    firebase open hosting    - Open in browser
echo    firebase serve          - Test locally

echo.
echo ✅ SWBQ is now accessible worldwide!
echo 🌍 Users can download and connect from anywhere!

pause
