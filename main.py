from fastapi import FastAPI,Request,Depends
from app.utils.template import template
from app.api.authenticaiton import router as auth_router
from app.api.chat import router as chat_router
from fastapi.staticfiles import StaticFiles
from app.utils.db_connetion import Base,engine
from app.services.dependencies import get_current_user
from fastapi.responses import RedirectResponse

app=FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="static"), name="static")

api_list=[auth_router, chat_router]

for api in api_list:
    app.include_router(api)

@app.get("/")
def home(request:Request,user=Depends(get_current_user)):
    return template.TemplateResponse(request=request,name="home.html")


@app.get("/logout")
def logout():

    response = RedirectResponse(
        url="/account/signin",
        status_code=303
    )

    response.delete_cookie("access_token")

    return response