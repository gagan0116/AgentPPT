import os
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .api.router import api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensure storage directories exist
    os.makedirs(settings.UPLOADS_DIR, exist_ok=True)
    os.makedirs(settings.OUTPUTS_DIR, exist_ok=True)
    yield
    # Flush any pending Langfuse traces before the process exits
    from langfuse import Langfuse
    Langfuse().flush()

app = FastAPI(
    title="PPT Generator API",
    description="API for AI-powered presentation generation",
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS for frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
