from pydantic import BaseModel

class URL_schema(BaseModel):
    url:str

class ChatRequest(BaseModel):
    question:str