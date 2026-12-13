from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description=(
        "API for analyzing related documents and identifying inconsistencies "
        "with semantic, temporal, and source-provenance context."
    ),
    version=settings.app_version,
)


@app.get("/", summary="Welcome")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to the DocuGuard API."}


@app.get("/health", summary="Health check")
def read_health() -> dict[str, str]:
    return {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
    }
