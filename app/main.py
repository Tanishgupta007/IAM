from fastapi import FastAPI
from app.routes.organization_routes import router as orgRouter
from app.routes.user_routes import router as userRouter
from app.routes.auth_routes import router as authRouter
from app.routes.audit_routes import router as auditRouter
from app.routes.role_assignment_routes import router as role_assign_Router
from app.db import Base, engine
from fastapi.middleware.cors import CORSMiddleware

# Base.metadata.drop_all(bind=engine)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)
app.include_router(orgRouter)
app.include_router(userRouter)
app.include_router(authRouter)
app.include_router(auditRouter)
app.include_router(role_assign_Router)
