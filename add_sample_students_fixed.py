#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from datetime import datetime, timedelta
import random
from backend.firebase_config import db

def add_sample_students():
    
    sample_students = [
        {
            "name": "Alex Johnson",
            "email": "alex.johnson@email.com",
            "phone": "+1-555-0123",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Shortlisting",
            "tags": ["high-priority", "engineering", "international"],
            "gpa": 3.8,
            "school_year": "Senior",
            "preferred_majors": ["Computer Science", "Software Engineering", "Data Science"],
            "preferred_states": ["California", "Washington", "Massachusetts"],
            "class_size_preference": "Medium",
            "tuition_budget": 50000,
            "act_score": 32,
            "sat_score": 1450,
            "sat_english": 720,
            "sat_math": 730,
        },
        {
            "name": "Sarah Chen",
            "email": "sarah.chen@email.com",
            "phone": "+1-555-0124",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Applying",
            "tags": ["medicine", "pre-med", "volunteer"],
            "gpa": 3.9,
            "school_year": "Senior",
            "preferred_majors": ["Biology", "Pre-Med", "Biochemistry"],
            "preferred_states": ["New York", "Massachusetts", "Pennsylvania"],
            "class_size_preference": "Small",
            "tuition_budget": 60000,
            "act_score": 34,
            "sat_score": 1520,
            "sat_english": 760,
            "sat_math": 760,
        },
        {
            "name": "Michael Rodriguez",
            "email": "michael.rodriguez@email.com",
            "phone": "+1-555-0125",
            "country": "United States",
            "grade": "11th Grade",
            "status": "Exploring",
            "tags": ["business", "leadership", "entrepreneur"],
            "gpa": 3.6,
            "school_year": "Junior",
            "preferred_majors": ["Business Administration", "Entrepreneurship", "Economics"],
            "preferred_states": ["Texas", "California", "Florida"],
            "class_size_preference": "Large",
            "tuition_budget": 40000,
            "act_score": 28,
            "sat_score": 1320,
            "sat_english": 650,
            "sat_math": 670,
        },
        {
            "name": "Emma Thompson",
            "email": "emma.thompson@email.com",
            "phone": "+1-555-0126",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Submitted",
            "tags": ["arts", "creative", "scholarship"],
            "gpa": 3.7,
            "school_year": "Senior",
            "preferred_majors": ["Fine Arts", "Graphic Design", "Art History"],
            "preferred_states": ["New York", "California", "Rhode Island"],
            "class_size_preference": "Small",
            "tuition_budget": 45000,
            "act_score": 29,
            "sat_score": 1380,
            "sat_english": 720,
            "sat_math": 660,
        },
        {
            "name": "David Kim",
            "email": "david.kim@email.com",
            "phone": "+1-555-0127",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Shortlisting",
            "tags": ["engineering", "robotics", "research"],
            "gpa": 3.9,
            "school_year": "Senior",
            "preferred_majors": ["Mechanical Engineering", "Robotics", "Computer Engineering"],
            "preferred_states": ["Massachusetts", "California", "Georgia"],
            "class_size_preference": "Medium",
            "tuition_budget": 55000,
            "act_score": 33,
            "sat_score": 1480,
            "sat_english": 720,
            "sat_math": 760,
        },
        {
            "name": "Lisa Wang",
            "email": "lisa.wang@email.com",
            "phone": "+1-555-0128",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Applying",
            "tags": ["computer-science", "AI", "research"],
            "gpa": 4.0,
            "school_year": "Senior",
            "preferred_majors": ["Computer Science", "Artificial Intelligence", "Machine Learning"],
            "preferred_states": ["California", "Massachusetts", "Washington"],
            "class_size_preference": "Large",
            "tuition_budget": 60000,
            "act_score": 35,
            "sat_score": 1560,
            "sat_english": 760,
            "sat_math": 800,
        },
        {
            "name": "James Wilson",
            "email": "james.wilson@email.com",
            "phone": "+1-555-0129",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Exploring",
            "tags": ["sports", "athletics", "leadership"],
            "gpa": 3.5,
            "school_year": "Senior",
            "preferred_majors": ["Sports Management", "Business", "Kinesiology"],
            "preferred_states": ["Florida", "California", "Texas"],
            "class_size_preference": "Large",
            "tuition_budget": 35000,
            "act_score": 26,
            "sat_score": 1250,
            "sat_english": 620,
            "sat_math": 630,
        },
        {
            "name": "Maria Garcia",
            "email": "maria.garcia@email.com",
            "phone": "+1-555-0130",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Shortlisting",
            "tags": ["languages", "international", "diplomacy"],
            "gpa": 3.8,
            "school_year": "Senior",
            "preferred_majors": ["International Relations", "Political Science", "Languages"],
            "preferred_states": ["Washington DC", "New York", "Massachusetts"],
            "class_size_preference": "Small",
            "tuition_budget": 50000,
            "act_score": 31,
            "sat_score": 1420,
            "sat_english": 740,
            "sat_math": 680,
        },
        {
            "name": "Robert Taylor",
            "email": "robert.taylor@email.com",
            "phone": "+1-555-0131",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Exploring",
            "tags": ["music", "performing-arts", "scholarship"],
            "gpa": 3.4,
            "school_year": "Senior",
            "preferred_majors": ["Music Performance", "Music Education", "Theater"],
            "preferred_states": ["New York", "California", "Illinois"],
            "class_size_preference": "Small",
            "tuition_budget": 40000,
            "act_score": 27,
            "sat_score": 1280,
            "sat_english": 650,
            "sat_math": 630,
        },
        {
            "name": "Jennifer Lee",
            "email": "jennifer.lee@email.com",
            "phone": "+1-555-0132",
            "country": "United States",
            "grade": "11th Grade",
            "status": "Exploring",
            "tags": ["environmental", "research", "volunteer"],
            "gpa": 3.7,
            "school_year": "Junior",
            "preferred_majors": ["Environmental Science", "Biology", "Sustainability"],
            "preferred_states": ["Oregon", "Washington", "California"],
            "class_size_preference": "Medium",
            "tuition_budget": 35000,
            "act_score": 29,
            "sat_score": 1350,
            "sat_english": 680,
            "sat_math": 670,
        },
        {
            "name": "Ryan Murphy",
            "email": "ryan.murphy@email.com",
            "phone": "+1-555-0133",
            "country": "United States",
            "grade": "12th Grade",
            "status": "Exploring",
            "tags": ["undecided", "exploring", "low-engagement"],
            "gpa": 3.2,
            "school_year": "Senior",
            "preferred_majors": ["Undecided", "General Studies", "Liberal Arts"],
            "preferred_states": ["Any", "Local", "Affordable"],
            "class_size_preference": "Any",
            "tuition_budget": 25000,
            "act_score": 22,
            "sat_score": 1100,
            "sat_english": 550,
            "sat_math": 550,
        }
    ]
    
    successful_adds = 0
    failed_adds = 0
    
    for i, student in enumerate(sample_students, 1):
        try:
            student['created_at'] = datetime.now()
            student['updated_at'] = datetime.now()
            
            # Make James Wilson, Maria Garcia, Robert Taylor, and Jennifer Lee appear as not active
            # Ryan Murphy will be active but with low intent (few interactions)
            if student['name'] in ['James Wilson', 'Maria Garcia', 'Robert Taylor', 'Jennifer Lee']:
                # Set last active to 60+ days ago for inactive students
                days_ago = random.randint(60, 90)
                last_active_date = datetime.now() - timedelta(days=days_ago)
                hours = random.randint(8, 22)
                minutes = random.randint(0, 59)
                seconds = random.randint(0, 59)
                last_active_date = last_active_date.replace(hour=hours, minute=minutes, second=seconds)
                student['last_active'] = last_active_date
            else:
                # Normal active students
                days_ago = random.randint(1, 30)
                last_active_date = datetime.now() - timedelta(days=days_ago)
                hours = random.randint(8, 22)
                minutes = random.randint(0, 59)
                seconds = random.randint(0, 59)
                last_active_date = last_active_date.replace(hour=hours, minute=minutes, second=seconds)
                student['last_active'] = last_active_date
            
            # Set initial intent (will be updated after interactions are added)
            student['intent'] = 'medium'
            
            doc_ref = db.collection('students').add(student)
            student_id = doc_ref[1].id
            
            successful_adds += 1
            
        except Exception as e:
            failed_adds += 1

