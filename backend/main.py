from fastapi import FastAPI

from backend.api.routes import router as api_router
from backend.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")
app.include_router(api_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}
