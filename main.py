from fastapi import FastAPI,Request
from app.utils.template import template
from app.api.authenticaiton import router as auth_router
from fastapi.staticfiles import StaticFiles
from app.utils.db_connetion import Base,engine

app=FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")

api_list=[auth_router]

for api in api_list:
    app.include_router(api)

@app.get("/")
def home(request:Request):
    return template.TemplateResponse(request=request,name="home.html")