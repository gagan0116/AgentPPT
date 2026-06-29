from .base import BaseSlideRenderer
from pptx.util import Pt
from pptx.dml.color import RGBColor

class TitleSlideRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        
        self.format_heading(title, content.get("title", ""))
        self.set_font(title.text_frame.paragraphs[0].font, size=Pt(44))
        
        tf = subtitle.text_frame
        tf.text = content.get("subtitle", "")
        
        # Optionally add author/date if provided, appended to subtitle
        extras = []
        if content.get("author"):
            extras.append(content.get("author"))
        if content.get("date"):
            extras.append(content.get("date"))
            
        if extras:
            p = tf.add_paragraph()
            p.text = " | ".join(extras)
            self.set_font(p.font, size=Pt(14), color=RGBColor(128, 128, 128))
