from datetime import datetime
from fastapi import APIRouter, Depends
from app.api.deps import get_repo, get_tv_device
from app.core.config import get_settings
from app.repositories.signage_repository import SignageRepository

router = APIRouter(prefix="/playback", tags=["playback"])


@router.get("/active")
def active_playback(device=Depends(get_tv_device), repo: SignageRepository = Depends(get_repo)):
    schedule = repo.active_schedule_for_device(device.id, datetime.utcnow())
    if not schedule:
        settings = get_settings()
        return {"mode": "fallback", "asset": settings.default_fallback_asset}
    video = repo.get_video(schedule.video_id)
    return {
        "mode": "video",
        "video_id": video.id,
        "title": video.title,
        "asset": video.file_path,
        "start_time": schedule.start_time,
        "end_time": schedule.end_time,
    }
