from fastapi import FastAPI,Request
from app.utils.template import template
from app.api.authenticaiton import router as auth_router


app=FastAPI()

api_list=[auth_router]

for api in api_list:
    app.include_router(api)

@app.get("/")
def home(request:Request):
    return template.TemplateResponse(request=request,name="home.html")