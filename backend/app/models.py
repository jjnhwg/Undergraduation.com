from pydantic import BaseModel, field_validator
from typing import Optional, List, Literal, Dict, Any, Union
from datetime import datetime

# Student Models
class Student(BaseModel):
    id: Optional[str] = None
    name: str
    email: str
    phone: Optional[str] = None
    country: Optional[str] = None
    grade: Optional[str] = None
    status: Literal["Exploring", "Shortlisting", "Applying", "Submitted"]
    last_active: Optional[datetime] = None
    last_outbound_at: Optional[datetime] = None
    tags: List[str] = []
    notes: Optional[str] = None
    
    # Academic Profile
    gpa: Optional[float] = None
    school_year: Optional[str] = None  # Freshman, Sophomore, Junior, Senior
    preferred_majors: List[str] = []
    preferred_states: List[str] = []
    class_size_preference: Optional[str] = None  # Small, Medium, Large
    tuition_budget: Optional[int] = None  # Annual budget in USD
    
    # Test Scores
    act_score: Optional[int] = None
    sat_score: Optional[int] = None
    sat_english: Optional[int] = None
    sat_math: Optional[int] = None
    
    # AI Summary
    ai_summary: Optional[str] = None
    
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class StudentCreate(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    country: Optional[str] = None
    grade: Optional[str] = None
    status: Literal["Exploring", "Shortlisting", "Applying", "Submitted"]
    tags: List[str] = []
    notes: Optional[str] = None
    
    # Academic Profile
    gpa: Optional[float] = None
    school_year: Optional[str] = None
    preferred_majors: List[str] = []
    preferred_states: List[str] = []
    class_size_preference: Optional[str] = None
    tuition_budget: Optional[int] = None
    
    # Test Scores
    act_score: Optional[int] = None
    sat_score: Optional[int] = None
    sat_english: Optional[int] = None
    sat_math: Optional[int] = None
    
    # AI Summary
    ai_summary: Optional[str] = None

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    country: Optional[str] = None
    grade: Optional[str] = None
    status: Optional[Literal["Exploring", "Shortlisting", "Applying", "Submitted"]] = None
    tags: Optional[List[str]] = None
    notes: Optional[str] = None
    
    # Academic Profile
    gpa: Optional[float] = None
    school_year: Optional[str] = None
    preferred_majors: Optional[List[str]] = None
    preferred_states: Optional[List[str]] = None
    class_size_preference: Optional[str] = None
    tuition_budget: Optional[int] = None
    
    # Test Scores
    act_score: Optional[int] = None
    sat_score: Optional[int] = None
    sat_english: Optional[int] = None
    sat_math: Optional[int] = None
    
    # AI Summary
    ai_summary: Optional[str] = None

# Interaction Models
class Interaction(BaseModel):
    id: Optional[str] = None
    student_id: str
    type: Literal["login", "ai_question", "document_submit", "page_view", "form_submit"]
    timestamp: datetime
    message: Optional[str] = None
    meta: Dict[str, Any] = {}
    created_at: Optional[datetime] = None

class InteractionCreate(BaseModel):
    student_id: str
    type: Literal["login", "ai_question", "document_submit", "page_view", "form_submit"]
    message: Optional[str] = None
    meta: Dict[str, Any] = {}

# Communication Models
class Communication(BaseModel):
    id: Optional[str] = None
    student_id: str
    channel: Literal["email", "sms", "call", "meeting", "chat"]
    direction: Literal["inbound", "outbound"]
    timestamp: Optional[datetime] = None
    subject: Optional[str] = None
    body: str
    created_at: Optional[datetime] = None

class CommunicationCreate(BaseModel):
    channel: Literal["email", "sms", "call", "meeting", "chat"]
    direction: Literal["inbound", "outbound"]
    subject: Optional[str] = None
    body: str

# Note Models
class Note(BaseModel):
    id: Optional[str] = None
    student_id: str
    author: str
    text: str
    timestamp: datetime
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class NoteCreate(BaseModel):
    author: str
    text: str

# User Models
class User(BaseModel):
    id: Optional[str] = None
    name: str
    email: str
    role: Literal["admin", "counselor", "readonly"]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class UserCreate(BaseModel):
    name: str
    email: str
    role: Literal["admin", "counselor", "readonly"]

# Task Models
class Task(BaseModel):
    id: Optional[str] = None
    student_id: str
    assignee_uid: str
    due_at: datetime
    status: Literal["pending", "in_progress", "completed", "cancelled"]
    title: str
    description: Optional[str] = None
    priority: Literal["low", "medium", "high", "urgent"] = "medium"
    category: Optional[str] = None  # e.g., "follow_up", "application", "communication"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    # Student information (populated by repository)
    student_name: Optional[str] = None
    student_email: Optional[str] = None

class TaskCreate(BaseModel):
    student_id: str
    assignee_uid: str
    due_at: Union[datetime, str]
    status: Literal["pending", "in_progress", "completed", "cancelled"] = "pending"
    title: str
    description: Optional[str] = None
    priority: Literal["low", "medium", "high", "urgent"] = "medium"
    category: Optional[str] = None
    
    @field_validator('due_at', mode='before')
    @classmethod
    def parse_due_at(cls, v):
        if isinstance(v, str):
            return datetime.fromisoformat(v.replace('Z', '+00:00'))
        return v

class TaskUpdate(BaseModel):
    status: Optional[Literal["pending", "in_progress", "completed", "cancelled"]] = None
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[Literal["low", "medium", "high", "urgent"]] = None
    category: Optional[str] = None
    due_at: Optional[Union[datetime, str]] = None
    
    @field_validator('due_at', mode='before')
    @classmethod
    def parse_due_at(cls, v):
        if isinstance(v, str):
            return datetime.fromisoformat(v.replace('Z', '+00:00'))
        return v

# Audit Models
class Audit(BaseModel):
    id: Optional[str] = None
    actor_uid: str
    action: str
    target: str
    timestamp: datetime
    diff: Dict[str, Any] = {}
    created_at: Optional[datetime] = None

class AuditCreate(BaseModel):
    actor_uid: str
    action: str
    target: str
    diff: Dict[str, Any] = {}

# College Models
class College(BaseModel):
    id: Optional[str] = None
    student_id: str
    name: str
    location: str
    status: Literal["interested", "shortlisting", "applying", "applied", "accepted", "rejected", "waitlisted"]
    application_deadline: Optional[datetime] = None
    notes: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

class CollegeCreate(BaseModel):
    student_id: str
    name: str
    location: str
    status: Literal["interested", "shortlisting", "applying", "applied", "accepted", "rejected", "waitlisted"]
    application_deadline: Optional[datetime] = None
    notes: Optional[str] = None

class CollegeUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    status: Optional[Literal["interested", "applied", "accepted", "rejected", "waitlisted"]] = None
    application_deadline: Optional[datetime] = None
    notes: Optional[str] = None