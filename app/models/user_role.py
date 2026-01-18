from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey
from app.db import Base

class UserRole(Base):
    __tablename__ = "user_roles"

    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)
    role_id = Column(Integer, ForeignKey("roles.id"), primary_key=True)

    assigned_at = Column(DateTime, default=datetime.utcnow)