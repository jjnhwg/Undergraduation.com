"""
User API Routes
"""
from fastapi import APIRouter, HTTPException, Depends
from ...core.container import container
from ...models import User

router = APIRouter()

@router.get("/by-email/{email}", response_model=User)
async def get_user_by_email(email: str):
    """Get user by email address"""
    try:
        # For now, we'll create a simple admin user lookup
        # In a real application, this would query a database
        if email == "admin@undergraduation.com":
            admin_user = {
                "id": "admin-1",
                "email": "admin@undergraduation.com",
                "name": "Admin User",
                "role": "admin",
                "created_at": "2024-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z"
            }
            return User(**admin_user)
        elif email == "test@undergraduation.com":
            test_user = {
                "id": "test-1",
                "email": "test@undergraduation.com",
                "name": "Test Admin",
                "role": "admin",
                "created_at": "2024-01-01T00:00:00Z",
                "updated_at": "2024-01-01T00:00:00Z"
            }
            return User(**test_user)
        else:
            raise HTTPException(status_code=404, detail="User not found")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
