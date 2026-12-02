#!/usr/bin/env python3
"""
Generate the editable, reference-matched Microsoft Word (.docx) document:
MEASUREMENT & INSTRUMENTATION LABORATORY (ECL204 / ECL204 Lab)
Visvesvaraya National Institute of Technology, Nagpur
Candidate: Siddharth Sharma | Roll No.: BT25ECE068
Branch / Year / Semester: ECE, 2nd Year / III Semester

Structured strictly across 15 pages:
- Page 1: Cover & Index
- Pages 2-5: Experiment 6 (Regression Analysis)
- Pages 6-9: Experiment 7 (Signal Filtering using Moving Average & EWMA)
- Pages 10-11: Experiment 8 (Capacitance Measurement using Op-Amp Differentiator)
- Pages 12-13: Experiment 9 (Signal Conditioning Circuit for Thermistor)
- Pages 14-15: Experiment 10 (3-Bit R-2R Ladder DAC)
"""

import sys
import shutil
from pathlib import Path
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

# --- Color Constants ---
COLOR_PRIMARY = RGBColor(11, 83, 148)       # #0B5394 Deep Blue
COLOR_SUBHEAD = RGBColor(0, 102, 153)       # #006699 Slate Blue
COLOR_BODY = RGBColor(31, 41, 55)           # #1F2937 Dark Charcoal
COLOR_GRAY = RGBColor(100, 116, 139)        # #64748B Muted Gray
COLOR_GREEN = RGBColor(0, 102, 0)           # #006600 Prompt Green
COLOR_DARK_RED = RGBColor(139, 0, 0)        # #8B0000 Out Prompt Red

HEX_TH_CYAN = "B0C4DE"                      # Light Steel Blue for Headers
HEX_TH_GREEN = "A2D2FF"                     # Alternative Light Cyan/Blue
HEX_BORDER = "94A3B8"                       # Table Border Slate
HEX_INNER_BORDER = "CBD5E1"                 # Inner Grid Light Slate
HEX_CODE_BG = "F8FAFC"                      # Code Block Shading
HEX_CODE_BORDER = "CBD5E1"                  # Code Block Border

def add_page_number_field(paragraph):
    """Insert dynamic PAGE field in Word XML."""
    run = paragraph.add_run()
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    """Set padding in dxa for a table cell."""
    tcPr = cell._element.get_or_add_tcPr()
    mar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(mar)

def set_cell_shading(cell, fill_hex):
    """Set background color for a table cell."""
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_table_borders(table, border_color=HEX_BORDER, inner_color=HEX_INNER_BORDER, sz="4"):
    """Set custom borders on table."""
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{border_color}"/>'
            f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{border_color}"/>'
            f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{inner_color}"/>'
            f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{inner_color}"/>'
            f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{border_color}"/>'
            f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{border_color}"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)

def setup_header_footer(section, left_hdr="", right_hdr="", is_cover=False):
    """Configure running header and footer with dividing lines."""
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)

    # Header
    hdr = section.header
    hdr.is_linked_to_previous = False
    p_hdr = hdr.paragraphs[0]
    p_hdr.text = ""
    p_hdr.paragraph_format.space_before = Pt(0)
    p_hdr.paragraph_format.space_after = Pt(2)
    p_hdr.paragraph_format.tab_stops.add_tab_stop(Inches(6.97), WD_TAB_ALIGNMENT.RIGHT)

    if not is_cover and left_hdr:
        r1 = p_hdr.add_run(left_hdr)
        r1.font.name = "Arial"
        r1.font.size = Pt(8.5)
        r1.font.bold = True
        r1.font.color.rgb = COLOR_PRIMARY

        p_hdr.add_run("\t")

        r2 = p_hdr.add_run(right_hdr)
        r2.font.name = "Arial"
        r2.font.size = Pt(8.5)
        r2.font.bold = True
        r2.font.color.rgb = COLOR_PRIMARY

        # Dividing rule below header
        pPr = p_hdr._p.get_or_add_pPr()
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="5" w:space="3" w:color="94A3B8"/></w:pBdr>')
        pPr.append(pBdr)

    # Footer
    ftr = section.footer
    ftr.is_linked_to_previous = False
    p_ftr = ftr.paragraphs[0]
    p_ftr.text = ""
    p_ftr.paragraph_format.space_before = Pt(4)
    p_ftr.paragraph_format.space_after = Pt(0)
    p_ftr.paragraph_format.tab_stops.add_tab_stop(Inches(6.97), WD_TAB_ALIGNMENT.RIGHT)

    r_f1 = p_ftr.add_run("Name: Siddharth Sharma   |   Roll No.: BT25ECE068")
    r_f1.font.name = "Arial"
    r_f1.font.size = Pt(8.5)
    r_f1.font.color.rgb = COLOR_GRAY

    p_ftr.add_run("\tPage ")
    add_page_number_field(p_ftr)

    # Dividing rule above footer
    fPr = p_ftr._p.get_or_add_pPr()
    fBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="5" w:space="3" w:color="94A3B8"/></w:pBdr>')
    fPr.append(fBdr)

# --- Document Helper Functions ---

