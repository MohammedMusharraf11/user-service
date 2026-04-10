from pydantic import BaseModel, Field
from datetime import datetime

class LoginRequestCreate(BaseModel):
    username: str
    password: str

class LoginRequestUpdate(BaseModel):
    username: str | None = None
    password: str | None = None

class LoginRequestResponse(BaseModel):
    username: str
    password: str
    model_config = dict(from_attributes=True)