# -*- coding: utf-8 -*-
"""
Run python build_slides.py to sync thesis-slide.pptx and script-thesis.md.
Uses Desktop/notes.md (override via THESIS_NOTES). Accepts both the 22+5 source
and the updated 21+5 deck. The Auction introduction is removed only once.
The separate --legacy option rebuilds the archived defense_slides.pptx.
16:9 widescreen, UET-VNU palette, 19 main slides (12 min) + 4 backup slides.
"""

import os
import sys
from pathlib import Path


def sync_defense():
    """Build the current 21+5 presentation in place from notes.md and the UET deck."""
    import shutil
    import subprocess
    import tempfile

    folder = Path(__file__).resolve().parent
    skills = Path.home() / ".codex/plugins/cache/openai-primary-runtime/presentations"
    if not os.getenv("SKILL_DIR"):
        helpers = list(skills.glob("*/skills/presentations/container_tools/artifact_tool_utils.mjs"))
        if helpers:
            os.environ["SKILL_DIR"] = str(max(helpers, key=lambda f: f.stat().st_mtime).parents[1])
    if os.name == "nt" and not os.getenv("RUNTIME_NODE_MODULES"):
        location = subprocess.run(
            ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
             "Get-AppxPackage 'OpenAI.CodexPrimaryRuntime*' | Sort-Object Version -Descending | "
             "Select-Object -First 1 -ExpandProperty InstallLocation"],
            capture_output=True, text=True, check=True).stdout.strip()
        if location:
            runtime = Path(location) / "dependencies"
            os.environ.setdefault("RUNTIME_NODE", str(runtime / "node/bin/node.exe"))
            os.environ["RUNTIME_NODE_MODULES"] = str(runtime / "node/node_modules")
            os.environ.setdefault("RUNTIME_PYTHON", str(runtime / "python/python.exe"))
    node = os.getenv("RUNTIME_NODE") or shutil.which("node")
    if not node:
        raise SystemExit("Set RUNTIME_NODE to the Node executable with @oai/artifact-tool and jszip.")
    with tempfile.TemporaryDirectory(prefix="jcm2use-") as tmp:
        root = Path(tmp)
        src = folder / "sync_defense.mjs"
        modules = os.environ.get("RUNTIME_NODE_MODULES")
        if modules:
            link = root / "node_modules"
            if os.name == "nt":
                subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                                "New-Item -ItemType Junction -Path $env:LINK_DIR -Target $env:RUNTIME_NODE_MODULES | Out-Null"],
                               env=dict(os.environ, LINK_DIR=str(link)), check=True)
            else:
                link.symlink_to(modules, target_is_directory=True)
            src = Path(shutil.copy2(src, root))
        subprocess.run([node, "--check", str(src)], check=True)
        subprocess.run([node, str(src), str(folder), tmp], check=True)


if __name__ == "__main__" and sys.argv[1:] != ["--legacy"]:
    sync_defense()
    sys.exit(0)


# Archived 19+4 draft, only used for --legacy.
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from pptx.oxml import parse_xml

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
OUT_PPTX = os.path.join(BASE_DIR, "defense_slides.pptx")

# Slide dimensions: 16:9 (13.333 in x 7.5 in)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

# UET-VNU Color Palette
NAVY = RGBColor(0x00, 0x33, 0x66)       # #003366 Primary
BLUE = RGBColor(0x00, 0x66, 0xCC)       # #0066CC Secondary
BLUE_SOFT = RGBColor(0xEB, 0xF3, 0xFC)
GREEN = RGBColor(0x1B, 0x7F, 0x3B)      # #1B7F3B APPROVE / FULFILLED
GREEN_SOFT = RGBColor(0xEC, 0xFD, 0xF5)
RED = RGBColor(0xC6, 0x28, 0x28)        # #C62828 HOLD_FAILURE / VIOLATED
RED_SOFT = RGBColor(0xFE, 0xF2, 0xF2)
AMBER = RGBColor(0xD9, 0x77, 0x06)      # #D97706 HOLD_UNVERIFIED / PENDING
AMBER_SOFT = RGBColor(0xFF, 0xFB, 0xEB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)   # #F8FAFC
INK = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x64, 0x74, 0x8B)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
BORDER_SOFT = RGBColor(0xE2, 0xE8, 0xF0)
CODE_BG = RGBColor(0x0F, 0x17, 0x2A)
CODE_FG = RGBColor(0xE2, 0xE8, 0xF0)

FONT_MAIN = "Arial"
FONT_MONO = "Consolas"

IMAGE_AUDIT = []


def asset(name: str) -> str:
    path = os.path.join(ASSETS_DIR, name)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Missing asset: {path}")
    return path


