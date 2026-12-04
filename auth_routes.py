from fastapi import APIRouter, Depends
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from passlib.context import CryptContext
from schemas import UserSchema

CRYPT_CONTEXT = CryptContext(schemes=["bcrypt"], deprecated="auto")
auth_router = APIRouter(prefix="/auth",tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "Auth router begins here"}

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