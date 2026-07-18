from fastapi  import APIRouter,Request
from app.utils.template import template

router=APIRouter(prefix="/account")

@router.get("/signin")
def signin(request:Request):
    return template.TemplateResponse(request=request,name="signin.html")

@router.get("/signup")
def signup(request:Request):
    return template.TemplateResponse(request=request,name="signup.html")