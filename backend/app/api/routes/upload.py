import uuid
import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from ..schemas.responses import UploadResponse, UploadMetadata
from ...services.document_parser import document_parser
from ...config import settings

router = APIRouter()

SUPPORTED_EXTENSIONS = {'.txt', '.md', '.pdf', '.docx'}
MAX_FILE_SIZE = 10 * 1024 * 1024 # 10MB

@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in SUPPORTED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Unsupported file type. Supported: {SUPPORTED_EXTENSIONS}")
        
    file_bytes = await file.read()
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File too large. Maximum size is 10MB.")
        
    document_id = str(uuid.uuid4())
    upload_dir = settings.UPLOADS_DIR / document_id
    upload_dir.mkdir(parents=True, exist_ok=True)
    
    file_path = upload_dir / f"original{ext}"
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    try:
        parsed_doc = document_parser.parse(str(file_path), file.filename, document_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse document: {str(e)}")
        
    return UploadResponse(
        documentId=document_id,
        metadata=UploadMetadata(
            fileName=parsed_doc.fileName,
            fileType=parsed_doc.fileType,
            wordCount=parsed_doc.wordCount,
            pageCount=parsed_doc.pageCount
        )
    )
