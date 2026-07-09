from pydantic import BaseModel, EmailStr, Field

from typing import Literal

class AdminUserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=8)

    role: Literal[
        "admin",
        "user",
        "manager"
    ]
    
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = None
    password: str | None = Field(
        default=None,
        min_length=8
    )


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str