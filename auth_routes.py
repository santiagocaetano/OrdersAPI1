from fastapi import APIRouter, Depends, HTTPException
from models import User, db
from sqlalchemy.orm import sessionmaker
from dependencies import get_session
from main import CRYPT_CONTEXT
from schemas import UserSchema

auth_router = APIRouter(prefix="/auth",tags=["auth"])

@auth_router.get("/") # http://127.0.0.1:8000/auth/
async def index():
    return { "message": "Auth router begins here"}

@auth_router.post("/register")
async def register(u: UserSchema, session = Depends(get_session)):
    # Abrir uma sessão
    Session = sessionmaker(bind=db)
    session = Session()

    # Saber se já tenho na tabela de utilizadores um utilizador
    # com este email
    user = session.query(User).filter(User.email==u.email).first()

    if user: # Se já existe o utilizador
        raise HTTPException(status_code=400, detail="An user with this email address already exists")
    else:
        password_crypted = CRYPT_CONTEXT.hash(u.password)
        new_user  = User(u.name, u.email, password_crypted, u.active if u.admin is not None else False)
        session.add(new_user)
        session.commit()
        return { "message": "User registered with success" }

    
       
    
    

