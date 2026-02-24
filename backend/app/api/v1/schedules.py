from fastapi import APIRouter, Depends
from app.api.deps import get_current_admin, get_repo
from app.repositories.signage_repository import SignageRepository
from app.schemas.schedule import ScheduleCreate, ScheduleOut
from app.services.schedule_service import ScheduleService

router = APIRouter(prefix="/schedules", tags=["schedules"])


@router.post("", response_model=list[ScheduleOut])
def create_schedule(payload: ScheduleCreate, repo: SignageRepository = Depends(get_repo), admin=Depends(get_current_admin)):
    return ScheduleService(repo).create_for_devices(
        video_id=payload.video_id,
        device_ids=payload.device_ids,
        start_time=payload.start_time,
        end_time=payload.end_time,
        priority=payload.priority,
        created_by=admin.id,
    )


@router.get("", response_model=list[ScheduleOut])
def list_schedules(repo: SignageRepository = Depends(get_repo), _=Depends(get_current_admin)):
    return repo.list_schedules()
