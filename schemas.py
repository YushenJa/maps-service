from pydantic import BaseModel

class MapRequest(BaseModel):
    query: str