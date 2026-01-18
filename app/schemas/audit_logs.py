from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AuditLogResponse(BaseModel):
    id: int
    action: str
    resource: str
    resource_id: Optional[int]
    actor_user_id: Optional[int]
    ip_address: Optional[str]
    user_agent: Optional[str]

    created_at: datetime


    