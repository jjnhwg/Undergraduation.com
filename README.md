# Undergraduation.com CRM Dashboard

A modern, full-stack CRM dashboard for managing student interactions and applications for undergraduation.com.

## 🚀 Tech Stack

- **Frontend**: React 18 + TypeScript + Tailwind CSS
- **Backend**: FastAPI (Python 3.11) + Dependency Injection
- **Database**: Firebase Firestore
- **Authentication**: Firebase Auth
- **AI Integration**: OpenAI GPT for intelligent summaries
- **State Management**: React Context API

## ✨ Features

### Core Functionality
- **Student Directory**: Comprehensive student management with search and filtering
- **Student Profiles**: Detailed individual student views with complete interaction history
- **Communication Tracking**: Log emails, calls, meetings, and notes
- **College Management**: Track student college applications and preferences
- **Task Management**: Team task assignment and tracking
- **AI-Powered Insights**: Intelligent summaries and recommendations

### Modern UI/UX
- Responsive design with Tailwind CSS
- Clean, professional interface
- Real-time updates and notifications
- Intuitive navigation and user experience

## 🛠️ Quick Start

### Prerequisites
- Node.js 16+ 
- Python 3.11+
- Firebase account
- OpenAI API key (optional, for AI features)

### 1. Clone and Setup

```bash
# Clone the repository
git clone https://github.com/jjnhwg/Undergraduation.com.git
cd Undergraduation.com

# Backend setup
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Frontend setup
cd ../frontend
npm install
```

### 2. Environment Configuration

**Backend Environment** (`backend/.env`):
```bash
# Copy the example file
cp backend/.env.example backend/.env

# Edit with your actual values
OPENAI_API_KEY=your-openai-api-key
FIREBASE_AUTH_URI=https://accounts.google.com/o/oauth2/auth
FIREBASE_TOKEN_URI=https://oauth2.googleapis.com/token
FIREBASE_AUTH_PROVIDER_X509_CERT_URL=https://www.googleapis.com/oauth2/v1/certs
DATABASE_URL=your-database-url
PORT=8000
DEBUG=True
```

**Frontend Environment** (`frontend/.env`):
```bash
# Copy the example file
cp frontend/.env.example frontend/.env

# Edit with your Firebase config
REACT_APP_FIREBASE_API_KEY=your-firebase-api-key
REACT_APP_FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
REACT_APP_FIREBASE_PROJECT_ID=your-project-id
REACT_APP_FIREBASE_STORAGE_BUCKET=your-project.appspot.com
REACT_APP_FIREBASE_MESSAGING_SENDER_ID=your-sender-id
REACT_APP_FIREBASE_APP_ID=your-app-id
REACT_APP_FIREBASE_MEASUREMENT_ID=your-measurement-id
```

### 3. Firebase Setup

