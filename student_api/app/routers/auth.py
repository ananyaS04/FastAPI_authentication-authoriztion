from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session as DBSession

from ..database import get_db
from ..models import User, Session

from ..utils import (
    verify_password,
    hash_refresh_token
)

from ..auth import (
    create_access_token,
    create_refresh_token
)

from ..config import (
    REFRESH_TOKEN_EXPIRE_DAYS
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: DBSession = Depends(get_db)
):

    # Find user
    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(
        form_data.password,
        user.password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate Access Token
    access_token = create_access_token(
        data={"sub": user.email}
    )

    # Generate Refresh Token
    refresh_token = create_refresh_token(
        data={"sub": user.email}
    )

    # Hash Refresh Token
    hashed_refresh = hash_refresh_token(
        refresh_token
    )

    # Create Session
    new_session = Session(
        user_id=user.id,
        refresh_token=hashed_refresh,
        is_active=True,
        expires_at=datetime.now(timezone.utc)
        + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
    )

    db.add(new_session)
    db.commit()

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }