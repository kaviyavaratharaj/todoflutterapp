from fastapi import APIRouter, Depends
from app.api.deps import get_repo
from app.repositories.signage_repository import SignageRepository
from app.schemas.auth import LoginRequest, TokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, repo: SignageRepository = Depends(get_repo)):
    token = AuthService(repo).login(payload.email, payload.password)
    return TokenResponse(access_token=token)
