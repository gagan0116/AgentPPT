from .base import BaseSlideRenderer
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

class QuoteRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        # We assume Title Only layout is used for Quote
        # Remove the title shape to center everything, or leave it blank
        if slide.shapes.title:
            slide.shapes.title.text = ""
            
        slide_width = self.prs.slide_width
        slide_height = self.prs.slide_height
        
        # Center the quote text
        tx_box = slide.shapes.add_textbox(Inches(1.5), Inches(2), slide_width - Inches(3), slide_height - Inches(4))
        tf = tx_box.text_frame
        tf.word_wrap = True
        
        p_quote = tf.add_paragraph()
        p_quote.text = f'"{content.get("quote", "")}"'
        p_quote.alignment = PP_ALIGN.CENTER
        self.set_font(p_quote.font, size=Pt(36), bold=True, color=RGBColor(15, 14, 34))
        
        p_attr = tf.add_paragraph()
        p_attr.text = f"- {content.get('attribution', '')}"
        p_attr.alignment = PP_ALIGN.CENTER
        self.set_font(p_attr.font, size=Pt(20), color=RGBColor(226, 205, 120)) # Gold
