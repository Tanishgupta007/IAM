from app.core.role_permissions import ROLE_PERMISSIONS

def get_permissions_for_roles(role_names: list[str]) -> set[str]:
    permissions: set[str] = set()

    for role in role_names:
        permissions |= ROLE_PERMISSIONS.get(role, set())

    return permissions
    