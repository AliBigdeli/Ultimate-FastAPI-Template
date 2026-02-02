# schemas/users.py
from pydantic import BaseModel, ConfigDict
from datetime import datetime

class UserListSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    username: str | None
    type: str
    is_active: bool
    created_date: datetime    
