from pydantic import BaseModel, EmailStr
from typing import Optional



class ProfileResponseSchema(BaseModel):    
    email: EmailStr
    first_name: Optional[str]
    last_name: Optional[str]
    fullname: str    


class ProfileUpdateRequestSchema(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]


class ProfileUpdateResponseSchema(BaseModel):    
    first_name: Optional[str]
    last_name: Optional[str]
    detail: str
