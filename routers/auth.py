from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from models.user import User
from schemas.user_schema import RegisterRequest,LoginRequest
from services.auth_service import hash_password,verify_password
router=APIRouter(prefix="/auth",tags=["Authentication"])
@router.post("/register",status_code=201)
def register(data:RegisterRequest,db:Session=Depends(get_db)):
    if db.query(User).filter(User.username==data.username).first(): raise HTTPException(409,"Username already exists")
    user=User(full_name=data.full_name,username=data.username,password_hash=hash_password(data.password))
    db.add(user); db.commit()
    return {"message":"User registered","username":user.username}
@router.post("/login")
def login(data:LoginRequest,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.username==data.username).first()
    if not user or not verify_password(data.password,user.password_hash): raise HTTPException(401,"Invalid username or password")
    return {"message":"Login successful","user":user.full_name,"role":user.role}
