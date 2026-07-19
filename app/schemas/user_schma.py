from pydantic import BaseModel

class signup_schema(BaseModel):
    name:str
    password:str
    confirm_password:str
    email:str


class signin_schema(BaseModel):
    email:str
    password:str