def add_sample_interactions():
    try:
        students_ref = db.collection('students')
        students_docs = students_ref.stream()
        
        students = []
        for doc in students_docs:
            student_data = doc.to_dict()
            student_data['id'] = doc.id
            students.append(student_data)
        interaction_templates = {
            "Alex Johnson": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.1", "device": "desktop"}},
                {"type": "ai_question", "message": "Asked about computer science program requirements", "meta": {"question_category": "academics", "response_time": "2 minutes"}},
                {"type": "document_submit", "message": "Submitted transcript", "meta": {"document_type": "transcript", "file_size": "2.3MB"}},
                {"type": "page_view", "message": "Viewed CS program details", "meta": {"page": "/programs/cs", "duration": "5 minutes"}},
                {"type": "form_submit", "message": "Completed interest form for robotics programs", "meta": {"form_type": "interest", "completion_time": "8 minutes"}},
                {"type": "form_submit", "message": "Started application for Stanford University", "meta": {"college": "Stanford University", "program": "Computer Science"}},
                {"type": "form_submit", "message": "Applied for merit scholarship", "meta": {"scholarship_type": "merit", "amount": "$5000"}},
                {"type": "form_submit", "message": "Scheduled interview with admissions counselor", "meta": {"interview_type": "admissions", "date": "2024-02-15"}}
            ],
            "Sarah Chen": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.2", "device": "mobile"}},
                {"type": "ai_question", "message": "Asked about pre-med requirements and MCAT preparation", "meta": {"question_category": "academics", "response_time": "3 minutes"}},
                {"type": "document_submit", "message": "Uploaded volunteer certificates", "meta": {"document_type": "certificates", "file_size": "1.2MB"}},
                {"type": "page_view", "message": "Viewed medical school preparation resources", "meta": {"page": "/resources/pre-med", "duration": "7 minutes"}},
                {"type": "form_submit", "message": "Completed scholarship application", "meta": {"form_type": "scholarship", "completion_time": "15 minutes"}},
                {"type": "form_submit", "message": "Scheduled MCAT exam", "meta": {"test_type": "MCAT", "date": "2024-03-15"}},
                {"type": "form_submit", "message": "Requested recommendation from biology professor", "meta": {"professor": "Dr. Smith", "subject": "Biology"}},
                {"type": "form_submit", "message": "Scheduled meeting with pre-med advisor", "meta": {"advisor": "Dr. Johnson", "date": "2024-01-20"}}
            ],
            "Michael Rodriguez": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.3", "device": "tablet"}},
                {"type": "ai_question", "message": "Asked about entrepreneurship programs and startup resources", "meta": {"question_category": "programs", "response_time": "4 minutes"}},
                {"type": "document_submit", "message": "Submitted business plan", "meta": {"document_type": "business_plan", "file_size": "3.1MB"}},
                {"type": "page_view", "message": "Viewed business school rankings", "meta": {"page": "/rankings/business", "duration": "4 minutes"}},
                {"type": "form_submit", "message": "Registered for entrepreneurship webinar", "meta": {"form_type": "event_registration", "completion_time": "2 minutes"}},
                {"type": "form_submit", "message": "Completed meeting with business mentor", "meta": {"mentor": "John Smith", "duration": "45 minutes"}},
                {"type": "document_submit", "message": "Uploaded startup pitch deck", "meta": {"document_type": "pitch_deck", "file_size": "5.2MB"}},
                {"type": "form_submit", "message": "Applied for entrepreneurship scholarship", "meta": {"scholarship_type": "entrepreneurship", "amount": "$10000"}}
            ],
            "Emma Thompson": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.4", "device": "desktop"}},
                {"type": "ai_question", "message": "Asked about portfolio requirements for art schools", "meta": {"question_category": "application", "response_time": "5 minutes"}},
                {"type": "document_submit", "message": "Uploaded art portfolio", "meta": {"document_type": "portfolio", "file_size": "15.2MB"}},
                {"type": "page_view", "message": "Viewed art school application deadlines", "meta": {"page": "/deadlines/arts", "duration": "6 minutes"}},
                {"type": "form_submit", "message": "Submitted scholarship application", "meta": {"form_type": "scholarship", "completion_time": "12 minutes"}},
                {"type": "document_submit", "message": "Uploaded digital art portfolio", "meta": {"portfolio_type": "digital_art", "pieces": "15"}},
                {"type": "form_submit", "message": "Scheduled portfolio review with RISD", "meta": {"school": "RISD", "date": "2024-02-10"}},
                {"type": "form_submit", "message": "Received recommendation from art teacher", "meta": {"teacher": "Ms. Davis", "subject": "Fine Arts"}}
            ],
            "David Kim": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.5", "device": "desktop"}},
                {"type": "ai_question", "message": "Asked about robotics engineering programs", "meta": {"question_category": "programs", "response_time": "3 minutes"}},
                {"type": "document_submit", "message": "Submitted competition certificates", "meta": {"document_type": "certificates", "file_size": "2.8MB"}},
                {"type": "page_view", "message": "Viewed engineering program requirements", "meta": {"page": "/programs/engineering", "duration": "8 minutes"}},
                {"type": "form_submit", "message": "Completed research interest form", "meta": {"form_type": "research", "completion_time": "6 minutes"}},
                {"type": "form_submit", "message": "Completed SAT Subject Test in Math", "meta": {"test_type": "SAT Math", "score": "800"}},
                {"type": "form_submit", "message": "Completed interview with MIT robotics professor", "meta": {"professor": "Dr. Wilson", "duration": "30 minutes"}},
                {"type": "form_submit", "message": "Submitted application to MIT", "meta": {"college": "MIT", "program": "Mechanical Engineering"}}
            ],
            "Lisa Wang": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.6", "device": "desktop"}},
                {"type": "ai_question", "message": "Asked about AI research opportunities", "meta": {"question_category": "research", "response_time": "4 minutes"}},
                {"type": "document_submit", "message": "Uploaded research papers", "meta": {"document_type": "research", "file_size": "4.5MB"}},
                {"type": "page_view", "message": "Viewed AI program details", "meta": {"page": "/programs/ai", "duration": "10 minutes"}},
                {"type": "form_submit", "message": "Applied for research internship", "meta": {"form_type": "internship", "completion_time": "20 minutes"}},
                {"type": "form_submit", "message": "Received acceptance from Stanford AI program", "meta": {"college": "Stanford", "program": "AI Research"}},
                {"type": "form_submit", "message": "Paid enrollment deposit", "meta": {"amount": "$500", "college": "Stanford"}},
                {"type": "form_submit", "message": "Registered for orientation", "meta": {"date": "2024-08-15", "college": "Stanford"}}
            ],
            "James Wilson": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.7", "device": "mobile"}},
                {"type": "ai_question", "message": "Asked about sports management programs", "meta": {"question_category": "programs", "response_time": "2 minutes"}},
                {"type": "document_submit", "message": "Submitted athletic achievements", "meta": {"document_type": "achievements", "file_size": "1.5MB"}},
                {"type": "page_view", "message": "Viewed sports scholarship opportunities", "meta": {"page": "/scholarships/sports", "duration": "5 minutes"}},
                {"type": "form_submit", "message": "Completed athletic recruitment form", "meta": {"form_type": "recruitment", "completion_time": "8 minutes"}},
                {"type": "form_submit", "message": "Called athletic coach at University of Florida", "meta": {"coach": "Coach Johnson", "sport": "Football"}},
                {"type": "form_submit", "message": "Sent highlight video to recruiters", "meta": {"recipients": "5", "video_size": "25MB"}},
                {"type": "form_submit", "message": "Scheduled campus visit", "meta": {"college": "University of Florida", "date": "2024-02-20"}}
            ],
            "Maria Garcia": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.8", "device": "desktop"}},
                {"type": "ai_question", "message": "Asked about international relations programs", "meta": {"question_category": "programs", "response_time": "3 minutes"}},
                {"type": "document_submit", "message": "Uploaded language proficiency certificates", "meta": {"document_type": "certificates", "file_size": "1.8MB"}},
                {"type": "page_view", "message": "Viewed international student resources", "meta": {"page": "/resources/international", "duration": "6 minutes"}},
                {"type": "form_submit", "message": "Completed cultural exchange application", "meta": {"form_type": "exchange", "completion_time": "10 minutes"}},
                {"type": "form_submit", "message": "Received visa approval notification", "meta": {"visa_type": "F-1", "country": "USA"}},
                {"type": "form_submit", "message": "Received call from Georgetown admissions", "meta": {"college": "Georgetown", "duration": "15 minutes"}},
                {"type": "page_view", "message": "Researched international student programs", "meta": {"programs": "5", "countries": "3"}}
            ],
            "Robert Taylor": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.9", "device": "mobile"}},
                {"type": "ai_question", "message": "Asked about music program requirements", "meta": {"question_category": "programs", "response_time": "4 minutes"}}
            ],
            "Jennifer Lee": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.10", "device": "tablet"}},
                {"type": "ai_question", "message": "Asked about environmental science programs", "meta": {"question_category": "programs", "response_time": "3 minutes"}}
            ],
            "Ryan Murphy": [
                {"type": "login", "message": "Logged into the platform", "meta": {"ip_address": "192.168.1.11", "device": "mobile"}},
                {"type": "ai_question", "message": "Asked about general college options", "meta": {"question_category": "general", "response_time": "2 minutes"}}
            ]
        }
        
        for student in students:
            student_name = student['name']
            student_id = student['id']
            
            if student_name in interaction_templates:
                interactions = interaction_templates[student_name]
                
                # Make James Wilson, Maria Garcia, Robert Taylor, Jennifer Lee, and Ryan Murphy have very few interactions for demo
                if student_name in ["James Wilson", "Maria Garcia", "Robert Taylor", "Jennifer Lee", "Ryan Murphy"]:
                    interactions = interactions[:2]  # Only keep first 2 interactions
                
                most_recent_timestamp = None
                
                for i, interaction_template in enumerate(interactions):
                    try:
                        hours_ago = random.randint(1, 72)
                        minutes_ago = random.randint(0, 59)
                        interaction_timestamp = datetime.now() - timedelta(hours=hours_ago, minutes=minutes_ago)
                        
                        if most_recent_timestamp is None or interaction_timestamp > most_recent_timestamp:
                            most_recent_timestamp = interaction_timestamp
                        
                        interaction = {
                            "student_id": student_id,
                            "type": interaction_template["type"],
                            "message": interaction_template["message"],
                            "meta": interaction_template["meta"],
                            "timestamp": interaction_timestamp,
                            "created_at": interaction_timestamp
                        }
                        
                        db.collection('students').document(student_id).collection('interactions').add(interaction)
                    except Exception as e:
                        pass
                
                # Calculate intent based on number of interactions (matching frontend logic)
                if len(interactions) >= 5:
                    intent = "high"
                elif len(interactions) <= 2:
                    intent = "low"
                else:
                    intent = "medium"
                
                try:
                    # Always update intent for all students
                    if student_name in ["James Wilson", "Maria Garcia", "Robert Taylor", "Jennifer Lee"]:
                        # For inactive students, don't update last_active with recent timestamp
                        if most_recent_timestamp:
                            # Keep the old last_active date, only update intent
                            db.collection('students').document(student_id).update({
                                'intent': intent
                            })
                        else:
                            # No recent interactions, just update intent
                            db.collection('students').document(student_id).update({
                                'intent': intent
                            })
                    elif student_name == "Ryan Murphy":
                        # Ryan Murphy is active but has low intent (few interactions)
                        if most_recent_timestamp:
                            db.collection('students').document(student_id).update({
                                'last_active': most_recent_timestamp,
                                'intent': intent
                            })
                        else:
                            # No interactions, just update intent
                            db.collection('students').document(student_id).update({
                                'intent': intent
                            })
                    else:
                        # For other active students, update both last_active and intent
                        if most_recent_timestamp:
                            db.collection('students').document(student_id).update({
                                'last_active': most_recent_timestamp,
                                'intent': intent
                            })
                        else:
                            # No interactions, just update intent
                            db.collection('students').document(student_id).update({
                                'intent': intent
                            })
                except Exception as e:
                    pass
                    
    except Exception as e:
        pass

