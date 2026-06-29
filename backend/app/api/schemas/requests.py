from pydantic import BaseModel
from typing import Optional, List, Dict, Any

class OutlineRequest(BaseModel):
    documentId: str
    presetType: str
    customInstructions: Optional[str] = None

class GenerateRequest(BaseModel):
    documentId: str
    outline: List[Dict[str, Any]]  # Raw outline to be passed to step 2
