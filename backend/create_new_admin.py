#!/usr/bin/env python3
"""
Script to create a new admin user with fresh credentials
"""

import firebase_admin
from firebase_admin import auth, credentials, firestore
from datetime import datetime

def initialize_firebase():
    """Initialize Firebase Admin SDK"""
    if not firebase_admin._apps:
        try:
            cred = credentials.Certificate('firebase-service-account.json')
            firebase_admin.initialize_app(cred)
        except FileNotFoundError:
            print("Error: firebase-service-account.json not found!")
            return None
    
    return firestore.client()

def create_new_admin():
    """Create a new admin user with fresh credentials"""
    db = initialize_firebase()
    
    if not db:
        return
    
    print("=== Creating New Admin User ===")
    
    # New admin user details
    name = "Admin User"
    email = "admin@undergraduation.com"
    password = input("Enter admin password: ")
    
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
        print("🎉 New admin user created successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print(f"Role: admin")
        print()
        print("You can now log in to the CRM dashboard using these credentials.")
        
    except auth.EmailAlreadyExistsError:
        print("❌ Error: A user with this email already exists in Firebase Auth")
        print("Trying to update existing user...")
        try:
            # Try to get existing user
            user = auth.get_user_by_email(email)
            print(f"✅ User already exists: {user.uid}")
            print(f"Email: {email}")
            print(f"Password: {password}")
            print("You can try logging in with these credentials.")
        except Exception as e:
            print(f"❌ Error getting existing user: {str(e)}")
    except Exception as e:
        print(f"❌ Error creating user: {str(e)}")

if __name__ == "__main__":
    create_new_admin()
