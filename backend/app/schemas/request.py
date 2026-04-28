#Define the structure of incoming request
from pydantic import BaseModel

class TextRequest(BaseModel):
    text: str
    model: str = "auto" #default model
    preference: str = "balanced"