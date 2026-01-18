import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime,Integer, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID

from app.db import Base

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key = True, autoincrement=True)

    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False)
    name = Column(String(100), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)


    __table_args__ = (
        UniqueConstraint("org_id", "name", name="uq_roles_org_name"),
    )