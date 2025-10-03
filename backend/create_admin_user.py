#!/usr/bin/env python3
"""
Script to create an admin user in Firebase Auth and Firestore
Usage: python create_admin_user.py
"""

import firebase_admin
from firebase_admin import auth, credentials, firestore
import getpass
import sys
from datetime import datetime

def initialize_firebase():
    """Initialize Firebase Admin SDK"""
    if not firebase_admin._apps:
        try:
            cred = credentials.Certificate('firebase-service-account.json')
            firebase_admin.initialize_app(cred)
        except FileNotFoundError:
            print("Error: firebase-service-account.json not found!")
            print("Please ensure the Firebase service account file is in the backend directory.")
            sys.exit(1)
    
    return firestore.client()

def create_admin_user():
    """Create an admin user in Firebase Auth and Firestore"""
    db = initialize_firebase()
    
    print("=== Create Admin User for Undergraduation CRM ===")
    print()
    
    # Get user details
    name = input("Enter admin name: ").strip()
    email = input("Enter admin email: ").strip()
    password = getpass.getpass("Enter admin password (min 6 characters): ")
    
    if len(password) < 6:
        print("Error: Password must be at least 6 characters long")
        return
    
    try:
        # Create user in Firebase Auth
        print("Creating user in Firebase Auth...")
        user_record = auth.create_user(
            email=email,
            password=password,
            display_name=name,
            email_verified=True
        )
        
        print(f"✅ Firebase Auth user created: {user_record.uid}")
        
        # Create user in Firestore
        print("Creating user in Firestore...")
        user_data = {
            'name': name,
            'email': email,
            'role': 'admin',
            'created_at': datetime.now(),
            'updated_at': datetime.now()
        }
        
        # Add to users collection
        doc_ref = db.collection('users').add(user_data)
        user_id = doc_ref[1].id
        
        print(f"✅ Firestore user created: {user_id}")
        print()
        print("🎉 Admin user created successfully!")
        print(f"Email: {email}")
        print(f"Role: admin")
        print()
        print("You can now log in to the CRM dashboard using these credentials.")
        
    except auth.EmailAlreadyExistsError:
        print("❌ Error: A user with this email already exists in Firebase Auth")
    except Exception as e:
        print(f"❌ Error creating user: {str(e)}")

if __name__ == "__main__":
    create_admin_user()
