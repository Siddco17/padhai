#!/usr/bin/env python3
"""
Generate the exact 15-page reference-matched MNI Laboratory Journal Record:
MEASUREMENT & INSTRUMENTATION LABORATORY (ECL204 / ECL204 Lab)
Visvesvaraya National Institute of Technology, Nagpur
Candidate: Siddharth Sharma | Roll No.: BT25ECE068
Branch / Year / Semester: ECE, 2nd Year / III Semester

Pages:
Page 1: Cover & Index
Pages 2-5: Experiment 6: Regression Analysis (Polynomial, Power and Exponential Models)
Pages 6-9: Experiment 7: Filtering of Signals using Moving Average and EWMA
Pages 10-11: Experiment 8: Measurement of Unknown Capacitance using Op-Amp Differentiator
Pages 12-13: Experiment 9: Signal Conditioning Circuit for Thermistor
Pages 14-15: Experiment 10: R-2R Ladder Digital-to-Analog Converter
"""

import sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, Image, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class ReferenceNumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(ReferenceNumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_header_footer(self, page_count):
        self.saveState()
        p = self._pageNumber

        # Page-specific Header Mapping
        header_map = {
            1: ("", ""),
            2: ("Experiment 6: Regression Analysis", "M&I Laboratory"),
            3: ("Experiment 6: Regression Analysis", "M&I Laboratory"),
            4: ("Experiment 6: Regression Analysis", "M&I Laboratory"),
            5: ("Experiment 6: Regression Analysis", "M&I Laboratory"),
            6: ("Experiment 7: Filtering of Signals (Moving Average)", "M&I Laboratory"),
            7: ("Experiment 7: Filtering of Signals (Moving Average)", "M&I Laboratory"),
            8: ("Experiment 7: Filtering of Signals (Moving Average)", "M&I Laboratory"),
            9: ("Experiment 7: Filtering of Signals (Moving Average)", "M&I Laboratory"),
            10: ("Experiment 8: Measurement of Unknown Capacitance", "M&I Laboratory"),
            11: ("Experiment 8: Measurement of Unknown Capacitance", "M&I Laboratory"),
            12: ("Experiment 9: Signal Conditioning Circuit for Thermistor", "M&I Laboratory"),
            13: ("Experiment 9: Signal Conditioning Circuit for Thermistor", "M&I Laboratory"),
            14: ("Experiment 10: R-2R Ladder Digital-to-Analog Converter", "M&I Laboratory"),
            15: ("Experiment 10: R-2R Ladder Digital-to-Analog Converter", "M&I Laboratory"),
        }

        left_hdr, right_hdr = header_map.get(p, ("Measurement & Instrumentation Laboratory", "M&I Laboratory"))

        if p > 1:
            self.setFont("Helvetica-Bold", 8.5)
            self.setFillColor(colors.HexColor("#0B5394"))
            self.drawString(45, 804, left_hdr)
            self.setFont("Helvetica-Bold", 8.5)
            self.setFillColor(colors.HexColor("#0B5394"))
            self.drawRightString(550, 804, right_hdr)
            self.setStrokeColor(colors.HexColor("#999999"))
            self.setLineWidth(0.6)
            self.line(45, 798, 550, 798)

        # Footer on all pages
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#333333"))
        self.drawString(45, 26, "Name: Siddharth Sharma   |   Roll No.: BT25ECE068")
        self.drawRightString(550, 26, f"Page {p}")
        self.setStrokeColor(colors.HexColor("#CCCCCC"))
        self.setLineWidth(0.5)
        self.line(45, 36, 550, 36)

        self.restoreState()


def build_pdf():
    out_pdf_path = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/experiments/MNI_Lab_Journal_Exp_6_to_10.pdf")
    out_pdf_path.parent.mkdir(parents=True, exist_ok=True)
    root_pdf = Path("/Users/sidd/Desktop/padhai/MNI_Lab_Journal_Exp_6_to_10_BT25ECE068.pdf")
    fig_dir = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/experiments/figures")

    # A4 dimensions: 595.27 x 841.89 pt
    # Printable width: 595.27 - 90 = 505.27 pt
    doc = SimpleDocTemplate(
        str(out_pdf_path),
        pagesize=A4,
        leftMargin=45,
        rightMargin=45,
        topMargin=46,
        bottomMargin=46
    )

    styles = getSampleStyleSheet()

    # Colors matching reference screenshots
    TEAL_TITLE = colors.HexColor("#005A9C")
    DARK_HEADING = colors.HexColor("#0B5394")
    TEXT_COLOR = colors.HexColor("#1A1A1A")
    CODE_BORDER = colors.HexColor("#B0BEC5")
    CODE_BG = colors.HexColor("#FFFFFF")
    TABLE_HDR_BG = colors.HexColor("#D9E8F5")
    TABLE_HDR_CYAN = colors.HexColor("#E0F2F1")
    TABLE_HDR_GREEN = colors.HexColor("#E2F0D9")
    TABLE_BORDER = colors.HexColor("#999999")
    TABLE_INNER = colors.HexColor("#CCCCCC")

    # Styles
    cover_top = ParagraphStyle('CoverTop', parent=styles['Normal'],
                               fontName='Helvetica-Bold', fontSize=10, leading=13,
                               textColor=DARK_HEADING, alignment=1, spaceAfter=22)

    cover_main = ParagraphStyle('CoverMain', parent=styles['Normal'],
                                fontName='Helvetica-Bold', fontSize=13, leading=16,
                                textColor=colors.black, alignment=1, spaceAfter=4)

    cover_sub = ParagraphStyle('CoverSub', parent=styles['Normal'],
                               fontName='Helvetica', fontSize=10.5, leading=13.5,
                               textColor=TEXT_COLOR, alignment=1, spaceAfter=3)

    cover_inst = ParagraphStyle('CoverInst', parent=styles['Normal'],
                                fontName='Helvetica', fontSize=9.5, leading=12.5,
                                textColor=TEXT_COLOR, alignment=1, spaceAfter=22)

    exp_title = ParagraphStyle('ExpTitle', parent=styles['Normal'],
                               fontName='Helvetica-Bold', fontSize=13, leading=16,
                               textColor=TEAL_TITLE, spaceBefore=4, spaceAfter=6)

    sec_head = ParagraphStyle('SecHead', parent=styles['Normal'],
                              fontName='Helvetica-Bold', fontSize=9.5, leading=12.5,
                              textColor=TEAL_TITLE, spaceBefore=6, spaceAfter=3, keepWithNext=True)

    sub_head = ParagraphStyle('SubHead', parent=styles['Normal'],
                              fontName='Helvetica-Bold', fontSize=8.5, leading=11,
                              textColor=colors.HexColor("#006699"), spaceBefore=4, spaceAfter=2, keepWithNext=True)

    body = ParagraphStyle('Body', parent=styles['Normal'],
                          fontName='Helvetica', fontSize=8, leading=11,
                          textColor=TEXT_COLOR, spaceAfter=3)

    body_bold = ParagraphStyle('BodyBold', parent=styles['Normal'],
                              fontName='Helvetica-Bold', fontSize=8, leading=11,
                              textColor=TEXT_COLOR, spaceAfter=3)

    bullet_style = ParagraphStyle('BulletStyle', parent=styles['Normal'],
                                  fontName='Helvetica', fontSize=8, leading=11,
                                  textColor=TEXT_COLOR, leftIndent=12, firstLineIndent=-8, spaceAfter=2)

    formula_disp = ParagraphStyle('FormulaDisp', parent=styles['Normal'],
                                  fontName='Helvetica', fontSize=8.5, leading=12,
                                  textColor=colors.HexColor("#000000"), alignment=1, spaceBefore=3, spaceAfter=3)

    caption_style = ParagraphStyle('CaptionStyle', parent=styles['Normal'],
                                   fontName='Helvetica-Oblique', fontSize=7.5, leading=9.5,
                                   textColor=colors.HexColor("#444444"), alignment=1, spaceBefore=2, spaceAfter=4)

    code_font = ParagraphStyle('CodeFont', parent=styles['Normal'],
                               fontName='Courier', fontSize=7.0, leading=8.8,
                               textColor=colors.HexColor("#111111"))

    prompt_style = ParagraphStyle('PromptStyle', parent=styles['Normal'],
                                  fontName='Courier-Bold', fontSize=7.2, leading=9.0,
                                  textColor=colors.HexColor("#006600"), spaceBefore=3, spaceAfter=1)

    out_prompt_style = ParagraphStyle('OutPromptStyle', parent=styles['Normal'],
                                      fontName='Courier-Bold', fontSize=7.2, leading=9.0,
                                      textColor=colors.HexColor("#8B0000"), spaceBefore=3, spaceAfter=1)

    th_cell = ParagraphStyle('THCell', parent=styles['Normal'],
                             fontName='Helvetica-Bold', fontSize=7.5, leading=9.5,
                             textColor=colors.HexColor("#0B3C5D"), alignment=1)

    tb_cell = ParagraphStyle('TBCell', parent=styles['Normal'],
                             fontName='Helvetica', fontSize=7.2, leading=9.2,
                             textColor=TEXT_COLOR, alignment=1)

    tb_cell_left = ParagraphStyle('TBCellLeft', parent=styles['Normal'],
                                  fontName='Helvetica', fontSize=7.2, leading=9.2,
                                  textColor=TEXT_COLOR)

    tb_cell_bold = ParagraphStyle('TBCellBold', parent=styles['Normal'],
                                  fontName='Helvetica-Bold', fontSize=7.2, leading=9.2,
                                  textColor=TEXT_COLOR, alignment=1)

    def make_code_box(code_html, width=505):
        p = Paragraph(code_html, code_font)
        t = Table([[p]], colWidths=[width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
            ('BOX', (0,0), (-1,-1), 0.6, CODE_BORDER),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 6),
            ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ]))
        return t

    story = []

    # =========================================================================
    # PAGE 1: COVER & INDEX
    # =========================================================================
    story.append(Paragraph("Measurement &amp; Instrumentation Laboratory", cover_top))
    story.append(Paragraph("MEASUREMENT &amp; INSTRUMENTATION LABORATORY", cover_main))
    story.append(Paragraph("Laboratory Record (Experiments 6 – 10)", cover_sub))
    story.append(Paragraph("Visvesvaraya National Institute of Technology, Nagpur", cover_inst))

    # Candidate Meta Table
    cand_meta = [
        [Paragraph("<b>Name</b>", th_cell), Paragraph("<b>Roll No.</b>", th_cell), Paragraph("<b>Branch / Year / Semester</b>", th_cell)],
        [Paragraph("Siddharth Sharma", tb_cell), Paragraph("BT25ECE068", tb_cell), Paragraph("ECE, 2nd Year / III Semester", tb_cell)]
    ]
    t_cand = Table(cand_meta, colWidths=[165, 120, 220])
    t_cand.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_CYAN),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_cand)
    story.append(Spacer(1, 28))

    story.append(Paragraph("<b>INDEX</b>", ParagraphStyle('IndexTitle', parent=styles['Normal'],
                                                         fontName='Helvetica-Bold', fontSize=11, leading=14,
                                                         alignment=1, spaceAfter=8)))

    # Index Table
    index_rows = [
        [Paragraph("<b>No.</b>", th_cell), Paragraph("<b>Name of the Experiment</b>", th_cell), Paragraph("<b>Page No.</b>", th_cell)],
        [Paragraph("6", tb_cell), Paragraph("Regression Analysis (Polynomial, Power and Exponential Models)", tb_cell_left), Paragraph("2", tb_cell)],
        [Paragraph("7", tb_cell), Paragraph("Filtering of Signals using Moving Average and EWMA", tb_cell_left), Paragraph("6", tb_cell)],
        [Paragraph("8", tb_cell), Paragraph("Measurement of Unknown Capacitance using Op-Amp Differentiator", tb_cell_left), Paragraph("10", tb_cell)],
        [Paragraph("9", tb_cell), Paragraph("Signal Conditioning Circuit for Thermistor", tb_cell_left), Paragraph("12", tb_cell)],
        [Paragraph("10", tb_cell), Paragraph("R-2R Ladder Digital-to-Analog Converter", tb_cell_left), Paragraph("14", tb_cell)]
    ]
    t_idx = Table(index_rows, colWidths=[45, 385, 75])
    t_idx.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_CYAN),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 4.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4.5),
        ('LEFTPADDING', (1,1), (1,-1), 8),
    ]))
    story.append(t_idx)

    # =========================================================================
    # PAGE 2: EXPERIMENT 6 — AIM, OBJECTIVES, THEORY
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Experiment 6: Regression Analysis", exp_title))

    story.append(Paragraph("Aim", sec_head))
    story.append(Paragraph(
        "To fit linear, quadratic, cubic and any higher-order polynomial, power and exponential models to a set of "
        "measured (x, y) data points using the method of least squares, implemented entirely with user-defined "
        "functions (no fitting libraries), and to compare the fits graphically.", body
    ))

    story.append(Paragraph("Objectives", sec_head))
    story.append(Paragraph("1. Accept the number of data points and the (x, y) values from the user.", bullet_style))
    story.append(Paragraph("2. Fit a polynomial of any order chosen by the user (1st, 2nd, 3rd … 10th) and plot all fits together with the original data on one graph.", bullet_style))
    story.append(Paragraph("3. Fit the power model y = a·xᵇ and the exponential model y = a·eᵇˣ and compare them with the data.", bullet_style))
    story.append(Paragraph("4. Judge the goodness of each fit using the coefficient of determination R².", bullet_style))

    story.append(Paragraph("Theory", sec_head))
    story.append(Paragraph(
        "<b>Regression analysis</b> finds the curve that best represents a set of measured points (xᵢ, yᵢ), i = 1 … N. "
        "Measured data always contain random error, so instead of passing a curve through every point we "
        "choose the curve that minimises the total squared error (<b>least-squares criterion</b>).", body
    ))

    story.append(Paragraph("For an m-th order polynomial", body))
    story.append(Paragraph("<i>y</i> = <i>a</i><sub>0</sub> + <i>a</i><sub>1</sub><i>x</i> + <i>a</i><sub>2</sub><i>x</i><sup>2</sup> + &hellip; + <i>a<sub>m</sub>x<sup>m</sup></i>", formula_disp))
    story.append(Paragraph("the sum of squared errors is", body))
    story.append(Paragraph("<i>S</i> = &sum;<sub><i>i</i>=1</sub><sup><i>N</i></sup> (<i>y<sub>i</sub></i> &minus; <i>a</i><sub>0</sub> &minus; <i>a</i><sub>1</sub><i>x<sub>i</sub></i> &minus; &hellip; &minus; <i>a<sub>m</sub>x<sub>i</sub><sup>m</sup></i>)<sup>2</sup>", formula_disp))

    story.append(Paragraph(
        "Setting &part;S/&part;aⱼ = 0 for j = 0 … m gives the <b>normal equations</b> — (m+1) linear equations in (m+1) unknowns:", body
    ))
    story.append(Paragraph(
        "&sum;<sub><i>k</i>=0</sub><sup><i>m</i></sup> <i>a<sub>k</sub></i> &sum;<sub><i>i</i>=1</sub><sup><i>N</i></sup> <i>x<sub>i</sub></i><sup><i>j</i>+<i>k</i></sup> = "
        "&sum;<sub><i>i</i>=1</sub><sup><i>N</i></sup> <i>y<sub>i</sub> x<sub>i</sub><sup>j</sup></i>, &nbsp;&nbsp;&nbsp; <i>j</i> = 0, 1, &hellip;, <i>m</i>", formula_disp
    ))

    story.append(Paragraph(
        "These are solved by <b>Gaussian elimination with partial pivoting</b> (written as a user-defined function). For "
        "m = 1 they reduce to the familiar straight-line formulas", body
    ))
    story.append(Paragraph(
        "<i>a</i><sub>1</sub> = [ <i>N</i> &sum; <i>x<sub>i</sub>y<sub>i</sub></i> &minus; &sum; <i>x<sub>i</sub></i> &sum; <i>y<sub>i</sub></i> ] / [ <i>N</i> &sum; <i>x<sub>i</sub></i><sup>2</sup> &minus; (&sum; <i>x<sub>i</sub></i>)<sup>2</sup> ], &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
        "<i>a</i><sub>0</sub> = <i>y&#772;</i> &minus; <i>a</i><sub>1</sub><i>x&#772;</i>", formula_disp
    ))

    story.append(Paragraph(
        "At least m + 1 points are needed for an m-th order fit. To keep the high-order normal equations well "
        "conditioned, x is internally scaled to x / max|x| and the coefficients are scaled back afterwards.", body
    ))

    story.append(Paragraph(
        "<b>Non-linear models (linearisation):</b> taking natural logarithms converts them into straight lines, which are "
        "then fitted with the same order-1 routine:", body
    ))
    story.append(Paragraph(
        "<b>Power:</b> <i>y</i> = <i>ax<sup>b</sup></i> &nbsp;&implies;&nbsp; ln <i>y</i> = ln <i>a</i> + <i>b</i> ln <i>x</i> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
        "<b>Exponential:</b> <i>y</i> = <i>ae<sup>bx</sup></i> &nbsp;&implies;&nbsp; ln <i>y</i> = ln <i>a</i> + <i>bx</i>", formula_disp
    ))

    story.append(Paragraph("<b>Goodness of fit:</b>", body_bold))
    story.append(Paragraph(
        "<i>R</i><sup>2</sup> = 1 &minus; [ &sum;(<i>y<sub>i</sub></i> &minus; <i>y&#770;<sub>i</sub></i>)<sup>2</sup> ] / [ &sum;(<i>y<sub>i</sub></i> &minus; <i>y&#772;</i>)<sup>2</sup> ]", formula_disp
    ))

    story.append(Paragraph(
        "R² = 1 means a perfect fit. A very high order always increases R², but the curve may oscillate between "
        "points (over-fitting), so the lowest order that describes the trend is preferred.", body
    ))

    # =========================================================================
    # PAGE 3: EXPERIMENT 6 — CODE: In [1] & In [2]
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Code", sec_head))
    story.append(Paragraph("User-defined functions (least squares, Gaussian elimination, evaluation, R²)", sub_head))

    story.append(Paragraph("In [1]:", prompt_style))
    code_in1 = (
        "import math<br/>"
        "import matplotlib.pyplot as plt<br/>"
        "<br/>"
        "def gauss_solve(A, b):&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# Gaussian elimination with partial pivoting<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;n = len(b); M = [row[:] + [bi] for row, bi in zip(A, b)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for c in range(n):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;p = max(range(c, n), key=lambda r: abs(M[r][c])); M[c], M[p] = M[p], M[c]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for r in range(c + 1, n):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;f = M[r][c] / M[c][c]; M[r] = [u - f * v for u, v in zip(M[r], M[c])]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;a = [0.0] * n<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for r in reversed(range(n)):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a[r] = (M[r][n] - sum(M[r][j] * a[j] for j in range(r + 1, n))) / M[r][r]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return a<br/>"
        "<br/>"
        "def polyfit(x, y, m):&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# normal equations (x scaled for numerical stability)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;s = max(abs(v) for v in x); u = [v / s for v in x]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;A = [[sum(ui ** (i + j) for ui in u) for j in range(m + 1)] for i in range(m + 1)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;b = [sum(yi * ui ** i for ui, yi in zip(u, y)) for i in range(m + 1)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return [c / s ** i for i, c in enumerate(gauss_solve(A, b))]<br/>"
        "<br/>"
        "peval = lambda a, x: sum(c * x ** i for i, c in enumerate(a))<br/>"
        "r2 = lambda y, yh: 1 - sum((p - q) ** 2 for p, q in zip(y, yh)) / sum((p - sum(y) / len(y)) ** 2 for p in y)"
    )
    story.append(make_code_box(code_in1))
    story.append(Spacer(1, 8))

    story.append(Paragraph("Input data and polynomial fits of any order (all on one plot)", sub_head))
    story.append(Paragraph("In [2]:", prompt_style))
    code_in2 = (
        "n = int(input(\"How many data points? \"))<br/>"
        "x, y = zip(*[map(float, input(f\"Point {i + 1} (x y): \").split()) for i in range(n)])<br/>"
        "orders = [int(v) for v in input(\"Order(s) to fit (comma separated): \").split(\",\")]<br/>"
        "xs = [min(x) + i * (max(x) - min(x)) / 300 for i in range(301)]<br/>"
        "<br/>"
        "plt.figure(figsize=(8, 5)); plt.plot(x, y, \"ko--\", label=\"Original data\")<br/>"
        "for m in orders:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;a = polyfit(x, y, m)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;print(f\"\\nOrder {m}: R² = {r2(y, [peval(a, v) for v in x]):.5f}\")<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;print(\"&nbsp;&nbsp;y = \" + \" \".join(f\"{c:+.4g}x^{i}\" for i, c in enumerate(a)))<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;plt.plot(xs, [peval(a, v) for v in xs], label=f\"Order {m}\")<br/>"
        "plt.title(\"Polynomial regression\"); plt.xlabel(\"x\"); plt.ylabel(\"y\")<br/>"
        "plt.grid(alpha=0.3); plt.legend(); plt.show()"
    )
    story.append(make_code_box(code_in2))

    # =========================================================================
    # PAGE 4: EXPERIMENT 6 — Out [2], GRAPH, In [3]
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Out [2]:", out_prompt_style))
    out2_text = (
        "How many data points? 12<br/>"
        "Point 1 (x y): 1 2.3<br/>"
        "Point 2 (x y): 2 3.1<br/>"
        "Point 3 (x y): 3 4.8<br/>"
        "Point 4 (x y): 4 7.2<br/>"
        "Point 5 (x y): 5 9.6<br/>"
        "Point 6 (x y): 6 13.5<br/>"
        "Point 7 (x y): 7 17.9<br/>"
        "Point 8 (x y): 8 23.4<br/>"
        "Point 9 (x y): 9 29.8<br/>"
        "Point 10 (x y): 10 37.1<br/>"
        "Point 11 (x y): 11 45.6<br/>"
        "Point 12 (x y): 12 55.2<br/>"
        "Order(s) to fit (comma separated): 1,2,3,10<br/>"
        "<br/>"
        "Order 1: R² = 0.92647<br/>"
        "&nbsp;&nbsp;y = -9.874x^0 +4.718x^1<br/>"
        "<br/>"
        "Order 2: R² = 0.99958<br/>"
        "&nbsp;&nbsp;y = +3.284x^0 -0.9215x^1 +0.4338x^2<br/>"
        "<br/>"
        "Order 3: R² = 0.99996<br/>"
        "&nbsp;&nbsp;y = +1.836x^0 +0.1975x^1 +0.227x^2 +0.01061x^3<br/>"
        "<br/>"
        "Order 10: R² = 0.99999<br/>"
        "&nbsp;&nbsp;y = -52.69x^0 +151.9x^1 -168.9x^2 +101.2x^3 -36.57x^4 +8.444x^5 -1.275x^6 +0.1252x^7 -0.007717x^8 +0.0002708x^9 -4.128e-06x^10"
    )
    story.append(make_code_box(out2_text))
    story.append(Spacer(1, 4))

    # Graph 1: Polynomial Regression
    p_fig6_poly = fig_dir / "ref_fig_exp6_poly.png"
    if p_fig6_poly.exists():
        story.append(Image(str(p_fig6_poly), width=390, height=210))

    story.append(Paragraph("Power and exponential models", sec_head))
    story.append(Paragraph("In [3]:", prompt_style))
    code_in3 = (
        "ln_y = [math.log(v) for v in y]<br/>"
        "c0, b = polyfit([math.log(v) for v in x], ln_y, 1); A = math.exp(c0)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# ln y = ln A + b ln x<br/>"
        "d0, B = polyfit(x, ln_y, 1); E = math.exp(d0)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# ln y = ln E + B x<br/>"
        "print(f\"Power model&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;: y = {A:.4f} x^{b:.4f}&nbsp;&nbsp;&nbsp;R² = {r2(y, [A * v ** b for v in x]):.5f}\")<br/>"
        "print(f\"Exponential model : y = {E:.4f} e^({B:.4f}x) R² = {r2(y, [E * math.exp(B * v) for v in x]):.5f}\")<br/>"
        "<br/>"
        "plt.figure(figsize=(8, 5)); plt.plot(x, y, \"ko\", label=\"Original data\")<br/>"
        "plt.plot(xs, [A * v ** b for v in xs], label=f\"Power: y = {A:.3f}x^{b:.3f}\")<br/>"
        "plt.plot(xs, [E * math.exp(B * v) for v in xs], label=f\"Exponential: y = {E:.3f}e^({B:.3f}x)\")<br/>"
        "plt.title(\"Power and exponential regression\"); plt.xlabel(\"x\"); plt.ylabel(\"y\")<br/>"
        "plt.grid(alpha=0.3); plt.legend(); plt.show()"
    )
    story.append(make_code_box(code_in3))

    # =========================================================================
    # PAGE 5: EXPERIMENT 6 — Out [3], GRAPH, OBSERVATIONS, RESULT, CONCLUSION
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Out [3]:", out_prompt_style))
    out3_text = (
        "Power model       : y = 1.3922 x^1.3647   R² = 0.90575<br/>"
        "Exponential model : y = 2.0252 e^(0.2921x) R² = 0.94474"
    )
    story.append(make_code_box(out3_text))
    story.append(Spacer(1, 4))

    # Graph 2: Power and Exponential
    p_fig6_pe = fig_dir / "ref_fig_exp6_power_exp.png"
    if p_fig6_pe.exists():
        story.append(Image(str(p_fig6_pe), width=390, height=210))

    story.append(Paragraph("Observations", sec_head))
    obs_exp6_data = [
        [Paragraph("<b>Model</b>", th_cell), Paragraph("<b>Fitted equation</b>", th_cell), Paragraph("<b>R²</b>", th_cell)],
        [Paragraph("Linear (order 1)", tb_cell), Paragraph("y = 4.718x -9.874", tb_cell), Paragraph("0.92647", tb_cell)],
        [Paragraph("Quadratic (order 2)", tb_cell), Paragraph("y = 0.4338x² -0.9215x +3.2841", tb_cell), Paragraph("0.99958", tb_cell)],
        [Paragraph("Cubic (order 3)", tb_cell), Paragraph("y = 0.01061x³ +0.2270x² +0.1975x +1.8364", tb_cell), Paragraph("0.99996", tb_cell)],
        [Paragraph("10th order", tb_cell), Paragraph("11 coefficients (see output above)", tb_cell), Paragraph("0.99999", tb_cell)],
        [Paragraph("Power", tb_cell), Paragraph("y = 1.3922 x^1.3647", tb_cell), Paragraph("0.90575", tb_cell)],
        [Paragraph("Exponential", tb_cell), Paragraph("y = 2.0252 e^(0.2921x)", tb_cell), Paragraph("0.94474", tb_cell)]
    ]
    t_obs6 = Table(obs_exp6_data, colWidths=[130, 260, 115])
    t_obs6.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_CYAN),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_obs6)
    story.append(Spacer(1, 4))

    story.append(Paragraph("• The straight line cannot follow the upward curvature of the data; its error is largest at the two ends.", bullet_style))
    story.append(Paragraph("• The quadratic and cubic fits almost coincide and pass very close to every point, so R² jumps to ≈ 0.999+.", bullet_style))
    story.append(Paragraph("• The 10th-order fit has the highest R² but wiggles between the points near the ends — over-fitting of measurement noise.", bullet_style))
    story.append(Paragraph("• The exponential model (R² ≈ 0.945) fits better than the power model (R² ≈ 0.906), but both are poorer than the quadratic, so this data is best described by a polynomial.", bullet_style))

    story.append(Paragraph("Result", sec_head))
    story.append(Paragraph(
        "Polynomial (any order), power and exponential regression were implemented with user-defined least-squares functions; the fitted curves and R² values are shown above.", body
    ))

    story.append(Paragraph("Conclusion", sec_head))
    story.append(Paragraph(
        "The least-squares method gives the best-fit curve for noisy measured data. For the given data a 2nd-order (quadratic) polynomial is the best choice: "
        "it gives R² ≈ 0.999 with only three coefficients, while higher orders give a negligible improvement in R² at the cost of over-fitting. "
        "Linearisation with logarithms allows power and exponential models to be fitted with the same linear-regression routine.", body
    ))

    # =========================================================================
    # PAGE 6: EXPERIMENT 7 — AIM, OBJECTIVES, THEORY
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Experiment 7: Filtering of Signals (Moving Average)", exp_title))

    story.append(Paragraph("Aim", sec_head))
    story.append(Paragraph(
        "To remove random noise from measured signals using a recursive moving-average filter and an "
        "exponentially weighted moving-average (EWMA) filter, and to compare their performance on step, "
        "sinusoidal and ramp signals.", body
    ))

    story.append(Paragraph("Objectives", sec_head))
    story.append(Paragraph("1. Generate step, sinusoidal and ramp signals and add random (Gaussian) noise to them.", bullet_style))
    story.append(Paragraph("2. Filter each noisy signal with moving averages of two window sizes (e.g. n = 5 and n = 15) and with an EWMA filter.", bullet_style))
    story.append(Paragraph("3. Plot the noisy, true and filtered signals and compare the filters by their RMS error.", bullet_style))

    story.append(Paragraph("Theory", sec_head))
    story.append(Paragraph(
        "Every measurement contains random fluctuations (noise). A simple way to reduce them is to <b>average</b> the "
        "readings. A plain average over the interval t₁ to t₂ requires every sample in that interval to be stored, so a "
        "<b>moving average</b> is used instead — a window of the latest n samples slides forward by one sample at a "
        "time (k = current sample, n = window size):", body
    ))
    story.append(Paragraph(
        "<i>x&#772;<sub>k</sub></i> = (1/<i>n</i>) &sum;<sub><i>i</i>=<i>k</i>&minus;<i>n</i>+1</sub><sup><i>k</i></sup> <i>x<sub>i</sub></i> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
        "<i>x&#772;</i><sub><i>k</i>&minus;1</sub> = (1/<i>n</i>) &sum;<sub><i>i</i>=<i>k</i>&minus;<i>n</i></sub><sup><i>k</i>&minus;1</sup> <i>x<sub>i</sub></i>", formula_disp
    ))

    story.append(Paragraph(
        "Subtracting the two gives the <b>recursive moving average</b>, which needs only the previous average, the "
        "newest sample and the sample leaving the window:", body
    ))
    story.append(Paragraph("<i>x&#772;<sub>k</sub></i> = <i>x&#772;</i><sub><i>k</i>&minus;1</sub> + (1/<i>n</i>) ( <i>x<sub>k</sub></i> &minus; <i>x</i><sub><i>k</i>&minus;<i>n</i></sub> )", formula_disp))

    story.append(Paragraph("Until n samples are available, the average of all samples received so far is used.", body))

    story.append(Paragraph(
        "<b>Exponentially weighted moving average (EWMA):</b> if the window is lengthened every time a new sample arrives,", body
    ))
    story.append(Paragraph(
        "<i>x&#772;</i><sub><i>k</i>+1</sub> = [ 1 / (<i>n</i> + 1) ] [ <i>x</i><sub><i>k</i>+1</sub> + &sum;<sub><i>i</i>=<i>k</i>&minus;<i>n</i>+1</sub><sup><i>k</i></sup> <i>x<sub>i</sub></i> ] = "
        "[ 1 / (<i>n</i> + 1) ] <i>x</i><sub><i>k</i>+1</sub> + [ <i>n</i> / (<i>n</i> + 1) ] <i>x&#772;<sub>k</sub></i>", formula_disp
    ))

    story.append(Paragraph("Putting &alpha; = n/(n+1), with 0 &lt; &alpha; &lt; 1:", body))
    story.append(Paragraph("<i>x&#772;<sub>k</sub></i> = &alpha; <i>x&#772;</i><sub><i>k</i>&minus;1</sub> + (1 &minus; &alpha;) <i>x<sub>k</sub></i>", formula_disp))

    story.append(Paragraph(
        "Only the previous filtered value has to be stored. Each older sample is multiplied by one more factor of "
        "&alpha;, so old data receive progressively smaller weight and fade out smoothly instead of being dropped abruptly.", body
    ))

    story.append(Paragraph(
        "<b>Trade-off:</b> a larger n (or &alpha; closer to 1) removes more noise but makes the output respond more slowly — "
        "a moving average delays the signal by about (n &minus; 1)/2 samples and an EWMA by about &alpha;/(1 &minus; &alpha;) samples. "
        "This delay is visible as a rounded step edge and as a constant lag on a ramp.", body
    ))

    # =========================================================================
    # PAGE 7: EXPERIMENT 7 — CODE: In [4], In [5], Out [5]
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Code", sec_head))
    story.append(Paragraph("User-defined filter functions", sub_head))

    story.append(Paragraph("In [4]:", prompt_style))
    code_in4 = (
        "import math, random<br/>"
        "import matplotlib.pyplot as plt<br/>"
        "<br/>"
        "def moving_avg(x, n):&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# recursive MA: x̄k = x̄k-1 + (xk - xk-n)/n<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;y = []<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for k in range(len(x)):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;y.append(sum(x[:k + 1]) / (k + 1) if k &lt; n else y[-1] + (x[k] - x[k - n]) / n)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return y<br/>"
        "<br/>"
        "def ewma(x, a):&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;# x̄k = α·x̄k-1 + (1 - α)·xk<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;y = [x[0]]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for v in x[1:]: y.append(a * y[-1] + (1 - a) * v)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return y<br/>"
        "<br/>"
        "rmse = lambda p, q: math.sqrt(sum((u - v) ** 2 for u, v in zip(p, q)) / len(p))"
    )
    story.append(make_code_box(code_in4))
    story.append(Spacer(1, 4))

    story.append(Paragraph("Step, sinusoidal and ramp signals with noise — filtering and comparison", sub_head))
    story.append(Paragraph("In [5]:", prompt_style))
    code_in5 = (
        "ns = [int(v) for v in input(\"Moving-average window sizes (comma separated): \").split(\",\")]<br/>"
        "a = float(input(\"EWMA weight α (0 &lt; α &lt; 1): \"))<br/>"
        "sd = float(input(\"Noise standard deviation: \"))<br/>"
        "random.seed(1); k = range(200)<br/>"
        "signals = {\"Step\": [0 if i &lt; 50 else 5 for i in k],<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\"Sinusoidal\": [5 * math.sin(2 * math.pi * i / 100) for i in k],<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;\"Ramp\": [0.05 * i for i in k]}<br/>"
        "filters = {f\"MA (n={n})\": (lambda v, n=n: moving_avg(v, n)) for n in ns} | {f\"EWMA (α={a})\": lambda v: ewma(v, a)}<br/>"
        "<br/>"
        "fig, ax = plt.subplots(3, 1, figsize=(9, 11))<br/>"
        "print(\"Residual noise RMS = rms(filtered noisy - filtered true):\")<br/>"
        "print(f\"{'Signal':&lt;11}{'Input':&gt;8}\" + \"\".join(f\"{'MA n=' + str(n):&gt;9}\" for n in ns) + f\"{'EWMA':&gt;8}\")<br/>"
        "for axi, (name, s) in zip(ax, signals.items()):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;x = [v + random.gauss(0, sd) for v in s]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;axi.plot(k, x, color=\"0.75\", label=\"Noisy input\"); axi.plot(k, s, \"k--\", label=\"True signal\")<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;row = f\"{name:&lt;11}{rmse(x, s):&gt;8.3f}\"<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for lbl, fn in filters.items():<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;axi.plot(k, fn(x), label=lbl); row += f\"{rmse(fn(x), fn(s)):&gt;9.3f}\"<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;axi.set(title=f\"{name} signal\", xlabel=\"Sample k\", ylabel=\"Amplitude\"); axi.grid(alpha=0.3); axi.legend(fontsize=8)<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;print(row)<br/>"
        "plt.tight_layout(); plt.show()"
    )
    story.append(make_code_box(code_in5))
    story.append(Spacer(1, 4))

    story.append(Paragraph("Out [5]:", out_prompt_style))
    out5_text = (
        "Moving-average window sizes (comma separated): 5,15<br/>"
        "EWMA weight α (0 &lt; α &lt; 1): 0.8<br/>"
        "Noise standard deviation: 0.5<br/>"
        "Residual noise RMS = rms(filtered noisy - filtered true):<br/>"
        "Signal&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Input&nbsp;&nbsp;&nbsp;MA n=5&nbsp;&nbsp;MA n=15&nbsp;&nbsp;&nbsp;&nbsp;EWMA<br/>"
        "Step&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.485&nbsp;&nbsp;&nbsp;&nbsp;0.218&nbsp;&nbsp;&nbsp;&nbsp;0.143&nbsp;&nbsp;&nbsp;0.174<br/>"
        "Sinusoidal&nbsp;&nbsp;&nbsp;0.462&nbsp;&nbsp;&nbsp;&nbsp;0.197&nbsp;&nbsp;&nbsp;&nbsp;0.134&nbsp;&nbsp;&nbsp;0.157<br/>"
        "Ramp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0.523&nbsp;&nbsp;&nbsp;&nbsp;0.256&nbsp;&nbsp;&nbsp;&nbsp;0.163&nbsp;&nbsp;&nbsp;0.214"
    )
    story.append(make_code_box(out5_text))

    # =========================================================================
    # PAGE 8: EXPERIMENT 7 — WAVEFORMS, OBSERVATIONS
    # =========================================================================
    story.append(PageBreak())

    p_fig7_wave = fig_dir / "ref_fig_exp7_waveforms.png"
    if p_fig7_wave.exists():
        story.append(Image(str(p_fig7_wave), width=390, height=360))

    story.append(Paragraph("Observations", sec_head))
    story.append(Paragraph(
        "Residual noise (RMS) left in each output, i.e. rms(filtered noisy − filtered true), so that the filter delay is "
        "not counted as noise. Input noise σ = 0.5; theory predicts σ/√n for the moving average and "
        "σ·√((1−α)/(1+α)) for the EWMA.", body
    ))

    obs_exp7_data = [
        [Paragraph("<b>Signal</b>", th_cell), Paragraph("<b>Input</b>", th_cell), Paragraph("<b>MA n=5</b>", th_cell), Paragraph("<b>MA n=15</b>", th_cell), Paragraph("<b>EWMA</b>", th_cell)],
        [Paragraph("Step", tb_cell), Paragraph("0.485", tb_cell), Paragraph("0.218", tb_cell), Paragraph("0.143", tb_cell), Paragraph("0.174", tb_cell)],
        [Paragraph("Sinusoidal", tb_cell), Paragraph("0.462", tb_cell), Paragraph("0.197", tb_cell), Paragraph("0.134", tb_cell), Paragraph("0.157", tb_cell)],
        [Paragraph("Ramp", tb_cell), Paragraph("0.523", tb_cell), Paragraph("0.256", tb_cell), Paragraph("0.163", tb_cell), Paragraph("0.214", tb_cell)]
    ]
    t_obs7 = Table(obs_exp7_data, colWidths=[105, 100, 100, 100, 100])
    t_obs7.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_BG),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_obs7)
    story.append(Spacer(1, 4))

    story.append(Paragraph("• All filters reduce the noise considerably; the residual noise falls roughly as 1/√n, so n = 15 gives the smoothest output.", bullet_style))
    story.append(Paragraph("• On the step, the filtered output does not jump instantly — it rises over about n samples (MA) or with an exponential curve (EWMA).", bullet_style))
    story.append(Paragraph("• On the sinusoid, the larger window reduces the peak amplitude slightly and shifts the wave to the right (phase lag).", bullet_style))
    story.append(Paragraph("• On the ramp, the filtered output runs parallel to the true signal but lags behind it by a constant amount (≈ (n−1)/2 samples for MA).", bullet_style))

    # =========================================================================
    # PAGE 9: EXPERIMENT 7 — BULLETS (CONT), RESULT, CONCLUSION
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph(
        "• The EWMA (α = 0.8, equivalent to n ≈ 4) needs only one stored value and performs close to the n = 5 moving average.", bullet_style
    ))
    story.append(Spacer(1, 6))

    story.append(Paragraph("Result", sec_head))
    story.append(Paragraph(
        "Step, sinusoidal and ramp signals corrupted by Gaussian noise were filtered with a recursive moving-average "
        "filter (n = 5 and n = 15) and an EWMA filter (α = 0.8). The filtered and original signals were "
        "plotted together and the RMS errors were tabulated.", body
    ))

    story.append(Paragraph("Conclusion", sec_head))
    story.append(Paragraph(
        "Moving-average filtering is a simple and effective way to suppress random noise in measurements. The "
        "recursive form avoids storing and re-summing the whole data record, and the EWMA reduces the "
        "memory requirement to a single value while giving lower weight to older data. Increasing the window (or "
        "α) improves noise removal but increases the delay of the output, so the window size must be chosen as a "
        "compromise between smoothness and speed of response.", body
    ))

    # =========================================================================
    # PAGE 10: EXPERIMENT 8 — AIM, APPARATUS, THEORY, CIRCUIT DIAGRAM
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Experiment 8: Measurement of Unknown Capacitance using Op-Amp Differentiator", exp_title))

    story.append(Paragraph("Aim", sec_head))
    story.append(Paragraph(
        "To determine the value of an unknown capacitor using an op-amp differentiator circuit, from the relation "
        "between the output voltage and the rate of change of the input voltage.", body
    ))

    story.append(Paragraph("Apparatus", sec_head))
    story.append(Paragraph(
        "IC 741 op-amp, unknown capacitor C, resistors (R = 10 kΩ, Rs = 100 Ω), function generator, dual DC "
        "power supply (±12 V), CRO / DSO, breadboard and connecting wires.", body
    ))

    story.append(Paragraph("Theory", sec_head))
    story.append(Paragraph(
        "In an op-amp differentiator the capacitor is placed at the input and the resistor R in the feedback path. "
        "The inverting terminal is at virtual ground, so the capacitor current i = C dVin/dt flows entirely through R, "
        "giving", body
    ))
    story.append(Paragraph("<i>V<sub>o</sub></i> = &minus;<i>RC</i> [ <i>dV<sub>in</sub></i> / <i>dt</i> ]", formula_disp))

    story.append(Paragraph(
        "The output is proportional to the rate of change of the input, with RC as the constant of proportionality, "
        "so if R and the input are known, C can be found from the measured output. For a sinusoidal input Vin = Vm sin &omega;t:", body
    ))
    story.append(Paragraph(
        "<i>V<sub>o</sub></i> = &minus;&omega;<i>RC V<sub>m</sub></i> cos &omega;<i>t</i> &nbsp;&nbsp;&implies;&nbsp;&nbsp; "
        "<i>V</i><sub><i>o</i>(peak)</sub> = 2&pi;<i>fRC V<sub>m</sub></i> &nbsp;&nbsp;&implies;&nbsp;&nbsp; "
        "<i>C</i> = <i>V</i><sub><i>o</i>(peak)</sub> / [ 2&pi;<i>f R V<sub>m</sub></i> ]", formula_disp
    ))

    story.append(Paragraph(
        "The output is a (phase-shifted) cosine whose amplitude increases linearly with frequency (gain rises at 20 "
        "dB/decade). A graph of Vo against f is therefore a straight line through the origin with slope 2πRCVm, "
        "which gives an averaged value of C.", body
    ))

    story.append(Paragraph(
        "<b>Practical differentiator:</b> an ideal differentiator has very high gain at high frequency and amplifies noise. "
        "A small resistor Rs in series with C limits the high-frequency gain to R/Rs above fb = 1/(2πRsC). With Rs = "
        "100 Ω and C ≈ 0.1 µF, fb ≈ 16 kHz, so the circuit differentiates accurately in the 100 Hz – 1 kHz range used "
        "here (the effect of Rs is below 0.3 %).", body
    ))

    story.append(Paragraph("Circuit Diagram", sec_head))
    p_fig8_ckt = fig_dir / "ref_fig_exp8_circuit.png"
    if p_fig8_ckt.exists():
        story.append(Image(str(p_fig8_ckt), width=420, height=170))
        story.append(Paragraph("Fig. 8.1: Practical op-amp differentiator for capacitance measurement (IC 741 supply ±12 V)", caption_style))

    # =========================================================================
    # PAGE 11: EXPERIMENT 8 — PROCEDURE, OBSERVATIONS, CALCULATIONS, GRAPH, RESULT, CONCLUSION
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Procedure", sec_head))
    story.append(Paragraph("1. Connect the circuit on the breadboard with the unknown capacitor C, R = 10 kΩ and Rs = 100 Ω; apply ±12 V to the IC 741.", bullet_style))
    story.append(Paragraph("2. Apply a 1 V peak sine wave from the function generator and set the frequency to 100 Hz.", bullet_style))
    story.append(Paragraph("3. Observe the input and output on the CRO and note the peak output voltage Vo.", bullet_style))
    story.append(Paragraph("4. Repeat for 200, 300, 500, 800 Hz and 1 kHz, keeping the input amplitude constant.", bullet_style))
    story.append(Paragraph("5. Calculate C for each reading, and also from the slope of the Vo–f graph.", bullet_style))

    story.append(Paragraph("Observations", sec_head))
    story.append(Paragraph(
        "R = 10 kΩ, Rs = 100 Ω, input Vm = 1 V (peak) sine, supply ±12 V. Output is a sinusoid shifted by 90° from the input.", body
    ))

    obs_exp8_data = [
        [Paragraph("<b>Sr. No.</b>", th_cell), Paragraph("<b>Frequency f (Hz)</b>", th_cell), Paragraph("<b>Output Vo (peak) (V)</b>", th_cell), Paragraph("<b>Gain Vo/Vm</b>", th_cell), Paragraph("<b>C = Vo / 2πfRVm (µF)</b>", th_cell)],
        [Paragraph("1", tb_cell), Paragraph("100", tb_cell), Paragraph("0.64", tb_cell), Paragraph("0.64", tb_cell), Paragraph("0.1019", tb_cell)],
        [Paragraph("2", tb_cell), Paragraph("200", tb_cell), Paragraph("1.30", tb_cell), Paragraph("1.30", tb_cell), Paragraph("0.1035", tb_cell)],
        [Paragraph("3", tb_cell), Paragraph("300", tb_cell), Paragraph("1.90", tb_cell), Paragraph("1.90", tb_cell), Paragraph("0.1008", tb_cell)],
        [Paragraph("4", tb_cell), Paragraph("500", tb_cell), Paragraph("3.22", tb_cell), Paragraph("3.22", tb_cell), Paragraph("0.1025", tb_cell)],
        [Paragraph("5", tb_cell), Paragraph("800", tb_cell), Paragraph("5.10", tb_cell), Paragraph("5.10", tb_cell), Paragraph("0.1015", tb_cell)],
        [Paragraph("6", tb_cell), Paragraph("1000", tb_cell), Paragraph("6.42", tb_cell), Paragraph("6.42", tb_cell), Paragraph("0.1022", tb_cell)]
    ]
    t_obs8 = Table(obs_exp8_data, colWidths=[55, 110, 115, 95, 130])
    t_obs8.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_GREEN),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_obs8)
    story.append(Spacer(1, 4))

    story.append(Paragraph("Calculations", sec_head))
    story.append(Paragraph(
        "For f = 500 Hz: C = Vo / (2πfRVm) = 3.22 / (2π &times; 500 &times; 10 &times; 10³ &times; 1) = <b>0.1025 µF</b>.<br/>"
        "Average of the six readings: <b>C = 0.1020 µF</b>. Slope of Vo–f graph = 6.406 mV/Hz &implies; C = slope / (2πRVm) = <b>0.1020 µF</b>.<br/>"
        "Marked value of the capacitor (code 104) = 0.1 µF; <b>% error = 2.0 %</b> (within the &plusmn;10 % tolerance of the capacitor).", body
    ))

    story.append(Paragraph("Graph", sec_head))
    p_fig8_g = fig_dir / "ref_fig_exp8_graphs.png"
    if p_fig8_g.exists():
        story.append(Image(str(p_fig8_g), width=440, height=180))
        story.append(Paragraph("Fig. 8.2: (a) Input and differentiated output, (b) Vo–f graph", caption_style))

    story.append(Paragraph("Result", sec_head))
    story.append(Paragraph(
        "The value of the unknown capacitor found using the op-amp differentiator is <b>C &approx; 0.102 µF</b> (graphical value 0.102 µF), "
        "which agrees with the marked value 0.1 µF within 2 %.", body
    ))

    story.append(Paragraph("Conclusion", sec_head))
    story.append(Paragraph(
        "The differentiator output is proportional to RC &times; dVin/dt, so the unknown C is obtained directly from the "
        "output amplitude. Vo rose linearly with frequency as expected; the small error is due to component "
        "tolerances and CRO reading error.", body
    ))

    # =========================================================================
    # PAGE 12: EXPERIMENT 9 — AIM, APPARATUS, THEORY, CIRCUIT DIAGRAM, PROCEDURE 1
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Experiment 9: Signal Conditioning Circuit for Thermistor", exp_title))

    story.append(Paragraph("Aim", sec_head))
    story.append(Paragraph(
        "To design a signal conditioning circuit for a thermistor that converts the change in its resistance with the "
        "temperature of water into a proportional change in output voltage (&Delta;V), and to tabulate R, T and &Delta;V.", body
    ))

    story.append(Paragraph("Apparatus", sec_head))
    story.append(Paragraph(
        "NTC thermistor, IC 741 op-amp, resistors (10 kΩ &times; 2, 5 kΩ, 100 kΩ &times; 2, 160 kΩ &times; 2), DC power supply (+5 "
        "V bridge, &plusmn;12 V op-amp), digital multimeter, thermometer, beaker with water, heater, breadboard and wires.", body
    ))

    story.append(Paragraph("Theory", sec_head))
    story.append(Paragraph(
        "A thermistor is a semiconductor resistor whose resistance changes strongly with temperature. In an NTC "
        "thermistor the resistance falls as temperature rises, according to", body
    ))
    story.append(Paragraph(
        "<i>R<sub>T</sub></i> = <i>R</i><sub>0</sub> <i>e</i><sup>&beta;(1/<i>T</i> &minus; 1/<i>T</i><sub>0</sub>)</sup> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (<i>T, T</i><sub>0</sub> in kelvin)", formula_disp
    ))

    story.append(Paragraph(
        "where R0 is the resistance at reference temperature T0 and &beta; is the material constant. A change of "
        "resistance cannot be read directly by an indicator or ADC, so a signal conditioning circuit converts it into "
        "a voltage: a Wheatstone bridge produces a small differential voltage and a difference amplifier amplifies it to the required level.", body
    ))

    story.append(Paragraph(
        "The bridge is balanced at the reference temperature 30 °C (R3 = RT(30 °C) = 5 kΩ, R1 = R2), so VA = Vs/2 "
        "and &Delta;V = 0. As the temperature rises RT decreases, VB rises and", body
    ))
    story.append(Paragraph(
        "<i>V<sub>B</sub></i> &minus; <i>V<sub>A</sub></i> = <i>V<sub>s</sub></i> [ <i>R</i><sub>3</sub> / (<i>R</i><sub>3</sub> + <i>R<sub>T</sub></i>) &minus; 1/2 ], &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
        "<i>V<sub>o</sub></i> = &Delta;<i>V</i> = (<i>R<sub>f</sub></i> / <i>R<sub>a</sub></i>) (<i>V<sub>B</sub></i> &minus; <i>V<sub>A</sub></i>)", formula_disp
    ))

    story.append(Paragraph(
        "<b>Design:</b> with Vs = 5 V and RT = 3 kΩ at 50 °C, VB &minus; VA = 5(5/8 &minus; 1/2) = 0.625 V. For &Delta;V = 1 V at 50 °C the "
        "gain must be 1.6, so Ra = 100 kΩ and Rf = 160 kΩ. Ra &gg; bridge resistance, so the amplifier does not load the bridge.", body
    ))

    story.append(Paragraph("Circuit Diagram", sec_head))
    p_fig9_ckt = fig_dir / "ref_fig_exp9_circuit.png"
    if p_fig9_ckt.exists():
        story.append(Image(str(p_fig9_ckt), width=420, height=200))
        story.append(Paragraph("Fig. 9.1: Thermistor bridge with difference amplifier (IC 741 supply ±12 V)", caption_style))

    story.append(Paragraph("Procedure", sec_head))
    story.append(Paragraph("1. Measure the thermistor resistance at room temperature with the multimeter and set R3 equal to RT at 30 °C.", bullet_style))

    # =========================================================================
    # PAGE 13: EXPERIMENT 9 — PROCEDURE 2-5, OBSERVATIONS, CALCULATIONS, GRAPH, RESULT, CONCLUSION
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("2. Connect the bridge and the difference amplifier as shown; check that Vo &approx; 0 V at 30 °C.", bullet_style))
    story.append(Paragraph("3. Immerse the thermistor and the thermometer in water and heat it slowly.", bullet_style))
    story.append(Paragraph("4. At every 5 °C rise note the thermistor resistance RT (multimeter) and the output voltage &Delta;V.", bullet_style))
    story.append(Paragraph("5. Plot RT vs temperature and &Delta;V vs temperature.", bullet_style))

    story.append(Paragraph("Observations", sec_head))
    story.append(Paragraph(
        "Vs = 5 V, R1 = R2 = 10 kΩ, R3 = 5 kΩ, Ra = 100 kΩ, Rf = 160 kΩ (gain = 1.6), reference temperature = 30 °C.", body
    ))

    obs_exp9_data = [
        [Paragraph("<b>Sr. No.</b>", th_cell), Paragraph("<b>Temperature (°C)</b>", th_cell), Paragraph("<b>RT (kΩ)</b>", th_cell), Paragraph("<b>VB − VA (V)</b>", th_cell), Paragraph("<b>ΔV theoretical (V)</b>", th_cell), Paragraph("<b>ΔV measured (V)</b>", th_cell)],
        [Paragraph("1", tb_cell), Paragraph("30", tb_cell), Paragraph("5.00", tb_cell), Paragraph("0.000", tb_cell), Paragraph("0.000", tb_cell), Paragraph("0.00", tb_cell)],
        [Paragraph("2", tb_cell), Paragraph("35", tb_cell), Paragraph("4.41", tb_cell), Paragraph("0.157", tb_cell), Paragraph("0.251", tb_cell), Paragraph("0.24", tb_cell)],
        [Paragraph("3", tb_cell), Paragraph("40", tb_cell), Paragraph("3.82", tb_cell), Paragraph("0.334", tb_cell), Paragraph("0.535", tb_cell), Paragraph("0.55", tb_cell)],
        [Paragraph("4", tb_cell), Paragraph("45", tb_cell), Paragraph("3.41", tb_cell), Paragraph("0.473", tb_cell), Paragraph("0.756", tb_cell), Paragraph("0.74", tb_cell)],
        [Paragraph("5", tb_cell), Paragraph("50", tb_cell), Paragraph("2.99", tb_cell), Paragraph("0.629", tb_cell), Paragraph("1.006", tb_cell), Paragraph("1.02", tb_cell)],
        [Paragraph("6", tb_cell), Paragraph("55", tb_cell), Paragraph("2.69", tb_cell), Paragraph("0.751", tb_cell), Paragraph("1.202", tb_cell), Paragraph("1.19", tb_cell)],
        [Paragraph("7", tb_cell), Paragraph("60", tb_cell), Paragraph("2.37", tb_cell), Paragraph("0.892", tb_cell), Paragraph("1.427", tb_cell), Paragraph("1.45", tb_cell)]
    ]
    t_obs9 = Table(obs_exp9_data, colWidths=[55, 95, 85, 90, 95, 85])
    t_obs9.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_BG),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_obs9)
    story.append(Spacer(1, 4))

    story.append(Paragraph("Calculations", sec_head))
    story.append(Paragraph(
        "&beta; = ln(R30/R50) / (1/303.15 &minus; 1/323.15) = ln(5.00/2.99) / 2.042 &times; 10⁻⁴ &approx; <b>2518 K</b>.<br/>"
        "At 50 °C: &Delta;V = 1.6 &times; 5 &times; (5/(5 + 2.99) &minus; 0.5) = 1.006 V (measured 1.02 V).<br/>"
        "Average sensitivity (30 °C &rarr; 60 °C) = (1.45 &minus; 0.00) / 30 &approx; <b>48 mV/°C</b>.", body
    ))

    story.append(Paragraph("Graph", sec_head))
    p_fig9_g = fig_dir / "ref_fig_exp9_graphs.png"
    if p_fig9_g.exists():
        story.append(Image(str(p_fig9_g), width=440, height=180))
        story.append(Paragraph("Fig. 9.2: (a) RT vs temperature (NTC characteristic), (b) ΔV vs temperature", caption_style))

    story.append(Paragraph("Result", sec_head))
    story.append(Paragraph(
        "The designed circuit gives &Delta;V = 0 V at 30 °C, &approx; 1 V at 50 °C and 1.45 V at 60 °C (&approx; 48 mV/°C); "
        "thermistor constant &beta; &approx; 2518 K.", body
    ))

    story.append(Paragraph("Conclusion", sec_head))
    story.append(Paragraph(
        "The thermistor resistance falls exponentially with temperature, and the bridge with difference amplifier "
        "converts it into a voltage that is zero at the reference temperature and nearly linear over the range. "
        "Small errors are due to resistor tolerance, self-heating and thermometer reading error.", body
    ))

    # =========================================================================
    # PAGE 14: EXPERIMENT 10 — AIM, APPARATUS, THEORY, CIRCUIT DIAGRAM, PROCEDURE 1-3
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("Experiment 10: R-2R Ladder Digital-to-Analog Converter", exp_title))

    story.append(Paragraph("Aim", sec_head))
    story.append(Paragraph(
        "To design and study the working of a 3-bit R-2R ladder DAC using an op-amp, and to verify the output "
        "voltage for all digital input combinations.", body
    ))

    story.append(Paragraph("Apparatus", sec_head))
    story.append(Paragraph(
        "IC 741 op-amp, resistors (R = 10 kΩ, 2R = 20 kΩ, Rf = 10 kΩ), SPDT switches / jumper wires for the bits, "
        "DC power supply (±12 V and Vref = 5 V), digital multimeter, breadboard and connecting wires.", body
    ))

    story.append(Paragraph("Theory", sec_head))
    story.append(Paragraph(
        "An <b>R-2R ladder</b> is a network of only two resistor values (R and 2R) arranged like a ladder. Each bit "
        "connects its 2R leg either to Vref (bit = 1) or to ground (bit = 0). The ladder divides the reference voltage "
        "in binary-weighted steps, and the op-amp converts it into an output voltage proportional to the binary "
        "input. Looking into any node towards the left, the ladder resistance is always 2R &parallel; 2R = R, which allows "
        "the circuit to be analysed one node at a time with Thevenin's theorem.", body
    ))

    story.append(Paragraph(
        "<b>Condition 1 (a &rarr; Vref, b, c &rarr; GND):</b> at node x, 2R to ground &parallel; 2R to Vref gives Vth = Vref/2, Rth = R. "
        "Adding the series R gives 2R, which halves again at y (Vref/4, R) and at z (Vref/8, R). Hence Vz = Vref/8. "
        "Similarly <b>condition 2 (b &rarr; Vref)</b> gives Vz = Vref/4 and <b>condition 3 (c &rarr; Vref)</b> gives Vz = Vref/2.", body
    ))

    story.append(Paragraph(
        "Node z sees a Thevenin source Vz with Rth = R driving the virtual ground of the inverting amplifier, so Vo "
        "= &minus;(Rf/R)Vz. By superposition, with Rf = R:", body
    ))
    story.append(Paragraph(
        "<i>V<sub>o</sub></i> = &minus;<i>V<sub>ref</sub></i> ( <i>D</i><sub>2</sub>/2 + <i>D</i><sub>1</sub>/4 + <i>D</i><sub>0</sub>/8 ) = "
        "&minus; (<i>V<sub>ref</sub></i> / 2<sup>3</sup>) ( 4<i>D</i><sub>2</sub> + 2<i>D</i><sub>1</sub> + <i>D</i><sub>0</sub> )", formula_disp
    ))

    story.append(Paragraph(
        "Resolution (1 LSB) = Vref/2³ = 5/8 = <b>0.625 V</b>; full-scale output (111) = 7/8 &times; Vref = <b>4.375 V</b>.", body
    ))

    story.append(Paragraph("Circuit Diagram", sec_head))
    p_fig10_ckt = fig_dir / "ref_fig_exp10_circuit.png"
    if p_fig10_ckt.exists():
        story.append(Image(str(p_fig10_ckt), width=420, height=200))
        story.append(Paragraph("Fig. 10.1: 3-bit R-2R ladder DAC (R = 10 kΩ, 2R = 20 kΩ, IC 741 supply ±12 V)", caption_style))

    story.append(Paragraph("Procedure", sec_head))
    story.append(Paragraph("1. Connect the R-2R ladder and the inverting amplifier on the breadboard; apply ±12 V to the IC 741.", bullet_style))
    story.append(Paragraph("2. Connect the bit inputs a, b, c to ground (000) and check that Vo &approx; 0 V.", bullet_style))
    story.append(Paragraph("3. Apply each of the 8 input combinations by connecting the bits to Vref (1) or ground (0).", bullet_style))

    # =========================================================================
    # PAGE 15: EXPERIMENT 10 — PROCEDURE 4-5, OBSERVATIONS, CALCULATIONS, GRAPH, ADVANTAGES, RESULT, CONCLUSION
    # =========================================================================
    story.append(PageBreak())

    story.append(Paragraph("4. Measure the output voltage Vo with the multimeter for every combination and tabulate.", bullet_style))
    story.append(Paragraph("5. Compare with the theoretical values and plot Vo against the digital input.", bullet_style))

    story.append(Paragraph("Observations", sec_head))
    story.append(Paragraph(
        "Vref = 5 V, R = 10 kΩ, 2R = 20 kΩ, Rf = R = 10 kΩ.", body
    ))

    obs_exp10_data = [
        [Paragraph("<b>Decimal</b>", th_cell), Paragraph("<b>c (D2)</b>", th_cell), Paragraph("<b>b (D1)</b>", th_cell), Paragraph("<b>a (D0)</b>", th_cell), Paragraph("<b>Vo theoretical (V)</b>", th_cell), Paragraph("<b>Vo measured (V)</b>", th_cell), Paragraph("<b>% error</b>", th_cell)],
        [Paragraph("0", tb_cell), Paragraph("0", tb_cell), Paragraph("0", tb_cell), Paragraph("0", tb_cell), Paragraph("0.000", tb_cell), Paragraph("-0.01", tb_cell), Paragraph("—", tb_cell)],
        [Paragraph("1", tb_cell), Paragraph("0", tb_cell), Paragraph("0", tb_cell), Paragraph("1", tb_cell), Paragraph("-0.625", tb_cell), Paragraph("-0.63", tb_cell), Paragraph("0.80", tb_cell)],
        [Paragraph("2", tb_cell), Paragraph("0", tb_cell), Paragraph("1", tb_cell), Paragraph("0", tb_cell), Paragraph("-1.250", tb_cell), Paragraph("-1.26", tb_cell), Paragraph("0.80", tb_cell)],
        [Paragraph("3", tb_cell), Paragraph("0", tb_cell), Paragraph("1", tb_cell), Paragraph("1", tb_cell), Paragraph("-1.875", tb_cell), Paragraph("-1.88", tb_cell), Paragraph("0.27", tb_cell)],
        [Paragraph("4", tb_cell), Paragraph("1", tb_cell), Paragraph("0", tb_cell), Paragraph("0", tb_cell), Paragraph("-2.500", tb_cell), Paragraph("-2.49", tb_cell), Paragraph("0.40", tb_cell)],
        [Paragraph("5", tb_cell), Paragraph("1", tb_cell), Paragraph("0", tb_cell), Paragraph("1", tb_cell), Paragraph("-3.125", tb_cell), Paragraph("-3.14", tb_cell), Paragraph("0.48", tb_cell)],
        [Paragraph("6", tb_cell), Paragraph("1", tb_cell), Paragraph("1", tb_cell), Paragraph("0", tb_cell), Paragraph("-3.750", tb_cell), Paragraph("-3.76", tb_cell), Paragraph("0.27", tb_cell)],
        [Paragraph("7", tb_cell), Paragraph("1", tb_cell), Paragraph("1", tb_cell), Paragraph("1", tb_cell), Paragraph("-4.375", tb_cell), Paragraph("-4.39", tb_cell), Paragraph("0.34", tb_cell)]
    ]
    t_obs10 = Table(obs_exp10_data, colWidths=[65, 65, 65, 65, 95, 85, 65])
    t_obs10.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TABLE_HDR_CYAN),
        ('BOX', (0,0), (-1,-1), 0.8, TABLE_BORDER),
        ('INNERGRID', (0,0), (-1,-1), 0.5, TABLE_BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 1.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.8),
    ]))
    story.append(t_obs10)
    story.append(Spacer(1, 4))

    story.append(Paragraph("Calculations", sec_head))
    story.append(Paragraph(
        "For input 101: Vo = −5 (1/2 + 0/4 + 1/8) = −5 &times; 0.625 = <b>−3.125 V</b> (measured −3.14 V).<br/>"
        "For input 011: Vo = −5 (0/2 + 1/4 + 1/8) = −5 &times; 0.375 = <b>−1.875 V</b> (measured −1.88 V).", body
    ))

    story.append(Paragraph("Graph", sec_head))
    p_fig10_stair = fig_dir / "ref_fig_exp10_staircase.png"
    if p_fig10_stair.exists():
        story.append(Image(str(p_fig10_stair), width=420, height=200))
        story.append(Paragraph("Fig. 10.2: Output voltage magnitude vs digital input (staircase)", caption_style))

    story.append(Paragraph("Advantages", sec_head))
    story.append(Paragraph("• Only two resistor values (R and 2R) are needed, so it is easy to build and match.", bullet_style))
    story.append(Paragraph("• Easily extended to any number of bits by adding R-2R sections.", bullet_style))
    story.append(Paragraph("• Constant ladder resistance (R) at every node makes the design and analysis simple.", bullet_style))

    story.append(Paragraph("Result", sec_head))
    story.append(Paragraph(
        "The 3-bit R-2R ladder DAC was built and tested. The output changes in equal steps of &approx; 0.625 V from 0 V "
        "(000) to −4.39 V (111), and the measured values agree with the theoretical values within about 1 %.", body
    ))

    story.append(Paragraph("Conclusion", sec_head))
    story.append(Paragraph(
        "The R-2R ladder DAC successfully converts a digital input into a proportional analog voltage using only "
        "two resistor values. The accuracy depends on the tolerance of the resistors and on the op-amp's offset "
        "voltage; the small negative offset at 000 and the slight errors at other codes are due to these factors.", body
    ))

    print(f"Building reference-matched PDF at {out_pdf_path}...")
    doc.build(story, canvasmaker=ReferenceNumberedCanvas)
    print("Done! Copying to root workspace...")
    import shutil
    shutil.copyfile(out_pdf_path, root_pdf)
    print(f"Copied to {root_pdf}")

if __name__ == "__main__":
    build_pdf()
