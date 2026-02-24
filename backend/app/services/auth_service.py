from fastapi import HTTPException, status
from app.core.security import create_access_token, verify_password
from app.repositories.signage_repository import SignageRepository


class AuthService:
    def __init__(self, repo: SignageRepository):
        self.repo = repo

    def login(self, email: str, password: str):
        user = self.repo.get_user_by_email(email)
        if not user or not verify_password(password, user.hashed_password):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        return create_access_token(str(user.id), user.role.value)
