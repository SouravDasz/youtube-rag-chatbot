from fastapi  import APIRouter,Request,HTTPException,Depends
from app.utils.template import template
from fastapi.responses import JSONResponse
from  app.schemas.user_schma import signup_schema
from app.utils.db_connetion import SessionLocal,get_db
from sqlalchemy.orm import Session
from jose import jwt
from app.model.user import User
from dotenv import load_dotenv
import os
from app.services.password_hash import hash_password,verify_password

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))



router=APIRouter(prefix="/account")

@router.get("/signin")
def signin(request:Request):
    return template.TemplateResponse(request=request,name="signin.html")

@router.get("/signup")
def signup(request:Request):
    return template.TemplateResponse(request=request,name="signup.html")


@router.post("/signup")
def signup(signup_user:signup_schema,db:Session=Depends(get_db)):
    
    user_email=db.query(User).filter_by(email=signup_user.email).first()
    print(signup_user.password)
    print(len(signup_user.password.encode("utf-8")))

    if user_email:
        raise HTTPException(
            status_code=401,
            details="You already have an accout try to login"
        )
    if signup_user.password==signup_user.confirm_password:
        hash_pass=hash_password(password=signup_user.password)

        new_user=User(name=signup_user.name,email=signup_user.email,hashed_password=hash_pass)

        db.add(new_user)
        db.commit()

        return {
            "message":"User register successfully"
        }
    else:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )


