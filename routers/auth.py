import bcrypt
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from utils.db import SessionLocal
from utils.jwt_utils import create_access_token
from models.user_model import User
from pydantic import BaseModel
from datetime import timedelta


router = APIRouter()


class SignupRequest(BaseModel):
    email: str
    password: str

def hash_password(password):
    # Convert the password string to bytes
    password_bytes = password.encode('utf-8')
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: bytes) -> bool:
    """Verify plain password against hashed password using bcrypt."""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == payload.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    hashed_pw = hash_password(payload.password)
    new_user = User(email=payload.email, password=hashed_pw)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    access_token = create_access_token(
        data={"sub": new_user.id},
        expires_delta=timedelta(minutes=60 * 24)
    )
    return {"access_token": access_token, "token_type": "bearer"}
    
@router.post("/login")
def login(payload: SignupRequest, db: Session = Depends(get_db)):
    try:
        user = db.query(User).filter_by(email = payload.email).one()
        print(user.password)
    except:
        return {"error": "User not found"}
    
    if not user or not verify_password(payload.password, user.password.encode('utf-8')):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    access_token = create_access_token(
        data={"sub": user.id},
        expires_delta=timedelta(minutes=60 * 24)
    )

    return {"access_token": access_token, "token_type": "bearer"}

    