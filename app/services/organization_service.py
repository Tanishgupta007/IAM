from sqlalchemy.orm import Session
from app.models.organization import Organization
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.user import User
from app.core.security import hash_password

DEFAULT_ROLES = ["Admin","Manager","Viewer"]

def create_org(db: Session, name: str):
    org = Organization(name = name)

    db.add(org)
    db.flush()

    for role_name in DEFAULT_ROLES:
        db.add(
            Role(
                org_id = org.id,
                name = role_name
            )
        )

    user = User(
        org_id = org.id,
        email = "tanish@yopmail.com",
        password_hash = hash_password("Strong@123")
    )
    db.add(user)    
    db.flush()
    admin_role=(
            db.query(Role)
            .filter(
                Role.org_id == org.id,
                Role.name == "Admin"
            ).first()
        )
    db.add(
            UserRole(
                user_id = user.id,
                role_id = admin_role.id
            )
        )
    db.commit()
    db.refresh(org)

    return org

def get_org(db: Session):
    return db.query(Organization).all()

def suspend_org(db: Session, org_id):
    org = db.query(Organization).filter_by(id = org_id).first()

    if not org:
        return None
    org.status = "SUSPENDED"
    db.commit()
    return org