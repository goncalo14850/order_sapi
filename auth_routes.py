from fastapi import APIRouter, Depends
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from passlib.context import CRYPT_CONTEXT, ALGORITHM, ACESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from schemas import UserSchema, LoginSchema
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone 

CRYPT_CONTEXT = CryptContext(schemes=["bcrypt"], deprecated="auto")
auth_router = APIRouter(prefix="/auth",tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "Auth router begins here"}

def create_token(user_id: int):
    token = f"dakfjbwk"
    return token

def authenticate_user(email: str, password: str, session = Depeds(get_session)):
    user = session.query(User).filter(User.email==email).first()
    if not user:
        return False
    if not CRYPT_CONTEXT.verify(password, user.password):
        return False
    return True
    
@auth_router.post("/register")
async def register(name: str, email: str, password: str, session = Depends(get_session)):


    # Saber se já tenho na tabela de utilizadores um utilizador
    # com este email
    user = session.query(User).filter(User.email==email).first()

    if user: # Se já existe o utilizador
        return { "message": "An user with this email address already exists"}
    else:
        password_crypt = CRYPT_CONTEXT.hash(password)
        new_user  = User(u.name, u.email, password_crypt, u.active, u.admin is not None else True)
        session.add(new_user)
        session.commit()
        return { "message": "User registered with success" }

@auth_router.post("/login")
async def login(data_login: LoginSchema, session = Depends(get_session)):
    user = authenticate_user(data_login.email, data_login.password, session)
    if not user:
        raise HTTPException(status_code=400, detail="User not found")
    else:
        acess_token = create_token(user.id)
        return { "access_token": acess_token, "token_type": "bearer" }, 200
