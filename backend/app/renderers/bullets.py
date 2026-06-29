from .base import BaseSlideRenderer
from pptx.util import Pt
from pptx.dml.color import RGBColor

class BulletsRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        body = slide.placeholders[1]
        
        self.format_heading(title, content.get("heading", ""))
        
        tf = body.text_frame
        tf.clear()
        
        for bullet in content.get("bullets", []):
            p = tf.add_paragraph()
            p.text = bullet
            p.level = 0
            self.set_font(p.font, size=Pt(18))
