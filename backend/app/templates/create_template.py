from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import os
from pathlib import Path

def create_base_template(output_path: str):
    prs = Presentation()
    
    # We will modify the existing blank presentation to have our layouts
    # python-pptx starts with 11 default layouts, but we'll adapt them.
    # Layout indices (0-indexed in prs.slide_layouts):
    # 0: Title Slide
    # 1: Title and Content (useful for bullets)
    # 2: Section Header (useful for section-divider)
    # 3: Two Content (useful for two-column)
    # 5: Title Only (useful for hybrids)
    # 6: Blank (useful for blank)
    
    # Let's adjust master font
    # Note: true master slide adjustment in python-pptx is limited,
    # so we will rely on the renderers to force font changes if necessary, 
    # but we can try to create a clean template.
    
    # For now, we will just save a blank presentation.
    # A true "base template" with customized master slides is usually created in PowerPoint
    # and saved as a .pptx, then loaded via Presentation('base_template.pptx').
    # But for programmatic generation, starting with the default and styling via renderers is safer
    # since python-pptx has limited master slide editing capabilities.
    
    prs.save(output_path)
    print(f"Template saved to {output_path}")

if __name__ == "__main__":
    current_dir = Path(__file__).parent
    output_file = current_dir / "base_template.pptx"
    create_base_template(str(output_file))
