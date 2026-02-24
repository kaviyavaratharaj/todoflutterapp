from datetime import datetime
from fastapi import HTTPException, status
from app.models.entities import Schedule
from app.repositories.signage_repository import SignageRepository


class ScheduleService:
    def __init__(self, repo: SignageRepository):
        self.repo = repo

    def create_for_devices(self, video_id: int, device_ids: list[int], start_time: datetime, end_time: datetime, priority: int, created_by: int):
        if start_time >= end_time:
            raise HTTPException(status_code=422, detail="start_time must be before end_time")

        created = []
        for device_id in device_ids:
            if self.repo.has_conflict(device_id, start_time, end_time):
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Schedule conflict detected for device_id={device_id}",
                )
            schedule = Schedule(
                video_id=video_id,
                device_id=device_id,
                start_time=start_time,
                end_time=end_time,
                priority=priority,
                created_by=created_by,
            )
            created.append(self.repo.create_schedule(schedule))
        return created
