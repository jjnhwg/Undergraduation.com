#!/bin/bash

echo "🚀 Setting up Undergraduation CRM Dashboard..."

# Check if we're in the right directory
if [ ! -f "README.md" ]; then
    echo "❌ Please run this script from the project root directory"
    exit 1
fi

echo "📦 Setting up backend..."

# Backend setup
cd backend

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "✅ Backend setup complete!"

cd ..

echo "📦 Setting up frontend..."

# Frontend setup
cd frontend

# Install dependencies
echo "Installing Node.js dependencies..."
npm install

echo "✅ Frontend setup complete!"

cd ..

echo ""
echo "🎉 Setup complete! Next steps:"
echo ""
echo "1. Configure Firebase:"
echo "   - Create a Firebase project at https://console.firebase.google.com"
echo "   - Enable Firestore Database and Authentication"
echo "   - Update backend/firebase-service-account.json or backend/.env"
echo "   - Update frontend/src/firebase/config.ts"
echo ""
echo "2. Start the application:"
echo "   Terminal 1 (Backend):"
echo "   cd backend && source venv/bin/activate && uvicorn main:app --reload"
echo ""
echo "   Terminal 2 (Frontend):"
echo "   cd frontend && npm start"
echo ""
echo "3. Access the application:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend API: http://localhost:8000"
echo "   - API Docs: http://localhost:8000/docs"
echo ""
echo "📚 See README.md for detailed instructions"
