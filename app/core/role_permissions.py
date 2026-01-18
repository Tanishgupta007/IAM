ROLE_PERMISSIONS = {
    "Admin": set([
        "USER_CREATE",
        "USER_DELETE",
        "USER_VIEW",
        "ROLE_ASSIGN",
        "ROLE_CREATE",
    ]),
    "Manager": set([
        "USER_VIEW",
    ]),
    "Viewer": set([
        "USER_VIEW",
    ]),
}
