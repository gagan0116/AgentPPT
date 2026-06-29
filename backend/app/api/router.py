from fastapi import APIRouter
from .routes import upload, outline, generate, download

api_router = APIRouter()

api_router.include_router(upload.router, tags=["Upload"])
api_router.include_router(outline.router, tags=["Outline"])
api_router.include_router(generate.router, tags=["Generate"])
api_router.include_router(download.router, tags=["Download"])
