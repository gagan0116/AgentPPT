from .base import BaseSlideRenderer
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

class TimelineRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        self.format_heading(title, content.get("heading", ""))
        
        milestones = content.get("milestones", [])
        if not milestones:
            return
            
        num = len(milestones)
        margin_x = Inches(1)
        slide_width = self.prs.slide_width
        usable_width = slide_width - (2 * margin_x)
        spacing = usable_width / max(1, (num - 1)) if num > 1 else usable_width / 2
        
        line_y = Inches(3.5)
        
        # Draw horizontal line
        connector = slide.shapes.add_connector(
            MSO_CONNECTOR.STRAIGHT, margin_x, line_y, slide_width - margin_x, line_y
        )
        connector.line.color.rgb = RGBColor(226, 205, 120) # Gold
        connector.line.width = Pt(3)
        
        for i, m in enumerate(milestones):
            x = margin_x + (i * spacing) if num > 1 else margin_x + spacing
            
            # Draw circle marker (using a small oval shape)
            marker_size = Inches(0.2)
            shape = slide.shapes.add_shape(
                MSO_SHAPE.OVAL, x - (marker_size/2), line_y - (marker_size/2), marker_size, marker_size
            )
            shape.fill.solid()
            shape.fill.fore_color.rgb = RGBColor(15, 14, 34)
            shape.line.color.rgb = RGBColor(226, 205, 120)
            shape.line.width = Pt(2)
            
            # Title above or below
            is_top = (i % 2 == 0)
            text_y = line_y - Inches(1.2) if is_top else line_y + Inches(0.4)
            
            tx_box = slide.shapes.add_textbox(x - Inches(1), text_y, Inches(2), Inches(1))
            tf = tx_box.text_frame
            tf.word_wrap = True
            
            p1 = tf.add_paragraph()
            p1.text = m.get("title", "")
            self.set_font(p1.font, size=Pt(16), bold=True)
            
            p2 = tf.add_paragraph()
            p2.text = m.get("description", "")
            self.set_font(p2.font, size=Pt(12), color=RGBColor(100, 100, 100))
