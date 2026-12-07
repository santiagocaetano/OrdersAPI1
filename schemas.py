from pydantic import BaseModel
from typing import Optional


class UserSchema(BaseModel):
    name: str
    email: str
    password: str
    active: Optional[bool] = True
    admin: Optional[bool] = False


    class config:
        from_attributes = True


class OrderSchema(BaseModel):
    user_id: int


    class config:
        from_attributes = True

class LoginSchema(BaseModel):
    email: str
    password: str


    class config:
        from_attributes = True