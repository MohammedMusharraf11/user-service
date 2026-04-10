from pydantic import BaseModel, Field
from datetime import datetime

class AuthRequestCreate(BaseModel):
    username: str = Field(min_length=1)
    password: str = Field(min_length=1)

class AuthRequestUpdate(BaseModel):
    username: str | None = None
    password: str | None = None
    id: int

class AuthRequestResponse(BaseModel):
    model_config = dict(from_attributes=True)
    id: int | None = None
    username: str | None = None
    password: str | None = None
    # Additional fields like timestamps are not present in the given Java DTO, so they are not included here. 
    # If they were present, they would be included with proper types, e.g., created_at: datetime | None = None