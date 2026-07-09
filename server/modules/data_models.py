from pydantic import BaseModel , Field


class QuestionRequest(BaseModel):
    question:str = Field(default="",description="Question or Query as input to LLM")
    
    
def some_function():
    print("Hey")
    
    
