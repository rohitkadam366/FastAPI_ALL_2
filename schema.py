from pydantic import BaseModel
from typing import Optional

class Blog(BaseModel):
    # id:int
    name:str
    city : str
    class Config:
        from_attributes  = True

