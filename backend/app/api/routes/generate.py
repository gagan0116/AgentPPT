import uuid
from fastapi import APIRouter, HTTPException
from ..schemas.requests import GenerateRequest
from ..schemas.responses import GenerateResponse
from ...services.pipeline import pipeline
from ...services.pptx_renderer import pptx_renderer
from ...config import settings

router = APIRouter()

@router.post("/generate", response_model=GenerateResponse)
async def generate_presentation(req: GenerateRequest):
    # Load extracted text
    text_path = settings.UPLOADS_DIR / req.documentId / "extracted.txt"
    if not text_path.exists():
        raise HTTPException(status_code=404, detail="Document not found")
        
    with open(text_path, "r", encoding="utf-8") as f:
        document_text = f.read()
        
    try:
        # Step 2: LLM writes slide content
        slide_spec = await pipeline.step2_generate(
            document_id=req.documentId,
            document_text=document_text,
            outline=req.outline
        )
        
        # Step 3: Render PPTX
        generation_id = str(uuid.uuid4())
        output_filename = f"{generation_id}/presentation.pptx"
        
        pptx_renderer.render(slide_spec, output_filename)
        
        return GenerateResponse(
            generationId=generation_id,
            status="completed"
        )
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")
