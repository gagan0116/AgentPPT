from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from ...config import settings

router = APIRouter()

@router.get("/download/{generation_id}")
async def download_presentation(generation_id: str):
    file_path = settings.OUTPUTS_DIR / generation_id / "presentation.pptx"
    
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Presentation not found")
        
    return FileResponse(
        path=str(file_path),
        filename="presentation.pptx",
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation"
    )
