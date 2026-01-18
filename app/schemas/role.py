from pydantic import BaseModel
from datetime import datetime


class RoleResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

