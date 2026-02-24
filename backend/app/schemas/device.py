from pydantic import BaseModel


class DeviceCreate(BaseModel):
    device_id: str
    name: str
    location_hint: str
    branch_id: int


class DeviceOut(BaseModel):
    id: int
    device_id: str
    name: str
    location_hint: str
    status: str

    class Config:
        from_attributes = True
