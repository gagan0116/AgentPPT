from fastapi import APIRouter, HTTPException
from ..schemas.requests import OutlineRequest
from ..schemas.responses import OutlineResponse, OutlineMetadata
from ...services.pipeline import pipeline
from ...config import settings

router = APIRouter()

@router.post("/outline", response_model=OutlineResponse)
async def generate_outline(req: OutlineRequest):
    # Load extracted text
    text_path = settings.UPLOADS_DIR / req.documentId / "extracted.txt"
    if not text_path.exists():
        raise HTTPException(status_code=404, detail="Document not found")
        
    with open(text_path, "r", encoding="utf-8") as f:
        document_text = f.read()
        
    try:
        outline_data = await pipeline.step1_analyze(
            document_id=req.documentId,
            document_text=document_text,
            preset_type=req.presetType,
            custom_instructions=req.customInstructions
        )
        return outline_data # Must match OutlineResponse schema
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="LLM generation failed")
