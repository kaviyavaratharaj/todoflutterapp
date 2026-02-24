from fastapi import APIRouter, Depends, File, Form, UploadFile
from app.api.deps import get_current_admin, get_repo
from app.models.entities import VideoAsset
from app.repositories.signage_repository import SignageRepository
from app.schemas.video import VideoOut
from app.storage.local_storage import save_upload

router = APIRouter(prefix="/videos", tags=["videos"])


@router.post("", response_model=VideoOut)
def upload_video(
    title: str = Form(...),
    file: UploadFile = File(...),
    repo: SignageRepository = Depends(get_repo),
    admin=Depends(get_current_admin),
):
    path = save_upload(file)
    video = VideoAsset(title=title, file_path=path, mime_type=file.content_type or "video/mp4", uploaded_by=admin.id)
    return repo.create_video(video)


@router.get("", response_model=list[VideoOut])
def list_videos(repo: SignageRepository = Depends(get_repo), _=Depends(get_current_admin)):
    return repo.list_videos()