1. **Create Firebase Project**:
   - Go to [Firebase Console](https://console.firebase.google.com)
   - Create a new project
   - Enable Firestore Database
   - Enable Authentication

2. **Get Firebase Configuration**:
   - Go to Project Settings > General
   - Add a web app to your project
   - Copy the Firebase config to your `frontend/.env` file

3. **Service Account Setup**:
   - Go to Project Settings > Service Accounts
   - Generate a new private key
   - Save the JSON file as `backend/firebase-service-account.json`
   - **Important**: This file is gitignored for security

### 4. Run the Application

**Terminal 1 - Backend**:
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend**:
```bash
cd frontend
npm start
```

### 5. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📁 Project Structure

```
Undergraduation.com/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── api/               # API routes
│   │   │   ├── students/      # Student management
│   │   │   ├── communications/ # Communication tracking
│   │   │   ├── colleges/      # College management
│   │   │   ├── interactions/  # Interaction logging
│   │   │   ├── notes/         # Note management
│   │   │   ├── tasks/         # Task management
│   │   │   └── users/         # User management
│   │   ├── core/              # Dependency injection
│   │   ├── models.py          # Data models
│   │   ├── repositories/      # Data access layer
│   │   ├── services/          # Business logic
│   │   └── utils/             # Utilities (AI integration)
│   ├── .env.example           # Environment template
│   └── requirements.txt       # Python dependencies
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── features/     # Feature components
│   │   │   ├── forms/        # Form components
│   │   │   ├── layout/       # Layout components
│   │   │   └── ui/           # UI components
│   │   ├── contexts/          # React contexts
│   │   ├── hooks/             # Custom hooks
│   │   ├── services/          # API services
│   │   ├── types/             # TypeScript types
│   │   └── utils/             # Utilities
│   ├── .env.example           # Environment template
│   └── package.json           # Node dependencies
└── README.md                  # This file
```

## 🔧 API Endpoints

### Students
- `GET /students` - Get all students with filtering
- `GET /students/{id}` - Get individual student
- `POST /students` - Create new student
- `PUT /students/{id}` - Update student
- `DELETE /students/{id}` - Delete student

### Communications
- `GET /students/{id}/communications` - Get communication history
- `POST /students/{id}/communications` - Log new communication

### Colleges
- `GET /students/{id}/colleges` - Get student's colleges
- `POST /students/{id}/colleges` - Add college to student
- `PUT /students/{id}/colleges/{college_id}` - Update college
- `DELETE /students/{id}/colleges/{college_id}` - Remove college

### Tasks
- `GET /tasks` - Get all tasks
- `POST /tasks` - Create new task
- `PUT /tasks/{id}` - Update task
- `DELETE /tasks/{id}` - Delete task

## 🗄️ Data Models

### Student
```typescript
interface Student {
  id: string;
  name: string;
  email: string;
  country: string;
  applicationStatus: "Exploring" | "Shortlisting" | "Applying" | "Submitted";
  lastActive: Date;
  createdAt: Date;
  updatedAt: Date;
  notes?: string;
  communications: Communication[];
  colleges: College[];
}
```

### Communication
```typescript
interface Communication {
  id: string;
  type: "email" | "call" | "meeting" | "note";
  content: string;
  timestamp: Date;
  teamMember: string;
  studentId: string;
}
```

### College
```typescript
interface College {
  id: string;
  name: string;
  country: string;
  applicationStatus: "Researching" | "Applied" | "Accepted" | "Rejected";
  deadline?: Date;
  studentId: string;
}
```

## 🤖 AI Integration

The system includes OpenAI integration for:
- **Intelligent Summaries**: Auto-generate student interaction summaries
- **Smart Recommendations**: AI-powered suggestions for next actions
- **Content Analysis**: Analyze communication patterns and sentiment

## 🔒 Security Features

- **Environment Variables**: All secrets stored in environment files
- **Firebase Security Rules**: Database access controlled by Firebase rules
- **CORS Configuration**: Proper cross-origin resource sharing setup
- **Input Validation**: Comprehensive data validation on all endpoints
- **Authentication**: Firebase Auth integration for secure access

## 🚀 Deployment

### Backend Deployment
1. Set up environment variables on your hosting platform
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `uvicorn app.main:app --host 0.0.0.0 --port 8000`

### Frontend Deployment
1. Build the project: `npm run build`
2. Deploy the `build` folder to your hosting platform
3. Ensure environment variables are set in your hosting platform

## 🧪 Development

### Adding New Features
1. Create new API routes in `backend/app/api/`
2. Add corresponding services in `backend/app/services/`
3. Create React components in `frontend/src/components/`
4. Update TypeScript types in `frontend/src/types/`

### Database Schema
The application uses Firebase Firestore with the following collections:
- `students` - Student records
- `communications` - Communication logs
- `colleges` - College information
- `tasks` - Team tasks
- `users` - System users

## 📝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/new-feature`
3. Commit changes: `git commit -m 'Add new feature'`
4. Push to branch: `git push origin feature/new-feature`
5. Submit a pull request

## 📄 License

This project is proprietary software for undergraduation.com internal use.

## 🆘 Support

For technical support or questions:
- Create an issue in the repository
- Contact the development team
- Check the API documentation at `/docs` when running locally

---

**Built with ❤️ for undergraduation.com**