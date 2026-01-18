from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.schemas.role_assignment import RoleAssignRequest
from app.services.role_assignment_service import assign_role_to_user
from app.core.permission_dependency import require_permission
from app.core.permissions import Permission
from app.core.dependencies import get_current_user
from app.services.audit_service import create_audit_log
from app.db import SessionLocal, get_db


router = APIRouter(
    prefix="/orgs/{org_id}/users/{user_id}/roles"
)

@router.post("/")
def assign_role(org_id:int, user_id:int, payload: RoleAssignRequest, request:Request,allowed = Depends(require_permission(Permission.ROLE_ASSIGN)),current_user = Depends(get_current_user),db:Session = Depends(get_db)):
    
    if str(current_user.id) != str(org_id):
        raise HTTPException(403, "cross-org access denied")
    
    role_name, error = assign_role_to_user(
        db = db,
        org_id= org_id,
        user_id= user_id,
        role_id= payload.role_id,
    )

    if error:
        raise HTTPException(400, error)
    
    create_audit_log(
        db=db,
        org_id=org_id,
        actor_user_id=current_user.id,
        action="ROLE_ASSIGN",
        resource="USER_ROLE",
        resource_id=user_id,
        ip_address=request.client.host,
        user_agent=request.headers.get("user-agent"),
    )


    return{
        "message": f"Role - {role_name} assigned successfully"
    }

