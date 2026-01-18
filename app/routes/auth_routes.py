from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal, get_db
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import login_user
from fastapi import Request
from app.models.user import User
from app.services.audit_service import create_audit_log

router = APIRouter(prefix="/orgs/{org_id}/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(org_id: str, payload: LoginRequest, request: Request, db:Session = Depends(get_db)):
    token = login_user(db, org_id, payload.email, payload.password)

    if not token:
        raise HTTPException(status_code=404,detail="Invalid Credentials")
    
    user = (
        db.query(User)
        .filter(User.org_id == org_id, User.email == payload.email)
        .first()
    )

    create_audit_log(
        db=db,
        org_id=org_id,
        actor_user_id=user.id,
        action="USER_LOGIN",
        resource="AUTH",
        ip_address=request.client.host,
        user_agent=request.headers.get("user-agent"),
    )



    return {"access_token": token}

