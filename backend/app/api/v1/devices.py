import secrets
from fastapi import APIRouter, Depends
from app.api.deps import get_current_admin, get_repo
from app.models.entities import Device
from app.repositories.signage_repository import SignageRepository
from app.schemas.device import DeviceCreate, DeviceOut

router = APIRouter(prefix="/devices", tags=["devices"])


@router.post("", response_model=DeviceOut)
def create_device(payload: DeviceCreate, repo: SignageRepository = Depends(get_repo), _=Depends(get_current_admin)):
    device = Device(
        device_id=payload.device_id,
        name=payload.name,
        location_hint=payload.location_hint,
        branch_id=payload.branch_id,
        api_key=secrets.token_urlsafe(32),
    )
    return repo.create_device(device)


@router.get("", response_model=list[DeviceOut])
def list_devices(repo: SignageRepository = Depends(get_repo), _=Depends(get_current_admin)):
    return repo.list_devices()
