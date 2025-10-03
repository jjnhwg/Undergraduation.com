# Undergraduation.com Internal CRM Dashboard

A lightweight internal CRM dashboard for managing student interactions on undergraduation.com.

## Tech Stack

- **Frontend**: React with TypeScript
- **Backend**: FastAPI (Python)
- **Database**: Firebase Firestore
- **Authentication**: Firebase Auth
- **Email**: Customer.io (integrated)

## Features

- Student Directory View with search and filtering
- Individual Student Profiles
- Application Status Tracking
- Communication History
- Team Actions (follow-ups, notes)

## Quick Start

### 1. Clone and Setup

```bash
# Navigate to the project directory
cd /Users/joonsun/Documents/[01] Justin/[1] Personal Projects/Undergraduation.com

# Set up backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set up frontend
cd ../frontend
npm install
```

### 2. Firebase Setup

1. **Create Firebase Project**:

   - Go to [Firebase Console](https://console.firebase.google.com)
   - Create a new project called "undergraduation-crm"
   - Enable Firestore Database
   - Enable Authentication

2. **Backend Firebase Configuration**:

   - Go to Project Settings > Service Accounts
   - Generate a new private key
   - Save the JSON file as `backend/firebase-service-account.json`
   - OR set environment variables in `backend/.env` (copy from `backend/env.example`)

3. **Frontend Firebase Configuration**:
   - Go to Project Settings > General
   - Add a web app to your project
   - Copy the Firebase config
   - Update `frontend/src/firebase/config.ts` with your config

### 3. Run the Application

**Terminal 1 - Backend**:

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend**:

```bash
cd frontend
npm start
```

### 4. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Detailed Setup Instructions

### Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- Firebase account

### Backend Setup

1. **Navigate to backend directory**:

   ```bash
   cd backend
   ```

2. **Create virtual environment**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Firebase Configuration** (Choose one method):

   **Method A: Service Account File**

   - Download service account JSON from Firebase Console
   - Save as `backend/firebase-service-account.json`

   **Method B: Environment Variables**

   - Copy `backend/env.example` to `backend/.env`
   - Fill in your Firebase project details

5. **Run the backend server**:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. **Navigate to frontend directory**:

   ```bash
   cd frontend
   ```

2. **Install dependencies**:

   ```bash
   npm install
   ```

3. **Firebase Configuration**:

   - Update `frontend/src/firebase/config.ts` with your Firebase config
   - Get config from Firebase Console > Project Settings > General > Your apps

4. **Start the development server**:
   ```bash
   npm start
   ```

## API Endpoints

- `GET /students` - Get all students with optional filtering
- `GET /students/{student_id}` - Get individual student details
- `POST /students` - Create new student
- `PUT /students/{student_id}` - Update student information
- `POST /students/{student_id}/communications` - Log communication
- `GET /students/{student_id}/communications` - Get communication history

## Student Data Model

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
}

interface Communication {
  id: string;
  type: "email" | "call" | "meeting" | "note";
  content: string;
  timestamp: Date;
  teamMember: string;
}
```

## Sample Data

To populate the database with sample data for testing:

```bash
# Make sure the backend server is running first
cd backend
uvicorn app.main:app --reload

# In another terminal, run the sample data script
python add_sample_students_fixed.py
```

This script will add:

- 8 diverse sample students with realistic data
- Sample interactions, communications, and notes
- Proper timestamps and last_active dates

## Development

The application runs on:

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Features Implemented

✅ **Student Directory View**

- Table view with all students
- Search by name or email
- Filter by application status and country
- Sort by last active date

✅ **Individual Student Profiles**

- Detailed student information
- Application status tracking
- Communication history
- Add new communications

✅ **Communication Management**

- Log emails, calls, meetings, and notes
- Track team member interactions
- Timestamp all communications

✅ **Modern UI**

- Responsive design with Tailwind CSS
- Clean, professional interface
- Intuitive navigation

## Next Steps for Production

1. **Authentication**: Implement Firebase Auth for team member login
2. **Email Integration**: Connect with Customer.io for automated emails
3. **Data Validation**: Add comprehensive input validation
4. **Error Handling**: Implement proper error boundaries
5. **Testing**: Add unit and integration tests
6. **Deployment**: Set up production deployment pipeline
