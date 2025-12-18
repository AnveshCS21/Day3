from pydantic import BaseModel

class Developer(BaseModel):
    name: str
    role: str
