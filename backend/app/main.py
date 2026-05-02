from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth, knowledge, profile, simulation
from app.core.config import get_settings
from app.db.database import Base, engine


settings = get_settings()
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(profile.router, prefix=settings.api_prefix)
app.include_router(simulation.router, prefix=settings.api_prefix)
app.include_router(knowledge.router, prefix=settings.api_prefix)


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}
