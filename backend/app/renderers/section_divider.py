from .base import BaseSlideRenderer
from pptx.util import Pt
from pptx.dml.color import RGBColor

class SectionDividerRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        self.format_heading(title, content.get("heading", ""))
        self.set_font(title.text_frame.paragraphs[0].font, size=Pt(40))
        
        tf = subtitle.text_frame
        tf.text = content.get("subheading", "")
        self.set_font(tf.paragraphs[0].font, size=Pt(20), color=RGBColor(100, 100, 100))
