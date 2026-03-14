
from fastapi import APIRouter,HTTPException,Depends
from jose import jwt
from passlib.context import CryptContext
from datetime import datetime,timedelta
from fastapi.security import OAuth2PasswordBearer
from database import SessionLocal
from models import User
from config import SECRET_KEY

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=60

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(p,h):
    return pwd_context.verify(p,h)

def create_token(data:dict):
    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data.update({"exp":expire})
    return jwt.encode(data,SECRET_KEY,algorithm=ALGORITHM)

def get_current_user(token:str=Depends(oauth2_scheme)):
    payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
    email=payload.get("sub")
    db=SessionLocal()
    user=db.query(User).filter(User.email==email).first()
    if not user:
        raise HTTPException(status_code=401,detail="User not found")
    return user

@router.post("/register")
def register(email:str,password:str):
    db=SessionLocal()
    if db.query(User).filter(User.email==email).first():
        raise HTTPException(status_code=400,detail="User exists")

    user=User(email=email,password=hash_password(password))
    db.add(user)
    db.commit()
    return {"msg":"user created"}

@router.post("/login")
def login(email:str,password:str):
    db=SessionLocal()
    user=db.query(User).filter(User.email==email).first()

    if not user or not verify_password(password,user.password):
        raise HTTPException(status_code=401,detail="invalid credentials")

    token=create_token({"sub":user.email})
    return {"access_token":token}
