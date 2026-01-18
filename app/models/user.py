from datetime import datetime
from sqlalchemy import Column, Text, Integer, String, Boolean, DateTime, ForeignKey, UniqueConstraint
from app.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)

    email = Column(String(50), nullable=False)
    password_hash = Column(Text, nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("org_id", "email", name = "uq_org_email"),
    )


