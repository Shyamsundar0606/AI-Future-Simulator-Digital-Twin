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


class ResumeParsedProfile(ProfileBase):
    name: str = ""
    email: str = ""
    projects: str = ""
    experience: str = ""
    career_focus: str = ""
    preferred_domains: str = ""


class ResumeUploadResponse(BaseModel):
    id: int
    filename: str
    raw_text: str
    parsed_profile: ResumeParsedProfile
    confidence_score: float
    missing_fields: list[str]
    uploaded_at: datetime


class ResumeSaveRequest(ProfileBase):
    pass


class ResumePreviewResponse(BaseModel):
    id: int
    filename: str
    raw_text: str
    parsed_profile: ResumeParsedProfile
    confidence_score: float
    missing_fields: list[str]
    uploaded_at: datetime
