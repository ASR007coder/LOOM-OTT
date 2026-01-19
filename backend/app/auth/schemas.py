from pydantic import BaseModel, Field
from typing import Optional

class UserRegister(BaseModel):
    first_name: str
    middle_name: Optional[str] = None
    last_name: str
    phone: str
    country: str
    state: str
    age: int
    password: str = Field(..., min_length=8, max_length=16)
    confirm_password: str = Field(..., min_length=8, max_length=16)

class UserLogin(BaseModel):
    phone: str
    password: str = Field(..., min_length=8, max_length=16)

class Token(BaseModel):
    access_token: str
    token_type: str