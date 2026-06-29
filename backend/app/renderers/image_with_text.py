from .base import BaseSlideRenderer
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

class ImageWithTextRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        self.format_heading(title, content.get("heading", ""))
        
        slide_width = self.prs.slide_width
        slide_height = self.prs.slide_height
        margin = Inches(1)
        
        usable_width = slide_width - (2 * margin)
        usable_height = slide_height - Inches(2)
        
        # Left side: Text
        tx_box = slide.shapes.add_textbox(margin, Inches(2), usable_width / 2 - Inches(0.5), usable_height)
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.add_paragraph()
        p.text = content.get("text", "")
        self.set_font(p.font, size=Pt(18))
        
        # Right side: Image Placeholder (Grey Box)
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            margin + usable_width / 2 + Inches(0.5), 
            Inches(2), 
            usable_width / 2 - Inches(0.5), 
            usable_height - Inches(1)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = RGBColor(220, 220, 220)
        shape.line.color.rgb = RGBColor(200, 200, 200)
        
        # Add text indicating it's an image placeholder
        tf_placeholder = shape.text_frame
        p_placeholder = tf_placeholder.add_paragraph()
        p_placeholder.text = "[ Add Image Here ]"
        p_placeholder.alignment = PP_ALIGN.CENTER
        self.set_font(p_placeholder.font, size=Pt(18), color=RGBColor(100, 100, 100))