def add_sample_communications():
    try:
        students_ref = db.collection('students')
        students_docs = students_ref.stream()
        
        students = []
        for doc in students_docs:
            student_data = doc.to_dict()
            student_data['id'] = doc.id
            students.append(student_data)
        communication_templates = {
            "Alex Johnson": [
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Alex, welcome to our platform! We're excited to help you with your computer science applications."},
                {"channel": "email", "direction": "inbound", "subject": "Question about CS requirements", "body": "Hi, I have a question about the computer science program requirements. Can you help?"},
                {"channel": "call", "direction": "outbound", "subject": "Follow-up call", "body": "Called to discuss CS program options and application timeline."},
                {"channel": "email", "direction": "outbound", "subject": "CS Program Resources", "body": "Here are some additional resources for computer science programs that might interest you."}
            ],
            "Sarah Chen": [  # Pre-med student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Sarah, welcome to our platform! We're excited to help you with your pre-med applications."},
                {"channel": "email", "direction": "inbound", "subject": "Pre-med requirements question", "body": "Hi, I need help understanding the pre-med requirements for different schools."},
                {"channel": "call", "direction": "outbound", "subject": "Pre-med consultation", "body": "Called to discuss pre-med program options and MCAT preparation timeline."},
                {"channel": "email", "direction": "outbound", "subject": "Medical School Resources", "body": "Here are some resources for medical school preparation and volunteer opportunities."}
            ],
            "Michael Rodriguez": [  # Business student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Michael, welcome to our platform! We're excited to help you with your business school applications."},
                {"channel": "email", "direction": "inbound", "subject": "Entrepreneurship programs", "body": "Hi, I'm interested in entrepreneurship programs. What options do you recommend?"},
                {"channel": "call", "direction": "outbound", "subject": "Business school consultation", "body": "Called to discuss business school options and entrepreneurship opportunities."},
                {"channel": "email", "direction": "outbound", "subject": "Startup Resources", "body": "Here are some resources for young entrepreneurs and business school preparation."}
            ],
            "Emma Thompson": [  # Arts student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Emma, welcome to our platform! We're excited to help you with your art school applications."},
                {"channel": "email", "direction": "inbound", "subject": "Portfolio requirements", "body": "Hi, I need help understanding portfolio requirements for art schools."},
                {"channel": "call", "direction": "outbound", "subject": "Art school consultation", "body": "Called to discuss art school options and portfolio development."},
                {"channel": "email", "direction": "outbound", "subject": "Art School Resources", "body": "Here are some resources for art school applications and portfolio development."}
            ],
            "David Kim": [  # Engineering student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi David, welcome to our platform! We're excited to help you with your engineering applications."},
                {"channel": "email", "direction": "inbound", "subject": "Robotics programs", "body": "Hi, I'm interested in robotics engineering programs. What are my options?"},
                {"channel": "call", "direction": "outbound", "subject": "Engineering consultation", "body": "Called to discuss engineering program options and robotics opportunities."},
                {"channel": "email", "direction": "outbound", "subject": "Engineering Resources", "body": "Here are some resources for engineering programs and robotics competitions."}
            ],
            "Lisa Wang": [  # AI student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Lisa, welcome to our platform! We're excited to help you with your AI/CS applications."},
                {"channel": "email", "direction": "inbound", "subject": "AI research opportunities", "body": "Hi, I'm interested in AI research opportunities. Can you help me find programs?"},
                {"channel": "call", "direction": "outbound", "subject": "AI program consultation", "body": "Called to discuss AI program options and research opportunities."},
                {"channel": "email", "direction": "outbound", "subject": "AI Research Resources", "body": "Here are some resources for AI programs and research opportunities."}
            ],
            "James Wilson": [  # Sports student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi James, welcome to our platform! We're excited to help you with your sports management applications."},
                {"channel": "email", "direction": "inbound", "subject": "Sports scholarships", "body": "Hi, I'm interested in sports management programs and athletic scholarships."},
                {"channel": "call", "direction": "outbound", "subject": "Sports program consultation", "body": "Called to discuss sports management programs and athletic opportunities."},
                {"channel": "email", "direction": "outbound", "subject": "Sports Resources", "body": "Here are some resources for sports management programs and athletic scholarships."}
            ],
            "Maria Garcia": [  # International student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Maria, welcome to our platform! We're excited to help you with your international relations applications."},
                {"channel": "email", "direction": "inbound", "subject": "International programs", "body": "Hi, I'm interested in international relations programs. What options do you recommend?"},
                {"channel": "call", "direction": "outbound", "subject": "International consultation", "body": "Called to discuss international relations programs and cultural exchange opportunities."},
                {"channel": "email", "direction": "outbound", "subject": "International Resources", "body": "Here are some resources for international relations programs and cultural exchange opportunities."}
            ],
            "Ryan Murphy": [  # Low intent student
                {"channel": "email", "direction": "outbound", "subject": "Welcome to Undergraduation!", "body": "Hi Ryan, welcome to our platform! We're here to help you explore your college options."},
                {"channel": "email", "direction": "inbound", "subject": "General college help", "body": "Hi, I'm not sure what I want to study. Can you help me figure out my options?"}
            ]
        }
        
        for student in students:
            student_name = student['name']
            student_id = student['id']
            
            # Skip communications for Robert Taylor and Jennifer Lee to show "Not Contacted in 7 Days"
            if student_name in ["Robert Taylor", "Jennifer Lee"]:
                print(f"⏭️  Skipping communications for {student_name} (will show as Not Contacted)")
                continue
            
            if student_name in communication_templates:
                communications = communication_templates[student_name]
                print(f"Adding {len(communications)} communications for: {student_name}")
                
                most_recent_outbound = None
                
                for i, comm_template in enumerate(communications):
                    try:
                        # Create communication with realistic timestamps
                        days_ago = random.randint(1, 7)  # Within last week
                        hours_ago = random.randint(0, 23)
                        comm_timestamp = datetime.now() - timedelta(days=days_ago, hours=hours_ago)
                        
                        communication = {
                            "student_id": student_id,
                            "channel": comm_template["channel"],
                            "direction": comm_template["direction"],
                            "subject": comm_template["subject"],
                            "body": comm_template["body"],
                            "timestamp": comm_timestamp,
                            "created_at": comm_timestamp
                        }
                        
                        db.collection('students').document(student_id).collection('communications').add(communication)
                        print(f"✅ Added communication: {communication['channel']} - {communication['direction']}")
                        
                        # Track most recent outbound communication
                        if comm_template["direction"] == "outbound":
                            if most_recent_outbound is None or comm_timestamp > most_recent_outbound:
                                most_recent_outbound = comm_timestamp
                                
                    except Exception as e:
                        print(f"❌ Failed to add communication: {comm_template['channel']} - {str(e)}")
                
                # Update student with last_outbound_at timestamp
                if most_recent_outbound:
                    try:
                        db.collection('students').document(student_id).update({
                            'last_outbound_at': most_recent_outbound
                        })
                        print(f"✅ Updated {student_name} with last_outbound_at: {most_recent_outbound}")
                    except Exception as e:
                        print(f"❌ Failed to update last_outbound_at for {student_name}: {str(e)}")
                    
    except Exception as e:
        print(f"❌ Error getting students: {str(e)}")


