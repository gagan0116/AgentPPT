import pytest
import os
from app.services.pptx_renderer import pptx_renderer
import uuid

def test_render_presentation():
    spec = {
        "slides": [
            {
                "slideNumber": 1,
                "layoutType": "title-slide",
                "content": {
                    "title": "Test Presentation",
                    "subtitle": "A PyTest generated deck",
                    "author": "AI Assistant"
                }
            },
            {
                "slideNumber": 2,
                "layoutType": "bullets",
                "content": {
                    "heading": "Features",
                    "bullets": ["Fast", "AI Powered", "Beautiful"]
                }
            }
        ]
    }
    
    gen_id = str(uuid.uuid4())
    output_filename = f"{gen_id}/presentation.pptx"
    
    out_path = pptx_renderer.render(spec, output_filename)
    
    assert os.path.exists(out_path)
    # Cleanup
    os.remove(out_path)
    os.rmdir(os.path.dirname(out_path))
