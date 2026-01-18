from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import verify_password
from app.core.jwt import create_access_token

def login_user(db:Session, org_id, email, password):
    user = (
        db.query(User)
        .filter(
            User.org_id == org_id, 
            User.email == email,
            User.is_active == True
            )
            .first()
    )
    if not user:
        return None
    
    if not verify_password(password, user.password_hash):
        return None
    

    token_data = {
        "sub": str(user.id),
        "org": str(user.org_id),
        "email": user.email,
    }


    return create_access_token(token_data)