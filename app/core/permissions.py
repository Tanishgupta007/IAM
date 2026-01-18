from enum import Enum

class Permission(str, Enum):
    USER_CREATE = "USER_CREATE"
    USER_DELETE = "USER_DELETE"
    USER_VIEW = "USER_VIEW"

    ROLE_CREATE = "ROLE_CREATE"
    ROLE_ASSIGN = "ROLE_ASSIGN"

    


