from utils.jwt_token import verify_access_token
from models.users import User
from fastapi import HTTPException, status, Depends

def admin(user: User = Depends(verify_access_token)):

    if not user or user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return user

