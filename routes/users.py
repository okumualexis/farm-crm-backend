from psycopg2 import IntegrityError
from sqlalchemy.orm import Session
from database.db_connection import get_db
from models.users import User, UserCreate, UserRead, UserLogin, UserUpdate
from utils.hash_pass import hash_password, verify_password
from utils.jwt_token import create_access_token, verify_access_token
from fastapi import HTTPException, Depends, APIRouter
from sqlalchemy import select

router = APIRouter(
    prefix='/users', 
    tags=["Users"],
)

@router.post("/signup", response_model=UserRead)
def signup(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter((User.email == user.email)).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=user.password,
        role=user.role)

    try:
        new_user.password = hash_password(new_user.password)

        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter((User.email == user.email)).first()

    if not existing_user:
        raise HTTPException(status_code=400, detail="Invalid email or password")

    if not verify_password(user.password, existing_user.password):
        raise HTTPException(status_code=400, detail="Invalid email or password")
    
    payload = {
        "sub": str(existing_user.id),
        "email": existing_user.email,
        "full_name": existing_user.full_name,
        "role": existing_user.role
    }

    access_token = create_access_token(data=payload)

    return {
        "message": "Login successful",
        "access_token": access_token,
        }

@router.get("/", response_model=list[UserRead])
def get_users(db: Session = Depends(get_db), user: User = Depends(verify_access_token)):

    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Access forbidden")

    users = db.query(User).all()

    return users


    
@router.get('/user/{id}', response_model=UserRead)
def get_user(
    id:str, 
    db:Session = Depends(get_db), 
    user: User = Depends(verify_access_token)):

    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Access forbidden")
    
    stmt = select(User).where(user.id == int(id))
    result = db.execute(stmt).scalar_one_or_none()

    if not result:
        raise HTTPException(status_code=404, detail="User not found")
    
    return result


@router.post("/update", response_model=UserRead)
def update_user(user_update: UserUpdate, db: Session = Depends(get_db), user: User = Depends(verify_access_token)):

    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Access forbidden")

    existing_user = db.query(User).filter((User.email == user_update.email)).first()

    if not existing_user:
        raise HTTPException(status_code=404, detail="User not found")

    if user_update.password:
        existing_user.password = hash_password(user_update.password)

    if user_update.full_name:
        existing_user.full_name = user_update.full_name

    if user_update.role:
        existing_user.role = user_update.role

    db.commit()
    db.refresh(existing_user)

    return existing_user


@router.delete('/delete/{id}')
def delete_user(
    id:int, 
    user: User = Depends(verify_access_token),
    db: Session = Depends(get_db)):

    if user.role != "admin":
        raise HTTPException(status_code=404,detail="Permission denied!")

    stmt = select(User).where(User.id == int(id))
    target_user = db.execute(stmt).scalar_one_or_none()

    if not target_user:
        raise HTTPException(
            status_code=404,
            detail="The user does not exist"
        )
    
    db.delete(target_user)
    db.commit()

    return {
       "message":"User deleted successfully"
    }
    

        