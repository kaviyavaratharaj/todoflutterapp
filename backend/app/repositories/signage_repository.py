from datetime import datetime
from sqlalchemy import and_, or_, select
from sqlalchemy.orm import Session
from app.models.entities import Device, Schedule, User, VideoAsset


class SignageRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_user_by_email(self, email: str):
        return self.db.scalar(select(User).where(User.email == email))

    def get_device_by_api_key(self, api_key: str):
        return self.db.scalar(select(Device).where(Device.api_key == api_key))

    def create_video(self, video: VideoAsset):
        self.db.add(video)
        self.db.commit()
        self.db.refresh(video)
        return video

    def list_videos(self):
        return self.db.scalars(select(VideoAsset).order_by(VideoAsset.created_at.desc())).all()

    def create_device(self, device: Device):
        self.db.add(device)
        self.db.commit()
        self.db.refresh(device)
        return device

    def list_devices(self):
        return self.db.scalars(select(Device)).all()

    def has_conflict(self, device_id: int, start_time: datetime, end_time: datetime):
        query = select(Schedule).where(
            and_(
                Schedule.device_id == device_id,
                or_(
                    and_(Schedule.start_time <= start_time, Schedule.end_time > start_time),
                    and_(Schedule.start_time < end_time, Schedule.end_time >= end_time),
                    and_(Schedule.start_time >= start_time, Schedule.end_time <= end_time),
                ),
            )
        )
        return self.db.scalar(query) is not None

    def create_schedule(self, schedule: Schedule):
        self.db.add(schedule)
        self.db.commit()
        self.db.refresh(schedule)
        return schedule

    def list_schedules(self):
        return self.db.scalars(select(Schedule).order_by(Schedule.start_time.desc())).all()

    def active_schedule_for_device(self, device_id: int, now: datetime):
        query = (
            select(Schedule)
            .where(
                Schedule.device_id == device_id,
                Schedule.start_time <= now,
                Schedule.end_time >= now,
            )
            .order_by(Schedule.priority.desc(), Schedule.created_at.desc())
        )
        return self.db.scalars(query).first()

    def get_video(self, video_id: int):
        return self.db.get(VideoAsset, video_id)
