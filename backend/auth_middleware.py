from fastapi import HTTPException, Depends, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import firebase_admin
from firebase_admin import auth as firebase_auth
from typing import Optional
import requests

security = HTTPBearer()

class FirebaseAuthMiddleware:
    def __init__(self):
        self.firebase_auth = firebase_auth

    async def verify_token(self, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
        """Verify Firebase ID token and return user info"""
        try:
            # Verify the token with Firebase
            decoded_token = self.firebase_auth.verify_id_token(credentials.credentials)
            return decoded_token
        except Exception as e:
            raise HTTPException(
                status_code=401,
                detail=f"Invalid authentication credentials: {str(e)}"
            )

    async def get_current_user(self, credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
        """Get current authenticated user"""
        token_data = await self.verify_token(credentials)
        
        # Check if user exists in our admin users collection
        from firebase_config import db
        
        try:
            # Query users collection by email
            users_ref = db.collection('users')
            query = users_ref.where('email', '==', token_data.get('email')).limit(1)
            docs = query.get()
            
            if not docs:
                raise HTTPException(
                    status_code=403,
                    detail="User not found in admin users. Access denied."
                )
            
            user_doc = docs[0]
            user_data = user_doc.to_dict()
            user_data['id'] = user_doc.id
            
            # Check if user has admin or counselor role
            if user_data.get('role') not in ['admin', 'counselor']:
                raise HTTPException(
                    status_code=403,
                    detail="Insufficient permissions. Admin or counselor role required."
                )
            
            return user_data
            
        except HTTPException:
            raise
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Error verifying admin user: {str(e)}"
            )

# Create middleware instance
firebase_auth_middleware = FirebaseAuthMiddleware()

# Dependency for protected routes
async def get_current_admin_user(user_data: dict = Depends(firebase_auth_middleware.get_current_user)) -> dict:
    """Dependency to get current admin user"""
    return user_data