def set_slide_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_notes(slide, text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text.strip()


def add_rect(slide, x, y, w, h, fill_color=None, line_color=None, line_pt=1.0, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.shadow.inherit = False
    if rounded:
        shp.adjustments[0] = 0.04
    if fill_color is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_color
    else:
        shp.fill.background()
    if line_color is not None:
        shp.line.color.rgb = line_color
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()
    return shp


def add_textbox(slide, x, y, w, h, text="", font_size=15, bold=False, italic=False,
                color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, font_name=FONT_MAIN):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    if text:
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = text
        r.font.name = font_name
        r.font.size = Pt(font_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = color
    return tb


def add_runs(p, segments, default_size=15, default_color=INK):
    """Add rich formatted runs: list of (text, {bold, italic, color, size, mono})."""
    for seg in segments:
        txt = seg[0]
        opts = seg[1] if len(seg) > 1 else {}
        r = p.add_run()
        r.text = txt
        r.font.name = FONT_MONO if opts.get("mono") else FONT_MAIN
        r.font.size = Pt(opts.get("size", default_size))
        r.font.bold = opts.get("bold", False)
        r.font.italic = opts.get("italic", False)
        r.font.color.rgb = opts.get("color", default_color)


def add_bullet_list(slide, x, y, w, h, items, font_size=15.5, space_after=10, bullet_char="▪ "):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.02)
    tf.margin_bottom = Inches(0.02)
    for idx, segments in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.2
        if bullet_char:
            add_runs(p, [(bullet_char, {"bold": True, "color": BLUE, "size": font_size})], font_size)
        add_runs(p, segments, font_size)
    return tb


def add_badge(slide, x, y, w, h, text, bg_color=NAVY, fg_color=WHITE, font_size=11):
    shp = add_rect(slide, x, y, w, h, fill_color=bg_color, line_color=None, rounded=True)
    shp.shadow.inherit = False
    shp.adjustments[0] = 0.25
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT_MAIN
    r.font.size = Pt(font_size)
    r.font.bold = True
    r.font.color.rgb = fg_color
    return shp


def add_picture_fit(slide, slide_label, img_name, x, y, max_w, max_h, frame_color=BORDER):
    """Insert image preserving exact aspect ratio, centered inside (x, y, max_w, max_h)."""
    path = asset(img_name)
    with Image.open(path) as im:
        px_w, px_h = im.size
    ratio = px_w / px_h
    box_ratio = max_w / max_h
    if ratio >= box_ratio:
        w = max_w
        h = w / ratio
    else:
        h = max_h
        w = h * ratio
    dx = x + (max_w - w) / 2.0
    dy = y + (max_h - h) / 2.0
    if frame_color is not None:
        add_rect(slide, dx - 0.03, dy - 0.03, w + 0.06, h + 0.06,
                 fill_color=WHITE, line_color=frame_color, line_pt=0.9, rounded=False)
    pic = slide.shapes.add_picture(path, Inches(dx), Inches(dy), width=Inches(w), height=Inches(h))
    IMAGE_AUDIT.append((slide_label, os.path.join("6, Slide", "assets", img_name), f"{px_w}x{px_h}"))
    return pic, (dx, dy, w, h)


def add_chrome(slide, title, section_label, slide_num_label, bg_color=BG_LIGHT):
    """Consistent header & footer for content and backup slides."""
    set_slide_bg(slide, bg_color)
    # Top slim accent bar
    add_rect(slide, 0, 0, 13.333, 0.07, fill_color=NAVY)
    # Header area
    add_rect(slide, 0, 0.07, 13.333, 0.96, fill_color=WHITE)
    add_rect(slide, 0, 1.03, 13.333, 0.015, fill_color=BORDER_SOFT)

    # Section pill
    add_badge(slide, 0.55, 0.19, 2.75, 0.27, section_label, bg_color=BLUE_SOFT, fg_color=BLUE, font_size=10)
    # Slide title
    add_textbox(slide, 0.55, 0.48, 11.4, 0.50, title, font_size=22, bold=True, color=NAVY)

    # Top-right UET logo
    logo_path = asset("logo_uet.png")
    slide.shapes.add_picture(logo_path, Inches(12.22), Inches(0.18), width=Inches(0.68), height=Inches(0.68))

    # Footer (minimal: UET-VNU on left, page number on right)
    add_rect(slide, 0.55, 7.06, 12.23, 0.012, fill_color=BORDER_SOFT)
    add_textbox(slide, 0.55, 7.11, 2.5, 0.28, "UET-VNU",
                font_size=10.5, bold=True, color=MUTED, align=PP_ALIGN.LEFT)
    add_textbox(slide, 10.28, 7.11, 2.5, 0.28, slide_num_label,
                font_size=10.5, bold=True, color=NAVY, align=PP_ALIGN.RIGHT)


def set_cell_border(cell, border_color="CBD5E1", border_width="6350"):
    tcPr = cell._tc.get_or_add_tcPr()
    for edge in ("lnL", "lnR", "lnT", "lnB"):
        ln = tcPr.find(qn(f"a:{edge}"))
        if ln is not None:
            tcPr.remove(ln)
        ln_xml = parse_xml(
            f'<a:{edge} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" w="{border_width}" cap="flat" cmpd="sng" algn="ctr">'
            f'<a:solidFill><a:srgbClr val="{border_color}"/></a:solidFill>'
            f'</a:{edge}>'
        )
        tcPr.append(ln_xml)


def format_table_cell(cell, segments, bg_color=WHITE, align=PP_ALIGN.LEFT, default_size=13, border_hex="CBD5E1"):
    cell.fill.solid()
    cell.fill.fore_color.rgb = bg_color
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = Inches(0.09)
    cell.margin_right = Inches(0.09)
    cell.margin_top = Inches(0.05)
    cell.margin_bottom = Inches(0.05)
    set_cell_border(cell, border_color=border_hex)
    tf = cell.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    add_runs(p, segments, default_size=default_size)


def add_card_with_header(slide, x, y, w, h, title, accent_color=NAVY, bg_color=WHITE):
    add_rect(slide, x, y, w, h, fill_color=bg_color, line_color=BORDER, line_pt=0.9, rounded=False)
    add_rect(slide, x, y, w, 0.08, fill_color=accent_color, rounded=False)
    add_textbox(slide, x + 0.16, y + 0.14, w - 0.32, 0.40, title, font_size=16, bold=True, color=accent_color)


# =============================================================================
# SLIDE BUILDERS (1..19 + Backup 1..3)
# =============================================================================

def build_slide_01_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)
    # Left navy accent column
    add_rect(slide, 0, 0, 0.42, 7.5, fill_color=NAVY)
    add_rect(slide, 0.42, 0, 0.10, 7.5, fill_color=BLUE)
    # Bottom navy footer band
    add_rect(slide, 0.52, 6.72, 12.813, 0.78, fill_color=NAVY)

    # Top institution header + UET logo
    logo_path = asset("logo_uet.png")
    slide.shapes.add_picture(logo_path, Inches(0.95), Inches(0.55), width=Inches(1.18), height=Inches(1.18))
    IMAGE_AUDIT.append(("Slide 1", os.path.join("6, Slide", "assets", "logo_uet.png"), "640x640"))

    add_textbox(slide, 2.32, 0.65, 9.5, 0.40, "ĐẠI HỌC QUỐC GIA HÀ NỘI", font_size=15, bold=True, color=MUTED)
    add_textbox(slide, 2.32, 1.00, 9.5, 0.45, "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ — KHOA CÔNG NGHỆ THÔNG TIN",
                font_size=17, bold=True, color=NAVY)

    # Badge
    add_badge(slide, 0.95, 2.15, 4.30, 0.38, "BẢO VỆ KHÓA LUẬN TỐT NGHIỆP · JCM2USE",
              bg_color=BLUE_SOFT, fg_color=BLUE, font_size=11.5)

    # Main Thesis Title
    add_textbox(slide, 0.95, 2.70, 11.6, 1.85,
                "NGHIÊN CỨU MỞ RỘNG CÔNG CỤ USE HỖ TRỢ\nĐẶC TẢ VÀ KIỂM CHỨNG HỆ THỐNG ĐA TÁC TỬ",
                font_size=30, bold=True, color=NAVY)

    # Accent divider
    add_rect(slide, 0.95, 4.72, 2.4, 0.06, fill_color=BLUE)

    # Metadata block
    tb = add_textbox(slide, 0.95, 5.02, 11.2, 1.35)
    tf = tb.text_frame
    p1 = tf.paragraphs[0]
    p1.space_after = Pt(8)
    add_runs(p1, [
        ("Sinh viên thực hiện: ", {"size": 17, "color": MUTED}),
        ("Nguyễn Trung Nghĩa", {"size": 18, "bold": True, "color": INK}),
        ("   ·   Khóa QH-2023-K68I-IT20", {"size": 16, "color": MUTED}),
    ])
    p2 = tf.add_paragraph()
    add_runs(p2, [
        ("Giảng viên hướng dẫn: ", {"size": 17, "color": MUTED}),
        ("PGS. TS. Đặng Đức Hạnh", {"size": 18, "bold": True, "color": NAVY}),
    ])

    add_textbox(slide, 0.95, 6.90, 11.8, 0.42,
                "Hà Nội, năm 2026",
                font_size=14, bold=False, color=WHITE)

    set_notes(slide, """Kính thưa Quý Thầy, Cô trong Hội đồng chấm khóa luận tốt nghiệp. Em tên là Nguyễn Trung Nghĩa, sinh viên lớp K68I-IT20. Dưới sự hướng dẫn của Phó Giáo sư, Tiến sĩ Đặng Đức Hạnh, hôm nay em xin phép trình bày đề tài khóa luận: “Nghiên cứu mở rộng công cụ USE hỗ trợ đặc tả và kiểm chứng hệ thống đa tác tử”.""")


def build_slide_02_agenda(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Nội dung trình bày", "MỞ ĐẦU", "2 / 19")

    items = [
        ("01", "Đặt vấn đề & Câu hỏi nghiên cứu", "Bối cảnh MAS, thách thức kiểm chứng và 3 câu hỏi RQ1–RQ3", NAVY),
        ("02", "Phương pháp JCM2USE", "CSL, iStar mở rộng, đồng bộ trạng thái & đánh giá kiểm chứng", BLUE),
        ("03", "Triển khai & Thực nghiệm", "Kiến trúc plugin USE-JaCaMo & đánh giá 4 kịch bản TN01–TN04", GREEN),
        ("04", "Kết luận & Đóng góp", "Đóng góp chính, hạn chế và hướng phát triển", NAVY),
    ]
    start_x = 0.58
    card_w = 2.82
    gap = 0.30
    for i, (num, title, desc, col) in enumerate(items):
        cx = start_x + i * (card_w + gap)
        add_rect(slide, cx, 1.85, card_w, 4.35, fill_color=WHITE, line_color=BORDER, line_pt=1.0, rounded=True)
        add_rect(slide, cx, 1.85, card_w, 0.12, fill_color=col)
        add_badge(slide, cx + 0.25, 2.25, 0.72, 0.56, num, bg_color=col, fg_color=WHITE, font_size=20)
        add_textbox(slide, cx + 0.22, 3.05, card_w - 0.44, 1.05, title, font_size=18.5, bold=True, color=NAVY)
        add_rect(slide, cx + 0.25, 4.18, 0.85, 0.04, fill_color=BLUE)
        add_textbox(slide, cx + 0.22, 4.40, card_w - 0.44, 1.45, desc, font_size=14.5, color=MUTED)
        if i < 3:
            arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                         Inches(cx + card_w + 0.05), Inches(3.88), Inches(0.20), Inches(0.24))
            arr.fill.solid()
            arr.fill.fore_color.rgb = BLUE
            arr.line.fill.background()

    set_notes(slide, """Bài trình bày của em gồm bốn phần chính: đầu tiên là đặt vấn đề và các câu hỏi nghiên cứu; thứ hai là phương pháp JCM2USE mà em đề xuất; thứ ba là kiến trúc triển khai công cụ cùng các kết quả thực nghiệm; và cuối cùng là tổng kết đóng góp cũng như hướng phát triển của đề tài.""")


def build_slide_03_context(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Bối cảnh: Hệ thống đa tác tử (MAS) & Nền tảng JaCaMo", "1. ĐẶT VẤN ĐỀ", "3 / 19")

    # Left: 3 concise bullets inside clean cards
    bullets = [
        ("MAS là gì?", "Tập hợp tác tử tự chủ, tương tác và phối hợp đạt mục tiêu chung.", NAVY),
        ("Nền tảng JaCaMo", "Tích hợp 3 chiều: Jason (Tác tử) · CArtAgO (Môi trường) · Moise (Tổ chức).", BLUE),
        ("Tính cấp thiết", "Ứng dụng rộng rãi (robot tự hành, lưới điện vi mô, tác tử AI/LLM) → đòi hỏi độ tin cậy cao lúc vận hành.", GREEN),
    ]
    for i, (head, body, col) in enumerate(bullets):
        cy = 1.45 + i * 1.72
        add_rect(slide, 0.55, cy, 6.25, 1.45, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
        add_rect(slide, 0.55, cy, 0.10, 1.45, fill_color=col)
        add_textbox(slide, 0.82, cy + 0.16, 5.8, 0.40, head, font_size=17, bold=True, color=col)
        add_textbox(slide, 0.82, cy + 0.60, 5.8, 0.72, body, font_size=15, color=INK)

    # Right: Clean 3-circle JaCaMo diagram
    add_rect(slide, 7.10, 1.45, 5.68, 4.90, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
    add_textbox(slide, 7.25, 1.62, 5.38, 0.38, "Kiến trúc 3 chiều của JaCaMo", font_size=16, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

    circles = [
        (8.92, 2.25, 2.05, 1.55, "Jason\n(Tác tử BDI)", "Kế hoạch, niềm tin, ý định", NAVY, BLUE_SOFT),
        (7.55, 4.05, 2.15, 1.55, "CArtAgO\n(Môi trường)", "Hiện vật & thuộc tính quan sát", BLUE, BLUE_SOFT),
        (10.18, 4.05, 2.15, 1.55, "Moise\n(Tổ chức)", "Nhóm, vai trò & lược đồ", GREEN, GREEN_SOFT),
    ]
    # Connecting triangle lines behind circles
    for (x1, y1, x2, y2) in [(9.95, 3.05, 8.62, 4.75), (9.95, 3.05, 11.25, 4.75), (8.62, 4.82, 11.25, 4.82)]:
        conn = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        conn.line.color.rgb = BORDER
        conn.line.width = Pt(2.2)

    for (cx, cy, cw, ch, title, sub, stroke, fill) in circles:
        ov = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx), Inches(cy), Inches(cw), Inches(ch))
        ov.fill.solid()
        ov.fill.fore_color.rgb = fill
        ov.line.color.rgb = stroke
        ov.line.width = Pt(2.0)
        tf = ov.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p1 = tf.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        add_runs(p1, [(title, {"bold": True, "size": 14.5, "color": stroke})])
        p2 = tf.add_paragraph()
        p2.alignment = PP_ALIGN.CENTER
        add_runs(p2, [(sub, {"size": 11.5, "color": INK})])

    add_badge(slide, 9.02, 3.88, 1.85, 0.42, "JaCaMo", bg_color=NAVY, fg_color=WHITE, font_size=13)
    add_textbox(slide, 7.25, 5.82, 5.38, 0.38, "Nguồn dữ liệu runtime đa chiều cần giám sát đồng thời",
                font_size=12.5, italic=True, color=MUTED, align=PP_ALIGN.CENTER)

    set_notes(slide, """Trước hết, để dễ hình dung về hệ thống đa tác tử, Thầy Cô có thể liên tưởng đến một đội robot tự hành trong kho hàng thông minh hay một đội xe tự lái đang di chuyển cùng nhau. Thay vì có một bộ não trung tâm điều khiển từng bước, mỗi thành phần — gọi là một tác tử — có khả năng tự suy nghĩ, tự ra quyết định và phối hợp với nhau để hoàn thành mục tiêu chung.

Để xây dựng những hệ thống như vậy một cách bài bản, nền tảng JaCaMo chia hệ thống thành ba góc nhìn rất tự nhiên như sơ đồ bên phải:
• Jason đóng vai trò “bộ não” của từng tác tử, quyết định xem khi gặp tình huống này thì nên làm gì.
• CArtAgO là “môi trường làm việc” chung chứa các công cụ, dữ liệu mà các tác tử cùng nhìn thấy và tương tác.
• Moise đóng vai trò “quy chế tổ chức”, quy định rõ ai thuộc nhóm nào và giữ vai trò gì.

Ngày nay, khi các hệ thống tự hành và các tác tử AI ngày càng phổ biến, việc bảo đảm hệ thống vận hành đúng đắn, không xảy ra sự cố ngoài ý muốn trở thành yêu cầu sống còn.""")


def build_slide_04_challenges(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Thách thức khi kiểm chứng hệ thống đa tác tử", "1. ĐẶT VẤN ĐỀ", "4 / 19")

    cards = [
        ("01", "Hành vi động & đan xen", NAVY,
         [("Tác tử tự quyết định; nhiều tiến trình chạy song song trong môi trường biến đổi liên tục.", {"size": 16})],
         "Khó bao quát trước khi chạy"),
        ("02", "Kiểm chứng đa chiều", BLUE,
         [("Cần kiểm tra đồng thời ", {"size": 16}), ("trạng thái dữ liệu", {"bold": True, "size": 16, "color": NAVY}),
          (", ", {"size": 16}), ("cấu trúc tổ chức", {"bold": True, "size": 16, "color": NAVY}),
          (" và ", {"size": 16}), ("tiến độ mục tiêu", {"bold": True, "size": 16, "color": NAVY}),
          (" theo lịch sử.", {"size": 16})],
         "Phải kết nối trạng thái ↔ mục tiêu"),
        ("03", "Bất định khi quan sát", AMBER,
         [("Dữ liệu lúc chạy có thể bị thiếu hụt → khó phân định chắc chắn đúng hay sai.", {"size": 16})],
         "Cần tách bạch lỗi logic vs thiếu dữ liệu"),
    ]
    w = 3.82
    gap = 0.38
    sx = 0.55
    for i, (num, title, col, segs, tag) in enumerate(cards):
        cx = sx + i * (w + gap)
        add_rect(slide, cx, 1.55, w, 4.95, fill_color=WHITE, line_color=BORDER, line_pt=1.0, rounded=True)
        add_rect(slide, cx, 1.55, w, 0.12, fill_color=col)
        add_badge(slide, cx + 0.25, 1.95, 0.65, 0.45, num, bg_color=col, fg_color=WHITE, font_size=15)
        add_textbox(slide, cx + 0.25, 2.55, w - 0.50, 0.72, title, font_size=19, bold=True, color=NAVY)
        add_rect(slide, cx + 0.25, 3.35, 1.1, 0.04, fill_color=col)
        tb = add_textbox(slide, cx + 0.25, 3.55, w - 0.50, 1.75)
        p = tb.text_frame.paragraphs[0]
        p.line_spacing = 1.28
        add_runs(p, segs)
        add_badge(slide, cx + 0.25, 5.75, w - 0.50, 0.44, tag,
                  bg_color=AMBER_SOFT if col == AMBER else BLUE_SOFT, fg_color=col, font_size=12)

    set_notes(slide, """Tuy nhiên, chính sự tự chủ và linh hoạt đó lại tạo ra ba thách thức lớn khi chúng ta muốn kiểm tra tính đúng đắn của hệ thống:
• Thứ nhất là hành vi động và đan xen: Nhiều tác tử cùng chạy song song, hành động xen kẽ trong môi trường thay đổi liên tục. Số tình huống có thể xảy ra lớn đến mức chúng ta không thể ngồi tính hết trước khi hệ thống chạy.
• Thứ hai là bài toán kiểm chứng đa chiều: Không chỉ cần biết dữ liệu hiện tại có hợp lệ hay không, ta còn phải biết tổ chức có phân công đúng vai trò không, và quan trọng nhất là liệu chuỗi hành động đó có đang đi đúng hướng tới mục tiêu chung theo lịch sử hay không.
• Thứ ba là sự bất định khi quan sát: Trong thực tế vận hành, dữ liệu thu thập được có lúc bị thiếu hụt. Nếu thiếu dữ liệu mà vội kết luận hệ thống sai thì không chính xác, nhưng bỏ qua thì lại mất an toàn — do đó cần tách bạch rõ giữa lỗi logic thực sự và tình huống chưa đủ dữ liệu để kết luận.""")


def build_slide_05_limitations(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Hạn chế của các nghiên cứu hiện có", "1. ĐẶT VẤN ĐỀ", "5 / 19")

    rows = [
        ["Hướng tiếp cận", "Kiểm chứng\nlúc chạy", "Dữ liệu &\nTổ chức", "Tiến độ mục tiêu\n(lịch sử)", "Phân biệt\nthiếu dữ liệu"],
        ["Model Checking (MCMAS)", "✗  (Trước chạy; bùng nổ trạng thái)", "△", "△", "✗"],
        ["RV4JaCa (JaCaMo)", "✓  (Giao thức)", "✗", "✗", "✗"],
        ["USE / OCL", "✗  (Tĩnh)", "△  (Chỉ dữ liệu, thiếu tổ chức)", "✗", "✗"],
        ["iStar / piStar", "✗  (Tĩnh)", "△  (Chỉ vai trò / ý định)", "✗  (Chưa gắn dữ liệu)", "✗"],
        ["JCM2USE (Đề xuất)", "✓", "✓  (CSL)", "✓  (iStar mở rộng)", "✓  (3 quyết định)"],
    ]

    tbl_shape = slide.shapes.add_table(len(rows), 5, Inches(0.55), Inches(1.32), Inches(12.23), Inches(4.42))
    tbl = tbl_shape.table
    col_widths = [2.85, 2.55, 2.55, 2.38, 1.90]
    for ci, cw in enumerate(col_widths):
        tbl.columns[ci].width = Inches(cw)

    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            if ri == 0:
                format_table_cell(cell, [(val, {"bold": True, "color": WHITE, "size": 13.5})],
                                  bg_color=NAVY, align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER)
            elif ri == len(rows) - 1:
                format_table_cell(cell, [(val, {"bold": True, "color": GREEN if ci > 0 else NAVY, "size": 14})],
                                  bg_color=GREEN_SOFT, align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER, border_hex="1B7F3B")
            else:
                bg = WHITE if ri % 2 == 1 else BG_LIGHT
                if ci == 0:
                    segs = [(val, {"bold": True, "color": INK, "size": 13.5})]
                else:
                    col = GREEN if val.startswith("✓") else (RED if val.startswith("✗") else AMBER)
                    segs = [(val, {"bold": True, "color": col, "size": 13})]
                format_table_cell(cell, segs, bg_color=bg, align=PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER)

    # Legend line below table
    add_textbox(slide, 0.55, 5.80, 12.23, 0.30,
                "✓: Hỗ trợ đầy đủ   ·   △: Hỗ trợ một phần   ·   ✗: Chưa hỗ trợ",
                font_size=12.5, bold=True, color=MUTED, align=PP_ALIGN.CENTER)

    # Bottom takeaway bar
    add_rect(slide, 0.55, 6.20, 12.23, 0.62, fill_color=BLUE_SOFT, line_color=BLUE, line_pt=1.0, rounded=True)
    add_textbox(slide, 0.72, 6.29, 11.89, 0.44,
                "Khoảng trống: Chưa có giải pháp thống nhất kết nối hợp lệ trạng thái với tiến độ mục tiêu lúc chạy.",
                font_size=15, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    set_notes(slide, """Nhìn vào bảng đối chiếu các hướng nghiên cứu hiện nay, có thể thấy mỗi công cụ mới chỉ giải quyết được một mảnh ghép riêng lẻ:
• Nhóm kiểm chứng mô hình như MCMAS kiểm tra trước khi chạy nên dễ gặp tình trạng bùng nổ số lượng trạng thái.
• Công cụ RV4JaCa giám sát được lúc hệ thống chạy, nhưng mới tập trung vào luồng trao đổi thông điệp giữa các tác tử chứ chưa gắn với dữ liệu nghiệp vụ và mục tiêu.
• Ngược lại, USE/OCL rất mạnh trong việc kiểm tra ràng buộc dữ liệu, còn iStar rất trực quan để mô tả mục tiêu, nhưng cả hai đều mới dừng ở mức phân tích tĩnh, chưa kết nối trực tiếp với dữ liệu đang biến đổi của hệ đa tác tử.

Khoảng trống lớn nhất chính là: chưa có một giải pháp thống nhất giúp vừa kiểm tra tính hợp lệ của trạng thái, vừa theo dõi tiến độ đạt mục tiêu ngay trong lúc hệ thống đang chạy.""")


def build_slide_06_rqs(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Câu hỏi nghiên cứu & Đóng góp cốt lõi", "1. ĐẶT VẤN ĐỀ", "6 / 19")

    rqs = [
        ("i) RQ1", "Bảo toàn & Cô lập",
         [("Làm thế nào bảo toàn ", {}), ("định danh", {"bold": True, "color": NAVY}),
          (", trạng thái, vai trò tổ chức và theo dõi độc lập mục tiêu khi nhiều phiên chạy xen kẽ?", {})],
         NAVY),
        ("ii) RQ2", "Phát hiện & Phân biệt",
         [("Làm thế nào phát hiện kịp thời vi phạm ", {}), ("mục tiêu theo lịch sử", {"bold": True, "color": RED}),
          (" và phân biệt lỗi logic với thiếu dữ liệu quan sát?", {})],
         RED),
        ("iii) RQ3", "Tính tái hiện",
         [("Làm thế nào bảo đảm kết quả kiểm chứng nhất quán và ", {}), ("tái hiện hoàn toàn", {"bold": True, "color": GREEN}),
          (" khi đánh giá lại vết đã lưu?", {})],
         GREEN),
    ]
    for i, (code, subtitle, segs, col) in enumerate(rqs):
        cy = 1.38 + i * 1.48
        add_rect(slide, 0.55, cy, 12.23, 1.28, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
        add_badge(slide, 0.78, cy + 0.24, 1.45, 0.44, code, bg_color=col, fg_color=WHITE, font_size=15)
        add_textbox(slide, 0.78, cy + 0.74, 2.15, 0.36, subtitle, font_size=12.5, bold=True, color=col)
        tb = add_textbox(slide, 2.75, cy + 0.26, 9.75, 0.80, anchor=MSO_ANCHOR.MIDDLE)
        p = tb.text_frame.paragraphs[0]
        p.line_spacing = 1.2
        add_runs(p, segs, default_size=16.5, default_color=INK)

    # Bottom solution box
    add_rect(slide, 0.55, 5.90, 12.23, 0.92, fill_color=NAVY, rounded=True)
    tb = add_textbox(slide, 0.80, 6.04, 11.7, 0.64, anchor=MSO_ANCHOR.MIDDLE)
    p = tb.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_runs(p, [
        ("Đóng góp: ", {"bold": True, "size": 16.5, "color": WHITE}),
        ("Phương pháp JCM2USE", {"bold": True, "size": 16.5, "color": RGBColor(0x93, 0xC5, 0xFD)}),
        ("  +  ", {"size": 16.5, "color": WHITE}),
        ("Plugin USE-JaCaMo", {"bold": True, "size": 16.5, "color": RGBColor(0x93, 0xC5, 0xFD)}),
        ("  +  ", {"size": 16.5, "color": WHITE}),
        ("Đánh giá trên bài toán Auction", {"bold": True, "size": 16.5, "color": RGBColor(0x93, 0xC5, 0xFD)}),
    ])

    set_notes(slide, """Từ khoảng trống đó, khóa luận tập trung trả lời ba câu hỏi nghiên cứu cốt lõi:
• Thứ nhất (RQ1): Khi có nhiều tiến trình cùng chạy xen kẽ trên một hệ thống, làm thế nào để nhận diện đúng từng tiến trình, không làm lẫn trạng thái hay tiến độ mục tiêu của tiến trình này sang tiến trình khác?
• Thứ hai (RQ2): Làm thế nào để phát hiện kịp thời các vi phạm mục tiêu dựa trên lịch sử vận hành, đồng thời phân biệt rạch ròi giữa vi phạm logic với trường hợp thiếu dữ liệu?
• Thứ ba (RQ3): Làm thế nào để kết quả kiểm chứng có tính nhất quán, cho phép đánh giá lại các vết thực thi đã lưu với độ chính xác tuyệt đối?

Để trả lời ba câu hỏi này, em đề xuất phương pháp JCM2USE, hiện thực hóa thành một phần mở rộng trên công cụ USE và kiểm chứng trên bài toán đấu giá ngược.""")


def build_slide_07_method_overview(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Tổng quan phương pháp JCM2USE", "2. PHƯƠNG PHÁP JCM2USE", "7 / 19")

    # Main figure (~70% width on left)
    add_picture_fit(slide, "Slide 7", "fig-2-1-method-overview.png", 0.55, 1.30, 8.20, 5.55, frame_color=BORDER)

    # Right 3 summary cards
    cards = [
        ("Đầu vào", "Đặc tả (CSL, iStar, XML)\n+ Ứng dụng JaCaMo\n+ Cấu hình .jcm & kịch bản", BLUE),
        ("4 bước cốt lõi", "(1) Nạp & Biên dịch\n(2) Thực thi & Chọn mốc\n(3) Chiếu CSL & Đồng bộ\n(4) Đánh giá đồng thời", NAVY),
        ("Đầu ra phản hồi", "APPROVE / HOLD (dừng + phản ví dụ)\nKết thúc hợp lệ → Nhất quán &\nTiến độ iStarSCN", GREEN),
    ]
    for i, (t, body, col) in enumerate(cards):
        cy = 1.30 + i * 1.90
        add_card_with_header(slide, 8.98, cy, 3.80, 1.72, t, accent_color=col)
        add_textbox(slide, 9.14, cy + 0.54, 3.48, 1.12, body, font_size=13.5, color=INK)

    set_notes(slide, """Đây là bức tranh tổng thể của phương pháp JCM2USE. Ý tưởng cốt lõi rất trực quan: thay vì kiểm tra trực tiếp trên mã nguồn phân tán phức tạp của JaCaMo, tại những thời điểm quan trọng khi hệ thống đang chạy, chúng ta sẽ "chụp một bức ảnh" toàn bộ trạng thái hệ thống và đưa sang môi trường USE để "chấm điểm" theo bộ quy tắc đã định sẵn.

Quy trình vận hành theo bốn bước khép kín:
1. Bước 1 — Nạp và biên dịch: Trước khi chạy, công cụ đọc bộ đặc tả yêu cầu của người thiết kế vào môi trường USE.
2. Bước 2 — Thực thi và chọn mốc: Khi JaCaMo vận hành, hệ thống tự động nhận diện các ranh giới ổn định, tạm dừng ngắn để thu thập ảnh chụp trạng thái.
3. Bước 3 — Chiếu trạng thái và đồng bộ mục tiêu: Dữ liệu từ ảnh chụp được chuyển đổi thành mô hình đối tượng trong USE, đồng thời cập nhật tiến độ cho từng tiến trình.
4. Bước 4 — Đánh giá đồng thời: USE kiểm tra cả các ràng buộc trạng thái lẫn tiến độ mục tiêu. Nếu mọi thứ hợp lệ, USE gửi tín hiệu APPROVE cho phép hệ thống chạy tiếp; ngược lại, nếu phát hiện sai phạm hoặc thiếu dữ liệu, USE gửi lệnh HOLD để giữ nguyên trạng thái tạm dừng và chỉ rõ nguyên nhân.""")


def build_slide_08_auction_case(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Ca dẫn dắt: Bài toán Đấu giá ngược (Auction)", "2. PHƯƠNG PHÁP JCM2USE", "8 / 19")

    # Left: Minimalist block diagram
    add_card_with_header(slide, 0.55, 1.35, 6.15, 5.45, "Thiết lập 2 phiên đấu giá ngược chạy xen kẽ", NAVY)

    # Bob box
    add_badge(slide, 2.15, 2.05, 2.95, 0.62, "bob (Auctioneer)\nMở & Đóng phiên", bg_color=NAVY, fg_color=WHITE, font_size=13)
    # a1 & a2 boxes
    add_badge(slide, 1.15, 3.45, 2.10, 0.85, "Phiên a1 : Auction\n(best_bid, running)", bg_color=BLUE_SOFT, fg_color=NAVY, font_size=13)
    add_badge(slide, 3.98, 3.45, 2.10, 0.85, "Phiên a2 : Auction\n(best_bid, running)", bg_color=BLUE_SOFT, fg_color=NAVY, font_size=13)
    # 4 Participants
    add_badge(slide, 1.15, 5.10, 4.93, 0.72, "4 Tác tử Participant (alice, maria, francois, giacomo)\nTheo dõi (focus) & Trả giá thấp hơn",
              bg_color=GREEN_SOFT, fg_color=GREEN, font_size=13)

    # Arrows
    for (x1, y1, x2, y2) in [(3.20, 2.67, 2.20, 3.45), (4.05, 2.67, 5.03, 3.45),
                             (2.20, 5.10, 2.20, 4.30), (5.03, 5.10, 5.03, 4.30)]:
        c = slide.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        c.line.color.rgb = BLUE
        c.line.width = Pt(2.0)

    add_textbox(slide, 0.65, 6.12, 5.95, 0.46,
                "Dùng chung 1 bộ đặc tả CSL, iStar, XML — tách biệt theo ngữ cảnh a1 / a2",
                font_size=11.8, italic=True, color=MUTED, align=PP_ALIGN.CENTER)

    # Right: 3 representative rules
    add_textbox(slide, 7.05, 1.38, 5.7, 0.42, "3 quy tắc kiểm chứng tiêu biểu", font_size=18, bold=True, color=NAVY)
    rules = [
        ("1. Hợp lệ trạng thái (OCL)", "ValidBid (best_bid >= 0) & RunningAuctionIsObserved\n(phiên mở phải có Auctioneer theo dõi).", NAVY),
        ("2. Lịch sử duy trì (Maintain)", "BidNeverIncreases: giá tốt nhất\nkhông bao giờ tăng giữa các mốc.", RED),
        ("3. Nhiệm vụ nối tiếp (Task)", "StopAuction: phiên phải từng mở\n(running=true) rồi mới đóng.", GREEN),
    ]
    for i, (rt, rb, col) in enumerate(rules):
        ry = 1.95 + i * 1.62
        add_rect(slide, 7.05, ry, 5.73, 1.42, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
        add_rect(slide, 7.05, ry, 0.11, 1.42, fill_color=col)
        add_textbox(slide, 7.32, ry + 0.14, 5.30, 0.38, rt, font_size=16, bold=True, color=col)
        add_textbox(slide, 7.32, ry + 0.54, 5.30, 0.78, rb, font_size=14.5, color=INK)

    set_notes(slide, """Để Thầy Cô dễ theo dõi cách phương pháp hoạt động qua các slide tiếp theo, em sử dụng bài toán đấu giá ngược làm ví dụ xuyên suốt.

Trong kịch bản này, tác tử Bob giữ vai trò người tổ chức, mở đồng thời hai phiên đấu giá a1 và a2 chạy xen kẽ nhau. Bốn tác tử còn lại đóng vai trò người tham gia, cùng theo dõi và gửi mức giá đấu thầu — vì là đấu giá ngược nên ai đưa ra mức giá thấp hơn sẽ dẫn đầu.

Trên bài toán này, chúng ta cần giám sát ba quy tắc điển hình:
1. Giá tốt nhất phải không âm và phiên đang mở phải có người tổ chức theo dõi.
2. Giá tốt nhất không bao giờ được phép tăng lên theo thời gian.
3. Một phiên đấu giá chỉ được tính là hoàn thành khi nó đã từng mở rồi sau đó mới đóng lại.""")


def build_slide_09_csl(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Chi tiết (1/4): Ngôn ngữ tổng hợp trạng thái CSL", "2. PHƯƠNG PHÁP JCM2USE", "9 / 19")

    add_card_with_header(slide, 0.55, 1.35, 5.45, 5.45, "Thống nhất dữ liệu & tổ chức", NAVY)
    add_bullet_list(slide, 0.72, 1.96, 5.10, 2.75, [
        [("Mở rộng UML: ", {"bold": True, "color": NAVY}),
         ("gộp dữ liệu nghiệp vụ (", {}), ("Entity", {"mono": True, "bold": True}),
         (") và cấu trúc tổ chức (", {}), ("OrgCtx, Role", {"mono": True, "bold": True}), (").", {})],
        [("Biên dịch trực tiếp: ", {"bold": True, "color": BLUE}),
         ("chuyển thành lớp UML/OCL trong lõi USE.", {})],
        [("Trạng thái hợp lệ: ", {"bold": True, "color": GREEN}),
         ("đúng siêu mô hình CSL + thỏa mọi bất biến OCL.", {})],
    ], font_size=15, space_after=11)

    # OCL box illustrating data + organization navigation
    add_rect(slide, 0.72, 4.78, 5.10, 1.46, fill_color=CODE_BG, line_color=BLUE, line_pt=1.0, rounded=True)
    add_textbox(slide, 0.86, 4.85, 4.82, 0.28, "OCL đọc trực tiếp dữ liệu + tổ chức",
                font_size=11, bold=True, color=RGBColor(0x93, 0xC5, 0xFD))
    add_textbox(slide, 0.86, 5.16, 4.86, 1.02,
                "ValidBid: self.best_bid >= 0\nRunningAuctionIsObserved:\n  self.running implies self.focusedBy->exists(...)",
                font_size=10.2, color=CODE_FG, font_name=FONT_MONO)
    add_textbox(slide, 0.74, 6.29, 5.06, 0.42,
                "Biên dịch M1 → trạng thái M0 với liên kết tự sinh focusedBy, cslEntityScope.",
                font_size=11, italic=True, color=MUTED)

    add_card_with_header(slide, 6.22, 1.35, 6.56, 5.45, "Mô hình CSL của bài toán Auction (trên USE)", BLUE)
    add_picture_fit(slide, "Slide 9", "fig-2-2-csl-right.png", 6.42, 2.00, 6.16, 4.55, frame_color=BORDER_SOFT)

    set_notes(slide, """Đi vào thành phần đầu tiên của giải pháp: để USE hiểu được dữ liệu của hệ đa tác tử, em sử dụng ngôn ngữ tổng hợp trạng thái CSL.

Nếu như biểu đồ lớp UML truyền thống chỉ mô tả được dữ liệu nghiệp vụ — ví dụ như thông tin của một phiên đấu giá — thì CSL mở rộng thêm khái niệm ngữ cảnh tổ chức và vai trò. Nhờ vậy, chỉ trên một sơ đồ thống nhất như bên phải, ta vừa thấy được dữ liệu của Auction, vừa thấy được nhóm auctionGroup và các vai trò auctioneer, participant.

Khi biên dịch sang USE, công cụ tự động sinh ra các đường liên kết điều hướng. Nhờ đó, chỉ bằng một biểu thức OCL ngắn gọn như ở khung bên trái, ta có thể kiểm tra chéo từ dữ liệu sang tổ chức — ví dụ kiểm tra xem phiên Auction đang mở có đúng là đang được tác tử giữ vai trò auctioneer theo dõi hay không.""")


def build_slide_10_istar(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Chi tiết (2/4): Mô hình mục tiêu iStar mở rộng", "2. PHƯƠNG PHÁP JCM2USE", "10 / 19")

    add_card_with_header(slide, 0.55, 1.35, 5.65, 5.45, "3 mở rộng cốt lõi cho runtime", NAVY)
    add_bullet_list(slide, 0.72, 1.92, 5.30, 3.10, [
        [("Điều kiện OCL ở nút lá: ", {"bold": True, "color": NAVY}),
         ("Goal gắn ", {}), ("condition", {"mono": True}), ("; Task gắn ", {}), ("pre & post", {"mono": True}), (".", {})],
        [("4 ngữ nghĩa thời gian: ", {"bold": True, "color": BLUE}),
         ("Achieve · Maintain · Sustain · None\n", {"mono": True, "size": 13.5, "bold": True}),
         ("(VD: Achieve — đạt 1 lần giữ mãi; Maintain — luôn đúng mọi mốc).", {"italic": True, "size": 12.5, "color": MUTED})],
        [("Thích ứng lúc chạy: ", {"bold": True, "color": AMBER}),
         ("thêm trạng thái ", {}), ("PENDING", {"mono": True, "bold": True, "color": AMBER}),
         (" + tách phiên độc lập theo ", {}), ("@csl-context", {"mono": True, "bold": True}), (".", {})],
    ], font_size=15, space_after=10)

    # Full 4-line OCL snippet box (Đoạn mã 2.5)
    add_rect(slide, 0.72, 5.06, 5.32, 1.54, fill_color=CODE_BG, line_color=BLUE, line_pt=1.0, rounded=True)
    add_textbox(slide, 0.88, 5.13, 5.00, 0.28, "Ví dụ OCL (@pre) — BidNeverIncreases",
                font_size=11, bold=True, color=RGBColor(0x93, 0xC5, 0xFD))
    add_textbox(slide, 0.88, 5.44, 5.04, 1.08,
                "goal BidNeverIncreases : Maintain condition {[\n  Auction.allInstances@pre()->excludes(self)\n  or self.best_bid <= self.best_bid@pre\n]}",
                font_size=11, color=CODE_FG, font_name=FONT_MONO)

    add_card_with_header(slide, 6.42, 1.35, 6.36, 5.45, "Mô hình iStar đầy đủ của Auction (3 vùng trọng tâm)", BLUE)
    add_picture_fit(slide, "Slide 10", "fig-2-4-istar-auction.png", 6.56, 1.95, 6.08, 4.72, frame_color=BORDER_SOFT)

    set_notes(slide, """Thành phần thứ hai là mô hình mục tiêu iStar mở rộng dùng để theo dõi xem hệ thống có đang đi đúng hướng tới mục tiêu hay không.

So với mô hình iStar 2.0 chuẩn vốn chỉ là bản vẽ tĩnh, em bổ sung ba điểm mở rộng để chạy được trong thực tế:
• Thứ nhất: Gắn trực tiếp các biểu thức điều kiện OCL vào các nút lá dưới cùng để mô hình tự đọc được dữ liệu thực tế từ trạng thái CSL.
• Thứ hai: Gắn ngữ nghĩa thời gian cho từng mục tiêu. Ví dụ, mục tiêu AuctionCompleted mang kiểu Achieve — tức là chỉ cần đạt được một lần là ghi nhận hoàn thành; còn mục tiêu BidNeverIncreases mang kiểu Maintain — tức là phải đúng liên tục ở mọi thời điểm, chỉ cần một lần giá vọt tăng so với mốc trước (@pre) là lập tức bị đánh dấu vi phạm.
• Thứ ba: Vì một nhiệm vụ thực tế thường kéo dài qua nhiều bước, em bổ sung trạng thái PENDING (đang chờ) để tránh báo lỗi oan khi việc chưa làm xong, đồng thời tách riêng lịch sử theo dõi cho từng phiên a1 và a2.""")


def build_slide_11_sync(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Chi tiết (3/4): Đồng bộ trạng thái (Thuật toán 1 & 2)", "2. PHƯƠNG PHÁP JCM2USE", "11 / 19")

    # Top 2 algorithm cards
    add_card_with_header(slide, 0.55, 1.22, 5.85, 2.48, "Thuật toán 1: Chọn mốc (JaCaMo)", NAVY)
    add_bullet_list(slide, 0.72, 1.76, 5.50, 1.85, [
        [("Gom nhóm kế hoạch; ", {"bold": True}), ("tạm dừng ở ranh giới ổn định để thu ảnh chụp.", {})],
        [("4 loại mốc: ", {"bold": True, "color": BLUE}),
         ("INITIAL · PLAN_COMPLETED · AGENT_HANDOFF · GOAL_FAILED", {"mono": True, "size": 11.5, "bold": True}), (".", {})],
    ], font_size=14, space_after=8)

    add_card_with_header(slide, 6.62, 1.22, 6.16, 2.48, "Thuật toán 2: Chiếu CSL & Đồng bộ iStar (USE)", BLUE)
    add_bullet_list(slide, 6.78, 1.74, 5.85, 1.90, [
        [("Ánh xạ XML: ", {"bold": True, "color": NAVY}),
         ("JaCaMo → CSL; kiểm tra hợp lệ trước khi cập nhật.", {})],
        [("Định danh & Liên kết: ", {"bold": True}),
         ("(runId, sourceId, targetType)", {"mono": True, "size": 12, "bold": True}),
         (", lưu (trước/sau), dựng 4 liên kết.", {})],
        [("Đồng bộ vòng đời phiên iStar: ", {"bold": True, "color": GREEN}),
         ("mở/đóng theo đối tượng ngữ cảnh.", {})],
    ], font_size=13, space_after=5)

    # Bottom strip: Fig 2.7 -> Fig 2.8
    add_rect(slide, 0.55, 3.84, 12.23, 3.06, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
    add_textbox(slide, 0.75, 3.92, 11.8, 0.34,
                "Minh họa phép chiếu Moise → CSL: bob đảm nhiệm vai trò auctioneer trong nhóm agrp",
                font_size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)

    add_picture_fit(slide, "Slide 11", "fig-2-7-moise-roles.png", 1.15, 4.30, 4.55, 2.45, frame_color=BORDER_SOFT)
    arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.25), Inches(5.32), Inches(0.85), Inches(0.40))
    arr.fill.solid()
    arr.fill.fore_color.rgb = BLUE
    arr.line.fill.background()
    add_textbox(slide, 5.95, 5.76, 1.45, 0.30, "Thuật toán 2", font_size=11.5, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    add_picture_fit(slide, "Slide 11", "fig-2-8-oal-roles.png", 7.65, 4.30, 4.55, 2.45, frame_color=BORDER_SOFT)

    set_notes(slide, """Vậy làm sao dữ liệu từ JaCaMo sang được USE một cách nhịp nhàng và không bị lẫn lộn? Quá trình này do hai thuật toán đảm nhiệm:

• Thuật toán 1 nằm ở phía JaCaMo, đóng vai trò như người chọn thời điểm bấm máy ảnh. Nó gom nhóm các kế hoạch liên quan và chỉ tạm dừng hệ thống ở những ranh giới ổn định — như lúc khởi tạo (INITIAL), khi hoàn thành một nhóm kế hoạch (PLAN_COMPLETED), lúc chuyển giao giữa các tác tử (AGENT_HANDOFF), hoặc khi một mục tiêu thất bại (GOAL_FAILED) — rồi mới thu thập ảnh chụp.
• Thuật toán 2 nằm ở phía USE, dựa vào tệp cấu hình ánh xạ XML để chuyển dữ liệu thô thành các đối tượng CSL. Điểm mấu chốt ở đây là mỗi đối tượng được gắn một mã định danh cố định xuyên suốt lần chạy, giúp lưu giữ đồng thời cặp trạng thái trước và sau để phục vụ so sánh lịch sử, đồng thời tự động mở hoặc đóng phiên theo dõi mục tiêu tương ứng. Như hình minh họa bên dưới, thông tin “Bob đóng vai trò auctioneer trong nhóm agrp” từ tổ chức Moise được chiếu sang đúng cấu trúc đối tượng và liên kết trên USE.""")


def build_slide_12_history_verdict(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Chi tiết (4/4): Đánh giá theo lịch sử & Phản hồi quyết định", "2. PHƯƠNG PHÁP JCM2USE", "12 / 19")

    # Left: 2-flag task state machine
    add_card_with_header(slide, 0.55, 1.35, 6.05, 5.45, "Cơ chế 2 cờ cho nhiệm vụ kéo dài", NAVY)

    # State nodes
    add_badge(slide, 0.85, 2.45, 1.50, 0.68, "UNKNOWN", bg_color=BG_LIGHT, fg_color=MUTED, font_size=13)
    add_badge(slide, 2.88, 2.45, 1.50, 0.68, "PENDING", bg_color=AMBER_SOFT, fg_color=AMBER, font_size=13)
    add_badge(slide, 4.90, 2.45, 1.45, 0.68, "FULFILLED", bg_color=GREEN_SOFT, fg_color=GREEN, font_size=13)

    for (ax, lbl) in [(2.40, "pre = true"), (4.42, "post = true")]:
        arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(ax), Inches(2.67), Inches(0.42), Inches(0.24))
        arr.fill.solid()
        arr.fill.fore_color.rgb = BLUE
        arr.line.fill.background()
        add_textbox(slide, ax - 0.25, 2.08, 0.95, 0.34, lbl, font_size=12, bold=True, color=BLUE,
                    align=PP_ALIGN.CENTER, font_name=FONT_MONO)

    add_textbox(slide, 0.85, 3.24, 5.45, 0.36,
                "Tổng hợp lên mục tiêu cha qua AND/OR & quan hệ phụ thuộc.",
                font_size=12.5, bold=True, color=BLUE, align=PP_ALIGN.CENTER)

    add_rect(slide, 0.85, 3.74, 5.45, 2.75, fill_color=BG_LIGHT, line_color=BORDER_SOFT, line_pt=0.9, rounded=True)
    add_textbox(slide, 1.05, 3.88, 5.05, 0.36, "Ví dụ: Nhiệm vụ StopAuction", font_size=15, bold=True, color=NAVY)
    add_bullet_list(slide, 1.05, 4.30, 5.05, 2.05, [
        [("Cờ 1 (pre): ", {"bold": True, "color": AMBER}), ("self.running → ", {"mono": True, "size": 13.5}),
         ("PENDING", {"mono": True, "bold": True, "color": AMBER})],
        [("Cờ 2 (post): ", {"bold": True, "color": GREEN}), ("not self.running → ", {"mono": True, "size": 13.5}),
         ("FULFILLED", {"mono": True, "bold": True, "color": GREEN})],
        [("Tránh báo đạt giả cho phiên chưa từng mở.", {"italic": True, "color": MUTED, "size": 14})],
    ], font_size=14, space_after=8)

    # Right: 3 priority decisions
    add_textbox(slide, 6.85, 1.38, 5.9, 0.42, "Thứ tự ưu tiên 3 quyết định phản hồi", font_size=18, bold=True, color=NAVY)
    decisions = [
        ("1", "HOLD_FAILURE", "Sai OCL hoặc mục tiêu VIOLATED\n→ Dừng thực thi + xuất phản ví dụ.", RED, RED_SOFT),
        ("2", "HOLD_UNVERIFIED", "Thiếu dữ liệu, lỗi ánh xạ, UNDEFINED / ERROR\n→ Dừng thực thi + nêu rõ nguyên nhân.", AMBER, AMBER_SOFT),
        ("3", "APPROVE", "Hợp lệ & đủ căn cứ (kể cả còn PENDING)\n→ Cho phép JaCaMo tiếp tục chạy.", GREEN, GREEN_SOFT),
    ]
    for i, (prio, name, desc, col, bg) in enumerate(decisions):
        dy = 1.95 + i * 1.62
        add_rect(slide, 6.85, dy, 5.93, 1.42, fill_color=bg, line_color=col, line_pt=1.3, rounded=True)
        add_badge(slide, 7.08, dy + 0.42, 0.52, 0.52, prio, bg_color=col, fg_color=WHITE, font_size=16)
        add_textbox(slide, 7.78, dy + 0.16, 4.80, 0.38, name, font_size=16.5, bold=True, color=col, font_name=FONT_MONO)
        add_textbox(slide, 7.78, dy + 0.58, 4.80, 0.72, desc, font_size=14, color=INK)

    set_notes(slide, """Sau khi trạng thái được đồng bộ, USE tiến hành đánh giá theo hai cơ chế:

• Bên trái là cơ chế hai cờ dành cho các nhiệm vụ kéo dài. Lấy ví dụ nhiệm vụ đóng phiên StopAuction: ban đầu nhiệm vụ ở trạng thái chưa xác định (UNKNOWN). Khi thấy phiên đang mở, hệ thống bật cờ thứ nhất và chuyển sang trạng thái chờ (PENDING). Chỉ đến khi thấy chính phiên đó chuyển sang đóng, cờ thứ hai mới bật để xác nhận hoàn thành (FULFILLED). Cách làm này ngăn chặn hoàn toàn việc báo hoàn thành giả cho một phiên đấu giá vốn chưa từng được mở.
• Bên phải là thứ tự ưu tiên của ba quyết định phản hồi:
  1. Nếu phát hiện bất kỳ ràng buộc hoặc mục tiêu nào bị vi phạm, công cụ ưu tiên trả về HOLD_FAILURE để dừng hệ thống ngay lập tức kèm theo bằng chứng lỗi.
  2. Nếu chưa thấy vi phạm nhưng dữ liệu quan sát bị thiếu hoặc lỗi ánh xạ, công cụ trả về HOLD_UNVERIFIED để tạm dừng và báo rõ thiếu thông tin gì.
  3. Chỉ khi dữ liệu đầy đủ và không có vi phạm — kể cả lúc nhiều nhiệm vụ vẫn đang PENDING — công cụ mới trả về APPROVE để JaCaMo chạy tiếp.""")


def build_slide_13_architecture(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kiến trúc triển khai plugin USE-JaCaMo", "3. TRIỂN KHAI & THỰC NGHIỆM", "13 / 19")

    add_picture_fit(slide, "Slide 13", "fig-3-1-architecture.png", 0.95, 1.25, 11.43, 3.80, frame_color=BORDER)

    cards = [
        ("Hai tiến trình tách biệt (IPC)", "Tận dụng lõi use-core, cô lập hoàn toàn thư viện JaCaMo.", NAVY),
        ("Gói thực nghiệm .mrv", "Đóng gói đặc tả (CSL, iStar, XML) + mã JaCaMo trên USE 7.5.0.", BLUE),
        ("Chế độ Replay", "Tách thu ảnh và đánh giá → chạy lại kiểm chứng trên vết đã lưu.", GREEN),
    ]
    w = 3.85
    gap = 0.34
    for i, (t, b, col) in enumerate(cards):
        cx = 0.55 + i * (w + gap)
        add_card_with_header(slide, cx, 5.22, w, 1.62, t, accent_color=col)
        add_textbox(slide, cx + 0.16, 5.82, w - 0.32, 0.90, b, font_size=14, color=INK)

    set_notes(slide, """Về mặt cài đặt, em thiết kế hệ thống theo kiến trúc hai tiến trình tách biệt giao tiếp qua cơ chế liên tiến trình. Cách tách này giúp tận dụng trọn vẹn bộ máy đánh giá OCL mạnh mẽ của lõi USE mà không gây xung đột thư viện với môi trường JaCaMo.

Toàn bộ đặc tả và mã nguồn được đóng gói gọn trong một tệp thực nghiệm .mrv để người dùng có thể mở và theo dõi trực quan ngay trên giao diện của USE. Ngoài ra, nhờ lưu lại toàn bộ ảnh chụp và quyết định ở từng mốc, công cụ còn hỗ trợ chế độ Replay, cho phép chạy lại quá trình kiểm chứng trên vết đã lưu mà không cần khởi chạy lại toàn bộ hệ đa tác tử.""")


def build_slide_14_setup(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Thiết lập thực nghiệm & 4 kịch bản kiểm thử", "3. TRIỂN KHAI & THỰC NGHIỆM", "14 / 19")

    # Top config bar
    add_rect(slide, 0.55, 1.22, 12.23, 0.54, fill_color=NAVY, rounded=True)
    add_textbox(slide, 0.78, 1.28, 11.75, 0.40,
                "Môi trường: USE 7.5.0  ·  Plugin JaCaMo 1.0.1  ·  JDK 21  ·  Ca Auction (2 phiên a1, a2; 5 tác tử)",
                font_size=14.5, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    # Compact TC1-TC6 definitions box (2 rows x 3 cols)
    add_rect(slide, 0.55, 1.88, 12.23, 1.12, fill_color=BLUE_SOFT, line_color=BLUE, line_pt=0.9, rounded=True)
    add_textbox(slide, 0.75, 1.94, 11.83, 0.28, "Bộ 6 tiêu chí đánh giá (TC1–TC6):",
                font_size=12, bold=True, color=NAVY)
    tc_grid = [
        ("TC1: Đúng phép chiếu", "TC2: Cô lập ngữ cảnh", "TC3: Đánh giá theo lịch sử"),
        ("TC4: Phân biệt phản hồi", "TC5: Chặn kịp thời", "TC6: Khả năng tái hiện"),
    ]
    for r_idx, row_vals in enumerate(tc_grid):
        for c_idx, txt in enumerate(row_vals):
            tx = 0.78 + c_idx * 4.02
            ty = 2.26 + r_idx * 0.34
            add_textbox(slide, tx, ty, 3.90, 0.32, f"▪  {txt}", font_size=13, bold=True, color=INK)

    rows = [
        ["Kịch bản", "Câu hỏi & Tiêu chí", "Thiết lập kiểm thử"],
        ["TN01", "RQ1  (TC1–TC4)", "Chạy chuẩn 2 phiên a1, a2 xen kẽ (cùng đặc tả)."],
        ["TN02", "RQ3  (TC6)", "Replay vết 58 ảnh chụp từ TN01."],
        ["TN03", "RQ2  (TC3–TC5)", "Tiêm lỗi giá 10 → 20 (đối chứng giữ 10); so sánh AGENT_HANDOFF vs PLAN_COMPLETED."],
        ["TN04", "RQ2  (TC4–TC5)", "Bỏ công bố best_bid; so sánh AGENT_HANDOFF vs PLAN_COMPLETED."],
    ]
    tbl_shape = slide.shapes.add_table(len(rows), 3, Inches(0.55), Inches(3.14), Inches(12.23), Inches(3.68))
    tbl = tbl_shape.table
    widths = [1.50, 2.40, 8.33]
    for ci, cw in enumerate(widths):
        tbl.columns[ci].width = Inches(cw)

    badges_col = {1: GREEN, 2: BLUE, 3: RED, 4: AMBER}
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            if ri == 0:
                format_table_cell(cell, [(val, {"bold": True, "color": WHITE, "size": 14})],
                                  bg_color=NAVY, align=PP_ALIGN.CENTER if ci < 2 else PP_ALIGN.LEFT)
            else:
                bg = WHITE if ri % 2 == 1 else BG_LIGHT
                col = badges_col[ri] if ci == 0 else (NAVY if ci == 1 else INK)
                format_table_cell(cell, [(val, {"bold": ci < 2, "color": col, "size": 13.5})],
                                  bg_color=bg, align=PP_ALIGN.CENTER if ci < 2 else PP_ALIGN.LEFT)

    set_notes(slide, """Để đánh giá toàn diện công cụ, em xây dựng bộ sáu tiêu chí (TC1 đến TC6) ánh xạ trực tiếp tới ba câu hỏi nghiên cứu ban đầu, và thiết kế bốn kịch bản thực nghiệm trên bài toán Auction:
• TN01 chạy chuẩn hai phiên a1, a2 xen kẽ để kiểm tra khả năng bảo toàn trạng thái và cô lập ngữ cảnh.
• TN02 dùng chế độ Replay đánh giá lại toàn bộ 58 ảnh chụp thu được từ TN01 để kiểm tra tính tái hiện.
• TN03 cố tình tiêm lỗi làm giá tốt nhất tăng bất thường từ 10 lên 20.
• TN04 cố tình ẩn đi thuộc tính giá tốt nhất best_bid để mô phỏng tình huống thiếu dữ liệu.

Đặc biệt, ở cả TN03 và TN04, em đối chiếu hai chính sách đặt mốc kiểm tra là mốc chuyển giao (AGENT_HANDOFF) và mốc cuối nhóm kế hoạch (PLAN_COMPLETED) để đo độ kịp thời của hệ thống.""")


def build_slide_15_rq1(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kết quả RQ1 (TN01): Bảo toàn trạng thái & Cô lập ngữ cảnh", "3. TRIỂN KHAI & THỰC NGHIỆM", "15 / 19")

    # Left: OAL State at Checkpoint 41
    add_card_with_header(slide, 0.55, 1.25, 6.00, 4.78, "Mốc 41 — Hai đối tượng a1, a2 trong OAL State", NAVY)
    add_picture_fit(slide, "Slide 15", "fig-3-5-oal-state.png", 0.72, 1.82, 5.66, 2.25, frame_color=BORDER_SOFT)
    add_bullet_list(slide, 0.74, 4.25, 5.60, 1.65, [
        [("a1: ", {"bold": True, "mono": True, "color": AMBER}), ("giữ giá khởi tạo (1.798E308).", {})],
        [("a2: ", {"bold": True, "mono": True, "color": GREEN}), ("cập nhật giá tốt nhất = 105.11.", {})],
        [("Khớp dữ liệu nguồn JaCaMo & cô lập định danh.", {"bold": True, "color": NAVY})],
    ], font_size=14.5, space_after=7)

    # Right: Markings a1 vs a2
    add_card_with_header(slide, 6.78, 1.25, 6.00, 4.78, "Mốc 41 — Đối chiếu tiến độ iStarSCN", BLUE)
    add_textbox(slide, 6.95, 1.78, 5.65, 0.28, "(a) Phiên a1: ObserveBid = PENDING (vẫn APPROVE)", font_size=12.5, bold=True, color=AMBER)
    add_picture_fit(slide, "Slide 15", "fig-3-7a-a1-progress.png", 6.95, 2.06, 5.66, 1.75, frame_color=AMBER)
    add_textbox(slide, 6.95, 3.88, 5.65, 0.28, "(b) Phiên a2: ObserveBid = FULFILLED (APPROVE)", font_size=12.5, bold=True, color=GREEN)
    add_picture_fit(slide, "Slide 15", "fig-3-7b-a2-progress.png", 6.95, 4.16, 5.66, 1.75, frame_color=GREEN)

    # Bottom Green summary banner
    add_rect(slide, 0.55, 6.18, 12.23, 0.68, fill_color=GREEN_SOFT, line_color=GREEN, line_pt=1.2, rounded=True)
    add_textbox(slide, 0.70, 6.26, 11.93, 0.52,
                "Kết quả: Mốc cuối 58 hoàn thành độc lập cả a1 & a2 (58/58 APPROVE) → Đạt TC1, TC2, TC3 & nhánh APPROVE khi chờ (TC4)",
                font_size=13.5, bold=True, color=GREEN, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    set_notes(slide, """Ở kịch bản chạy chuẩn TN01, chúng ta hãy cùng quan sát tại điểm kiểm tra số 41 ở giữa quá trình chạy:
• Ở khung phía trên, trong góc nhìn trạng thái của USE, hai đối tượng a1 và a2 tồn tại độc lập với đúng giá trị từ JaCaMo: phiên a1 vẫn giữ giá khởi tạo ban đầu, trong khi phiên a2 đã nhận được mức giá tốt hơn là 105.11.
• Nhìn xuống hai bảng tiến độ mục tiêu ở phía dưới, công cụ phản ánh chính xác thực tế này: nhiệm vụ ghi nhận trả giá của a1 vẫn đang ở trạng thái chờ PENDING, còn của a2 đã chuyển sang đạt FULFILLED — hoàn toàn không hề lẫn lộn giữa hai phiên. Và tại mốc này, hệ thống vẫn trả về APPROVE cho phép cả hai tiếp tục chạy.

Đến mốc cuối cùng số 58, cả hai phiên đều hoàn thành mục tiêu độc lập, khớp trọn vẹn 58 trên 58 mốc APPROVE, qua đó trả lời khẳng định cho câu hỏi nghiên cứu RQ1.""")


def build_slide_16_rq2(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kết quả RQ2 (TN03 & TN04): Vi phạm lịch sử vs Thiếu dữ liệu", "3. TRIỂN KHAI & THỰC NGHIỆM", "16 / 19")

    # Left: TN03
    add_card_with_header(slide, 0.55, 1.22, 6.00, 4.70, "TN03 — Lỗi logic lịch sử (HOLD_FAILURE)", RED)
    add_picture_fit(slide, "Slide 16", "fig-3-9a-bid10.png", 0.75, 1.72, 5.60, 0.52, frame_color=BLUE)
    add_picture_fit(slide, "Slide 16", "fig-3-9b-bid20.png", 0.75, 2.29, 5.60, 0.52, frame_color=RED)
    add_picture_fit(slide, "Slide 16", "fig-3-10a-violated.png", 0.75, 2.90, 5.60, 1.52, frame_color=RED)
    add_picture_fit(slide, "Slide 16", "fig-3-10c-hold-failure.png", 0.75, 4.50, 5.60, 0.56, frame_color=RED)
    add_textbox(slide, 0.75, 5.16, 5.60, 0.66,
                "Giá 10 → 20: 17/17 OCL PASS, nhưng BidNeverIncreases = VIOLATED → HOLD_FAILURE (mốc 22).",
                font_size=12.5, bold=True, color=RED)

    # Right: TN04
    add_card_with_header(slide, 6.78, 1.22, 6.00, 4.70, "TN04 — Thiếu dữ liệu (HOLD_UNVERIFIED)", AMBER)
    add_picture_fit(slide, "Slide 16", "fig-3-11-hold-unverified.png", 6.95, 1.80, 5.66, 2.48, frame_color=AMBER)
    add_bullet_list(slide, 6.98, 4.44, 5.60, 1.40, [
        [("Thiếu thuộc tính bắt buộc ", {"bold": True}), ("best_bid", {"mono": True, "bold": True, "color": AMBER}), (".", {})],
        [("Trả ", {"bold": True}), ("HOLD_UNVERIFIED", {"mono": True, "bold": True, "color": AMBER}),
         (" (ATTRIBUTE_VALUE_MISSING).", {"mono": True, "size": 12.5})],
        [("Tách bạch hoàn toàn với lỗi logic TN03.", {"bold": True, "color": NAVY})],
    ], font_size=13.5, space_after=5)

    # Bottom banner with control comparison
    add_rect(slide, 0.55, 6.06, 12.23, 0.84, fill_color=BLUE_SOFT, line_color=NAVY, line_pt=1.0, rounded=True)
    tb = add_textbox(slide, 0.72, 6.12, 11.89, 0.72, anchor=MSO_ANCHOR.MIDDLE)
    p1 = tb.text_frame.paragraphs[0]
    p1.alignment = PP_ALIGN.CENTER
    p1.space_after = Pt(2)
    add_runs(p1, [("Kết luận RQ2: Đạt TC3, TC4, TC5 tại mốc chuyển giao AGENT_HANDOFF (chặn kịp thời trước bước kế tiếp)",
                   {"bold": True, "size": 13.5, "color": NAVY})])
    p2 = tb.text_frame.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    add_runs(p2, [("Đối chứng giữ giá 10 → APPROVE; mốc cuối nhóm (PLAN_COMPLETED) bỏ sót giá 10 (TN03) và chặn muộn (TN04).",
                   {"bold": False, "size": 12.5, "color": INK})])

    set_notes(slide, """Sang hai kịch bản sự cố để trả lời câu hỏi RQ2, sự khác biệt thể hiện rất rõ ở hai cột màn hình:
• Ở cột bên trái (TN03), sau lượt trả giá 10, một lỗi làm giá tốt nhất nhảy vọt lên 20. Một điểm rất đáng chú ý là tại thời điểm này, tất cả 17 ràng buộc tĩnh OCL đều báo đạt (PASS) vì mức giá 20 xét riêng lẻ vẫn là số dương hợp lệ. Tuy nhiên, nhờ cơ chế theo dõi lịch sử, mục tiêu duy trì BidNeverIncreases lập tức phát hiện giá đã tăng so với mốc trước và đánh dấu VIOLATED, khiến USE trả về HOLD_FAILURE và chặn hệ thống ngay tại mốc 22.
• Ở cột bên phải (TN04), khi hiện vật không công bố giá tốt nhất, công cụ nhận diện ngay việc thiếu thuộc tính bắt buộc và trả về HOLD_UNVERIFIED, tách bạch hoàn toàn với lỗi logic ở bên trái.

Đồng thời, phép đối chiếu cũng cho thấy chính sách đặt mốc tại điểm chuyển giao (AGENT_HANDOFF) chặn đứng được lỗi ngay trước bước xử lý tiếp theo; trong khi nếu đợi đến cuối nhóm kế hoạch mới chụp ảnh thì giá trị trung gian 10 bị ghi đè mất ở TN03 và việc chặn bị muộn một nhịp ở TN04.""")


def build_slide_17_rq3_summary(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kết quả RQ3 (TN02) & Tổng hợp đánh giá", "3. TRIỂN KHAI & THỰC NGHIỆM", "17 / 19")

    # Top highlight box for TN02
    add_rect(slide, 0.55, 1.28, 12.23, 1.45, fill_color=GREEN_SOFT, line_color=GREEN, line_pt=1.5, rounded=True)
    add_badge(slide, 0.80, 1.55, 2.25, 0.44, "TN02 · REPLAY (RQ3)", bg_color=GREEN, fg_color=WHITE, font_size=13)
    add_textbox(slide, 0.80, 2.08, 2.25, 0.36, "Đạt tiêu chí TC6", font_size=14, bold=True, color=GREEN, align=PP_ALIGN.CENTER)
    add_textbox(slide, 3.30, 1.46, 9.25, 1.10,
                "Đánh giá lại 58 ảnh chụp TN01 (cùng đặc tả & ánh xạ XML)\n→ Khớp 100% quyết định và trạng thái mục tiêu trên mọi mốc.",
                font_size=17, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)

    # Bottom 4-row summary table
    rows = [
        ["Kịch bản", "RQ / Tiêu chí", "Kết quả chính", "Đánh giá"],
        ["TN01 (Chạy chuẩn)", "RQ1 · TC1–TC4", "Bảo toàn định danh; tách biệt a1/a2; 58/58 APPROVE", "Đạt"],
        ["TN02 (Replay)", "RQ3 · TC6", "Khớp 100% quyết định & mục tiêu (58/58 mốc)", "Đạt"],
        ["TN03 (Lỗi giá tăng)", "RQ2 · TC3–TC5", "Phát hiện BidNeverIncreases VIOLATED → HOLD_FAILURE", "Đạt tại mốc chuyển giao"],
        ["TN04 (Thiếu best_bid)", "RQ2 · TC4–TC5", "Phát hiện thiếu thuộc tính → HOLD_UNVERIFIED", "Đạt tại mốc chuyển giao"],
    ]
    tbl_shape = slide.shapes.add_table(len(rows), 4, Inches(0.55), Inches(2.96), Inches(12.23), Inches(3.85))
    tbl = tbl_shape.table
    widths = [2.45, 1.95, 5.38, 2.45]
    for ci, cw in enumerate(widths):
        tbl.columns[ci].width = Inches(cw)

    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            if ri == 0:
                format_table_cell(cell, [(val, {"bold": True, "color": WHITE, "size": 14.5})],
                                  bg_color=NAVY, align=PP_ALIGN.CENTER if ci in (1, 3) else PP_ALIGN.LEFT)
            else:
                bg = WHITE if ri % 2 == 1 else BG_LIGHT
                col = GREEN if ci == 3 else (NAVY if ci == 0 else INK)
                format_table_cell(cell, [(val, {"bold": ci in (0, 3), "color": col, "size": 14})],
                                  bg_color=bg, align=PP_ALIGN.CENTER if ci in (1, 3) else PP_ALIGN.LEFT)

    set_notes(slide, """Với câu hỏi RQ3, khi chạy lại toàn bộ vết 58 ảnh chụp từ kịch bản chuẩn trên cùng bộ đặc tả (TN02), kết quả quyết định và trạng thái đạt được của mọi mục tiêu đều trùng khớp 100% trên tất cả các mốc, xác nhận tính nhất quán và khả năng tái hiện của công cụ.

Bảng tổng hợp phía dưới cho thấy cả bốn kịch bản đều đáp ứng đầy đủ các tiêu chí đề ra từ TC1 đến TC6.""")


def build_slide_18_conclusion(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Đóng góp chính, Hạn chế & Hướng phát triển", "4. KẾT LUẬN & ĐÓNG GÓP", "18 / 19")

    # Left: Contributions
    add_card_with_header(slide, 0.55, 1.30, 5.95, 5.50, "Đóng góp chính của khóa luận", NAVY)
    contribs = [
        ("i) Phương pháp JCM2USE", "Thống nhất trạng thái (CSL) + mục tiêu thời gian (iStar), bảo toàn định danh & cô lập ngữ cảnh.", NAVY),
        ("ii) Công cụ USE-JaCaMo", "Plugin 2 tiến trình, 3 quyết định phản hồi & chế độ Replay.", BLUE),
        ("iii) Thực nghiệm kiểm chứng", "Đáp ứng TC1–TC6, trả lời RQ1–RQ3 trên ca Auction.", GREEN),
    ]
    for i, (ct, cb, col) in enumerate(contribs):
        cy = 1.98 + i * 1.56
        add_rect(slide, 0.78, cy, 5.48, 1.36, fill_color=BG_LIGHT, line_color=BORDER_SOFT, line_pt=0.9, rounded=True)
        add_rect(slide, 0.78, cy, 0.10, 1.36, fill_color=col)
        add_textbox(slide, 1.02, cy + 0.12, 5.10, 0.34, ct, font_size=15.5, bold=True, color=col)
        add_textbox(slide, 1.02, cy + 0.48, 5.10, 0.80, cb, font_size=14, color=INK)

    # Right: Limitations -> Future work
    add_card_with_header(slide, 6.83, 1.30, 5.95, 5.50, "Hạn chế  →  Hướng phát triển", BLUE)
    pairs = [
        ("Ánh xạ XML thủ công", "Bộ luật ánh xạ mẫu & hỗ trợ tự động."),
        ("Mốc gom nhóm dễ lỡ giá trị trung gian", "Đặt checkpoint theo sự kiện nghiệp vụ."),
        ("Thử nghiệm quy mô cục bộ", "Đánh giá hệ phân tán nhiều nút & hiệu năng."),
    ]
    for i, (lim, fut) in enumerate(pairs):
        py = 1.98 + i * 1.56
        add_rect(slide, 7.06, py, 5.48, 1.36, fill_color=WHITE, line_color=BORDER, line_pt=0.9, rounded=True)
        add_textbox(slide, 7.22, py + 0.16, 5.15, 0.42, lim, font_size=14.5, bold=True, color=AMBER)
        add_textbox(slide, 7.22, py + 0.64, 5.15, 0.56, f"→  {fut}", font_size=14.5, bold=True, color=NAVY)

    set_notes(slide, """Tổng kết lại, khóa luận của em đóng góp trên ba khía cạnh chính:
• Thứ nhất, đề xuất phương pháp JCM2USE kết nối kiểm chứng trạng thái với theo dõi mục tiêu theo lịch sử và cô lập theo từng ngữ cảnh.
• Thứ hai, xây dựng thành công plugin USE-JaCaMo theo kiến trúc hai tiến trình, phân biệt rõ ba loại phản hồi và hỗ trợ đánh giá lại vết thực thi.
• Thứ ba, kiểm chứng tính khả thi và độ chính xác của giải pháp qua bốn kịch bản thực nghiệm trên bài toán đấu giá.

Bên cạnh kết quả đạt được, em cũng nhận thấy ba hạn chế gắn liền với ba hướng phát triển tiếp theo:
1. Việc khai báo ánh xạ XML hiện còn thủ công — hướng tới xây dựng bộ luật ánh xạ mẫu để tự động hóa một phần.
2. Việc gom nhóm kế hoạch đôi khi có thể bỏ lỡ giá trị trung gian — hướng tới cho phép người dùng chỉ định điểm kiểm tra gắn trực tiếp với từng sự kiện nghiệp vụ trọng tâm.
3. Thực nghiệm hiện mới chạy trên môi trường cục bộ — hướng tới mở rộng đánh giá hiệu năng trên các hệ thống phân tán quy mô lớn.""")


def build_slide_19_thanks(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, NAVY)
    add_rect(slide, 0, 0, 0.45, 7.5, fill_color=BLUE)

    logo_path = asset("logo_uet.png")
    add_rect(slide, 5.95, 0.72, 1.44, 1.44, fill_color=WHITE, rounded=True)
    slide.shapes.add_picture(logo_path, Inches(6.05), Inches(0.82), width=Inches(1.24), height=Inches(1.24))
    IMAGE_AUDIT.append(("Slide 19", os.path.join("6, Slide", "assets", "logo_uet.png"), "640x640"))

    add_textbox(slide, 1.0, 2.50, 11.33, 1.25,
                "TRÂN TRỌNG CẢM ƠN QUÝ THẦY/CÔ HỘI ĐỒNG\nĐÃ LẮNG NGHE!",
                font_size=30, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

    add_badge(slide, 4.95, 3.95, 3.43, 0.48, "HỎI & ĐÁP (Q&A)", bg_color=BLUE, fg_color=WHITE, font_size=15)

    add_rect(slide, 2.8, 4.80, 7.73, 1.45, fill_color=RGBColor(0x0A, 0x45, 0x80),
             line_color=RGBColor(0x60, 0xA5, 0xFA), line_pt=1.0, rounded=True)
    add_textbox(slide, 3.0, 4.96, 7.33, 0.45,
                "Mã nguồn:  https://github.com/nguyentrungnghia1802/use",
                font_size=15, bold=True, color=WHITE, align=PP_ALIGN.CENTER, font_name=FONT_MONO)
    add_textbox(slide, 3.0, 5.52, 7.33, 0.50,
                "Nguyễn Trung Nghĩa  ·  GVHD: PGS. TS. Đặng Đức Hạnh  ·  UET-VNU, 2026",
                font_size=14.5, color=RGBColor(0xCB, 0xD5, 0xE1), align=PP_ALIGN.CENTER)

    set_notes(slide, """Phần trình bày của em đến đây là kết thúc. Em xin trân trọng cảm ơn Quý Thầy, Cô trong Hội đồng đã chú ý lắng nghe và rất mong nhận được những ý kiến đóng góp quý báu từ Quý Thầy, Cô ạ!""")


# =============================================================================
# 3 BACKUP SLIDES (Q&A)
# =============================================================================

def build_backup_1_sequence(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Backup 1: Luồng tương tác tuần tự trong 1 phiên kiểm chứng", "BACKUP Q&A", "B1")

    add_picture_fit(slide, "Backup 1", "fig-3-2-sequence.png", 0.55, 1.25, 12.23, 4.45, frame_color=BORDER)

    steps = [
        ("Khởi tạo (1–3)", "Nạp .mrv → biên dịch CSL/iStar vào lõi USE → khởi chạy tiến trình JaCaMo.", NAVY),
        ("Vòng lặp mốc (4–6)", "JaCaMo tạm dừng, gửi ảnh chụp → Plugin chiếu CSL & đánh giá OCL/iStar.", BLUE),
        ("Hàng rào phản hồi (7)", "JaCaMo chỉ tiếp tục khi nhận đủ APPROVE; HOLD giữ nguyên tạm dừng.", GREEN),
    ]
    w = 3.85
    gap = 0.34
    for i, (t, b, col) in enumerate(steps):
        cx = 0.55 + i * (w + gap)
        add_card_with_header(slide, cx, 5.82, w, 1.12, t, accent_color=col)
        add_textbox(slide, cx + 0.14, 6.26, w - 0.28, 0.62, b, font_size=12.5, color=INK)

    set_notes(slide, """Dạ thưa Thầy/Cô, luồng tương tác diễn ra qua 7 bước như sơ đồ trên màn hình ạ. Sau khi nạp gói .mrv, plugin biên dịch đặc tả sang lõi USE và khởi chạy JaCaMo ở một tiến trình riêng. Tại mỗi điểm kiểm tra, phía JaCaMo tạm dừng tiếp nhận hành động mới, đợi các việc đang dở ổn định rồi gửi ảnh chụp sang USE. Phía JaCaMo chỉ mở khóa chạy tiếp khi nhận được đúng tín hiệu APPROVE cho mọi yêu cầu trong đợt dừng đó; nếu nhận HOLD hoặc gặp sự cố truyền tin thì hệ thống giữ nguyên trạng thái tạm dừng để bảo đảm an toàn ạ.""")


def build_backup_2_gui(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Backup 2: Giao diện theo dõi trực tiếp của plugin USE-JaCaMo", "BACKUP Q&A", "B2")

    add_picture_fit(slide, "Backup 2", "fig-3-4-use-jacamo.png", 0.55, 1.22, 8.75, 5.65, frame_color=BORDER)

    add_card_with_header(slide, 9.52, 1.22, 3.26, 2.70, "Trái: Dữ liệu JaCaMo", NAVY)
    add_bullet_list(slide, 9.66, 1.84, 2.98, 2.00, [
        [("Project / Agents: ", {"bold": True}), ("trạng thái tác tử đang chạy.", {})],
        [("Artifacts: ", {"bold": True}), ("thuộc tính quan sát nguồn (", {}), ("a1, a2", {"mono": True}), (").", {})],
        [("Console: ", {"bold": True}), ("nhật ký & đường dẫn ", {}), ("Run evidence", {"mono": True, "size": 12.5}), (" phục vụ Replay.", {})],
    ], font_size=13.5, space_after=8)

    add_card_with_header(slide, 9.52, 4.12, 3.26, 2.75, "Phải: USE Evaluation", BLUE)
    add_bullet_list(slide, 9.66, 4.74, 2.98, 2.05, [
        [("CSL & OAL State: ", {"bold": True}), ("đối tượng và liên kết.", {})],
        [("iStarSCN: ", {"bold": True}), ("chuyển phiên qua ", {}), ("Execution", {"mono": True}), (".", {})],
        [("OCL & Checkpoints: ", {"bold": True}), ("bất biến và quyết định.", {})],
    ], font_size=13.5, space_after=8)

    set_notes(slide, """Dạ thưa Thầy/Cô, đây là màn hình làm việc thực tế tích hợp ngay trong USE 7.5.0. Khung bên trái hiển thị dữ liệu gốc thu từ JaCaMo gồm các tác tử, thuộc tính hiện vật và đường dẫn lưu vết. Khung bên phải là phần mở rộng đánh giá của em, cho phép xem trạng thái đối tượng, kiểm tra từng ràng buộc OCL, chuyển đổi qua lại giữa các phiên a1, a2 và bấm theo dõi trực tiếp từng mốc kiểm tra ạ.""")


def build_backup_3_timeliness(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Backup 3: Độ kịp thời giữa AGENT_HANDOFF và PLAN_COMPLETED", "BACKUP Q&A", "B3")

    rows = [
        ["Kịch bản", "Chính sách AGENT_HANDOFF\n(Mốc chuyển giao)", "Chính sách PLAN_COMPLETED\n(Cuối nhóm kế hoạch)", "Ý nghĩa với TC5"],
        ["TN03\n(Giá 10 → 20)",
         "Bắt đủ cả hai giá trị 10 và 20.\nPhát hiện VIOLATED & chặn tại mốc 22.",
         "Chỉ còn giá trị cuối 20.\nMất giá trung gian 10 → vẫn APPROVE.",
         "Độ phân giải mốc quyết định\nkhả năng bắt lỗi lịch sử."],
        ["TN04\n(Thiếu best_bid)",
         "Trả HOLD_UNVERIFIED ngay tại mốc\nchuyển giao, chặn bước kế tiếp.",
         "Vẫn phát hiện thiếu best_bid nhưng\nbước kế tiếp đã kịp thực thi.",
         "Mốc chuyển giao chặn\nkịp thời hơn trước bước sau."],
    ]
    tbl_shape = slide.shapes.add_table(len(rows), 4, Inches(0.55), Inches(1.45), Inches(12.23), Inches(3.95))
    tbl = tbl_shape.table
    widths = [1.95, 3.65, 3.65, 2.98]
    for ci, cw in enumerate(widths):
        tbl.columns[ci].width = Inches(cw)

    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            if ri == 0:
                format_table_cell(cell, [(val, {"bold": True, "color": WHITE, "size": 14})],
                                  bg_color=NAVY, align=PP_ALIGN.CENTER)
            else:
                bg = GREEN_SOFT if ci == 1 else (AMBER_SOFT if ci == 2 else (WHITE if ri == 1 else BG_LIGHT))
                col = GREEN if ci == 1 else (RED if (ri == 1 and ci == 2) else (AMBER if ci == 2 else NAVY if ci == 0 else INK))
                format_table_cell(cell, [(val, {"bold": ci in (0, 1), "color": col, "size": 14})],
                                  bg_color=bg, align=PP_ALIGN.CENTER if ci == 0 else PP_ALIGN.LEFT)

    add_rect(slide, 0.55, 5.72, 12.23, 0.90, fill_color=BLUE_SOFT, line_color=BLUE, line_pt=1.0, rounded=True)
    add_textbox(slide, 0.72, 5.88, 11.89, 0.56,
                "Hướng cải tiến: Gắn checkpoint trực tiếp theo sự kiện nghiệp vụ thay vì chỉ theo nhóm kế hoạch.",
                font_size=14.5, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    set_notes(slide, """Dạ thưa Thầy/Cô, vì trong thuật toán chọn mốc hiện tại, PLAN_COMPLETED gom toàn bộ kế hoạch con lại và chỉ chụp ảnh một lần khi kế hoạch gốc kết thúc. Ở TN03, cả hai lượt trả giá 10 và 20 diễn ra trong cùng một cụm kế hoạch nên ảnh chụp cuối chỉ còn thấy số 20, làm mất bằng chứng so sánh lịch sử. Tương tự ở TN04, lỗi thiếu dữ liệu vẫn bị bắt tại cuối nhóm nhưng bước hành động kế tiếp đã kịp chạy qua rồi. Chính thực nghiệm đối chứng này là cơ sở để em đề xuất hướng cải tiến cho phép đặt checkpoint theo sự kiện nghiệp vụ cụ thể ạ.""")


def build_backup_4_csl_state(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Backup 4: Trạng thái tổng hợp CSL theo 3 nhóm liên kết (Mốc 47)", "BACKUP Q&A", "B4")

    panels = [
        ("(a) Phạm vi (Scope)", "fig-2-6-a.png", NAVY,
         "aorg → agrp → a1, a2 (CslContextScopes & CslEntityScopes)"),
        ("(b) Thành viên & Vai trò", "fig-2-6-b.png", BLUE,
         "bob đóng auctioneer; 4 tác tử đóng participant trong agrp"),
        ("(c) Tác tử quan sát (Focus)", "fig-2-6-c.png", GREEN,
         "5 tác tử đặt giữa a1, a2 — lần theo liên kết quan sát trực tiếp"),
    ]
    w = 3.88
    gap = 0.295
    for i, (title, img, col, cap) in enumerate(panels):
        cx = 0.55 + i * (w + gap)
        add_card_with_header(slide, cx, 1.26, w, 4.82, title, accent_color=col)
        add_picture_fit(slide, "Backup 4", img, cx + 0.14, 1.84, w - 0.28, 3.10, frame_color=BORDER_SOFT)
        add_textbox(slide, cx + 0.14, 5.10, w - 0.28, 0.85, cap, font_size=12.5, color=INK, align=PP_ALIGN.CENTER)

    add_rect(slide, 0.55, 6.22, 12.23, 0.62, fill_color=BLUE_SOFT, line_color=BLUE, line_pt=1.0, rounded=True)
    add_textbox(slide, 0.75, 6.31, 11.83, 0.44,
                "3 nhóm liên kết cùng nằm trong 1 trạng thái CSL → OCL truy vấn thẳng từ a1/a2 sang nhóm & vai trò.",
                font_size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

    set_notes(slide, """Dạ thưa Thầy/Cô, tại mỗi mốc kiểm tra, toàn bộ dữ liệu nghiệp vụ và tổ chức được gom vào một trạng thái CSL duy nhất gồm ba nhóm liên kết chính: thứ nhất là quan hệ phạm vi chứa đựng từ tổ chức xuống nhóm và các phiên đấu giá; thứ hai là quan hệ thành viên và việc từng tác tử đảm nhiệm vai trò cụ thể; và thứ ba là quan hệ quan sát nối tác tử với hiện vật mà nó đang theo dõi. Nhờ nối sẵn như vậy nên các biểu thức OCL có thể truy vấn xuyên suốt từ dữ liệu sang tổ chức rất nhanh ạ.""")


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    builders = [
        build_slide_01_cover,
        build_slide_02_agenda,
        build_slide_03_context,
        build_slide_04_challenges,
        build_slide_05_limitations,
        build_slide_06_rqs,
        build_slide_07_method_overview,
        build_slide_08_auction_case,
        build_slide_09_csl,
        build_slide_10_istar,
        build_slide_11_sync,
        build_slide_12_history_verdict,
        build_slide_13_architecture,
        build_slide_14_setup,
        build_slide_15_rq1,
        build_slide_16_rq2,
        build_slide_17_rq3_summary,
        build_slide_18_conclusion,
        build_slide_19_thanks,
        build_backup_1_sequence,
        build_backup_2_gui,
        build_backup_3_timeliness,
        build_backup_4_csl_state,
    ]
    for fn in builders:
        fn(prs)

    prs.save(OUT_PPTX)
    print(f"Generated {OUT_PPTX} with {len(prs.slides)} slides.")
    print("\n--- WORD COUNT & NOTES CHECK ---")
    for idx, sl in enumerate(prs.slides, 1):
        words = []
        for shp in sl.shapes:
            if shp.has_text_frame:
                txt = shp.text_frame.text.strip()
                # exclude recurring footer/section boilerplate for content density check
                if txt in ("UET-VNU", "MỞ ĐẦU", "1. ĐẶT VẤN ĐỀ", "2. PHƯƠNG PHÁP JCM2USE", "3. TRIỂN KHAI & THỰC NGHIỆM", "4. KẾT LUẬN & ĐÓNG GÓP", "BACKUP Q&A"):
                    continue
                words.extend(txt.split())
            if shp.has_table:
                for row in shp.table.rows:
                    for c in row.cells:
                        words.extend(c.text.strip().split())
        notes = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide else ""
        print(f"Slide {idx:2d}: body_words={len(words):3d} | notes_words={len(notes.split()):3d}")

    print("\n--- IMAGE AUDIT ---")
    for sl_lbl, p, dim in IMAGE_AUDIT:
        print(f"{sl_lbl:10s} | {p:48s} | {dim}")


if __name__ == "__main__":
    main()
