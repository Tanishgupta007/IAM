from pydantic import BaseModel

class RoleAssignRequest(BaseModel):
    role_id: int
