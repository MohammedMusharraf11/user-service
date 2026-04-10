from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from app.models.user import User

class UserCreate(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)

class UserUpdate(BaseModel):
    id: int
    username: str | None = None
    password: str | None = None

class UserResponse(BaseModel):
    id: int
    username: str
    password: str
    model_config = ConfigDict(from_attributes=True)