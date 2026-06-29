import os
from typing import Dict, Any, List
from pptx import Presentation
from pathlib import Path

from ..renderers.title_slide import TitleSlideRenderer
from ..renderers.section_divider import SectionDividerRenderer
from ..renderers.bullets import BulletsRenderer
from ..renderers.two_column import TwoColumnRenderer
from ..renderers.stats_grid import StatsGridRenderer
from ..renderers.timeline import TimelineRenderer
from ..renderers.image_with_text import ImageWithTextRenderer
from ..renderers.quote import QuoteRenderer
from ..renderers.summary import SummaryRenderer

from ..config import settings

class PPTXRenderer:
    def __init__(self):
        # Map our logical layout names to the base layout index in our template
        self.LAYOUT_MAP = {
            "title-slide": 0,
            "section-divider": 2, # Section Header
            "bullets": 1,         # Title and Content
            "two-column": 3,      # Two Content
            "stats-grid": 5,      # Title Only (Custom hybrid rendering)
            "timeline": 5,        # Title Only (Custom hybrid rendering)
            "image-with-text": 5, # Title Only (Custom hybrid rendering)
            "quote": 5,           # Title Only (Custom hybrid rendering)
            "summary": 1,         # Title and Content
        }

    def _get_renderer(self, prs, layout_type: str):
        renderers = {
            "title-slide": TitleSlideRenderer(prs),
            "section-divider": SectionDividerRenderer(prs),
            "bullets": BulletsRenderer(prs),
            "two-column": TwoColumnRenderer(prs),
            "stats-grid": StatsGridRenderer(prs),
            "timeline": TimelineRenderer(prs),
            "image-with-text": ImageWithTextRenderer(prs),
            "quote": QuoteRenderer(prs),
            "summary": SummaryRenderer(prs),
        }
        return renderers.get(layout_type)

    def render(self, slide_spec: Dict[str, Any], output_filename: str) -> str:
        current_dir = Path(__file__).parent.parent
        template_path = current_dir / "templates" / "base_template.pptx"
        
        prs = Presentation(str(template_path))
        
        # Remove any existing blank slides from the template
        for i in range(len(prs.slides)-1, -1, -1):
            xml_slides = prs.slides._sldIdLst
            slides = list(xml_slides)
            xml_slides.remove(slides[i])

        for slide_data in slide_spec.get("slides", []):
            layout_type = slide_data.get("layoutType")
            content = slide_data.get("content", {})
            
            layout_idx = self.LAYOUT_MAP.get(layout_type, 6) # Default to blank
            slide_layout = prs.slide_layouts[layout_idx]
            
            slide = prs.slides.add_slide(slide_layout)
            
            renderer = self._get_renderer(prs, layout_type)
            if renderer:
                renderer.render(slide, content)
                
        out_path = settings.OUTPUTS_DIR / output_filename
        out_path.parent.mkdir(parents=True, exist_ok=True)
        prs.save(str(out_path))
        
        return str(out_path)

pptx_renderer = PPTXRenderer()
