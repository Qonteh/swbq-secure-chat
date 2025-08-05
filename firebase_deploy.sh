#!/bin/bash
# 🔥 SWBQ - Firebase Deployment Script 🔥
# Automatic setup and deployment to Firebase Hosting

echo "🔥🔥🔥 SWBQ - FIREBASE DEPLOYMENT 🔥🔥🔥"
echo "================================================="
echo "🚀 Making your SWBQ app LIVE worldwide!"
echo "================================================="

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js not found!"
    echo "📥 Please install Node.js from: https://nodejs.org"
    echo "💡 Download LTS version and restart terminal"
    exit 1
fi

echo "✅ Node.js detected: $(node --version)"

# Check if npm is available
if ! command -v npm &> /dev/null; then
    echo "❌ npm not found!"
    echo "📥 npm should come with Node.js installation"
    exit 1
fi

echo "✅ npm detected: $(npm --version)"

# Install Firebase CLI
echo "🔧 Installing Firebase CLI..."
npm install -g firebase-tools

# Check if Firebase CLI was installed
if ! command -v firebase &> /dev/null; then
    echo "❌ Firebase CLI installation failed!"
    echo "💡 Try running: npm install -g firebase-tools"
    exit 1
fi

echo "✅ Firebase CLI installed: $(firebase --version)"

# Create public directory if it doesn't exist
echo "📁 Creating public directory..."
mkdir -p public

# Copy necessary files to public directory
echo "📋 Copying files to public directory..."

# Copy the server file
if [ -f "quantisbroker_bluehost_server.py" ]; then
    cp quantisbroker_bluehost_server.py public/quantisbroker_server.py
    echo "✅ Server file copied"
else
    echo "⚠️ Server file not found, creating default..."
    echo "# SWBQ Server - Download from Firebase Hosting" > public/quantisbroker_server.py
fi

# Copy deployment script
if [ -f "bluehost_deploy.sh" ]; then
    cp bluehost_deploy.sh public/bluehost_deploy.sh
    echo "✅ Deployment script copied"
fi

# Check if APK exists
if [ -f "app/build/outputs/flutter-apk/app-release.apk" ]; then
    cp app/build/outputs/flutter-apk/app-release.apk public/swbq.apk
    echo "✅ APK file copied"
elif [ -f "build/app/outputs/flutter-apk/app-release.apk" ]; then
    cp build/app/outputs/flutter-apk/app-release.apk public/swbq.apk
    echo "✅ APK file copied"
else
    echo "⚠️ APK not found! Please build Flutter APK first:"
    echo "   cd app && flutter build apk --release"
    echo "🔄 Continuing without APK..."
fi

# Login to Firebase
echo "🔑 Logging into Firebase..."
echo "📱 This will open your browser for authentication..."
firebase login

# Check if login was successful
if [ $? -ne 0 ]; then
    echo "❌ Firebase login failed!"
    echo "💡 Make sure you have a Google account and try again"
    exit 1
fi

echo "✅ Firebase login successful!"

# Initialize Firebase project
echo "🏗️ Initializing Firebase project..."
echo "📋 Please follow these steps:"
echo "   1. Choose 'Hosting: Configure files for Firebase Hosting'"
echo "   2. Create new project or use existing"
echo "   3. Public directory: public"
echo "   4. Single-page app: No"
echo "   5. Overwrite index.html: No"

firebase init

# Check if initialization was successful
if [ $? -ne 0 ]; then
    echo "❌ Firebase initialization failed!"
    echo "💡 Try running 'firebase init' manually"
    exit 1
fi

echo "✅ Firebase project initialized!"

# Deploy to Firebase
echo "🚀 Deploying to Firebase Hosting..."
firebase deploy

# Check if deployment was successful
if [ $? -eq 0 ]; then
    echo ""
    echo "🔥🔥🔥 DEPLOYMENT SUCCESSFUL! 🔥🔥🔥"
    echo "================================================="
    echo "🌐 Your SWBQ app is now LIVE!"
    echo ""
    echo "📱 Website URL:"
    firebase hosting:site:get
    echo ""
    echo "📥 Direct APK Download:"
    echo "   https://your-project.web.app/swbq.apk"
    echo ""
    echo "🖥️ Server Download:"
    echo "   https://your-project.web.app/quantisbroker_server.py"
    echo ""
    echo "🔑 Connection Details:"
    echo "   Domain: quantisbroker.com"
    echo "   Port: 12345"
    echo "   Key: QnJvdGhlcl9Rb250ZWhfU2VjcmV0X0tleV8yMDI1"
    echo ""
    echo "================================================="
    echo "🎉 Share your website link with users!"
    echo "🔥 Developed by Brother_Qonteh!"
else
    echo "❌ Deployment failed!"
    echo "💡 Check your internet connection and try again"
    exit 1
fi

# Show project info
echo ""
echo "📊 Project Information:"
firebase projects:list

echo ""
echo "🔧 Useful Firebase Commands:"
echo "   firebase deploy          - Deploy updates"
echo "   firebase hosting:disable - Disable hosting"
echo "   firebase open hosting    - Open in browser"
echo "   firebase serve          - Test locally"

echo ""
echo "✅ SWBQ is now accessible worldwide!"
echo "🌍 Users can download and connect from anywhere!"
