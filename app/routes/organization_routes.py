from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal, get_db
from app.schemas.organization import OrgCreate, OrgResponse
from app.services.organization_service import create_org, get_org, suspend_org


router = APIRouter(prefix="/orgs", tags=["Organizations"])


@router.post("/create", response_model=OrgResponse)
def create_organization(org: OrgCreate, db: Session = Depends(get_db)):
    return create_org(db, org.name)

@router.get("/", response_model=list[OrgResponse])
def list_org(db: Session = Depends(get_db)):
    return get_org(db)

@router.patch("/{org_id}/suspend", response_model=OrgResponse)
def Suspend(org_id: str, db: Session = Depends(get_db)):
    org = suspend_org(db, org_id)

    if not org:
        raise HTTPException(404, "User not found")
    return org    






