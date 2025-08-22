from pydantic import BaseModel

class BriefRequest(BaseModel):
    topic: str
