import json

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import Profile, ResumeUpload, User
from app.resume.pdf_extractor import extract_pdf_text
from app.resume.resume_parser import parse_resume_text
from app.resume.profile_builder import missing_profile_fields
from app.schemas.profile import (
    ProfileCreate,
    ProfileRead,
    ProfileUpdate,
    ResumePreviewResponse,
    ResumeSaveRequest,
    ResumeUploadResponse,
)


router = APIRouter(prefix="/profile", tags=["profile"])
MAX_RESUME_BYTES = 5 * 1024 * 1024


@router.post("", response_model=ProfileRead)
def create_profile(
    payload: ProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Profile:
    existing = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Profile already exists")
    profile = Profile(user_id=current_user.id, **payload.model_dump())
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("", response_model=ProfileRead)
def get_profile(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)) -> Profile:
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found")
    return profile


@router.put("", response_model=ProfileRead)
def update_profile(
    payload: ProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Profile:
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
    for key, value in payload.model_dump().items():
        setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile


@router.post("/upload-resume", response_model=ResumeUploadResponse)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ResumeUploadResponse:
    if file.content_type != "application/pdf" and not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Only PDF resumes are supported")

    file_bytes = await file.read()
    if len(file_bytes) > MAX_RESUME_BYTES:
        raise HTTPException(status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, detail="Resume PDF must be 5MB or smaller")

    try:
        raw_text = extract_pdf_text(file_bytes)
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc

    if not raw_text:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No readable text found in this PDF")

    parsed = await parse_resume_text(raw_text)
    upload = ResumeUpload(
        user_id=current_user.id,
        filename=file.filename,
        raw_text=raw_text,
        parsed_data_json=json.dumps(parsed["parsed_profile"]),
        confidence_score=parsed["confidence_score"],
    )
    db.add(upload)
    db.commit()
    db.refresh(upload)
    return _resume_response(upload)


@router.post("/save-from-resume", response_model=ProfileRead)
def save_profile_from_resume(
    payload: ResumeSaveRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Profile:
    profile = db.query(Profile).filter(Profile.user_id == current_user.id).first()
    if not profile:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
    for key, value in payload.model_dump().items():
        setattr(profile, key, value)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/resume-preview", response_model=ResumePreviewResponse)
def get_resume_preview(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> ResumeUpload:
    upload = (
        db.query(ResumeUpload)
        .filter(ResumeUpload.user_id == current_user.id)
        .order_by(ResumeUpload.uploaded_at.desc())
        .first()
    )
    if not upload:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No resume preview found")
    return _resume_response(upload)


def _resume_response(upload: ResumeUpload) -> dict:
    parsed_profile = json.loads(upload.parsed_data_json or "{}")
    return {
        "id": upload.id,
        "filename": upload.filename,
        "raw_text": upload.raw_text,
        "parsed_profile": parsed_profile,
        "confidence_score": upload.confidence_score,
        "missing_fields": missing_profile_fields(parsed_profile),
        "uploaded_at": upload.uploaded_at,
    }
