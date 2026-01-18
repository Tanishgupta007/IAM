from sqlalchemy.orm import Session
from app.models.audit_log import AuditLog

def create_audit_log(
        db:Session,
        org_id,
        action:str,
        resource: str,
        actor_user_id = None,
        resource_id = None,
        ip_address = None,
        user_agent = None
):
    log = AuditLog(
        org_id = org_id,
        actor_user_id = actor_user_id,
        action = action,
        resource = resource,
        resource_id = resource_id,
        ip_address = ip_address,
        user_agent = user_agent,
    )

    db.add(log)
    db.commit()


def get_logs(db:Session, org_id, limit:int = 50, offset: int = 0,):
    return(
        db.query(AuditLog).filter(AuditLog.org_id == org_id)
        .order_by(AuditLog.created_at.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )