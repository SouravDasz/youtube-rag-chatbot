from fastapi import APIRouter
from app.schemas.chat import URL_schema
from app.services.transcript import get_video_id
router=APIRouter()

@router.post("/chat")
def chat(url_schema:URL_schema):
    video_id=get_video_id(url=url_schema.url)
    return {
        "video_id":video_id
    }
@router.get("/chat/{video_id}")
def  chat_start(video_id:str):
    return {"id":video_id}