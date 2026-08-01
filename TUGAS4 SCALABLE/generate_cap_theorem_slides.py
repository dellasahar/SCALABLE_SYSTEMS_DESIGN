import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_cap_presentation(output_filename="CAP_Theorem_Presentation.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme Colors (Slate & Indigo Palette)
    COLOR_BG_LIGHT = RGBColor(255, 255, 255)
    COLOR_BG_DARK = RGBColor(15, 23, 42)
    COLOR_PRIMARY = RGBColor(79, 70, 229)
    COLOR_CARD_BG = RGBColor(248, 250, 252)
    COLOR_CARD_BORDER = RGBColor(226, 232, 240)

    # Slide 1: Title Slide
    slide1 = prs.slides.add_slide(blank_layout)
    title_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.33), Inches(2.0))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "Teorema CAP dalam Sistem Terdistribusi"
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY

    prs.save(output_filename)
    print(f"[SUCCESS] Presentasi berhasil dibuat: {output_filename}")

if __name__ == "__main__":
    create_cap_presentation()