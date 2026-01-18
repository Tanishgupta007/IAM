from sqlalchemy.orm import Session
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole

def assign_role_to_user(
        db:Session,
        org_id,
        user_id,
        role_id,
):
    
    user = (
        db.query(User)
        .filter(
            User.id == user_id,
            User.org_id == org_id,
        ).first()
    )

    if not user:
        return None, "User not found in organization"
    
    role = (
        db.query(Role)
        .filter(
            Role.id == role_id,
            Role.org_id == org_id,
        ).first()
    )
    if not role:
        return None, "Role Not found in organization"

    role_exists = (
        db.query(UserRole)
        .filter(
            UserRole.role_id == role_id,
            UserRole.user_id == user_id
        )
        .first()
    )

    if role_exists:
        return None, "Role already assigned to user"
    

    db.add(
        UserRole(
            user_id = user_id,
            role_id = role_id,
        )
    )
    db.commit()

    return role.name, None