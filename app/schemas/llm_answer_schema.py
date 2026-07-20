from pydantic import BaseModel,Field

class AnswerSchema(BaseModel):
    answer: str = Field(
        description="Answer the user's question using only the provided video context"
    )
    
    start_time: str = Field(
        description="The video timestamp where this information starts, in HH:MM:SS format"
    )