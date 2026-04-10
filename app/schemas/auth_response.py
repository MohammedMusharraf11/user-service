from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class AuthResponseCreate(BaseModel):
    token: str

class AuthResponseUpdate(BaseModel):
    id: int
    token: str | None = None

class AuthResponseResponse(BaseModel):
    id: int
    token: str
    model_config = ConfigDict(from_attributes=True)