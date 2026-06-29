from .base import BaseSlideRenderer
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

class StatsGridRenderer(BaseSlideRenderer):
    def render(self, slide, content):
        title = slide.shapes.title
        self.format_heading(title, content.get("heading", ""))
        
        stats = content.get("stats", [])
        if not stats:
            return
            
        num_stats = len(stats)
        cols = 2 if num_stats <= 4 else 3
        rows = (num_stats + cols - 1) // cols
        
        slide_width = self.prs.slide_width
        slide_height = self.prs.slide_height
        
        margin_x = Inches(1)
        margin_top = Inches(1.5)
        margin_bottom = Inches(1)
        
        usable_width = slide_width - (2 * margin_x)
        usable_height = slide_height - margin_top - margin_bottom
        
        cell_width = usable_width / cols
        cell_height = usable_height / rows
        
        for i, stat in enumerate(stats):
            r = i // cols
            c = i % cols
            
            x = margin_x + (c * cell_width)
            y = margin_top + (r * cell_height)
            
            # Value
            tx_box = slide.shapes.add_textbox(x, y, cell_width, cell_height * 0.6)
            tf = tx_box.text_frame
            tf.word_wrap = True
            p = tf.add_paragraph()
            p.text = stat.get("value", "")
            self.set_font(p.font, size=Pt(44), bold=True, color=RGBColor(226, 205, 120)) # Gold primary
            
            # Label
            tx_box_label = slide.shapes.add_textbox(x, y + (cell_height * 0.5), cell_width, cell_height * 0.4)
            tf_label = tx_box_label.text_frame
            tf_label.word_wrap = True
            p_label = tf_label.add_paragraph()
            p_label.text = stat.get("label", "")
            self.set_font(p_label.font, size=Pt(18), color=RGBColor(80, 80, 80))
