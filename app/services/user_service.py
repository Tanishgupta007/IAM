from sqlalchemy.orm import Session
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.models.organization import Organization
from app.core.security import hash_password

def create_user(db:Session, org_id, email, password):
    org = db.query(Organization).filter_by(id = org_id).first()

    if not org:
        return None
    
    user = User(
        org_id = org_id,
        email = email,
        password_hash = hash_password(password)
    )

    db.add(user)
    db.flush()

    user_count = (
        db.query(User)
        .filter(User.org_id == org_id)
        .count()
    )

    if user_count == 1:
        admin_role=(
            db.query(Role)
            .filter(
                Role.org_id == org_id,
                Role.name == "Admin"
            ).first()
        )

        if admin_role:
            db.add(
                UserRole(
                    user_id = user.id,
                    role_id = admin_role.id
                )
            )

    db.commit()
    db.refresh(user)

    return user


def list_users(db: Session, org_id):
    return db.query(User).filter_by(org_id = org_id).all()


def deactivate_user(db: Session, user_id):
    user = db.query(User).filter_by(id = user_id).first()

    if not user:
        return None
    
    user.is_active = False
    db.commit()
    return user