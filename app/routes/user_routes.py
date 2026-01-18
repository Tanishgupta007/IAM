from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal, get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import create_user, list_users, deactivate_user
from app.core.dependencies import get_current_user
from app.models.user import User
from app.core.permission_dependency import require_permission
from app.core.permissions import Permission
from app.services.audit_service import create_audit_log
from fastapi import Request

router = APIRouter(prefix="/orgs/{org_id}/users", tags=["users"])

@router.post("/", response_model=UserResponse)
def create(org_id: int, 
           payload: UserCreate,
           request: Request, 
           allowed = Depends(require_permission(Permission.USER_CREATE)),
           current_user = Depends(get_current_user),
           db: Session = Depends(get_db)):
    user = create_user(db, org_id, payload.email, payload.password)

    create_audit_log(
        db = db,
        org_id=org_id,
        actor_user_id=current_user.id,
        action="USER_CREATE",
        resource="USER",
        resource_id=user.id,
        ip_address=request.client.host,
        user_agent=request.headers.get("user-agent"),
    )
    if not user:
        raise HTTPException(404, "Organization not found")
    
    return user

@router.get("/",response_model=list[UserResponse])
def list_all(org_id: int, current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
    if str(current_user.org_id) != str(org_id):
        raise HTTPException(403, "cross-org access denied")
    
    return list_users(db, org_id)


@router.patch("/{user_id}/deactivate", response_model=UserResponse)
def deactivate(user_id: int, db: Session = Depends(get_db)):
    user = deactivate_user(db, user_id)

    if not user:
        raise HTTPException(404, "User not found")
    
    return user