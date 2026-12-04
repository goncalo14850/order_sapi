from pydantic import BaseModel
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool] 
    admin: Optional[bool] 

class config:
    from_attributes = True

class OrderSchema(BaseModel):
    user_id: int

    class Config:
        from_attributes = True