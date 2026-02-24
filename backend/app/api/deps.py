from fastapi import Depends, Header, HTTPException, status
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from app.core.config import get_settings
from app.db.session import get_db
from app.models.entities import User, UserRole
from app.repositories.signage_repository import SignageRepository


def get_repo(db: Session = Depends(get_db)):
    return SignageRepository(db)


def get_current_admin(authorization: str = Header(...), repo: SignageRepository = Depends(get_repo)):
    token = authorization.replace("Bearer ", "")
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        user_id = int(payload.get("sub"))
        role = payload.get("role")
    except (JWTError, ValueError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

    user = repo.db.get(User, user_id)
    if not user or role not in {UserRole.admin.value, UserRole.super_admin.value}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    return user


def get_tv_device(x_device_key: str = Header(...), repo: SignageRepository = Depends(get_repo)):
    device = repo.get_device_by_api_key(x_device_key)
    if not device:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid device key")
    return device
