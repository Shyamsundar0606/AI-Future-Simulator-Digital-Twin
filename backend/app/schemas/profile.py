from datetime import datetime

from pydantic import BaseModel


class ProfileBase(BaseModel):
    education: str = ""
    skills: str = ""
    interests: str = ""
    goals: str = ""
    habits: str = ""
    time_availability: str = ""
    preferred_countries: str = ""
    career_interests: str = ""
    risk_tolerance: str = "Medium"


class ProfileCreate(ProfileBase):
    pass


class ProfileUpdate(ProfileBase):
    pass


class ProfileRead(ProfileBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
