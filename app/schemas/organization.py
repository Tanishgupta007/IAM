from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class OrgCreate(BaseModel):
    name: str

class OrgResponse(BaseModel):
    id: int
    name: str
    status: str
    created_at: datetime
