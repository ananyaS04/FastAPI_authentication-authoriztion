from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import (
    UserCreate,
    AdminUserCreate,
    UserResponse,
    UserUpdate
)
from ..utils import hash_password
from ..dependencies import get_current_user
from ..authorization import require_roles

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Read Current User"
)
def read_current_user(
    current_user: User = Depends(get_current_user)
):
    return current_user


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update Current User"
)
def update_current_user(
    user_update: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if user_update.username:
        current_user.username = user_update.username

    if user_update.email:

        existing_user = db.query(User).filter(
            User.email == user_update.email
        ).first()

        if existing_user and existing_user.id != current_user.id:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

        current_user.email = user_update.email

    if user_update.password:
        current_user.password = hash_password(
            user_update.password
        )

    db.commit()
    db.refresh(current_user)

    return current_user

@router.delete("/me")
def delete_current_user(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db.delete(current_user)
    db.commit()

    return {
        "message": "User deleted successfully"
    }

@router.get(
    "/",
    response_model=list[UserResponse],
    summary="Get All Users"
)
def get_all_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin")
    )
):
    return db.query(User).all()

@router.get(
    "/{user_id}",
    response_model=UserResponse,
    summary="Get User By ID"
)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin")
    )
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


@router.put(
    "/{user_id}",
    response_model=UserResponse,
    summary="Update Any User"
)
def update_user(
    user_id: int,
    user_update: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin")
    )
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user_update.username:
        user.username = user_update.username

    if user_update.email:
        user.email = user_update.email

    if user_update.password:
        user.password = hash_password(
            user_update.password
        )

    db.commit()
    db.refresh(user)

    return user
@router.delete(
    "/{user_id}",
    summary="Delete Any User"
)
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin")
    )
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db.delete(user)
    db.commit()

    return {
        "message": "User deleted successfully"
    }

@router.post(
    "/admin-create",
    response_model=UserResponse,
    status_code=201,
    summary="Admin Create User"
)
def admin_create_user(
    user: AdminUserCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin")
    )
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user