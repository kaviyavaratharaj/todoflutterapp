from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.v1 import auth, devices, playback, schedules, videos
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.session import engine
from app.db.base import Base

configure_logging()
settings = get_settings()
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)
app.include_router(auth.router, prefix="/api/v1")
app.include_router(devices.router, prefix="/api/v1")
app.include_router(videos.router, prefix="/api/v1")
app.include_router(schedules.router, prefix="/api/v1")
app.include_router(playback.router, prefix="/api/v1")
app.mount("/media", StaticFiles(directory=settings.media_root), name="media")


@app.get("/health")
def health():
    return {"status": "ok"}
