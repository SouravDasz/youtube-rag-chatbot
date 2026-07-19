from fastapi  import APIRouter,Request,HTTPException,Depends
from app.utils.template import template
from fastapi.responses import JSONResponse
from  app.schemas.user_schma import signup_schema,signin_schema
from app.utils.db_connetion import SessionLocal,get_db
from sqlalchemy.orm import Session
from jose import jwt
from app.model.user import User
from dotenv import load_dotenv
import os
from app.utils.jwt_token import create_access_token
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
            detail="You already have an account try to login"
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


from fastapi.responses import JSONResponse

@router.post("/signin")
def signin(signin_schema: signin_schema, db: Session = Depends(get_db)):

    user = db.query(User).filter_by(email=signin_schema.email).first()

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    verify_pass = verify_password(
        signin_schema.password,
        user.hashed_password
    )

    if not verify_pass:
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )

    token = create_access_token(
        data={
            "email": user.email
        }
    )

    response = JSONResponse(
        content={
            "message": "Login successfully"
        }
    )

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        secure=False,   # True in production with HTTPS
        max_age=1800
    )

    return response