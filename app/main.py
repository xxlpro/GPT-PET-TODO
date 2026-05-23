from fastapi import FastAPI
from .api.routers.root import router as root_router
from .api.routers.health import router as health_router

from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
    )

app.include_router(root_router)
app.include_router(health_router)