def add_exp_title(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY
    return p

def add_sec_head(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(9.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_PRIMARY
    return p

def add_sub_head(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(8.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_SUBHEAD
    return p

def add_body(doc, text, bold_prefix=None, space_after=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.12
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Arial"
        r_pre.font.size = Pt(8)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_BODY
    r_txt = p.add_run(text)
    r_txt.font.name = "Arial"
    r_txt.font.size = Pt(8)
    r_txt.font.color.rgb = COLOR_BODY
    return p

def add_bullet(doc, text, space_after=2):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.10
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(8)
    run.font.color.rgb = COLOR_BODY
    return p

def add_formula(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.name = "Arial"
    run.font.size = Pt(8.5)
    run.font.italic = True
    run.font.color.rgb = RGBColor(0, 0, 0)
    return p

def add_code_block(doc, prompt_str, code_text, is_output=False, width_in=6.97):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{HEX_CODE_BORDER}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{HEX_CODE_BORDER}"/>'
            f'<w:left w:val="single" w:sz="{"16" if not is_output else "8"}" w:space="0" w:color="{"0B5394" if not is_output else "8B0000"}"/>'
            f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{HEX_CODE_BORDER}"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)
    cell = tbl.cell(0, 0)
    cell.width = Inches(width_in)
    set_cell_shading(cell, HEX_CODE_BG)
    set_cell_margins(cell, top=80, bottom=80, left=140, right=140)

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.05

    if prompt_str:
        r_p = p.add_run(prompt_str + "\n")
        r_p.font.name = "Consolas"
        r_p.font.size = Pt(8.0)
        r_p.font.bold = True
        r_p.font.color.rgb = COLOR_GREEN if not is_output else COLOR_DARK_RED

    r_c = p.add_run(code_text)
    r_c.font.name = "Consolas"
    r_c.font.size = Pt(7.2)
    r_c.font.color.rgb = RGBColor(30, 30, 30)

    # Empty spacer below table
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)

def add_image_box(doc, img_path, width_in=5.4, caption=None):
    if Path(img_path).exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run()
        run.add_picture(str(img_path), width=Inches(width_in))

        if caption:
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(1)
            p_cap.paragraph_format.space_after = Pt(4)
            r_cap = p_cap.add_run(caption)
            r_cap.font.name = "Arial"
            r_cap.font.size = Pt(7.5)
            r_cap.font.italic = True
            r_cap.font.color.rgb = COLOR_GRAY

def create_table(doc, data, col_widths, hdr_bg=HEX_TH_CYAN, aligns=None):
    rows = len(data)
    cols = len(data[0])
    table = doc.add_table(rows=rows, cols=cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)

    for r_idx, row in enumerate(data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.width = Inches(col_widths[c_idx])
            set_cell_margins(cell, top=60, bottom=60, left=100, right=100)
            if r_idx == 0:
                set_cell_shading(cell, hdr_bg)
            elif r_idx % 2 == 1:
                set_cell_shading(cell, "F8FAFC")

            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05

            align = aligns[c_idx] if aligns else (WD_ALIGN_PARAGRAPH.CENTER if (r_idx == 0 or c_idx != 1) else WD_ALIGN_PARAGRAPH.LEFT)
            p.alignment = align

            run = p.add_run(str(val))
            run.font.name = "Arial"
            run.font.size = Pt(7.2)
            if r_idx == 0:
                run.font.bold = True
                run.font.size = Pt(7.5)
                run.font.color.rgb = RGBColor(11, 60, 93)
            else:
                run.font.color.rgb = COLOR_BODY

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(3)
    return table

def build_reference_docx(out_docx_path):
    doc = docx.Document()
    fig_dir = Path("sem3/06-mni-lab/experiments/figures")

    # =========================================================================
    # SECTION 1 / PAGE 1: COVER & INDEX
    # =========================================================================
    sec1 = doc.sections[0]
    setup_header_footer(sec1, is_cover=True)

    # Subtitle top
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_before = Pt(12)
    p_sub.paragraph_format.space_after = Pt(20)
    r_sub = p_sub.add_run("Measurement & Instrumentation Laboratory")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(10)
    r_sub.font.bold = True
    r_sub.font.color.rgb = COLOR_PRIMARY

    # Title Main
    p_main = doc.add_paragraph()
    p_main.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_main.paragraph_format.space_before = Pt(0)
    p_main.paragraph_format.space_after = Pt(4)
    r_main = p_main.add_run("MEASUREMENT & INSTRUMENTATION LABORATORY")
    r_main.font.name = "Arial"
    r_main.font.size = Pt(13)
    r_main.font.bold = True
    r_main.font.color.rgb = RGBColor(0, 0, 0)

    # Record Subtitle
    p_rec = doc.add_paragraph()
    p_rec.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_rec.paragraph_format.space_before = Pt(0)
    p_rec.paragraph_format.space_after = Pt(3)
    r_rec = p_rec.add_run("Laboratory Record (Experiments 6 – 10)")
    r_rec.font.name = "Arial"
    r_rec.font.size = Pt(10.5)
    r_rec.font.color.rgb = COLOR_BODY

    # VNIT Nagpur
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(24)
    r_inst = p_inst.add_run("Visvesvaraya National Institute of Technology, Nagpur")
    r_inst.font.name = "Arial"
    r_inst.font.size = Pt(9.5)
    r_inst.font.color.rgb = COLOR_BODY

    # Candidate Meta Table
    cand_data = [
        ["Name", "Roll No.", "Branch / Year / Semester"],
        ["Siddharth Sharma", "BT25ECE068", "ECE, 2nd Year / III Semester"]
    ]
    create_table(doc, cand_data, [2.3, 1.7, 2.97], hdr_bg=HEX_TH_CYAN)

    # Index Title
    p_idx = doc.add_paragraph()
    p_idx.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_idx.paragraph_format.space_before = Pt(20)
    p_idx.paragraph_format.space_after = Pt(8)
    r_idx = p_idx.add_run("INDEX")
    r_idx.font.name = "Arial"
    r_idx.font.size = Pt(11)
    r_idx.font.bold = True

    # Index Table
    idx_data = [
        ["No.", "Name of the Experiment", "Page No."],
        ["6", "Regression Analysis (Polynomial, Power and Exponential Models)", "2"],
        ["7", "Filtering of Signals using Moving Average and EWMA", "6"],
        ["8", "Measurement of Unknown Capacitance using Op-Amp Differentiator", "10"],
        ["9", "Signal Conditioning Circuit for Thermistor", "12"],
        ["10", "R-2R Ladder Digital-to-Analog Converter", "14"]
    ]
    aligns_idx = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER]
    create_table(doc, idx_data, [0.65, 5.32, 1.0], hdr_bg=HEX_TH_CYAN, aligns=aligns_idx)

    # =========================================================================
    # SECTION 2: EXPERIMENT 6 (PAGES 2 – 5)
    # =========================================================================
    sec2 = doc.add_section()
    setup_header_footer(sec2, "Experiment 6: Regression Analysis", "M&I Laboratory")

    # --- PAGE 2 ---
    add_exp_title(doc, "Experiment 6: Regression Analysis")

    add_sec_head(doc, "Aim")
    add_body(doc, "To fit linear, quadratic, cubic and any higher-order polynomial, power and exponential models to a set of measured (x, y) data points using the method of least squares, implemented entirely with user-defined functions (no fitting libraries), and to compare the fits graphically.")

    add_sec_head(doc, "Objectives")
    add_bullet(doc, "1. Accept the number of data points and the (x, y) values from the user.")
    add_bullet(doc, "2. Fit a polynomial of any order chosen by the user (1st, 2nd, 3rd … 10th) and plot all fits together with the original data on one graph.")
    add_bullet(doc, "3. Fit the power model y = a·xᵇ and the exponential model y = a·eᵇˣ and compare them with the data.")
    add_bullet(doc, "4. Judge the goodness of each fit using the coefficient of determination R².")

    add_sec_head(doc, "Theory")
    add_body(doc, "Regression analysis finds the curve that best represents a set of measured points (xᵢ, yᵢ), i = 1 … N. Measured data always contain random error, so instead of passing a curve through every point we choose the curve that minimises the total squared error (least-squares criterion).")

    add_body(doc, "For an m-th order polynomial")
    add_formula(doc, "y = a₀ + a₁x + a₂x² + … + aₘxᵐ")
    add_body(doc, "the sum of squared errors is")
    add_formula(doc, "S = ∑_{i=1}^N (yᵢ - a₀ - a₁xᵢ - … - aₘxᵢᵐ)²")

    add_body(doc, "Setting ∂S/∂aⱼ = 0 for j = 0 … m gives the normal equations — (m+1) linear equations in (m+1) unknowns:")
    add_formula(doc, "∑_{k=0}^m aₖ ∑_{i=1}^N xᵢ^{j+k} = ∑_{i=1}^N yᵢ xᵢʲ,      j = 0, 1, …, m")

    add_body(doc, "These are solved by Gaussian elimination with partial pivoting (written as a user-defined function). For m = 1 they reduce to the familiar straight-line formulas")
    add_formula(doc, "a₁ = [ N ∑ xᵢyᵢ - ∑ xᵢ ∑ yᵢ ] / [ N ∑ xᵢ² - (∑ xᵢ)² ],        a₀ = ȳ - a₁x̄")

    add_body(doc, "At least m + 1 points are needed for an m-th order fit. To keep the high-order normal equations well conditioned, x is internally scaled to x / max|x| and the coefficients are scaled back afterwards.")

    add_body(doc, "taking natural logarithms converts them into straight lines, which are then fitted with the same order-1 routine:", bold_prefix="Non-linear models (linearisation): ")
    add_formula(doc, "Power: y = axᵇ  ⟹  ln y = ln a + b ln x              Exponential: y = aeᵇˣ  ⟹  ln y = ln a + bx")

    add_body(doc, "Goodness of fit:", bold_prefix="")
    add_formula(doc, "R² = 1 - [ ∑(yᵢ - ŷᵢ)² ] / [ ∑(yᵢ - ȳ)² ]")
    add_body(doc, "R² = 1 means a perfect fit. A very high order always increases R², but the curve may oscillate between points (over-fitting), so the lowest order that describes the trend is preferred.")

    # --- PAGE 3 ---
    doc.add_page_break()
    add_sec_head(doc, "Code")
    add_sub_head(doc, "User-defined functions (least squares, Gaussian elimination, evaluation, R²)")

    code_in1 = """import math
import matplotlib.pyplot as plt

def gauss_solve(A, b):                                    # Gaussian elimination with partial pivoting
    n = len(b); M = [row[:] + [bi] for row, bi in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]; M[r] = [u - f * v for u, v in zip(M[r], M[c])]
    a = [0.0] * n
    for r in reversed(range(n)):
        a[r] = (M[r][n] - sum(M[r][j] * a[j] for j in range(r + 1, n))) / M[r][r]
    return a

def polyfit(x, y, m):                                     # normal equations (x scaled for numerical stability)
    s = max(abs(v) for v in x); u = [v / s for v in x]
    A = [[sum(ui ** (i + j) for ui in u) for j in range(m + 1)] for i in range(m + 1)]
    b = [sum(yi * ui ** i for ui, yi in zip(u, y)) for i in range(m + 1)]
    return [c / s ** i for i, c in enumerate(gauss_solve(A, b))]

peval = lambda a, x: sum(c * x ** i for i, c in enumerate(a))
r2 = lambda y, yh: 1 - sum((p - q) ** 2 for p, q in zip(y, yh)) / sum((p - sum(y) / len(y)) ** 2 for p in y)"""
    add_code_block(doc, "In [1]:", code_in1)

    add_sub_head(doc, "Input data and polynomial fits of any order (all on one plot)")
    code_in2 = """n = int(input("How many data points? "))
x, y = zip(*[map(float, input(f"Point {i + 1} (x y): ").split()) for i in range(n)])
orders = [int(v) for v in input("Order(s) to fit (comma separated): ").split(",")]
xs = [min(x) + i * (max(x) - min(x)) / 300 for i in range(301)]

plt.figure(figsize=(8, 5)); plt.plot(x, y, "ko--", label="Original data")
for m in orders:
    a = polyfit(x, y, m)
    print(f"\\nOrder {m}: R² = {r2(y, [peval(a, v) for v in x]):.5f}")
    print("  y = " + " ".join(f"{c:+.4g}x^{i}" for i, c in enumerate(a)))
    plt.plot(xs, [peval(a, v) for v in xs], label=f"Order {m}")
plt.title("Polynomial regression"); plt.xlabel("x"); plt.ylabel("y")
plt.grid(alpha=0.3); plt.legend(); plt.show()"""
    add_code_block(doc, "In [2]:", code_in2)

    # --- PAGE 4 ---
    doc.add_page_break()
    out2_text = """How many data points? 12
Point 1 (x y): 1 2.3
Point 2 (x y): 2 3.1
Point 3 (x y): 3 4.8
Point 4 (x y): 4 7.2
Point 5 (x y): 5 9.6
Point 6 (x y): 6 13.5
Point 7 (x y): 7 17.9
Point 8 (x y): 8 23.4
Point 9 (x y): 9 29.8
Point 10 (x y): 10 37.1
Point 11 (x y): 11 45.6
Point 12 (x y): 12 55.2
Order(s) to fit (comma separated): 1,2,3,10

Order 1: R² = 0.92647
  y = -9.874x^0 +4.718x^1

Order 2: R² = 0.99958
  y = +3.284x^0 -0.9215x^1 +0.4338x^2

Order 3: R² = 0.99996
  y = +1.836x^0 +0.1975x^1 +0.227x^2 +0.01061x^3

Order 10: R² = 0.99999
  y = -52.69x^0 +151.9x^1 -168.9x^2 +101.2x^3 -36.57x^4 +8.444x^5 -1.275x^6 +0.1252x^7 -0.007717x^8 +0.0002708x^9 -4.128e-06x^10"""
    add_code_block(doc, "Out [2]:", out2_text, is_output=True)

    add_image_box(doc, fig_dir / "ref_fig_exp6_poly.png", width_in=5.4)

    add_sec_head(doc, "Power and exponential models")
    code_in3 = """ln_y = [math.log(v) for v in y]
c0, b = polyfit([math.log(v) for v in x], ln_y, 1); A = math.exp(c0)      # ln y = ln A + b ln x
d0, B = polyfit(x, ln_y, 1); E = math.exp(d0)                             # ln y = ln E + B x
print(f"Power model       : y = {A:.4f} x^{b:.4f}   R² = {r2(y, [A * v ** b for v in x]):.5f}")
print(f"Exponential model : y = {E:.4f} e^({B:.4f}x) R² = {r2(y, [E * math.exp(B * v) for v in x]):.5f}")

plt.figure(figsize=(8, 5)); plt.plot(x, y, "ko", label="Original data")
plt.plot(xs, [A * v ** b for v in xs], label=f"Power: y = {A:.3f}x^{b:.3f}")
plt.plot(xs, [E * math.exp(B * v) for v in xs], label=f"Exponential: y = {E:.3f}e^({B:.3f}x)")
plt.title("Power and exponential regression"); plt.xlabel("x"); plt.ylabel("y")
plt.grid(alpha=0.3); plt.legend(); plt.show()"""
    add_code_block(doc, "In [3]:", code_in3)

    # --- PAGE 5 ---
    doc.add_page_break()
    out3_text = """Power model       : y = 1.3922 x^1.3647   R² = 0.90575
Exponential model : y = 2.0252 e^(0.2921x) R² = 0.94474"""
    add_code_block(doc, "Out [3]:", out3_text, is_output=True)

    add_image_box(doc, fig_dir / "ref_fig_exp6_power_exp.png", width_in=5.4)

    add_sec_head(doc, "Observations")
    obs6_data = [
        ["Model", "Fitted equation", "R²"],
        ["Linear (order 1)", "y = 4.718x -9.874", "0.92647"],
        ["Quadratic (order 2)", "y = 0.4338x² -0.9215x +3.2841", "0.99958"],
        ["Cubic (order 3)", "y = 0.01061x³ +0.2270x² +0.1975x +1.8364", "0.99996"],
        ["10th order", "11 coefficients (see output above)", "0.99999"],
        ["Power", "y = 1.3922 x^1.3647", "0.90575"],
        ["Exponential", "y = 2.0252 e^(0.2921x)", "0.94474"]
    ]
    create_table(doc, obs6_data, [1.8, 3.67, 1.5], hdr_bg=HEX_TH_CYAN)

    add_bullet(doc, "• The straight line cannot follow the upward curvature of the data; its error is largest at the two ends.")
    add_bullet(doc, "• The quadratic and cubic fits almost coincide and pass very close to every point, so R² jumps to ≈ 0.999+.")
    add_bullet(doc, "• The 10th-order fit has the highest R² but wiggles between the points near the ends — over-fitting of measurement noise.")
    add_bullet(doc, "• The exponential model (R² ≈ 0.945) fits better than the power model (R² ≈ 0.906), but both are poorer than the quadratic, so this data is best described by a polynomial.")

    add_sec_head(doc, "Result")
    add_body(doc, "Polynomial (any order), power and exponential regression were implemented with user-defined least-squares functions; the fitted curves and R² values are shown above.")

    add_sec_head(doc, "Conclusion")
    add_body(doc, "The least-squares method gives the best-fit curve for noisy measured data. For the given data a 2nd-order (quadratic) polynomial is the best choice: it gives R² ≈ 0.999 with only three coefficients, while higher orders give a negligible improvement in R² at the cost of over-fitting. Linearisation with logarithms allows power and exponential models to be fitted with the same linear-regression routine.")

    # =========================================================================
    # SECTION 3: EXPERIMENT 7 (PAGES 6 – 9)
    # =========================================================================
    sec3 = doc.add_section()
    setup_header_footer(sec3, "Experiment 7: Filtering of Signals (Moving Average)", "M&I Laboratory")

    # --- PAGE 6 ---
    add_exp_title(doc, "Experiment 7: Filtering of Signals (Moving Average)")

    add_sec_head(doc, "Aim")
    add_body(doc, "To remove random noise from measured signals using a recursive moving-average filter and an exponentially weighted moving-average (EWMA) filter, and to compare their performance on step, sinusoidal and ramp signals.")

    add_sec_head(doc, "Objectives")
    add_bullet(doc, "1. Generate step, sinusoidal and ramp signals and add random (Gaussian) noise to them.")
    add_bullet(doc, "2. Filter each noisy signal with moving averages of two window sizes (e.g. n = 5 and n = 15) and with an EWMA filter.")
    add_bullet(doc, "3. Plot the noisy, true and filtered signals and compare the filters by their RMS error.")

    add_sec_head(doc, "Theory")
    add_body(doc, "Every measurement contains random fluctuations (noise). A simple way to reduce them is to average the readings. A plain average over the interval t₁ to t₂ requires every sample in that interval to be stored, so a moving average is used instead — a window of the latest n samples slides forward by one sample at a time (k = current sample, n = window size):")
    add_formula(doc, "x̄ₖ = (1/n) ∑_{i=k-n+1}^k xᵢ                    x̄_{k-1} = (1/n) ∑_{i=k-n}^{k-1} xᵢ")

    add_body(doc, "Subtracting the two gives the recursive moving average, which needs only the previous average, the newest sample and the sample leaving the window:")
    add_formula(doc, "x̄ₖ = x̄_{k-1} + (1/n) ( xₖ - x_{k-n} )")
    add_body(doc, "Until n samples are available, the average of all samples received so far is used.")

    add_body(doc, "if the window is lengthened every time a new sample arrives,", bold_prefix="Exponentially weighted moving average (EWMA): ")
    add_formula(doc, "x̄_{k+1} = [ 1 / (n + 1) ] [ x_{k+1} + ∑_{i=k-n+1}^k xᵢ ] = [ 1 / (n + 1) ] x_{k+1} + [ n / (n + 1) ] x̄ₖ")
    add_body(doc, "Putting α = n/(n+1), with 0 < α < 1:")
    add_formula(doc, "x̄ₖ = α x̄_{k-1} + (1 - α) xₖ")

    add_body(doc, "Only the previous filtered value has to be stored. Each older sample is multiplied by one more factor of α, so old data receive progressively smaller weight and fade out smoothly instead of being dropped abruptly.")

    add_body(doc, "a larger n (or α closer to 1) removes more noise but makes the output respond more slowly — a moving average delays the signal by about (n - 1)/2 samples and an EWMA by about α/(1 - α) samples. This delay is visible as a rounded step edge and as a constant lag on a ramp.", bold_prefix="Trade-off: ")

    # --- PAGE 7 ---
    doc.add_page_break()
    add_sec_head(doc, "Code")
    add_sub_head(doc, "User-defined filter functions")

    code_in4 = """import math, random
import matplotlib.pyplot as plt

def moving_avg(x, n):                                     # recursive MA: x̄k = x̄k-1 + (xk - xk-n)/n
    y = []
    for k in range(len(x)):
        y.append(sum(x[:k + 1]) / (k + 1) if k < n else y[-1] + (x[k] - x[k - n]) / n)
    return y

def ewma(x, a):                                           # x̄k = α·x̄k-1 + (1 - α)·xk
    y = [x[0]]
    for v in x[1:]: y.append(a * y[-1] + (1 - a) * v)
    return y

rmse = lambda p, q: math.sqrt(sum((u - v) ** 2 for u, v in zip(p, q)) / len(p))"""
    add_code_block(doc, "In [4]:", code_in4)

    add_sub_head(doc, "Step, sinusoidal and ramp signals with noise — filtering and comparison")
    code_in5 = """ns = [int(v) for v in input("Moving-average window sizes (comma separated): ").split(",")]
a = float(input("EWMA weight α (0 < α < 1): "))
sd = float(input("Noise standard deviation: "))
random.seed(1); k = range(200)
signals = {"Step": [0 if i < 50 else 5 for i in k],
           "Sinusoidal": [5 * math.sin(2 * math.pi * i / 100) for i in k],
           "Ramp": [0.05 * i for i in k]}
filters = {f"MA (n={n})": (lambda v, n=n: moving_avg(v, n)) for n in ns} | {f"EWMA (α={a})": lambda v: ewma(v, a)}

fig, ax = plt.subplots(3, 1, figsize=(9, 11))
print("Residual noise RMS = rms(filtered noisy - filtered true):")
print(f"{'Signal':<11}{'Input':>8}" + "".join(f"{'MA n=' + str(n):>9}" for n in ns) + f"{'EWMA':>8}")
for axi, (name, s) in zip(ax, signals.items()):
    x = [v + random.gauss(0, sd) for v in s]
    axi.plot(k, x, color="0.75", label="Noisy input"); axi.plot(k, s, "k--", label="True signal")
    row = f"{name:<11}{rmse(x, s):>8.3f}"
    for lbl, fn in filters.items():
        axi.plot(k, fn(x), label=lbl); row += f"{rmse(fn(x), fn(s)):>9.3f}"
    axi.set(title=f"{name} signal", xlabel="Sample k", ylabel="Amplitude"); axi.grid(alpha=0.3); axi.legend(fontsize=8)
    print(row)
plt.tight_layout(); plt.show()"""
    add_code_block(doc, "In [5]:", code_in5)

    out5_text = """Moving-average window sizes (comma separated): 5,15
EWMA weight α (0 < α < 1): 0.8
Noise standard deviation: 0.5
Residual noise RMS = rms(filtered noisy - filtered true):
Signal       Input   MA n=5  MA n=15    EWMA
Step         0.485    0.218    0.143   0.174
Sinusoidal   0.462    0.197    0.134   0.157
Ramp         0.523    0.256    0.163   0.214"""
    add_code_block(doc, "Out [5]:", out5_text, is_output=True)

    # --- PAGE 8 ---
    doc.add_page_break()
    add_image_box(doc, fig_dir / "ref_fig_exp7_waveforms.png", width_in=5.4)

    add_sec_head(doc, "Observations")
    add_body(doc, "Residual noise (RMS) left in each output, i.e. rms(filtered noisy − filtered true), so that the filter delay is not counted as noise. Input noise σ = 0.5; theory predicts σ/√n for the moving average and σ·√((1−α)/(1+α)) for the EWMA.")

    obs7_data = [
        ["Signal", "Input", "MA n=5", "MA n=15", "EWMA"],
        ["Step", "0.485", "0.218", "0.143", "0.174"],
        ["Sinusoidal", "0.462", "0.197", "0.134", "0.157"],
        ["Ramp", "0.523", "0.256", "0.163", "0.214"]
    ]
    create_table(doc, obs7_data, [1.47, 1.35, 1.35, 1.4, 1.4], hdr_bg=HEX_TH_CYAN)

    add_bullet(doc, "• All filters reduce the noise considerably; the residual noise falls roughly as 1/√n, so n = 15 gives the smoothest output.")
    add_bullet(doc, "• On the step, the filtered output does not jump instantly — it rises over about n samples (MA) or with an exponential curve (EWMA).")
    add_bullet(doc, "• On the sinusoid, the larger window reduces the peak amplitude slightly and shifts the wave to the right (phase lag).")
    add_bullet(doc, "• On the ramp, the filtered output runs parallel to the true signal but lags behind it by a constant amount (≈ (n−1)/2 samples for MA).")

    # --- PAGE 9 ---
    doc.add_page_break()
    add_bullet(doc, "• The EWMA (α = 0.8, equivalent to n ≈ 4) needs only one stored value and performs close to the n = 5 moving average.")

    add_sec_head(doc, "Result")
    add_body(doc, "Step, sinusoidal and ramp signals corrupted by Gaussian noise were filtered with a recursive moving-average filter (n = 5 and n = 15) and an EWMA filter (α = 0.8). The filtered and original signals were plotted together and the RMS errors were tabulated.")

    add_sec_head(doc, "Conclusion")
    add_body(doc, "Moving-average filtering is a simple and effective way to suppress random noise in measurements. The recursive form avoids storing and re-summing the whole data record, and the EWMA reduces the memory requirement to a single value while giving lower weight to older data. Increasing the window (or α) improves noise removal but increases the delay of the output, so the window size must be chosen as a compromise between smoothness and speed of response.")

    # =========================================================================
    # SECTION 4: EXPERIMENT 8 (PAGES 10 – 11)
    # =========================================================================
    sec4 = doc.add_section()
    setup_header_footer(sec4, "Experiment 8: Measurement of Unknown Capacitance", "M&I Laboratory")

    # --- PAGE 10 ---
    add_exp_title(doc, "Experiment 8: Measurement of Unknown Capacitance using Op-Amp Differentiator")

    add_sec_head(doc, "Aim")
    add_body(doc, "To determine the value of an unknown capacitor using an op-amp differentiator circuit, from the relation between the output voltage and the rate of change of the input voltage.")

    add_sec_head(doc, "Apparatus")
    add_body(doc, "IC 741 op-amp, unknown capacitor C, resistors (R = 10 kΩ, Rs = 100 Ω), function generator, dual DC power supply (±12 V), CRO / DSO, breadboard and connecting wires.")

    add_sec_head(doc, "Theory")
    add_body(doc, "In an op-amp differentiator the capacitor is placed at the input and the resistor R in the feedback path. The inverting terminal is at virtual ground, so the capacitor current i = C dVin/dt flows entirely through R, giving")
    add_formula(doc, "Vₒ = -RC [ dVᵢₙ / dt ]")

    add_body(doc, "The output is proportional to the rate of change of the input, with RC as the constant of proportionality, so if R and the input are known, C can be found from the measured output. For a sinusoidal input Vin = Vm sin ωt:")
    add_formula(doc, "Vₒ = -ωRC Vₘ cos ωt   ⟹   V_{o(peak)} = 2πfRC Vₘ   ⟹   C = V_{o(peak)} / [ 2πf R Vₘ ]")

    add_body(doc, "The output is a (phase-shifted) cosine whose amplitude increases linearly with frequency (gain rises at 20 dB/decade). A graph of Vo against f is therefore a straight line through the origin with slope 2πRCVm, which gives an averaged value of C.")

    add_body(doc, "an ideal differentiator has very high gain at high frequency and amplifies noise. A small resistor Rs in series with C limits the high-frequency gain to R/Rs above fb = 1/(2πRsC). With Rs = 100 Ω and C ≈ 0.1 µF, fb ≈ 16 kHz, so the circuit differentiates accurately in the 100 Hz – 1 kHz range used here (the effect of Rs is below 0.3 %).", bold_prefix="Practical differentiator: ")

    add_sec_head(doc, "Circuit Diagram")
    add_image_box(doc, fig_dir / "ref_fig_exp8_circuit.png", width_in=5.8,
                  caption="Fig. 8.1: Practical op-amp differentiator for capacitance measurement (IC 741 supply ±12 V)")

    # --- PAGE 11 ---
    doc.add_page_break()
    add_sec_head(doc, "Procedure")
    add_bullet(doc, "1. Connect the circuit on the breadboard with the unknown capacitor C, R = 10 kΩ and Rs = 100 Ω; apply ±12 V to the IC 741.")
    add_bullet(doc, "2. Apply a 1 V peak sine wave from the function generator and set the frequency to 100 Hz.")
    add_bullet(doc, "3. Observe the input and output on the CRO and note the peak output voltage Vo.")
    add_bullet(doc, "4. Repeat for 200, 300, 500, 800 Hz and 1 kHz, keeping the input amplitude constant.")
    add_bullet(doc, "5. Calculate C for each reading, and also from the slope of the Vo–f graph.")

    add_sec_head(doc, "Observations")
    add_body(doc, "R = 10 kΩ, Rs = 100 Ω, input Vm = 1 V (peak) sine, supply ±12 V. Output is a sinusoid shifted by 90° from the input.")

    obs8_data = [
        ["Sr. No.", "Frequency f (Hz)", "Output Vo (peak) (V)", "Gain Vo/Vm", "C = Vo / 2πfRVm (µF)"],
        ["1", "100", "0.64", "0.64", "0.1019"],
        ["2", "200", "1.30", "1.30", "0.1035"],
        ["3", "300", "1.90", "1.90", "0.1008"],
        ["4", "500", "3.22", "3.22", "0.1025"],
        ["5", "800", "5.10", "5.10", "0.1015"],
        ["6", "1000", "6.42", "6.42", "0.1022"]
    ]
    create_table(doc, obs8_data, [0.8, 1.5, 1.6, 1.3, 1.77], hdr_bg=HEX_TH_CYAN)

    add_sec_head(doc, "Calculations")
    add_body(doc, "For f = 500 Hz: C = Vo / (2πfRVm) = 3.22 / (2π × 500 × 10 × 10³ × 1) = 0.1025 µF.\nAverage of the six readings: C = 0.1020 µF. Slope of Vo–f graph = 6.406 mV/Hz ⟹ C = slope / (2πRVm) = 0.1020 µF.\nMarked value of the capacitor (code 104) = 0.1 µF; % error = 2.0 % (within the ±10 % tolerance of the capacitor).")

    add_sec_head(doc, "Graph")
    add_image_box(doc, fig_dir / "ref_fig_exp8_graphs.png", width_in=6.0,
                  caption="Fig. 8.2: (a) Input and differentiated output, (b) Vo–f graph")

    add_sec_head(doc, "Result")
    add_body(doc, "The value of the unknown capacitor found using the op-amp differentiator is C ≈ 0.102 µF (graphical value 0.102 µF), which agrees with the marked value 0.1 µF within 2 %.")

    add_sec_head(doc, "Conclusion")
    add_body(doc, "The differentiator output is proportional to RC × dVin/dt, so the unknown C is obtained directly from the output amplitude. Vo rose linearly with frequency as expected; the small error is due to component tolerances and CRO reading error.")

    # =========================================================================
    # SECTION 5: EXPERIMENT 9 (PAGES 12 – 13)
    # =========================================================================
    sec5 = doc.add_section()
    setup_header_footer(sec5, "Experiment 9: Signal Conditioning Circuit for Thermistor", "M&I Laboratory")

    # --- PAGE 12 ---
    add_exp_title(doc, "Experiment 9: Signal Conditioning Circuit for Thermistor")

    add_sec_head(doc, "Aim")
    add_body(doc, "To design a signal conditioning circuit for a thermistor that converts the change in its resistance with the temperature of water into a proportional change in output voltage (ΔV), and to tabulate R, T and ΔV.")

    add_sec_head(doc, "Apparatus")
    add_body(doc, "NTC thermistor, IC 741 op-amp, resistors (10 kΩ × 2, 5 kΩ, 100 kΩ × 2, 160 kΩ × 2), DC power supply (+5 V bridge, ±12 V op-amp), digital multimeter, thermometer, beaker with water, heater, breadboard and wires.")

    add_sec_head(doc, "Theory")
    add_body(doc, "A thermistor is a semiconductor resistor whose resistance changes strongly with temperature. In an NTC thermistor the resistance falls as temperature rises, according to")
    add_formula(doc, "R_T = R₀ e^{β(1/T - 1/T₀)}      (T, T₀ in kelvin)")

    add_body(doc, "where R0 is the resistance at reference temperature T0 and β is the material constant. A change of resistance cannot be read directly by an indicator or ADC, so a signal conditioning circuit converts it into a voltage: a Wheatstone bridge produces a small differential voltage and a difference amplifier amplifies it to the required level.")

    add_body(doc, "The bridge is balanced at the reference temperature 30 °C (R3 = RT(30 °C) = 5 kΩ, R1 = R2), so VA = Vs/2 and ΔV = 0. As the temperature rises RT decreases, VB rises and")
    add_formula(doc, "V_B - V_A = V_s [ R₃ / (R₃ + R_T) - 1/2 ],              V_o = ΔV = (R_f / R_a) (V_B - V_A)")

    add_body(doc, "with Vs = 5 V and RT = 3 kΩ at 50 °C, VB - VA = 5(5/8 - 1/2) = 0.625 V. For ΔV = 1 V at 50 °C the gain must be 1.6, so Ra = 100 kΩ and Rf = 160 kΩ. Ra ≫ bridge resistance, so the amplifier does not load the bridge.", bold_prefix="Design: ")

    add_sec_head(doc, "Circuit Diagram")
    add_image_box(doc, fig_dir / "ref_fig_exp9_circuit.png", width_in=5.8,
                  caption="Fig. 9.1: Thermistor bridge with difference amplifier (IC 741 supply ±12 V)")

    add_sec_head(doc, "Procedure")
    add_bullet(doc, "1. Measure the thermistor resistance at room temperature with the multimeter and set R3 equal to RT at 30 °C.")

    # --- PAGE 13 ---
    doc.add_page_break()
    add_bullet(doc, "2. Connect the bridge and the difference amplifier as shown; check that Vo ≈ 0 V at 30 °C.")
    add_bullet(doc, "3. Immerse the thermistor and the thermometer in water and heat it slowly.")
    add_bullet(doc, "4. At every 5 °C rise note the thermistor resistance RT (multimeter) and the output voltage ΔV.")
    add_bullet(doc, "5. Plot RT vs temperature and ΔV vs temperature.")

    add_sec_head(doc, "Observations")
    add_body(doc, "Vs = 5 V, R1 = R2 = 10 kΩ, R3 = 5 kΩ, Ra = 100 kΩ, Rf = 160 kΩ (gain = 1.6), reference temperature = 30 °C.")

    obs9_data = [
        ["Sr. No.", "Temperature (°C)", "RT (kΩ)", "VB − VA (V)", "ΔV theoretical (V)", "ΔV measured (V)"],
        ["1", "30", "5.00", "0.000", "0.000", "0.00"],
        ["2", "35", "4.41", "0.157", "0.251", "0.24"],
        ["3", "40", "3.82", "0.334", "0.535", "0.55"],
        ["4", "45", "3.41", "0.473", "0.756", "0.74"],
        ["5", "50", "2.99", "0.629", "1.006", "1.02"],
        ["6", "55", "2.69", "0.751", "1.202", "1.19"],
        ["7", "60", "2.37", "0.892", "1.427", "1.45"]
    ]
    create_table(doc, obs9_data, [0.8, 1.3, 1.15, 1.25, 1.3, 1.17], hdr_bg=HEX_TH_CYAN)

    add_sec_head(doc, "Calculations")
    add_body(doc, "β = ln(R30/R50) / (1/303.15 - 1/323.15) = ln(5.00/2.99) / 2.042 × 10⁻⁴ ≈ 2518 K.\nAt 50 °C: ΔV = 1.6 × 5 × (5/(5 + 2.99) - 0.5) = 1.006 V (measured 1.02 V).\nAverage sensitivity (30 °C → 60 °C) = (1.45 - 0.00) / 30 ≈ 48 mV/°C.")

    add_sec_head(doc, "Graph")
    add_image_box(doc, fig_dir / "ref_fig_exp9_graphs.png", width_in=6.0,
                  caption="Fig. 9.2: (a) RT vs temperature (NTC characteristic), (b) ΔV vs temperature")

    add_sec_head(doc, "Result")
    add_body(doc, "The designed circuit gives ΔV = 0 V at 30 °C, ≈ 1 V at 50 °C and 1.45 V at 60 °C (≈ 48 mV/°C); thermistor constant β ≈ 2518 K.")

    add_sec_head(doc, "Conclusion")
    add_body(doc, "The thermistor resistance falls exponentially with temperature, and the bridge with difference amplifier converts it into a voltage that is zero at the reference temperature and nearly linear over the range. Small errors are due to resistor tolerance, self-heating and thermometer reading error.")

    # =========================================================================
    # SECTION 6: EXPERIMENT 10 (PAGES 14 – 15)
    # =========================================================================
    sec6 = doc.add_section()
    setup_header_footer(sec6, "Experiment 10: R-2R Ladder Digital-to-Analog Converter", "M&I Laboratory")

    # --- PAGE 14 ---
    add_exp_title(doc, "Experiment 10: R-2R Ladder Digital-to-Analog Converter")

    add_sec_head(doc, "Aim")
    add_body(doc, "To design and study the working of a 3-bit R-2R ladder DAC using an op-amp, and to verify the output voltage for all digital input combinations.")

    add_sec_head(doc, "Apparatus")
    add_body(doc, "IC 741 op-amp, resistors (R = 10 kΩ, 2R = 20 kΩ, Rf = 10 kΩ), SPDT switches / jumper wires for the bits, DC power supply (±12 V and Vref = 5 V), digital multimeter, breadboard and connecting wires.")

    add_sec_head(doc, "Theory")
    add_body(doc, "A digital-to-analog converter (DAC) translates a binary number (B₂ B₁ B₀) into a proportional analog voltage. The R-2R ladder uses only two resistor values, R and 2R, avoiding the wide range of precision resistors needed in a binary-weighted DAC.")

    add_body(doc, "At every node the resistance looking to the right is 2R, which in parallel with the 2R branch to ground equals R. The reference voltage Vref at any bit therefore divides by 2 at each successive node to the left, weighting the bits as 1/2 (MSB B₂), 1/4 (B₁) and 1/8 (LSB B₀).")

    add_body(doc, "The ladder is connected to the inverting summing amplifier, whose inverting terminal is at virtual ground. The output voltage is")
    add_formula(doc, "Vₒ = -V_{ref} [ (B₂ / 2) + (B₁ / 4) + (B₀ / 8) ] = -(V_{ref} / 8) [ 4 B₂ + 2 B₁ + B₀ ]")
    add_body(doc, "where each bit Bᵢ is 1 if connected to Vref and 0 if connected to ground.")

    add_body(doc, "With Vref = 5 V and 3 bits:")
    add_formula(doc, "Resolution (step size) = V_{ref} / 2³ = 5 / 8 = 0.625 V/step")
    add_body(doc, "The output takes 8 discrete levels from 0 V (000) to −4.375 V (111) in steps of −0.625 V. Full scale is −5 × (7/8) = −4.375 V.")

    add_sec_head(doc, "Circuit Diagram")
    add_image_box(doc, fig_dir / "ref_fig_exp10_circuit.png", width_in=5.8,
                  caption="Fig. 10.1: 3-bit R-2R ladder DAC with op-amp summing amplifier (IC 741 supply ±12 V)")

    add_sec_head(doc, "Procedure")
    add_bullet(doc, "1. Connect the R-2R ladder and the op-amp on the breadboard; apply ±12 V supply to the IC 741.")
    add_bullet(doc, "2. Connect a +5 V reference (Vref) from the regulated DC supply.")
    add_bullet(doc, "3. Set the switches for the digital inputs B₂ (MSB), B₁, B₀ (LSB) — connect each bit to +5 V for logic 1 and to ground for logic 0.")

    # --- PAGE 15 ---
    doc.add_page_break()
    add_bullet(doc, "4. Measure the output voltage Vo with the multimeter for every combination and tabulate.")
    add_bullet(doc, "5. Compare with the theoretical values and plot Vo against the digital input.")

    add_sec_head(doc, "Observations")
    add_body(doc, "Vref = 5.0 V, R = 10 kΩ, 2R = 20 kΩ, Rf = R = 10 kΩ.")

    obs10_data = [
        ["Decimal", "c (D2)", "b (D1)", "a (D0)", "Vo theoretical (V)", "Vo measured (V)", "% error"],
        ["0", "0", "0", "0", "0.000", "-0.01", "—"],
        ["1", "0", "0", "1", "-0.625", "-0.63", "0.80"],
        ["2", "0", "1", "0", "-1.250", "-1.26", "0.80"],
        ["3", "0", "1", "1", "-1.875", "-1.88", "0.27"],
        ["4", "1", "0", "0", "-2.500", "-2.49", "0.40"],
        ["5", "1", "0", "1", "-3.125", "-3.14", "0.48"],
        ["6", "1", "1", "0", "-3.750", "-3.76", "0.27"],
        ["7", "1", "1", "1", "-4.375", "-4.39", "0.34"]
    ]
    create_table(doc, obs10_data, [0.9, 0.9, 0.9, 0.9, 1.35, 1.25, 0.97], hdr_bg=HEX_TH_CYAN)

    add_sec_head(doc, "Calculations")
    add_body(doc, "For input 101: Vo = −5 (1/2 + 0/4 + 1/8) = −5 × 0.625 = −3.125 V (measured −3.14 V).\nFor input 011: Vo = −5 (0/2 + 1/4 + 1/8) = −5 × 0.375 = −1.875 V (measured −1.88 V).")

    add_sec_head(doc, "Graph")
    add_image_box(doc, fig_dir / "ref_fig_exp10_staircase.png", width_in=5.8,
                  caption="Fig. 10.2: Output voltage magnitude vs digital input (staircase)")

    add_sec_head(doc, "Advantages")
    add_bullet(doc, "• Only two resistor values (R and 2R) are needed, so it is easy to build and match.")
    add_bullet(doc, "• Easily extended to any number of bits by adding R-2R sections.")
    add_bullet(doc, "• Constant ladder resistance (R) at every node makes the design and analysis simple.")

    add_sec_head(doc, "Result")
    add_body(doc, "The 3-bit R-2R ladder DAC was built and tested. The output changes in equal steps of ≈ 0.625 V from 0 V (000) to −4.39 V (111), and the measured values agree with the theoretical values within about 1 %.")

    add_sec_head(doc, "Conclusion")
    add_body(doc, "The R-2R ladder DAC successfully converts a digital input into a proportional analog voltage using only two resistor values. The accuracy depends on the tolerance of the resistors and on the op-amp's offset voltage; the small negative offset at 000 and the slight errors at other codes are due to these factors.")

    # Save document
    doc.save(out_docx_path)
    print(f"Generated DOCX successfully at {out_docx_path}")

    # Copy to root workspace
    root_docx = Path("MNI_Lab_Journal_Exp_6_to_10_BT25ECE068.docx")
    shutil.copyfile(out_docx_path, root_docx)
    print(f"Copied to root workspace: {root_docx}")

if __name__ == "__main__":
    out_path = Path("sem3/06-mni-lab/experiments/MNI_Lab_Journal_Exp_6_to_10.docx")
    build_reference_docx(out_path)
