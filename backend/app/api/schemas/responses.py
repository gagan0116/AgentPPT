from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class UploadMetadata(BaseModel):
    fileName: str
    fileType: str
    wordCount: int
    pageCount: int

class UploadResponse(BaseModel):
    documentId: str
    metadata: UploadMetadata

class SlideOutline(BaseModel):
    slideNumber: int
    title: str
    layoutType: str
    contentNotes: str

class OutlineMetadata(BaseModel):
    title: str
    tokensUsed: int

class OutlineResponse(BaseModel):
    outline: List[SlideOutline]
    metadata: OutlineMetadata

class GenerateResponse(BaseModel):
    generationId: str
    status: str
