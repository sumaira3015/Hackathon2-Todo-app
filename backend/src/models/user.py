from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field
from passlib.context import CryptContext


pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[str] = Field(default=None, primary_key=True, max_length=255)
    name: str = Field(max_length=255)
    email: str = Field(unique=True, max_length=255)
    email_verified: bool = Field(default=False)
    password_hash: str = Field(max_length=255)
    image: Optional[str] = Field(default=None, max_length=500)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def verify_password(self, password: str) -> bool:
        return pwd_context.verify(password, self.password_hash)

    @classmethod
    def hash_password(cls, password: str) -> str:
        return pwd_context.hash(password)


class UserCreate(SQLModel):
    name: str
    email: str
    password: str

    def __init__(self, **data):
        super().__init__(**data)
        # Validate password length for bcrypt compatibility (max 72 bytes)
        if len(self.password.encode('utf-8')) > 72:
            raise ValueError("Password must not exceed 72 bytes when encoded")

        # Additional password validation
        if len(self.password) < 6:
            raise ValueError("Password must be at least 6 characters long")


class UserUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None


class UserPublic(SQLModel):
    id: str
    name: str
    email: str
    email_verified: bool
    image: Optional[str] = None
    created_at: datetime