def add_sample_colleges():
    """Add sample college lists for all students"""
    print("\n🏫 Adding sample college lists...")
    
    try:
        # Get all students
        students_ref = db.collection('students')
        students_docs = students_ref.stream()
        
        students = []
        for doc in students_docs:
            student_data = doc.to_dict()
            student_data['id'] = doc.id
            students.append(student_data)
        
        # College data for different student profiles
        college_lists = {
            "Alex Johnson": [  # CS/Engineering focus
                {"name": "Stanford University", "location": "Stanford, CA", "status": "shortlisting", "application_deadline": datetime(2024, 1, 1)},
                {"name": "MIT", "location": "Cambridge, MA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "UC Berkeley", "location": "Berkeley, CA", "status": "applying", "application_deadline": datetime(2024, 11, 30)},
                {"name": "University of Washington", "location": "Seattle, WA", "status": "interested", "application_deadline": datetime(2024, 1, 15)}
            ],
            "Sarah Chen": [  # Pre-med focus
                {"name": "Harvard University", "location": "Cambridge, MA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "Johns Hopkins University", "location": "Baltimore, MD", "status": "applying", "application_deadline": datetime(2024, 1, 2)},
                {"name": "Duke University", "location": "Durham, NC", "status": "shortlisting", "application_deadline": datetime(2024, 1, 2)},
                {"name": "University of Pennsylvania", "location": "Philadelphia, PA", "status": "interested", "application_deadline": datetime(2024, 1, 5)}
            ],
            "Michael Rodriguez": [  # Business focus
                {"name": "University of Texas at Austin", "location": "Austin, TX", "status": "applying", "application_deadline": datetime(2024, 12, 1)},
                {"name": "University of Southern California", "location": "Los Angeles, CA", "status": "shortlisting", "application_deadline": datetime(2024, 1, 15)},
                {"name": "University of Miami", "location": "Miami, FL", "status": "interested", "application_deadline": datetime(2024, 2, 1)},
                {"name": "Arizona State University", "location": "Tempe, AZ", "status": "interested", "application_deadline": datetime(2024, 2, 1)}
            ],
            "Emma Thompson": [  # Arts focus
                {"name": "Rhode Island School of Design", "location": "Providence, RI", "status": "applying", "application_deadline": datetime(2024, 2, 1)},
                {"name": "Parsons School of Design", "location": "New York, NY", "status": "applying", "application_deadline": datetime(2024, 1, 15)},
                {"name": "Art Center College of Design", "location": "Pasadena, CA", "status": "shortlisting", "application_deadline": datetime(2024, 2, 1)},
                {"name": "Savannah College of Art and Design", "location": "Savannah, GA", "status": "interested", "application_deadline": datetime(2024, 3, 1)}
            ],
            "David Kim": [  # Engineering focus
                {"name": "MIT", "location": "Cambridge, MA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "Carnegie Mellon University", "location": "Pittsburgh, PA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "Georgia Institute of Technology", "location": "Atlanta, GA", "status": "shortlisting", "application_deadline": datetime(2024, 1, 1)},
                {"name": "University of California, San Diego", "location": "San Diego, CA", "status": "interested", "application_deadline": datetime(2024, 11, 30)}
            ],
            "Lisa Wang": [  # AI/CS focus
                {"name": "Stanford University", "location": "Stanford, CA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "MIT", "location": "Cambridge, MA", "status": "applying", "application_deadline": datetime(2024, 1, 1)},
                {"name": "University of Washington", "location": "Seattle, WA", "status": "shortlisting", "application_deadline": datetime(2024, 1, 15)},
                {"name": "University of California, Berkeley", "location": "Berkeley, CA", "status": "interested", "application_deadline": datetime(2024, 11, 30)}
            ],
            "James Wilson": [  # Sports/Business focus
                {"name": "University of Florida", "location": "Gainesville, FL", "status": "applying", "application_deadline": datetime(2024, 11, 1)},
                {"name": "University of Southern California", "location": "Los Angeles, CA", "status": "shortlisting", "application_deadline": datetime(2024, 1, 15)},
                {"name": "University of Texas at Austin", "location": "Austin, TX", "status": "interested", "application_deadline": datetime(2024, 12, 1)},
                {"name": "Arizona State University", "location": "Tempe, AZ", "status": "interested", "application_deadline": datetime(2024, 2, 1)}
            ],
            "Maria Garcia": [  # International Relations focus
                {"name": "Georgetown University", "location": "Washington, DC", "status": "applying", "application_deadline": datetime(2024, 1, 10)},
                {"name": "American University", "location": "Washington, DC", "status": "shortlisting", "application_deadline": datetime(2024, 1, 15)},
                {"name": "Tufts University", "location": "Medford, MA", "status": "interested", "application_deadline": datetime(2024, 1, 1)},
                {"name": "George Washington University", "location": "Washington, DC", "status": "interested", "application_deadline": datetime(2024, 1, 5)}
            ],
            "Robert Taylor": [  # Music focus
                {"name": "Juilliard School", "location": "New York, NY", "status": "interested", "application_deadline": datetime(2024, 12, 1)},
                {"name": "Berklee College of Music", "location": "Boston, MA", "status": "interested", "application_deadline": datetime(2024, 1, 15)},
                {"name": "Manhattan School of Music", "location": "New York, NY", "status": "interested", "application_deadline": datetime(2024, 12, 1)},
                {"name": "Curtis Institute of Music", "location": "Philadelphia, PA", "status": "interested", "application_deadline": datetime(2024, 12, 1)}
            ],
            "Jennifer Lee": [  # Environmental Science focus
                {"name": "University of California, Berkeley", "location": "Berkeley, CA", "status": "interested", "application_deadline": datetime(2024, 11, 30)},
                {"name": "University of Washington", "location": "Seattle, WA", "status": "interested", "application_deadline": datetime(2024, 1, 15)},
                {"name": "Oregon State University", "location": "Corvallis, OR", "status": "interested", "application_deadline": datetime(2024, 2, 1)},
                {"name": "University of Oregon", "location": "Eugene, OR", "status": "interested", "application_deadline": datetime(2024, 1, 15)}
            ],
            "Ryan Murphy": [  # Undecided student
                {"name": "Community College", "location": "Local", "status": "interested", "application_deadline": datetime(2024, 3, 1)},
                {"name": "State University", "location": "In-State", "status": "interested", "application_deadline": datetime(2024, 2, 15)},
                {"name": "Liberal Arts College", "location": "Regional", "status": "interested", "application_deadline": datetime(2024, 2, 1)},
                {"name": "Public University", "location": "Nearby State", "status": "interested", "application_deadline": datetime(2024, 3, 15)}
            ]
        }
        
        for student in students:
            student_name = student['name']
            student_id = student['id']
            
            if student_name in college_lists:
                colleges = college_lists[student_name]
                print(f"Adding {len(colleges)} colleges for: {student_name}")
                
                for college in colleges:
                    try:
                        college['student_id'] = student_id
                        college['created_at'] = datetime.now()
                        college['updated_at'] = datetime.now()
                        db.collection('students').document(student_id).collection('colleges').add(college)
                        print(f"✅ Added college: {college['name']} ({college['status']})")
                    except Exception as e:
                        print(f"❌ Failed to add college {college['name']}: {str(e)}")
                    
    except Exception as e:
        print(f"❌ Error getting students: {str(e)}")

if __name__ == "__main__":
    print("🎓 Undergraduation CRM - Sample Data Generator (Fixed Version)")
    print("=" * 60)
    
    # Add students
    add_sample_students()
    
    # Add sample data for all students
    add_sample_colleges()
    add_sample_interactions()
    add_sample_communications()
    
    print("\n🎉 Sample data generation complete!")
    print("Visit http://localhost:3000 to see your CRM with sample data")
