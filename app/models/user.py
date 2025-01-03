""
User model for authentication and authorization.

This module defines the User model that will be used for authentication and authorization
in the application. It includes fields for user information, authentication, and permissions.
"""

from datetime import datetime
from typing import Optional

from pydantic import EmailStr
from sqlalchemy import Boolean, Column, DateTime, Integer, String, Text
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import Base

# Define user roles as an ENUM
class UserRole(str, ENUM):
    ADMIN = "admin"
    USER = "user"
    MANAGER = "manager"


class User(Base):
    """User model for authentication and authorization."""
    
    __tablename__ = "users"
    
    # User authentication information
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean(), default=True)
    is_verified = Column(Boolean(), default=False)
    
    # User information
    full_name = Column(String(255), nullable=True)
    role = Column(ENUM(UserRole), default=UserRole.USER, nullable=False)
    
    # Timestamps
    last_login = Column(DateTime(timezone=True), nullable=True)
    email_verified_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    # tokens = relationship("Token", back_populates="user")
    
    def __repr__(self) -> str:
        return f"<User {self.email}>"
    
    @property
    def is_admin(self) -> bool:
        """Check if user has admin role."""
        return self.role == UserRole.ADMIN
    
    @property
    def is_manager(self) -> bool:
        """Check if user has manager role."""
        return self.role in [UserRole.ADMIN, UserRole.MANAGER]
    
    def update_last_login(self) -> None:
        ""
        Update the last login timestamp to the current time.
        
        Returns:
            None
        """
        self.last_login = datetime.utcnow()
        # Note: You'll need to commit the session after calling this method


class UserCreate:
    """Schema for creating a new user."""
    email: EmailStr
    password: str
    full_name: Optional[str] = None


class UserUpdate:
    """Schema for updating an existing user."""
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[UserRole] = None


class UserInDB(User):
    """Schema for user data in the database."""
    hashed_password: str
