from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from app.schemas.audit_logs import AuditLogResponse
from app.services.audit_service import get_logs
from app.core.dependencies import get_current_user
from app.core.permission_dependency import require_permission
from app.core.permissions import Permission
from app.db import SessionLocal,get_db

router = APIRouter(prefix="/orgs/{org_id}/audit-logs", tags=["Audit Logs"])

@router.get("/", response_model=list[AuditLogResponse])
def get_audit_logs(
    org_id: str,
    limit: int = Query(50, le=100),
    offset: int = Query(0, ge=0),
    allowed=Depends(require_permission(Permission.ROLE_ASSIGN)),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if str(current_user.org_id) != str(org_id):
        raise HTTPException(status_code=403, detail="cross-org access denied")

    return get_logs(db, org_id, limit, offset)
        


