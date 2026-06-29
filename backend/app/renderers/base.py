from typing import Dict, Any
from pptx.slide import Slide
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.text.text import Font

class BaseSlideRenderer:
    def __init__(self, prs):
        self.prs = prs
        
    def render(self, slide: Slide, content: Dict[str, Any]):
        raise NotImplementedError("Subclasses must implement render()")
        
    def set_font(self, font: Font, name: str = "Inter", size: Pt = None, bold: bool = None, color: RGBColor = None):
        font.name = name
        if size is not None:
            font.size = size
        if bold is not None:
            font.bold = bold
        if color is not None:
            font.color.rgb = color

    def format_heading(self, shape, text: str):
        if not shape.has_text_frame:
            return
        tf = shape.text_frame
        tf.text = text
        p = tf.paragraphs[0]
        self.set_font(p.font, size=Pt(36), bold=True, color=RGBColor(15, 14, 34)) # #0f0e22
