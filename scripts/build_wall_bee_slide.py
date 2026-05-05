"""Generate wall-bee-slide.pptx — editable 16:9 PowerPoint slide of the
Wall-Bee functional decomposition.

Layout: 5-column card stack with F4 expanded inline as two sub-columns.
Run: python scripts/build_wall_bee_slide.py
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Pt

# --- Slide canvas (16:9, 13.333" x 7.5") -------------------------------------
SLIDE_W = Emu(12192000)   # 13.333"
SLIDE_H = Emu(6858000)    # 7.5"

# Palette ---------------------------------------------------------------------
BG = RGBColor(0xF5, 0xE9, 0xD5)
CARD = RGBColor(0xFF, 0xF5, 0xE0)
ROOT = RGBColor(0xF0, 0xDF, 0xC0)
STROKE = RGBColor(0x8A, 0x6A, 0x3A)
STROKE_ROOT = RGBColor(0x6F, 0x50, 0x28)
TEXT = RGBColor(0x2A, 0x2A, 0x2A)
META = RGBColor(0x6F, 0x50, 0x28)

# SVG-coord mapping: SVG is 1920x1080. Slide is 12192000 x 6858000 EMU.
# 1 svg-px = 6350 EMU (12192000 / 1920) horizontally
# 1 svg-px = 6350 EMU (6858000 / 1080) vertically
PX = 6350


def emu(svg_px: float) -> Emu:
    return Emu(int(svg_px * PX))


def add_rect(slide, x, y, w, h, fill, stroke, stroke_w=1.5, radius_pct=0.06):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, emu(x), emu(y), emu(w), emu(h)
    )
    # Tweak corner radius (rounded-rect adjustment value 0..50000 in OOXML;
    # python-pptx exposes via shape.adjustments)
    shape.adjustments[0] = radius_pct
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    shape.line.color.rgb = stroke
    shape.line.width = Pt(stroke_w)
    shape.shadow.inherit = False
    tf = shape.text_frame
    tf.margin_left = Emu(40000)
    tf.margin_right = Emu(40000)
    tf.margin_top = Emu(20000)
    tf.margin_bottom = Emu(20000)
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


def set_text(shape, lines, font_size, bold=False, color=TEXT):
    tf = shape.text_frame
    tf.clear()
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = PP_ALIGN.CENTER
        run = para.add_run()
        run.text = line
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Segoe UI"


def add_line(slide, x1, y1, x2, y2, color=STROKE, weight_pt=1.5):
    line = slide.shapes.add_connector(1, emu(x1), emu(y1), emu(x2), emu(y2))
    line.line.color.rgb = color
    line.line.width = Pt(weight_pt)
    return line


def add_textbox(slide, x, y, w, h, lines, size, color, italic=False, anchor="start"):
    tb = slide.shapes.add_textbox(emu(x), emu(y), emu(w), emu(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if anchor == "end":
            p.alignment = PP_ALIGN.RIGHT
        elif anchor == "middle":
            p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.italic = italic
        run.font.color.rgb = color
        run.font.name = "Segoe UI"
    return tb


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    blank_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(blank_layout)

    # Background ----------------------------------------------------------
    bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H
    )
    bg.fill.solid()
    bg.fill.fore_color.rgb = BG
    bg.line.fill.background()

    # Slide-title meta (top-left) ----------------------------------------
    add_textbox(
        slide, 60, 18, 800, 30,
        ["Wall-Bee — Functional Decomposition"],
        size=14, color=META, italic=True
    )

    # ROOT card -----------------------------------------------------------
    root = add_rect(slide, 760, 60, 400, 110, ROOT, STROKE_ROOT, stroke_w=2)
    set_text(root, ["Wall-Bee"], font_size=36, bold=True)

    # Trunk connectors: root → L1 bus
    # vertical drop from root
    add_line(slide, 960, 170, 960, 210)
    # horizontal bus
    add_line(slide, 220, 210, 1700, 210)
    # vertical drops to each L1 column
    for cx in (220, 560, 900, 1300, 1700):
        add_line(slide, cx, 210, cx, 250)

    # ==================== L1 cards ======================================
    l1 = [
        # (x, w, center_x, lines)
        (60, 320, 220, ["F1  Interact with operator", "(HMI)"]),
        (400, 320, 560, ["F2  Navigate through", "greenhouse"]),
        (740, 320, 900, ["F3  Perceive greenhouse", "and tulips"]),
        (1080, 440, 1300, ["F4  Inspect and harvest", "selected tulip"]),
        (1540, 320, 1700, ["F5  Record and report", "system state"]),
    ]
    for x, w, cx, lines in l1:
        c = add_rect(slide, x, 250, w, 130, CARD, STROKE)
        set_text(c, lines, font_size=14, bold=True)

    # ==================== F1 leaves =====================================
    add_line(slide, 220, 380, 220, 440)
    f1_leaves = [
        ["F1.1  Receive mission", "commands"],
        ["F1.2  Provide status", "feedback"],
        ["F1.3  Enable manual override", "/ teleoperation"],
    ]
    for i, lines in enumerate(f1_leaves):
        y = 440 + i * 120
        c = add_rect(slide, 60, y, 320, 100, CARD, STROKE)
        set_text(c, lines, font_size=13)
        if i < len(f1_leaves) - 1:
            add_line(slide, 220, y + 100, 220, y + 120)

    # ==================== F2 leaves =====================================
    add_line(slide, 560, 380, 560, 440)
    f2_leaves = [
        ["F2.1  Map environment and", "localize robot"],
        ["F2.2  Detect obstacles"],
        ["F2.3  Plan and follow", "collision-free path"],
    ]
    for i, lines in enumerate(f2_leaves):
        y = 440 + i * 120
        c = add_rect(slide, 400, y, 320, 100, CARD, STROKE)
        set_text(c, lines, font_size=13)
        if i < len(f2_leaves) - 1:
            add_line(slide, 560, y + 100, 560, y + 120)

    # ==================== F3 leaves =====================================
    add_line(slide, 900, 380, 900, 440)
    f3_leaves = [
        ["F3.1  Sense greenhouse", "conditions (apriltags)"],
        ["F3.2  Detect individual", "tulips"],
        ["F3.3  Extract tulip features"],
    ]
    for i, lines in enumerate(f3_leaves):
        y = 440 + i * 120
        c = add_rect(slide, 740, y, 320, 100, CARD, STROKE)
        set_text(c, lines, font_size=13)
        if i < len(f3_leaves) - 1:
            add_line(slide, 900, y + 100, 900, y + 120)

    # ==================== F4 sub-tree ===================================
    # F4 trunk splits to F4.1 and F4.2
    add_line(slide, 1300, 380, 1300, 410)
    add_line(slide, 1195, 410, 1415, 410)
    add_line(slide, 1195, 410, 1195, 440)
    add_line(slide, 1415, 410, 1415, 440)

    # F4.1 sub-header + leaves
    h41 = add_rect(slide, 1090, 440, 210, 80, CARD, STROKE)
    set_text(h41, ["F4.1  Assess", "tulip status"], font_size=12, bold=True)

    f41_leaves = [
        ["F4.1.1  Classify tulip", "readiness"],
        ["F4.1.2  Detect", "defects"],
        ["F4.1.3  Select tulip", "for cutting"],
    ]
    add_line(slide, 1195, 520, 1195, 545)
    for i, lines in enumerate(f41_leaves):
        y = 545 + i * 100
        c = add_rect(slide, 1090, y, 210, 80, CARD, STROKE)
        set_text(c, lines, font_size=11)
        if i < len(f41_leaves) - 1:
            add_line(slide, 1195, y + 80, 1195, y + 100)

    # F4.2 sub-header + leaves
    h42 = add_rect(slide, 1310, 440, 210, 80, CARD, STROKE)
    set_text(h42, ["F4.2  Harvest", "selected tulip"], font_size=12, bold=True)

    f42_leaves = [
        ["F4.2.1  Estimate", "cutting pose"],
        ["F4.2.2  Plan arm /", "gripper motion"],
        ["F4.2.3  Execute harvest", "(grasp / stabilize)"],
    ]
    add_line(slide, 1415, 520, 1415, 545)
    for i, lines in enumerate(f42_leaves):
        y = 545 + i * 100
        c = add_rect(slide, 1310, y, 210, 80, CARD, STROKE)
        set_text(c, lines, font_size=11)
        if i < len(f42_leaves) - 1:
            add_line(slide, 1415, y + 80, 1415, y + 100)

    # ==================== F5 leaves =====================================
    add_line(slide, 1700, 380, 1700, 440)
    f5_leaves = [
        ["F5.1  Update digital twin"],
        ["F5.2  Store plant and task", "data"],
        ["F5.3  Report errors, alerts,", "robot health & energy levels"],
    ]
    for i, lines in enumerate(f5_leaves):
        y = 440 + i * 120
        c = add_rect(slide, 1540, y, 320, 100, CARD, STROKE)
        set_text(c, lines, font_size=13)
        if i < len(f5_leaves) - 1:
            add_line(slide, 1700, y + 100, 1700, y + 120)

    # Footer meta
    add_textbox(
        slide, 1100, 1040, 760, 28,
        ["5 main functions  •  26 nodes  •  F4 expanded inline"],
        size=12, color=META, italic=True, anchor="end"
    )

    out_path = Path(__file__).resolve().parent.parent / "wall-bee-slide.pptx"
    prs.save(str(out_path))
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
