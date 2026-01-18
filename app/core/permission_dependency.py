from fastapi import Depends, HTTPException, status
from app.core.authorization import get_permissions_for_roles
from app.core.permissions import Permission

from app.core.dependencies import get_current_user
from app.models.user_role import UserRole
from app.models.role import Role
from sqlalchemy.orm import Session
from app.db import SessionLocal, get_db

def require_permission(permission: Permission):
    def dependency(
        current_user = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        roles = (
            db.query(Role.name)
            .join(UserRole,  UserRole.role_id == Role.id)
            .filter(UserRole.user_id == current_user.id,
                    Role.org_id == current_user.org_id,)
            .all()
        )

        role_names = [r[0] for r in roles]

        permissions = get_permissions_for_roles(role_names)
        print("========== RBAC DEBUG ==========")
        print("USER ID:", current_user.id)
        print("ORG ID:", current_user.org_id)
        print("ROLES:", role_names)
        print("PERMS:", permissions)
        print("REQUIRED:", permission.value)
        print("================================")
        if permission.value not in permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission Denied",
            )
        
        return True

    # print("ROLES:", role_names)
    # print("PERMS:", permissions)
    print("REQUIRED:", permission.value)

    return dependency

