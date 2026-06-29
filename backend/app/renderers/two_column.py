from .base import BaseSlideRenderer
from pptx.util import Pt
from pptx.dml.color import RGBColor

class TwoColumnRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        left_body = slide.placeholders[1]
        right_body = slide.placeholders[2]
        
        self.format_heading(title, content.get("heading", ""))
        
        def fill_column(body, col_data):
            tf = body.text_frame
            tf.clear()
            if col_data.get("title"):
                p = tf.add_paragraph()
                p.text = col_data.get("title")
                self.set_font(p.font, size=Pt(20), bold=True)
            for bullet in col_data.get("bullets", []):
                p = tf.add_paragraph()
                p.text = bullet
                p.level = 0
                self.set_font(p.font, size=Pt(16))
                
        fill_column(left_body, content.get("leftColumn", {}))
        fill_column(right_body, content.get("rightColumn", {}))
