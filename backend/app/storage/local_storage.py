from pathlib import Path
from fastapi import UploadFile
from app.core.config import get_settings


def save_upload(file: UploadFile) -> str:
    settings = get_settings()
    media_root = Path(settings.media_root)
    media_root.mkdir(parents=True, exist_ok=True)
    destination = media_root / file.filename
    with destination.open("wb") as out:
        out.write(file.file.read())
    return str(destination)
