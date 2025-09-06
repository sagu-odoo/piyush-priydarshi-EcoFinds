# app/routers/auth.py
from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from ..schemas import UserOut, UserCreate, LoginRequest, Token
from ..database import get_db
from ..supabase_client import supabase

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def register_user(body: UserCreate, db: Session = Depends(get_db)):
    # 1) Create auth user in Supabase
    resp = supabase.auth.sign_up({"email": body.email, "password": body.password})
    if resp.user is None:
        raise HTTPException(status_code=400, detail="Signup failed")

    # 2) Optionally mirror minimal profile locally (username, email, supabase user id)
    # Assuming your models.User has fields: id (int PK), email, username, supabase_id
    from .. import models
    existing = db.query(models.User).filter(models.User.email == body.email).first()
    if existing:
        # If re-running during dev, skip local insert
        user = existing
    else:
        user = models.User(email=body.email, username=body.username, supabase_id=resp.user.id)
        db.add(user)
        db.commit()
        db.refresh(user)

    return user  # FastAPI will serialize to UserOut

@router.post("/login", response_model=Token)
def login_for_access_token(body: LoginRequest):
    # Supabase email/password sign-in returns a session with access_token
    resp = supabase.auth.sign_in_with_password({"email": body.email, "password": body.password})
    if resp.user is None or resp.session is None:
        raise HTTPException(status_code=401, detail="Incorrect email or password")

    access = resp.session.access_token
    return {"access_token": access, "token_type": "bearer"}
